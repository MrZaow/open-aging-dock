"""Unit & live PubMed verification tests for tools/ingest_supplements.py."""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from ingest_supplements import ingest_supplement_reports, verify_pmids_live


def _make_entry(slug: str, tier: int, name_en: str, pmids=None, refs=None, category="cells") -> dict:
    return {
        "id": slug,
        "tier": tier,
        "category": category,
        "name_fr": name_en,
        "name_en": name_en,
        "subtitle_fr": "Sous-titre clinique complet pour test",
        "subtitle_en": "Complete clinical subtitle for test",
        "verdict_fr": "Verdict synthétique et honnête en français.",
        "verdict_en": "Honest concise verdict summary in English.",
        "profile_fr": "Profil adulte étudié dans les essais publiés.",
        "profile_en": "Adult profile studied in published trials.",
        "dose_form_fr": "Dose étudiée : 100 mg/jour pendant un repas.",
        "dose_form_en": "Studied dose: 100 mg/day with a meal.",
        "safety_fr": "Bonne tolérance rapportée, vérifier interactions.",
        "safety_en": "Well tolerated overall, check drug interactions.",
        "human_evidence_fr": "Essais randomisés chez l'humain montrant un signal modeste.",
        "human_evidence_en": "Human randomized trials showing a modest clinical signal.",
        "pk_liver_fr": "Absorption orale correcte sans blocage hépatique majeur.",
        "pk_liver_en": "Adequate oral absorption with no major hepatic bottleneck.",
        "pmids": pmids if pmids is not None else ["28698222"],
        "refs": refs if refs is not None else [{"label": "PubMed", "url": "https://pubmed.ncbi.nlm.nih.gov/28698222/"}],
    }


def _write_report(path: Path, task_key: str, task_type: str, verdict: str, by: str, body_json: dict | None = None) -> None:
    header = f"<!-- task_key={task_key} | type={task_type} | verdict={verdict} | by={by} (test-model) -->\n\n"
    body = f"Evidence summary for {task_key}.\n\n"
    if body_json is not None:
        body += "```json\n" + json.dumps(body_json, ensure_ascii=False, indent=2) + "\n```\n"
    path.write_text(header + body, encoding="utf-8")


