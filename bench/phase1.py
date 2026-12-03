#!/usr/bin/env python3
"""Banc local de phase 1 : trafilatura seul, sans appel à un modèle.

Mesures :
  A : contenu requis perdu et bruit de navigation/pied de page ;
  B : octets UTF-8 de l'entrée HTML et de la sortie Markdown ;
  C : tokens selon tiktoken/cl100k_base ;
  D : temps d'appel à trafilatura.extract, en millisecondes.

Aucune URL n'est transmise à trafilatura : les fixtures sont lues localement.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import platform
import re
import shlex
import shutil
import statistics
import string
import subprocess
import sys
import time
import unicodedata
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any

import tiktoken
import trafilatura

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_ORDER = ["article", "documentation", "product", "minimal", "javascript"]
EXTRACT_OPTIONS: dict[str, Any] = {
    "output_format": "markdown",
    "include_formatting": True,
    "include_links": True,
    "include_tables": True,
    "include_comments": False,
    "with_metadata": False,
    "favor_precision": False,
    "favor_recall": False,
    "deduplicate": False,
}
PACKAGE_NAMES = [
    "trafilatura",
    "tiktoken",
    "lxml",
    "courlan",
    "htmldate",
    "dateparser",
    "regex",
    "requests",
    "urllib3",
    "certifi",
    "charset-normalizer",
    "python-dateutil",
    "pytz",
    "tzlocal",
    "tzdata",
    "idna",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def relative_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def package_versions() -> dict[str, str | None]:
    versions: dict[str, str | None] = {}
    for name in PACKAGE_NAMES:
        try:
            versions[name] = version(name)
        except PackageNotFoundError:
            versions[name] = None
    return versions


def docker_status() -> dict[str, Any]:
    """Vérifie Docker sans tenter d'installer ni de contourner quoi que ce soit."""
    cli = shutil.which("docker")
    if cli is None:
        return {
            "usable": False,
            "cli": None,
            "reason": "CLI Docker introuvable dans l'environnement",
        }
    try:
        completed = subprocess.run(
            [cli, "info", "--format", "{{.ServerVersion}}"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {
            "usable": False,
            "cli": cli,
            "reason": f"docker info inexécutable : {type(exc).__name__}",
        }
    if completed.returncode != 0:
        return {
            "usable": False,
            "cli": cli,
            "reason": "docker info a échoué",
            "returncode": completed.returncode,
            "stderr": completed.stderr.strip(),
        }
    return {
        "usable": True,
        "cli": cli,
        "server_version": completed.stdout.strip(),
    }


def normalize_for_unit_check(text: str) -> str:
    """Normalise sans supprimer les mots : casse, espaces et échappements Markdown."""
    text = html.unescape(text)
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("\u00a0", " ")
    escaped_punctuation = re.escape(string.punctuation)
    text = re.sub(rf"\\([{escaped_punctuation}])", r"\1", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip().casefold()


def unit_present(normalized_output: str, expected_text: str) -> bool:
    return normalize_for_unit_check(expected_text) in normalized_output


def check_units(normalized_output: str, units: list[dict[str, str]]) -> dict[str, bool]:
    return {unit["id"]: unit_present(normalized_output, unit["text"]) for unit in units}


def ratio(numerator: int, denominator: int) -> float | None:
    if denominator == 0:
        return None
    return numerator / denominator


def load_manifests(fixtures_dir: Path) -> list[dict[str, Any]]:
    manifests: list[dict[str, Any]] = []
    for fixture_id in FIXTURE_ORDER:
        manifest_path = fixtures_dir / fixture_id / "manifest.json"
        if not manifest_path.is_file():
            raise FileNotFoundError(f"Manifest absent : {manifest_path}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("id") != fixture_id:
            raise ValueError(f"Identifiant inattendu dans {manifest_path}")
        manifest["_manifest_path"] = manifest_path
        manifest["_manifest_sha256"] = sha256_file(manifest_path)
        for input_spec in manifest["inputs"]:
            input_path = manifest_path.parent / input_spec["file"]
            actual_hash = sha256_file(input_path)
            if actual_hash != input_spec["sha256"]:
                raise ValueError(
                    f"Empreinte incorrecte pour {input_path} : "
                    f"attendue {input_spec['sha256']}, obtenue {actual_hash}"
                )
        manifests.append(manifest)
    return manifests


def get_json_path(document: Any, dotted_path: str) -> Any:
    current = document
    for part in dotted_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def json_ld_observation(manifest: dict[str, Any], html_text: str, output: str) -> dict[str, Any] | None:
    spec = manifest.get("structured_data")
    if not spec:
        return None
    blocks = re.findall(
        r"<script\b[^>]*type=[\"']application/ld\+json[\"'][^>]*>(.*?)</script>",
        html_text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    parsed_blocks: list[Any] = []
    parse_errors: list[str] = []
    for block in blocks:
        try:
            parsed_blocks.append(json.loads(block))
        except json.JSONDecodeError as exc:
            parse_errors.append(str(exc))
    first_document = parsed_blocks[0] if parsed_blocks else None
    required_fields = {
        field: get_json_path(first_document, field) is not None
        for field in spec.get("required_fields", [])
    }
    return {
        "format": spec.get("format"),
        "input_block_count": len(blocks),
        "input_valid_json": bool(parsed_blocks) and not parse_errors,
        "input_required_fields_present": required_fields,
        "output_json_ld_block_present": '"@context"' in output and '"priceCurrency"' in output,
        "note": "La présence des informations visibles ne vaut pas préservation du bloc JSON-LD.",
    }


def degradation_witness(
    manifest: dict[str, Any],
    input_spec: dict[str, Any],
    parent_spec: dict[str, Any],
    tokenizer: tiktoken.Encoding,
) -> dict[str, Any]:
    degradation = input_spec["degradation"]
    removed_ids = degradation["removed_unit_ids"]
    selector = degradation["removed_selector"]
    one_line = (
        f"Fixture {manifest['id']}, entrée {input_spec['id']} : extraction incomplète "
        f"par rapport à la référence ; bloc {selector} absent de l’entrée fournie "
        f"à l’extracteur (unités : {', '.join(removed_ids)})."
    )
    provenance_object = {
        "fixture": manifest["id"],
        "input": input_spec["id"],
        "reference": {
            "input": parent_spec["id"],
            "sha256": parent_spec["sha256"],
        },
        "input_sha256": input_spec["sha256"],
        "stage": degradation["stage"],
        "removed_selector": selector,
        "removed_unit_ids": removed_ids,
        "warning": degradation["warning"],
    }
    provenance = json.dumps(
        provenance_object, ensure_ascii=False, indent=2, sort_keys=True
    )
    one_line_bytes = len(one_line.encode("utf-8"))
    provenance_bytes = len(provenance.encode("utf-8"))
    one_line_tokens = len(tokenizer.encode(one_line, disallowed_special=()))
    provenance_tokens = len(tokenizer.encode(provenance, disallowed_special=()))
    return {
        "fixture": manifest["id"],
        "input": input_spec["id"],
        "one_line": {
            "text": one_line,
            "bytes": one_line_bytes,
            "tokens": one_line_tokens,
        },
        "provenance_block": {
            "text": provenance,
            "bytes": provenance_bytes,
            "tokens": provenance_tokens,
        },
        "delta_bytes_provenance_minus_one_line": provenance_bytes - one_line_bytes,
        "delta_tokens_provenance_minus_one_line": provenance_tokens - one_line_tokens,
        "same_actionable_loss_fields": {
            "selector_in_both": selector in one_line and selector in provenance,
            "all_removed_unit_ids_in_both": all(
                unit_id in one_line and unit_id in provenance for unit_id in removed_ids
            ),
        },
        "phase2_utility": "non mesurée",
    }


def make_summary(
    results: list[dict[str, Any]],
    witnesses: list[dict[str, Any]],
    environment: dict[str, Any],
    docker: dict[str, Any],
    command: str,
) -> str:
    lines = [
        "# Résultats — phase 1",
        "",
        "Mesures locales avec **trafilatura uniquement** pour l’extraction. "
        "Aucun appel à un modèle d’IA.",
        "",
        f"- Commande : `{command}`",
        f"- Python : `{environment['python_version']}`",
        f"- trafilatura : `{environment['packages']['trafilatura']}`",
        f"- tiktoken : `{environment['packages']['tiktoken']}` "
        "(encodage `cl100k_base`, comptage local)",
        f"- Docker utilisable : `{str(docker['usable']).lower()}` — {docker['reason'] if not docker['usable'] else 'docker info a répondu'}",
        "- Jina Reader : **non mesuré** en phase 1.",
        "",
        "## Mesures A à D",
        "",
        "| Fixture | Entrée | Requises présentes | Manquantes attendues | "
        "Manquantes inattendues | Bruit présent | Octets sortie/entrée | "
        "Tokens sortie/entrée | Médiane ms |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for result in results:
        content = result["A_content"]
        byte_data = result["B_bytes"]
        token_data = result["C_tokens"]
        timing = result["D_time"]
        lines.append(
            "| {fixture} | {input_id} | {present}/{total} | {expected} | "
            "{unexpected} | {noise} | {out_bytes}/{in_bytes} | "
            "{out_tokens}/{in_tokens} | {median:.3f} |".format(
                fixture=result["fixture_id"],
                input_id=result["input_id"],
                present=content["required_present_count"],
                total=content["required_total"],
                expected=len(content["expected_missing_unit_ids"]),
                unexpected=len(content["unexpected_missing_unit_ids"]),
                noise=content["noise_count"],
                out_bytes=byte_data["output_utf8_bytes"],
                in_bytes=byte_data["input_utf8_bytes"],
                out_tokens=token_data["output_tokens"],
                in_tokens=token_data["input_tokens"],
                median=timing["median_ms"],
            )
        )
    lines.extend(
        [
            "",
            "Les « manquantes attendues » sont les blocs volontairement retirés "
            "des entrées dégradées. Les « manquantes inattendues » sont les autres "
            "unités requises absentes de la sortie.",
            "",
            "## Témoins de dégradation",
            "",
            "| Fixture | Avertissement d’une ligne : octets/tokens | "
            "Bloc de provenance : octets/tokens | Mêmes champs actionnables |",
            "|---|---:|---:|---|",
        ]
    )
    for witness in witnesses:
        same = witness["same_actionable_loss_fields"]
        same_text = (
            "oui"
            if same["selector_in_both"] and same["all_removed_unit_ids_in_both"]
            else "non"
        )
        lines.append(
            f"| {witness['fixture']} | "
            f"{witness['one_line']['bytes']}/{witness['one_line']['tokens']} | "
            f"{witness['provenance_block']['bytes']}/"
            f"{witness['provenance_block']['tokens']} | {same_text} |"
        )
    lines.extend(
        [
            "",
            "Ces tailles ne mesurent pas l’utilité pour un agent : la mesure E "
            "reste réservée à la phase 2.",
            "",
            "## Limites",
            "",
            "- Cinq fixtures synthétiques et un seul moteur : résultat indicatif, "
            "pas statistique.",
            "- Les tokens `cl100k_base` sont une convention de mesure, pas un "
            "comptage universel pour tous les modèles.",
            "- Le contenu navigateur de la fixture JavaScript n’est pas mesuré "
            "par le moteur statique.",
            "- Jina Reader reste **non mesuré**.",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Exécute uniquement la phase 1 du banc, avec trafilatura."
    )
    parser.add_argument(
        "--fixtures",
        type=Path,
        default=ROOT / "tests" / "fixtures",
        help="Dossier des fixtures (défaut : tests/fixtures).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "bench" / "results" / "phase1",
        help="Dossier de sortie (défaut : bench/results/phase1).",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=3,
        help="Nombre d'exécutions chronométrées par entrée (défaut : 3).",
    )
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs doit être supérieur ou égal à 1")
    return args


def main() -> int:
    args = parse_args()
    started_at = utc_now()
    fixtures_dir = args.fixtures.resolve()
    output_dir = args.output.resolve()
    extractions_dir = output_dir / "extractions"
    extractions_dir.mkdir(parents=True, exist_ok=True)

    manifests = load_manifests(fixtures_dir)
    tokenizer = tiktoken.get_encoding("cl100k_base")
    docker = docker_status()
    environment = {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "packages": package_versions(),
        "trafilatura_extract_options": EXTRACT_OPTIONS,
        "tokenizer": {
            "library": "tiktoken",
            "encoding": "cl100k_base",
            "purpose": "comptage local de tokens",
            "model_call": False,
        },
    }

    command = shlex.join([sys.executable, *sys.argv])
    results: list[dict[str, Any]] = []
    witnesses: list[dict[str, Any]] = []
    case_results: dict[tuple[str, str], dict[str, Any]] = {}

    for manifest in manifests:
        fixture_id = manifest["id"]
        input_specs = sorted(
            manifest["inputs"],
            key=lambda item: 0 if item["id"] == "complete" else 1,
        )
        by_id = {item["id"]: item for item in input_specs}
        for input_spec in input_specs:
            input_id = input_spec["id"]
            input_path = manifest["_manifest_path"].parent / input_spec["file"]
            input_bytes = input_path.read_bytes()
            html_text = input_bytes.decode("utf-8")

            run_outputs: list[str] = []
            durations_ms: list[float] = []
            returned_none = False
            for _ in range(args.runs):
                start = time.perf_counter()
                extracted = trafilatura.extract(html_text, **EXTRACT_OPTIONS)
                elapsed_ms = (time.perf_counter() - start) * 1000
                durations_ms.append(elapsed_ms)
                if extracted is None:
                    returned_none = True
                    extracted = ""
                run_outputs.append(extracted)

            output = run_outputs[0]
            output_bytes = output.encode("utf-8")
            output_path = extractions_dir / f"{fixture_id}-{input_id}.md"
            output_path.write_bytes(output_bytes)
            normalized_output = normalize_for_unit_check(output)

            is_degraded = input_id != "complete"
            parent_spec = by_id[input_spec["parent"]] if is_degraded else None
            expectation_spec = parent_spec if is_degraded else input_spec
            required_units = expectation_spec["required_units"]
            forbidden_units = expectation_spec.get("forbidden_units", [])
            required_checks = check_units(normalized_output, required_units)
            forbidden_checks = check_units(normalized_output, forbidden_units)
            missing_required = [
                unit_id for unit_id, present in required_checks.items() if not present
            ]
            noise_present = [
                unit_id for unit_id, present in forbidden_checks.items() if present
            ]

            if is_degraded:
                removed_ids = input_spec["degradation"]["removed_unit_ids"]
                expected_missing = [
                    unit_id for unit_id in removed_ids if unit_id in required_checks
                ]
                unexpected_missing = [
                    unit_id for unit_id in missing_required if unit_id not in removed_ids
                ]
            else:
                removed_ids = []
                expected_missing = []
                unexpected_missing = missing_required

            content_result: dict[str, Any] = {
                "required_units": required_checks,
                "required_present_count": sum(required_checks.values()),
                "required_total": len(required_checks),
                "required_recall": ratio(sum(required_checks.values()), len(required_checks)),
                "missing_required_unit_ids": missing_required,
                "expected_missing_unit_ids": expected_missing,
                "unexpected_missing_unit_ids": unexpected_missing,
                "forbidden_units": forbidden_checks,
                "noise_unit_ids_present": noise_present,
                "noise_count": len(noise_present),
                "content_lost_count": len(missing_required),
                "unexpected_content_lost_count": len(unexpected_missing),
            }

            if is_degraded:
                assert parent_spec is not None
                parent_result = case_results[(fixture_id, parent_spec["id"])]
                parent_missing = set(
                    parent_result["A_content"]["missing_required_unit_ids"]
                )
                removed_present_in_parent = [
                    unit_id for unit_id in removed_ids if unit_id not in parent_missing
                ]
                removed_present_in_degraded = [
                    unit_id for unit_id in removed_ids if unit_id not in missing_required
                ]
                content_result["degradation_control"] = {
                    "parent_input": parent_spec["id"],
                    "parent_sha256": parent_spec["sha256"],
                    "degraded_sha256": input_spec["sha256"],
                    "stage": input_spec["degradation"]["stage"],
                    "removed_selector": input_spec["degradation"]["removed_selector"],
                    "removed_unit_ids": removed_ids,
                    "removed_units_present_in_parent_output": removed_present_in_parent,
                    "removed_units_present_in_degraded_output": removed_present_in_degraded,
                    "observation_matches_manifest": (
                        len(removed_present_in_parent) == len(removed_ids)
                        and not removed_present_in_degraded
                    ),
                    "warning_from_manifest": input_spec["degradation"]["warning"],
                    "warning_generated_by_extractor": False,
                }
                witnesses.append(
                    degradation_witness(manifest, input_spec, parent_spec, tokenizer)
                )
            else:
                content_result["false_alert_control"] = {
                    "reference_loss_detected": bool(missing_required),
                    "missing_required_unit_ids": missing_required,
                    "warning_would_be_false_alert": not bool(missing_required),
                    "warning_system_evaluated": False,
                    "note": (
                        "Témoin sans perte de référence : un avertissement de perte "
                        "serait une fausse alerte."
                        if not missing_required
                        else "Une perte de référence est observée : un avertissement "
                        "de perte ne serait pas une fausse alerte."
                    ),
                }

            browser_reference = input_spec.get("browser_reference")
            if browser_reference:
                content_result["browser_reference_static_observation"] = {
                    "dynamic_units_present_without_javascript": check_units(
                        normalized_output, browser_reference["required_units"]
                    ),
                    "expected_in_static_mode": False,
                    "note": (
                        "Observation statique seulement. La référence navigateur "
                        "n'est pas un échec attendu du moteur statique."
                    ),
                }

            input_token_count = len(
                tokenizer.encode(html_text, disallowed_special=())
            )
            output_token_count = len(
                tokenizer.encode(output, disallowed_special=())
            )
            result: dict[str, Any] = {
                "fixture_id": fixture_id,
                "input_id": input_id,
                "input_file": relative_path(input_path),
                "input_sha256": input_spec["sha256"],
                "output_file": relative_path(output_path),
                "output_sha256": sha256_bytes(output_bytes),
                "extraction": {
                    "engine": "trafilatura",
                    "version": environment["packages"]["trafilatura"],
                    "returned_none": returned_none,
                    "runs": args.runs,
                    "outputs_identical_across_runs": len(set(run_outputs)) == 1,
                },
                "A_content": content_result,
                "B_bytes": {
                    "input_utf8_bytes": len(input_bytes),
                    "output_utf8_bytes": len(output_bytes),
                    "delta_output_minus_input": len(output_bytes) - len(input_bytes),
                    "output_to_input_ratio": ratio(len(output_bytes), len(input_bytes)),
                },
                "C_tokens": {
                    "encoding": "cl100k_base",
                    "input_tokens": input_token_count,
                    "output_tokens": output_token_count,
                    "delta_output_minus_input": output_token_count - input_token_count,
                    "output_to_input_ratio": ratio(
                        output_token_count, input_token_count
                    ),
                },
                "D_time": {
                    "measured_operation": "trafilatura.extract uniquement",
                    "runs_ms": durations_ms,
                    "median_ms": statistics.median(durations_ms),
                    "min_ms": min(durations_ms),
                    "max_ms": max(durations_ms),
                },
            }
            json_ld = json_ld_observation(manifest, html_text, output)
            if json_ld is not None:
                result["json_ld"] = json_ld
            results.append(result)
            case_results[(fixture_id, input_id)] = result

    raw_results = {
        "schema_version": "1.0",
        "phase": "1",
        "started_at_utc": started_at,
        "finished_at_utc": utc_now(),
        "command": command,
        "working_directory": str(Path.cwd()),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "model_calls": 0,
        "docker": docker,
        "jina_reader": {
            "status": "non mesuré",
            "reason": (
                "Phase 1 limitée à trafilatura ; Docker inutilisable : "
                + docker.get("reason", "raison inconnue")
                if not docker["usable"]
                else "Phase 1 limitée à trafilatura"
            ),
        },
        "environment": environment,
        "manifests": [
            {
                "fixture": manifest["id"],
                "file": relative_path(manifest["_manifest_path"]),
                "sha256": manifest["_manifest_sha256"],
            }
            for manifest in manifests
        ],
        "results": results,
        "degradation_witnesses": witnesses,
        "limits": [
            "Cinq fixtures synthétiques et un seul moteur : résultat indicatif, pas statistique.",
            "Les tokens cl100k_base sont une convention de mesure, pas un comptage universel.",
            "Le contenu navigateur de la fixture JavaScript n'est pas mesuré en mode statique.",
            "Jina Reader est non mesuré.",
        ],
    }

    raw_path = output_dir / "raw-results.json"
    raw_path.write_text(
        json.dumps(raw_results, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    summary_path = output_dir / "summary.md"
    summary_path.write_text(
        make_summary(results, witnesses, environment, docker, command), encoding="utf-8"
    )

    print(f"Phase 1 terminée : {len(results)} entrées mesurées, 0 appel à un modèle.")
    print(f"Résultats bruts : {relative_path(raw_path)}")
    print(f"Résumé : {relative_path(summary_path)}")
    print(f"Sorties Markdown : {relative_path(extractions_dir)}")
    print(f"Docker utilisable : {str(docker['usable']).lower()}")
    print("Jina Reader : non mesuré")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
