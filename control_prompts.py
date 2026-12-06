#!/usr/bin/env python3
"""Contrôle les lots par le texte des prompts, sans lire le fichier de correspondance.

Classement : SHA-256(document normalisé + NUL + question exacte).
Normalisation : CRLF/CR -> LF, puis retrait des seuls retours de ligne de bord.
Le document source et le format du wrapper sont vérifiés séparément.

Pour tester une copie, passer son chemin avec --article et/ou --documentation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

PHASE = Path(__file__).resolve().parent
BLOCK_RE = re.compile(
    r"^## Identifiant de journal : `([^`]+)`\n\n### PROMPT À ENVOYER\n\n~~~~text\n(.*?)\n~~~~$",
    re.M | re.S,
)
OPEN = b"\n\n<document>\n"
CLOSE = b"</document>"
AFTER_CLOSE = b"\n\nQuestion : "


def normalize_document(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n").strip(b"\n")


def cell_key(document: bytes, question: str) -> str:
    return hashlib.sha256(normalize_document(document) + b"\0" + question.encode("utf-8")).hexdigest()


def parse_prompt(text: str):
    raw = text.encode("utf-8")
    if raw.count(b"<document>") != 1 or raw.count(CLOSE) != 1 or OPEN not in raw:
        return None
    instruction, tail = raw.split(OPEN, 1)
    if CLOSE not in tail:
        return None
    document_block, after_close = tail.split(CLOSE, 1)
    qmatch = re.fullmatch(rb"(?:\r?\n)*Question : ([^\r\n]*)(?:\r?\n)*", after_close)
    if qmatch is None:
        return None
    question = qmatch.group(1).decode("utf-8")
    after_ok = after_close.startswith(AFTER_CLOSE)
    return instruction, document_block, question, after_ok


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--article", type=Path, default=PHASE / "prompts_a_copier.md")
    parser.add_argument("--documentation", type=Path, default=PHASE / "prompts_documentation.md")
    args = parser.parse_args(argv)

    data = json.loads((PHASE / "questions_et_references.json").read_text(encoding="utf-8"))
    common_instruction = data["common_prompt"]["system"].encode("utf-8")
    variant_ids = list(data["variants"])
    lots = (("article", args.article), ("documentation", args.documentation))
    all_ok = True
    total_prompts = 0
    all_ids: set[str] = set()
    print("CONTRÔLE DES PROMPTS PHASE 2 — classement par hash(document normalisé + question exacte), sans correspondance")

    for fixture_id, path in lots:
        markdown = path.read_text(encoding="utf-8")
        blocks = list(BLOCK_RE.finditer(markdown))
        questions = {q["id"]: q for q in data["fixtures"][fixture_id]["questions"]}
        question_ids = list(questions)
        expected_cells = {(v, qid) for v in variant_ids for qid in question_ids}
        expected_by_hash: dict[str, list[tuple[str, str]]] = {}
        for variant in variant_ids:
            source = (PHASE / "variantes" / fixture_id / f"{variant}.md").read_bytes()
            for qid, q in questions.items():
                expected_by_hash.setdefault(cell_key(source, q["question"]), []).append((variant, qid))

        counts: Counter[tuple[str, str]] = Counter()
        unknown = 0
        instruction_hashes: set[str] = set()
        instruction_exact = 0
        doc_hash_matches = 0
        doc_byte_exact = 0
        wrapper_exact = 0
        question_exact = 0
        id_leaks = 0
        label_leaks = 0
        id_counts: Counter[str] = Counter()

        for match in blocks:
            prompt_id, prompt_text = match.group(1), match.group(2)
            id_counts[prompt_id] += 1
            all_ids.add(prompt_id)
            parsed = parse_prompt(prompt_text)
            if parsed is None:
                unknown += 1
                continue
            instruction, document_block, question_text, after_ok = parsed
            instruction_hashes.add(hashlib.sha256(instruction).hexdigest())
            if instruction == common_instruction:
                instruction_exact += 1
            sent_bytes = prompt_text.encode("utf-8")
            if prompt_id.encode("ascii", errors="ignore") in sent_bytes:
                id_leaks += 1
            if any(label.encode("utf-8") in sent_bytes for label in variant_ids):
                label_leaks += 1

            # Classification uses only the normalized document text and exact question.
            candidates = expected_by_hash.get(cell_key(document_block, question_text), [])
            if len(candidates) != 1:
                unknown += 1
                continue
            variant, qid = candidates[0]
            counts[(variant, qid)] += 1
            if question_text == questions[qid]["question"]:
                question_exact += 1

            source = (PHASE / "variantes" / fixture_id / f"{variant}.md").read_bytes()
            if normalize_document(document_block) == normalize_document(source):
                doc_hash_matches += 1
            # The closing tag is on its own line after one blank line. Keep source bytes intact.
            separator = b"\n" if source.endswith(b"\n") else b"\n\n"
            exact_block = document_block == source + separator
            if exact_block:
                doc_byte_exact += 1
            if exact_block and after_ok:
                wrapper_exact += 1

        duplicates = sum(n - 1 for n in counts.values() if n > 1)
        duplicate_cells = [
            (variant, qid, counts[(variant, qid)])
            for variant in variant_ids
            for qid in question_ids
            if counts[(variant, qid)] > 1
        ]
        missing_cells = [
            (variant, qid)
            for variant in variant_ids
            for qid in question_ids
            if (variant, qid) not in counts
        ]
        missing = len(missing_cells)
        expected_count = len(expected_cells)
        duplicate_ids = sum(n - 1 for n in id_counts.values() if n > 1)
        grid_ok = len(blocks) == expected_count and unknown == 0 and duplicates == 0 and missing == 0 and duplicate_ids == 0
        instruction_hash = next(iter(instruction_hashes)) if len(instruction_hashes) == 1 else "ECHEC"
        instruction_ok = len(instruction_hashes) == 1 and instruction_exact == expected_count
        document_ok = doc_hash_matches == expected_count and doc_byte_exact == expected_count
        wrapper_ok = wrapper_exact == expected_count and question_exact == expected_count
        leakage_ok = id_leaks == 0 and label_leaks == 0
        lot_ok = grid_ok and instruction_ok and document_ok and wrapper_ok and leakage_ok
        all_ok = all_ok and lot_ok
        total_prompts += len(blocks)

        duplicate_report = ", ".join(f"{v}×{q} ({n} occurrences)" for v, q, n in duplicate_cells) or "aucune"
        missing_report = ", ".join(f"{v}×{q}" for v, q in missing_cells) or "aucune"
        print(
            f"{fixture_id}: fichier={path} ; prompts={len(blocks)} ; cellules_reconnues={sum(counts.values())}/{expected_count} ; "
            f"inconnues={unknown} ; doublons_excedentaires={duplicates} ; cellules_doublonnees=[{duplicate_report}] ; "
            f"manquantes={missing} ; cellules_manquantes=[{missing_report}] ; PASS={grid_ok}"
        )
        for variant in variant_ids:
            cells = " ".join(f"{qid}={counts[(variant, qid)]}" for qid in question_ids)
            print(f"  {variant}: {cells}")
        print(f"{fixture_id}: IDs_doublons={duplicate_ids} ; consigne_exacte={instruction_exact}/{expected_count} ; hashes_consigne_distincts={len(instruction_hashes)} ; SHA256_consigne={instruction_hash} ; PASS={instruction_ok and duplicate_ids == 0}")
        print(f"{fixture_id}: hash_document_normalise={doc_hash_matches}/{expected_count} ; document_octet_pour_octet={doc_byte_exact}/{expected_count} ; formatage_wrapper={wrapper_exact}/{expected_count} ; question_exacte={question_exact}/{expected_count} ; PASS={document_ok and wrapper_ok}")
        print(f"{fixture_id}: identifiants_dans_texte_envoye={id_leaks} ; noms_variantes_dans_texte_envoye={label_leaks} ; PASS={leakage_ok}")

    all_ok = all_ok and total_prompts == 48 and len(all_ids) == 48
    print(f"total: prompts={total_prompts} ; identifiants_uniques={len(all_ids)} ; PASS={all_ok}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
