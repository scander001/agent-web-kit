"""Tests locaux des fixtures et du contrat de la phase 1.

Ces tests n'appellent aucun modèle et ne mesurent pas la phase 2.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from lxml import etree, html

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"


def load_manifest(fixture_id: str) -> dict:
    return json.loads(
        (FIXTURES / fixture_id / "manifest.json").read_text(encoding="utf-8")
    )


def test_fixture_hashes_match_manifests() -> None:
    for manifest_path in sorted(FIXTURES.glob("*/manifest.json")):
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for input_spec in manifest["inputs"]:
            input_path = manifest_path.parent / input_spec["file"]
            actual = hashlib.sha256(input_path.read_bytes()).hexdigest()
            assert actual == input_spec["sha256"], input_path


def remove_blank_text_nodes(root: etree._Element) -> None:
    for element in root.iter():
        if element.text is not None and not element.text.strip():
            element.text = None
        if element.tail is not None and not element.tail.strip():
            element.tail = None


def test_degraded_fixtures_only_remove_the_declared_block() -> None:
    cases = [
        ("article", "mur-aux-lichens"),
        ("documentation", "depannage"),
    ]
    for fixture_id, removed_id in cases:
        fixture_dir = FIXTURES / fixture_id
        source = html.fromstring((fixture_dir / "source.html").read_bytes())
        degraded = html.fromstring((fixture_dir / "degraded.html").read_bytes())
        assert source.get_element_by_id(removed_id) is not None
        assert not degraded.xpath(f"//*[@id='{removed_id}']")
        source.get_element_by_id(removed_id).drop_tree()
        remove_blank_text_nodes(source)
        remove_blank_text_nodes(degraded)
        assert etree.tostring(source, method="c14n") == etree.tostring(
            degraded, method="c14n"
        )


def test_phase1_contract_and_controls(tmp_path: Path) -> None:
    output_dir = tmp_path / "phase1"
    completed = subprocess.run(
        [
            sys.executable,
            str(ROOT / "bench" / "phase1.py"),
            "--fixtures",
            str(FIXTURES),
            "--output",
            str(output_dir),
            "--runs",
            "2",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert "0 appel à un modèle" in completed.stdout
    raw = json.loads((output_dir / "raw-results.json").read_text(encoding="utf-8"))
    assert raw["phase"] == "1"
    assert raw["model_calls"] == 0
    assert raw["jina_reader"]["status"] == "non mesuré"
    assert len(raw["results"]) == 7

    for result in raw["results"]:
        assert result["extraction"]["engine"] == "trafilatura"
        assert result["extraction"]["outputs_identical_across_runs"] is True
        assert {"A_content", "B_bytes", "C_tokens", "D_time"} <= result.keys()
        assert result["A_content"]["unexpected_missing_unit_ids"] == []
        assert result["B_bytes"]["output_utf8_bytes"] >= 0
        assert result["C_tokens"]["output_tokens"] >= 0
        assert result["D_time"]["median_ms"] > 0
        if result["input_id"] == "degraded":
            control = result["A_content"]["degradation_control"]
            assert control["observation_matches_manifest"] is True
            assert control["warning_generated_by_extractor"] is False

    by_case = {
        (result["fixture_id"], result["input_id"]): result
        for result in raw["results"]
    }
    product = by_case[("product", "complete")]
    assert product["json_ld"]["input_valid_json"] is True
    assert product["json_ld"]["output_json_ld_block_present"] is False

    javascript = by_case[("javascript", "complete")]
    dynamic_observation = javascript["A_content"][
        "browser_reference_static_observation"
    ]["dynamic_units_present_without_javascript"]
    assert dynamic_observation == {
        "dynamic-heading": False,
        "dynamic-content": False,
    }

    assert len(raw["degradation_witnesses"]) == 2
    for witness in raw["degradation_witnesses"]:
        assert witness["same_actionable_loss_fields"] == {
            "selector_in_both": True,
            "all_removed_unit_ids_in_both": True,
        }
        assert witness["phase2_utility"] == "non mesurée"
