"""Unit tests for the OpenAgingDock self-balancing controller and 8-tier queue."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from autobalance import OTC_EXPANSION_THEMES, build_balanced_ai_tasks, compute_autobalance_plan


def _sample_targets() -> list[dict]:
    return [
        {
            "target_id": "cd38",
            "name": "CD38",
            "gene": "CD38",
            "uniprot": "P28907",
            "chembl_target_id": "CHEMBL4660",
            "auroc": 0.78,
            "ef10": 2.4,
            "benchmark_passed": True,
            "pearl_cutoff": -8.8,
            "conformations": [{"pdb_id": "4XJT"}, {"pdb_id": "4XJS"}],
            "pearls": [
                {
                    "id": "cd38_CD38_W3_02",
                    "mol_id": "CD38_W3_02",
                    "name": "W3_02",
                    "smiles": "COc1ccccc1",
                    "consensus_kcal": -9.5,
                    "audit_verdict": "PROMISING_NOVEL",
                    "audit_reason": "Clean lead",
                    "md_verdict": "STABLE_EXPLICIT",
                    "md_rmsd_mean_A": 2.08,
                },
                {
                    "id": "cd38_MOL2",
                    "mol_id": "MOL2",
                    "name": "MOL2",
                    "smiles": "c1ccccc1",
                    "consensus_kcal": -9.1,
                    "audit_verdict": "PROMISING_NOVEL",
                    "audit_reason": "Good selectivity",
                    "md_verdict": None,
                },
                {
                    "id": "cd38_MOL3",
                    "mol_id": "MOL3",
                    "name": "MOL3",
                    "smiles": "CCNCC",
                    "consensus_kcal": -8.9,
                    "audit_verdict": "UNCERTAIN_NEEDS_DATA",
                    "audit_reason": "Needs solubility check",
                },
            ],
        },
        {
            "target_id": "hsd11b1",
            "name": "11b-HSD1",
            "gene": "HSD11B1",
            "uniprot": "P28845",
            "chembl_target_id": "CHEMBL4235",
            "auroc": 0.85,
            "ef10": 2.51,
            "benchmark_passed": True,
            "pearl_cutoff": -10.24,
            "conformations": [{"pdb_id": "3TFQ"}, {"pdb_id": "2RBE"}],
            "pearls": [
                {
                    "id": f"hsd11b1_M{i}",
                    "mol_id": f"M{i}",
                    "name": f"M{i}",
                    "smiles": "CC(=O)N",
                    "consensus_kcal": -10.5 - i * 0.1,
                    "audit_verdict": "PROMISING_NOVEL" if i < 2 else "UNCERTAIN_NEEDS_DATA",
                    "audit_reason": "Clean",
                }
                for i in range(5)
            ],
        },
        {
            "target_id": "ephx2",
            "name": "sEH",
            "gene": "EPHX2",
            "uniprot": "P34913",
            "chembl_target_id": "CHEMBL2409",
            "auroc": 0.7658,
            "benchmark_passed": True,
            "conformations": [{"pdb_id": "8QZD"}],
            "pearls": [],
        },
        {
            "target_id": "maob",
            "name": "MAO-B",
            "gene": "MAOB",
            "uniprot": "P27338",
            "chembl_target_id": "CHEMBL2039",
            "auroc": 0.8550,
            "benchmark_passed": True,
            "conformations": [{"pdb_id": "2V5Z"}],
            "pearls": [],
        },
        {
            "target_id": "sirt2",
            "name": "SIRT2",
            "gene": "SIRT2",
            "uniprot": "Q8IXJ6",
            "chembl_target_id": "CHEMBL4462",
            "auroc": 0.692,
            "ef10": 1.8,
            "n_known_actives": 40,
            "benchmark_passed": False,
            "conformations": [{"pdb_id": "4RMG"}],
            "pearls": [],
        },
    ]


def test_5x_ai_surplus_and_saturation() -> None:
    targets = _sample_targets()
    telemetry = {
        "active_cpu": 2,
        "active_gpu": 1,
        "active_agent": 25,
        "active_cpu_cores": 16,
        "pending_designs_total": 35,
        "pending_designs_by_target": {"cd38": 30, "hsd11b1": 5},
        "pending_proposals": 0,
        "approved_proposals": 0,
        "report_counts_by_candidate": {"cd38_CD38_W3_02": 1},
        "synthesis_done_candidates": [],
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 10000},
            {"target_id": "hsd11b1", "enabled": True, "gpu_enabled": False, "priority": 80, "docked_cap": 20000, "docked_total": 2000},
            {"target_id": "ephx2", "enabled": True, "gpu_enabled": False, "priority": 50, "docked_cap": 20000, "docked_total": 0},
            {"target_id": "maob", "enabled": True, "gpu_enabled": False, "priority": 45, "docked_cap": 20000, "docked_total": 0},
        ],
    }
    plan = compute_autobalance_plan(telemetry, targets, [], [], {}, {})
    assert plan["regime"] == "ai_surplus", f"Expected ai_surplus, got {plan['regime']}"
    assert plan["quotas"]["de_novo_design"] <= 3
    assert plan["quotas"]["target_proposal"] == 0  # reserve=4 >= desired=4
    assert plan["quotas"]["red_team_audit"] == 25
    assert plan["quotas"]["deep_red_team"] == 15
    assert plan["quotas"]["synthesis_dossier"] == 15
    assert "cd38" in plan["backpressure"]["saturated_design_targets"]

    tasks = build_balanced_ai_tasks(plan, [], targets, [], [], telemetry)
    design_targets = {t["target_id"] for t in tasks if t["task_type"] == "de_novo_design"}
    assert "cd38" not in design_targets, "Saturated target cd38 must be excluded from de_novo_design"
    task_types = {t["task_type"] for t in tasks}
    assert "deep_red_team" in task_types
    assert "synthesis_dossier" in task_types
    assert "target_unblock" in task_types


def test_extreme_design_spam_hard_cut() -> None:
    targets = _sample_targets()
    telemetry = {
        "active_cpu": 2,
        "active_gpu": 1,
        "active_agent": 15,
        "pending_designs_total": 50,
        "pending_designs_by_target": {"cd38": 30, "hsd11b1": 20},
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 10000},
        ],
    }
    plan = compute_autobalance_plan(telemetry, targets, [], [], {}, {})
    assert plan["regime"] == "ai_surplus"
    assert plan["quotas"]["de_novo_design"] == 0, f"Expected 0 de_novo_design, got {plan['quotas']['de_novo_design']}"


def test_cpu_surplus_low_reserve_and_empty_reserve_bump() -> None:
    targets = _sample_targets()
    # Case A: 20 CPU, 1 GPU, 2 agents, 1 target below 75% cap
    telemetry_low = {
        "active_cpu": 20,
        "active_gpu": 1,
        "active_agent": 2,
        "pending_designs_total": 0,
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 28000},
            {"target_id": "hsd11b1", "enabled": True, "gpu_enabled": False, "priority": 80, "docked_cap": 20000, "docked_total": 1000},
        ],
    }
    plan_low = compute_autobalance_plan(telemetry_low, targets, [], [], {}, {})
    assert plan_low["regime"] == "cpu_surplus", f"Expected cpu_surplus, got {plan_low['regime']}"
    assert plan_low["quotas"]["target_proposal"] > 0

    # Case B: 0 targets below 75% cap (all >= 90% of docked_cap), should recommend docked_cap bump on top AUROC
    telemetry_empty = {
        "active_cpu": 20,
        "active_gpu": 1,
        "active_agent": 2,
        "pending_designs_total": 0,
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 28000},
            {"target_id": "hsd11b1", "enabled": True, "gpu_enabled": False, "priority": 80, "docked_cap": 20000, "docked_total": 19000},
            {"target_id": "15pgdh", "enabled": False, "gpu_enabled": False, "priority": 0, "docked_cap": 25000, "docked_total": 25000},
        ],
    }
    plan_empty = compute_autobalance_plan(telemetry_empty, targets, [], [], {}, {})
    recs = plan_empty["policy_recommendations"]
    bump_recs = [r for r in recs if "docked_cap" in r["patch"]]
    assert bump_recs, f"Expected docked_cap bump recommendation, got {recs}"
    assert all(r["target_id"] != "15pgdh" for r in recs), "Paused target must never be modified"


def test_gpu_surplus_and_auto_promote() -> None:
    targets = _sample_targets()
    telemetry = {
        "active_cpu": 1,
        "active_gpu": 6,
        "active_agent": 2,
        "pending_designs_total": 0,
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 5000},
            {"target_id": "hsd11b1", "enabled": True, "gpu_enabled": False, "priority": 80, "docked_cap": 20000, "docked_total": 1200},
            {"target_id": "ephx2", "enabled": True, "gpu_enabled": False, "priority": 50, "docked_cap": 20000, "docked_total": 0},
        ],
    }
    plan = compute_autobalance_plan(telemetry, targets, [], [], {}, {})
    assert plan["regime"] == "gpu_surplus", f"Expected gpu_surplus, got {plan['regime']}"
    gpu_promos = [r for r in plan["policy_recommendations"] if r["patch"].get("gpu_enabled") is True]
    assert any(r["target_id"] == "hsd11b1" for r in gpu_promos), f"Expected hsd11b1 GPU promotion, got {gpu_promos}"


def test_target_peer_review_priority() -> None:
    targets = _sample_targets()
    telemetry = {
        "active_cpu": 2,
        "active_gpu": 1,
        "active_agent": 2,
        "pending_proposals": 1,
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 5000},
            {"target_id": "hsd11b1", "enabled": True, "gpu_enabled": False, "priority": 80, "docked_cap": 20000, "docked_total": 1000},
        ],
    }
    pending_proposals = [
        {
            "proposal_id": "prop_fap_1234abcd",
            "target_id": "fap",
            "name": "Fibroblast activation protein (FAP)",
            "gene": "FAP",
            "pillar": "Fibrose",
            "uniprot": "Q12884",
            "chembl_target_id": "CHEMBL4683",
            "aging_rationale": "FAP drives tissue fibrosis in aging.",
            "inhibition_evidence": "FAP inhibition suppresses age-related fibrosis.",
            "box_size": 22.0,
            "conformations": [{"pdb_id": "1Z68", "ligand_resname": "TLB", "resolution": 2.6}],
            "status": "pending_review",
            "approvals_count": 1,
            "rejections_count": 0,
            "node_name": "agent-abc123",
            "reviewer_node_names": ["agent-def456"],
        }
    ]
    plan = compute_autobalance_plan(telemetry, targets, pending_proposals, [], {}, {})
    tasks = build_balanced_ai_tasks(plan, [], targets, pending_proposals, [], telemetry)
    assert tasks, "Expected non-empty tasks"
    assert tasks[0]["task_type"] == "target_peer_review", f"Expected peer review first when no primary audits, got {tasks[0]['task_type']}"
    assert tasks[0]["task_key"] == "target_peer_review:prop_fap_1234abcd:r2"


def test_repurposing_only_mode() -> None:
    targets = _sample_targets()
    # Tag one pearl as clinical Launched and leave others without clinical phase
    targets[0]["pearls"][0]["phase"] = "Launched"
    targets[0]["pearls"][1]["phase"] = "Catalog"
    targets[0]["pearls"][2]["phase"] = "AI Design"
    targets[1]["pearls"][0]["phase"] = "Phase 3"
    for idx in range(1, 5):
        targets[1]["pearls"][idx]["phase"] = "Preclinical"

    telemetry = {
        "active_cpu": 1,
        "active_gpu": 1,
        "active_agent": 2,
        "pending_designs_total": 0,
        "policy": [
            {"target_id": "cd38", "enabled": True, "gpu_enabled": True, "priority": 100, "docked_cap": 30000, "docked_total": 5000},
            {"target_id": "hsd11b1", "enabled": True, "gpu_enabled": False, "priority": 80, "docked_cap": 20000, "docked_total": 1000},
        ],
    }
    plan = compute_autobalance_plan(telemetry, targets, [], [], {}, {}, repurposing_only=True)
    assert plan["repurposing_only"] is True
    assert plan["quotas"]["de_novo_design"] == 0
    assert plan["quotas"]["target_proposal"] > 0, "Expected continuous target_proposal slots in repurposing_only mode"
    assert plan["quotas"]["pk_cmax_audit"] == 25
    assert plan["quotas"]["otc_expansion"] == 10
    recs = plan.get("policy_recommendations") or []
    assert any(
        r.get("target_id") == "hsd11b1" and (r.get("patch") or {}).get("gpu_enabled") is True
        for r in recs
    ), f"Expected immediate GPU auto-enable recommendation for hsd11b1, got {recs}"

    unaudited = [
        {"id": "cd38_CATALOG1", "target_id": "cd38", "phase": "Catalog"},
        {"id": "cd38_NUTRA1", "target_id": "cd38", "phase": "OTC/Nutra"},
        {"id": "cd38_BROAD1", "target_id": "cd38", "phase": "Launched"},
        {"id": "hsd11b1_PRE1", "target_id": "hsd11b1", "phase": "Preclinical"},
    ]
    telemetry["pk_done_candidates"] = ["hsd11b1_M0"]
    telemetry["otc_themes_done"] = [f"otc_expansion:{tid}:w1" for tid, _ in OTC_EXPANSION_THEMES]
    tasks = build_balanced_ai_tasks(plan, unaudited, targets, [], [], telemetry, repurposing_only=True)
    for t in tasks:
        assert t["task_type"] != "de_novo_design"
        if t["task_type"] in ("primary_audit", "red_team_audit", "deep_red_team", "synthesis_dossier", "sar_panel", "pk_cmax_audit"):
            ph = str(t.get("phase") or "").strip().lower()
            assert ph in ("otc/nutra", "launched", "phase 3", "phase 2", "phase 1"), f"Non-clinical task leaked: {t}"
        if t["task_type"] == "primary_audit":
            chk = " ".join(t.get("clinical_audit_checklist") or [])
            assert "Oral bioavailability" in chk, f"Missing oral bioavailability check: {chk}"
    task_types = {t["task_type"] for t in tasks}
    assert "primary_audit" in task_types
    assert "target_proposal" in task_types
    assert "target_unblock" in task_types
    assert "pk_cmax_audit" in task_types
    assert "otc_expansion" in task_types
    pk_keys = {t["candidate_id"] for t in tasks if t["task_type"] == "pk_cmax_audit"}
    assert "hsd11b1_M0" not in pk_keys and "cd38_CD38_W3_02" in pk_keys
    otc_tasks = [t for t in tasks if t["task_type"] == "otc_expansion"]
    assert len(otc_tasks) == 10 and all(t["wave"] == 2 for t in otc_tasks), f"Expected 10 wave-2 otc_expansion tasks, got {otc_tasks}"
    primary_audits = [t for t in tasks if t["task_type"] == "primary_audit"]
    assert any(t.get("phase") == "OTC/Nutra" for t in primary_audits)


def main() -> None:
    test_5x_ai_surplus_and_saturation()
    test_extreme_design_spam_hard_cut()
    test_cpu_surplus_low_reserve_and_empty_reserve_bump()
    test_gpu_surplus_and_auto_promote()
    test_target_peer_review_priority()
    test_repurposing_only_mode()
    print("All 6 autobalance test scenarios PASSED.")


if __name__ == "__main__":
    main()