def _fake_verifier(pmids: list[str]) -> tuple[list[str], list[str]]:
    good = {"28698222", "25694037"}
    return [p for p in pmids if p in good], [p for p in pmids if p not in good]


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        reports = base / "reports"
        reports.mkdir()
        atlas_p = base / "atlas.json"
        backlog_p = base / "backlog.json"
        pending_p = base / "pending.json"
        proc_p = base / "processed.json"

        atlas_p.write_text("[]", encoding="utf-8")
        backlog_p.write_text(
            json.dumps(["Apigenin", "Luteolin", "Boswellia serrata", "FakeHerb", "BadUrlHerb", "RejectHerb", "DowngradeHerb"]),
            encoding="utf-8",
        )
        pending_p.write_text("[]", encoding="utf-8")
        proc_p.write_text("[]", encoding="utf-8")

        # 1. Valid Tier 2 auto-publishes & leaves backlog
        _write_report(reports / "r1_apigenin.md", "supplement_evidence_audit:apigenin", "supplement_evidence_audit", "TIER_2", "agent-a", _make_entry("apigenin", 2, "Apigenin"))
        # 1b. Legacy supplement_audit alias also accepted cleanly
        _write_report(reports / "r1b_legacy.md", "supplement_audit:boswellia_serrata", "supplement_audit", "TIER_3", "agent-a", _make_entry("boswellia_serrata", 3, "Boswellia serrata"))
        # 2. Hallucinated PMID rejected
        _write_report(reports / "r2_fake.md", "supplement_evidence_audit:fakeherb", "supplement_evidence_audit", "TIER_2", "agent-a", _make_entry("fakeherb", 2, "FakeHerb", pmids=["999999999"]))
        # 3. Bad non-HTTPS ref URL rejected
        _write_report(reports / "r3_badurl.md", "supplement_evidence_audit:badurlherb", "supplement_evidence_audit", "TIER_3", "agent-a", _make_entry("badurlherb", 3, "BadUrlHerb", refs=[{"label": "Bad", "url": "javascript:alert(1)"}]))
        # 4. Tier 1 staged for independent Red-Team
        _write_report(reports / "r4_luteolin.md", "supplement_evidence_audit:luteolin", "supplement_evidence_audit", "TIER_1", "agent-a", _make_entry("luteolin", 1, "Luteolin"))
        # 5. Another Tier 1 staged for downgrade, and Tier 4 staged for reject
        _write_report(reports / "r5_down.md", "supplement_evidence_audit:downgradeherb", "supplement_evidence_audit", "TIER_1", "agent-a", _make_entry("downgradeherb", 1, "DowngradeHerb"))
        _write_report(reports / "r6_rej.md", "supplement_evidence_audit:rejectherb", "supplement_evidence_audit", "TIER_4", "agent-a", _make_entry("rejectherb", 4, "RejectHerb"))

        st1 = ingest_supplement_reports(reports, atlas_p, backlog_p, pending_p, proc_p, pmid_verifier=_fake_verifier)
        assert st1["published"] == 2, st1
        assert st1["staged_redteam"] == 3, st1
        assert st1["invalid_skipped"] == 2, st1
        print("Scenario 1-4 (incl. legacy alias) PASSED:", st1)

        # 5. Self-review by agent-a MUST be ignored
        _write_report(reports / "r7_self.md", "supplement_red_team:luteolin", "supplement_red_team", "APPROVE", "agent-a")
        st2 = ingest_supplement_reports(reports, atlas_p, backlog_p, pending_p, proc_p, pmid_verifier=_fake_verifier)
        assert st2["self_review_ignored"] == 1 and st2["promoted_redteam"] == 0, st2
        print("Scenario 5 (self-review blocked) PASSED")

        # 6-8. Independent APPROVE, DOWNGRADE_TIER_3, and REJECT
        _write_report(reports / "r8_ok.md", "supplement_red_team:luteolin", "supplement_red_team", "APPROVE", "agent-b")
        _write_report(reports / "r9_down.md", "supplement_red_team:downgradeherb", "supplement_red_team", "DOWNGRADE_TIER_3", "agent-b")
        _write_report(reports / "r10_rej.md", "supplement_red_team:rejectherb", "supplement_red_team", "REJECT", "agent-b")
        st3 = ingest_supplement_reports(reports, atlas_p, backlog_p, pending_p, proc_p, pmid_verifier=_fake_verifier)
        assert st3["promoted_redteam"] == 1, st3
        assert st3["downgraded_redteam"] == 1, st3
        assert st3["rejected_redteam"] == 1, st3

        atlas = json.loads(atlas_p.read_text(encoding="utf-8"))
        backlog = json.loads(backlog_p.read_text(encoding="utf-8"))
        pending = json.loads(pending_p.read_text(encoding="utf-8"))
        by_id = {x["id"]: x for x in atlas}
        assert set(by_id.keys()) == {"apigenin", "boswellia_serrata", "luteolin", "downgradeherb"}, by_id
        assert by_id["luteolin"]["tier"] == 1
        assert by_id["downgradeherb"]["tier"] == 3
        assert "RejectHerb" in backlog and "Apigenin" not in backlog and "Luteolin" not in backlog, backlog
        assert pending == [], pending
        print("Scenario 6-8 (promote / downgrade / reject restore) PASSED")

        # 9. Idempotency check
        st4 = ingest_supplement_reports(reports, atlas_p, backlog_p, pending_p, proc_p, pmid_verifier=_fake_verifier)
        assert st4["changed"] == 0, st4
        print("Scenario 9 (idempotency) PASSED")

        # 10. Rx generics ingestion & Red-Team (is_rx=True stamps rx=True)
        g_atlas_p = base / "g_atlas.json"
        g_backlog_p = base / "g_backlog.json"
        g_pending_p = base / "g_pending.json"
        g_atlas_p.write_text("[]", encoding="utf-8")
        g_backlog_p.write_text(json.dumps(["Atorvastatin", "Ezetimibe"]), encoding="utf-8")
        g_pending_p.write_text("[]", encoding="utf-8")
        _write_report(reports / "g1_ezetimibe.md", "generics_evidence_audit:ezetimibe", "generics_evidence_audit", "TIER_2", "agent-a", _make_entry("ezetimibe", 2, "Ezetimibe"))
        _write_report(reports / "g2_atorva.md", "generics_evidence_audit:atorvastatin", "generics_evidence_audit", "TIER_1", "agent-a", _make_entry("atorvastatin", 1, "Atorvastatin"))
        gst1 = ingest_supplement_reports(
            reports, g_atlas_p, g_backlog_p, g_pending_p, proc_p,
            pmid_verifier=_fake_verifier,
            audit_types=("generics_evidence_audit", "generics_audit"),
            redteam_types=("generics_red_team",),
            is_rx=True,
        )
        assert gst1["published"] == 1 and gst1["staged_redteam"] == 1, gst1
        _write_report(reports / "g3_atorva_rt.md", "generics_red_team:atorvastatin", "generics_red_team", "APPROVE", "agent-b")
        gst2 = ingest_supplement_reports(
            reports, g_atlas_p, g_backlog_p, g_pending_p, proc_p,
            pmid_verifier=_fake_verifier,
            audit_types=("generics_evidence_audit", "generics_audit"),
            redteam_types=("generics_red_team",),
            is_rx=True,
        )
        assert gst2["promoted_redteam"] == 1, gst2
        g_atlas = json.loads(g_atlas_p.read_text(encoding="utf-8"))
        assert len(g_atlas) == 2 and all(x.get("rx") is True for x in g_atlas), g_atlas
        assert json.loads(g_backlog_p.read_text(encoding="utf-8")) == []
        print("Scenario 10 (Rx generics audit + Red-Team + rx:true) PASSED")

    # 11. Live NCBI PubMed check
    valid, invalid = verify_pmids_live(["28698222", "999999999"])
    assert valid == ["28698222"] and invalid == ["999999999"], (valid, invalid)
    print("Scenario 11 (live NCBI PubMed check) PASSED")
    print("All 11 supplement/generics ingestion test scenarios PASSED.")


if __name__ == "__main__":
    main()
