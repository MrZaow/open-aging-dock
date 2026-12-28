"""Unit & live PubMed verification tests for tools/ingest_supplements.py."""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from ingest_supplements import (
    ingest_atlas_expansions,
    ingest_evidence_refreshes,
    ingest_interaction_reports,
    ingest_supplement_reports,
    verify_pmids_live,
)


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

        # 12. Perpetual atlas_expansion (verified vs fake PMIDs, dedup)
        _write_report(
            reports / "exp_otc_1.md",
            "atlas_expansion:otc:bioavailable_forms:w1",
            "atlas_expansion",
            "EXPANSION_READY",
            "agent-c",
            {
                "target": "otc",
                "candidates": [
                    {"name": "Curcumin Phytosome", "pmid": "28698222", "rationale": "Improved oral absorption"},
                    {"name": "Apigenin", "pmid": "28698222", "rationale": "Duplicate of existing atlas entry"},
                    {"name": "Hallucinated Compound", "pmid": "999999999", "rationale": "Bad PMID"},
                ],
            },
        )
        _write_report(
            reports / "exp_rx_1.md",
            "atlas_expansion:rx:cardiovascular_metabolic:w1",
            "atlas_expansion",
            "EXPANSION_READY",
            "agent-c",
            {
                "target": "rx",
                "candidates": [
                    {"name": "Empagliflozin", "pmid": "25694037", "rationale": "SGLT2i mortality RCT"},
                ],
            },
        )
        est = ingest_atlas_expansions(
            reports, atlas_p, backlog_p, pending_p, g_atlas_p, g_backlog_p, g_pending_p, proc_p, pmid_verifier=_fake_verifier
        )
        assert est["added_otc"] == 1 and est["added_rx"] == 1 and est["duplicates_skipped"] == 1 and est["invalid_skipped"] == 1, est
        assert "Curcumin Phytosome" in json.loads(backlog_p.read_text(encoding="utf-8"))
        assert "Empagliflozin" in json.loads(g_backlog_p.read_text(encoding="utf-8"))
        print("Scenario 12 (atlas_expansion) PASSED:", est)

        # 13. interaction_evidence_audit (valid + invalid PMID + dedup)
        int_atlas_p = base / "int_atlas.json"
        int_backlog_p = base / "int_backlog.json"
        int_atlas_p.write_text("[]", encoding="utf-8")
        int_backlog_p.write_text(json.dumps([{"pair_a": "Vitamin D3", "pair_b": "Vitamin K2"}]), encoding="utf-8")
        int_entry = {
            "id": "vitamin_d3_plus_vitamin_k2",
            "pair_a": "Vitamin D3",
            "pair_b": "Vitamin K2",
            "interaction_type": "SYNERGY",
            "severity": 1,
            "name_fr": "Vitamine D3 + Vitamine K2",
            "name_en": "Vitamin D3 + Vitamin K2",
            "subtitle_fr": "Synergie potentielle calcium-os-artères",
            "subtitle_en": "Potential calcium bone-artery synergy",
            "verdict_fr": "Association cohérente avec tolérance favorable aux doses usuelles.",
            "verdict_en": "Coherent pairing with favorable safety at standard doses.",
            "mechanism_fr": "La K2 active l'ostéocalcine et la MGP induites par la vitamine D3.",
            "mechanism_en": "K2 carboxylates osteocalcin and MGP induced by vitamin D3.",
            "clinical_evidence_fr": "Essais humains suggérant un intérêt osseux et vasculaire modeste.",
            "clinical_evidence_en": "Human trials suggest modest bone and vascular benefits.",
            "guidance_fr": "Vérifier l'INR en cas d'anticoagulant anti-vitamine K concomitant.",
            "guidance_en": "Check INR if co-administered with vitamin K antagonist anticoagulants.",
            "pmids": ["28698222"],
            "refs": [{"label": "PubMed", "url": "https://pubmed.ncbi.nlm.nih.gov/28698222/"}],
        }
        _write_report(reports / "int_1.md", "interaction_evidence_audit:vitamin_d3_plus_vitamin_k2", "interaction_evidence_audit", "SYNERGY", "agent-c", int_entry)
        bad_int = dict(int_entry, id="bad_pair", pair_a="Foo", pair_b="Bar", pmids=["999999999"])
        _write_report(reports / "int_2.md", "interaction_evidence_audit:bad_pair", "interaction_evidence_audit", "SYNERGY", "agent-c", bad_int)
        ist = ingest_interaction_reports(reports, int_atlas_p, int_backlog_p, proc_p, pmid_verifier=_fake_verifier)
        assert ist["published"] == 1 and ist["invalid_skipped"] == 1, ist
        assert json.loads(int_backlog_p.read_text(encoding="utf-8")) == []
        print("Scenario 13 (interaction_evidence_audit) PASSED:", ist)

        # 14. evidence_refresh (CONFIRMED + new_pmids, and UPDATED)
        _write_report(
            reports / "ref_1.md",
            "evidence_refresh:otc:apigenin:q2026q4",
            "evidence_refresh",
            "CONFIRMED",
            "agent-d",
            {"new_pmids": ["25694037", "999999999"]},
        )
        updated_e = _make_entry("ezetimibe", 1, "Ezetimibe", pmids=["28698222", "25694037"])
        _write_report(
            reports / "ref_2.md",
            "evidence_refresh:rx:ezetimibe:q2026q4",
            "evidence_refresh",
            "UPDATED",
            "agent-d",
            updated_e,
        )
        rst_otc = ingest_evidence_refreshes(reports, atlas_p, proc_p, target_scope="otc", pmid_verifier=_fake_verifier)
        rst_rx = ingest_evidence_refreshes(reports, g_atlas_p, proc_p, target_scope="rx", pmid_verifier=_fake_verifier)
        assert rst_otc["confirmed"] == 1 and rst_rx["updated"] == 1, (rst_otc, rst_rx)
        ap_after = next(x for x in json.loads(atlas_p.read_text(encoding="utf-8")) if x["id"] == "apigenin")
        assert set(ap_after["pmids"]) == {"28698222", "25694037"} and ap_after.get("last_refreshed_utc"), ap_after
        ez_after = next(x for x in json.loads(g_atlas_p.read_text(encoding="utf-8")) if x["id"] == "ezetimibe")
        assert ez_after["tier"] == 1 and ez_after.get("rx") is True and ez_after.get("last_refreshed_utc"), ez_after
        print("Scenario 14 (evidence_refresh OTC+Rx) PASSED:", rst_otc, rst_rx)

    # 11. Live NCBI PubMed check
    valid, invalid = verify_pmids_live(["28698222", "999999999"])
    assert valid == ["28698222"] and invalid == ["999999999"], (valid, invalid)
    print("Scenario 11 (live NCBI PubMed check) PASSED")
    print("All 14 supplement/generics/perpetual ingestion test scenarios PASSED.")


if __name__ == "__main__":
    main()
