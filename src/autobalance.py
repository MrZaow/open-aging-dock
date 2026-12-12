"""Self-balancing multi-contributor controller and 8-tier AI task queue builder."""

from __future__ import annotations

from typing import Any

MAX_PENDING_DESIGNS_PER_TARGET = 30
MAX_PENDING_DESIGNS_TOTAL = 45
MIN_RESERVE_TARGETS = 3
MAX_RESERVE_TARGETS = 8
MAX_ATLAS_TARGETS = 40
MAX_INFLIGHT_PROPOSALS = 4
AI_SURPLUS_RATIO = 3.0
CPU_SURPLUS_RATIO = 3.0
GPU_SURPLUS_RATIO = 2.0

OTC_EXPANSION_THEMES: list[tuple[str, str]] = [
    ("flavonoids_polyphenols", "Dietary flavonoids, isoflavones, anthocyanins & catechins (edible plant polyphenols)"),
    ("endogenous_human_metabolites", "Safe endogenous human metabolites, NAD+/TCA/polyamine intermediates & cofactors"),
    ("adaptogens_herbal_alkaloids", "Edible adaptogen & longevity herbal alkaloids (ashwagandha, rhodiola, berberine-class, astragalus)"),
    ("terpenoids_carotenoids", "Food-grade terpenoids, triterpenoids, monoterpenes & carotenoids (ursolic, astaxanthin, celastrol analogs)"),
    ("vitamins_coenzymes_amino", "Vitamins, vitamers, coenzymes, non-standard amino acids & peptides available OTC"),
    ("microbiome_postbiotics", "Human gut microbiome postbiotics, urolithins, short-chain/indole metabolites & bile-acid derivatives"),
    ("marine_fungal_bioactives", "Edible mushroom / marine algae bioactives (ergothioneine, fucoidan small molecules, hericenones)"),
    ("organosulfur_cruciferous", "Cruciferous & allium organosulfur food bioactives (sulforaphane, allicin, indole-3-carbinol stable analogs)"),
    ("phenolic_acids_lignans", "Dietary phenolic acids, hydroxycinnamates & flax/sesame lignans (rosmarinic, chlorogenic, sesamin)"),
    ("traditional_longevity_botanicals", "Well-documented culinary spices & longevity botanicals (gingerols, curcuminoids, boswellic acids)"),
    ("dietary_saponins_triterpenes", "Edible plant saponins & pentacyclic triterpenes (ginsenosides, asiaticoside aglycones, oleanolic derivatives)"),
    ("stilbenes_chalcones_coumarins", "Dietary stilbenes, chalcones & edible coumarins (pterostilbene, xanthohumol, umbelliferone)"),
    ("fatty_acid_amides_lipids", "Endocannabinoid-like dietary lipid amides & specialized pro-resolving mediators (PEA, OEA, lipoxins)"),
    ("fermented_food_bioactives", "Fermented food & tea/coffee/cocoa small molecules (theaflavins, spermidine/spermine-safe analogs, trigonelline)"),
    ("otc_topical_oral_repurposing", "Non-prescription OTC pharmacy actives & topical/oral cosmeceuticals with human safety history"),
    ("natural_enzyme_modulators_food", "Lesser-explored GRAS flavor/aroma & botanical enzyme modulators excluding industrial dyes or plasticizers"),
]

CLINICAL_REPURPOSING_PHASES = {
    "otc/nutra",
    "otc",
    "nutraceutical",
    "gras",
    "launched",
    "approved",
    "phase 4",
    "phase 3",
    "phase 2/phase 3",
    "phase 2",
    "phase 1/phase 2",
    "phase 1",
    "early phase 1",
}

CLINICAL_REPURPOSING_CHECKLIST = [
    "PubMed novelty: verify whether this drug/supplement is already published as an inhibitor/modulator of this exact aging target.",
    "Oral bioavailability & delivery check: verify human oral absorption (%F), first-pass gut/liver metabolism (glucuronidation/sulfation), and unbound plasma Cmax at realistic doses — flag poor oral absorption and note whether phytosome/liposomal, sublingual, or derivative delivery is needed.",
    "Clinical PK/dose realism: compare known human clinical Cmax (unbound) at realistic/OTC doses against predicted affinity.",
    "Regimen & safety fit: classify as CHRONIC_DAILY_CANDIDATE vs INTERMITTENT_PULSE_ONLY vs REJECTED_CLINICAL_SAFETY (cytotoxic, hERG, DILI, black-box toxicity).",
    "Lab & OTC access: confirm CAS number, commercial vendor availability, and whether available OTC / as a cheap generic.",
]


def _is_clinical_phase(phase: Any) -> bool:
    return str(phase or "").strip().lower() in CLINICAL_REPURPOSING_PHASES


def _clinical_tier_rank(phase: Any) -> int:
    pl = str(phase or "").strip().lower()
    if pl in ("otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"):
        return 0
    if pl in ("phase 3", "phase 2/phase 3"):
        return 1
    if pl in ("phase 2", "phase 1/phase 2", "phase 1", "early phase 1"):
        return 2
    return 3


def _pearl_is_explicit_or_stable(pearl: dict[str, Any], gpu_entry: dict[str, Any] | None) -> bool:
    verdict = str((gpu_entry or {}).get("verdict") or pearl.get("md_verdict") or "")
    return verdict in ("STABLE_BINDER", "STABLE_EXPLICIT")


def compute_autobalance_plan(
    telemetry: dict[str, Any] | None,
    targets_out: list[dict[str, Any]],
    pending_proposals: list[dict[str, Any]] | None,
    rejected_targets: list[dict[str, Any]] | None,
    audited_map: dict[str, dict[str, Any]],
    gpu_md_map: dict[str, dict[str, Any]],
    repurposing_only: bool = False,
) -> dict[str, Any]:
    """Compute regime, backpressure caps, tier quotas, and safe policy updates."""
    tel = telemetry if isinstance(telemetry, dict) else {}
    proposals = list(pending_proposals or [])
    rejected = list(rejected_targets or [])

    active_cpu = int(tel.get("active_cpu") or 0)
    active_gpu = int(tel.get("active_gpu") or 0)
    active_agent = int(tel.get("active_agent") or 0)
    active_cpu_cores = int(tel.get("active_cpu_cores") or 0)

    eff_compute = max(1, active_cpu + active_gpu)
    ai_to_compute_ratio = round(active_agent / eff_compute, 2)
    cpu_to_gpu_ratio = round(active_cpu / max(1, active_gpu), 2)
    gpu_to_cpu_ratio = round(active_gpu / max(1, active_cpu), 2)

    pending_designs_total = int(tel.get("pending_designs_total") or 0)
    raw_by_target = tel.get("pending_designs_by_target") or {}
    pending_designs_by_target: dict[str, int] = {
        str(k): int(v or 0) for k, v in raw_by_target.items()
    }
    if pending_designs_total == 0 and pending_designs_by_target:
        pending_designs_total = sum(pending_designs_by_target.values())

    targets_by_id: dict[str, dict[str, Any]] = {
        str(t.get("target_id")): t for t in targets_out if t.get("target_id")
    }
    validated_ids = {
        tid for tid, t in targets_by_id.items() if t.get("benchmark_passed")
    }

    policy_rows: list[dict[str, Any]] = list(tel.get("policy") or [])
    if not policy_rows:
        # Offline fallback reconstructed from targets_out
        for t in targets_out:
            if not t.get("benchmark_passed"):
                continue
            tid = str(t["target_id"])
            policy_rows.append(
                {
                    "target_id": tid,
                    "enabled": True,
                    "gpu_enabled": False,
                    "priority": 50,
                    "docked_cap": 20000,
                    "docked_total": int(t.get("docked_total") or 0),
                    "pearls_total": len(t.get("pearls") or []),
                }
            )

    reserve_targets: list[str] = []
    for row in policy_rows:
        tid = str(row.get("target_id") or "")
        if not tid:
            continue
        if tid in targets_by_id and not targets_by_id[tid].get("benchmark_passed"):
            continue
        enabled = bool(row.get("enabled"))
        priority = int(row.get("priority") or 0)
        cap = int(row.get("docked_cap") or 0)
        docked = int(row.get("docked_total") or 0)
        if enabled and priority > 0 and (cap == 0 or docked < 0.75 * cap):
            reserve_targets.append(tid)

    review_list = [
        p for p in proposals if (p.get("status") or "pending_review") == "pending_review"
    ]
    approved_list = [p for p in proposals if p.get("status") == "approved_for_ci"]
    pending_proposals_count = max(int(tel.get("pending_proposals") or 0), len(review_list))
    approved_proposals_count = max(int(tel.get("approved_proposals") or 0), len(approved_list))
    inflight_proposals = pending_proposals_count + approved_proposals_count

    desired_reserve = max(MIN_RESERVE_TARGETS, min(MAX_RESERVE_TARGETS, active_cpu + 2))
    reserve_deficit = max(0, desired_reserve - len(reserve_targets) - inflight_proposals)

    if ai_to_compute_ratio >= AI_SURPLUS_RATIO or pending_designs_total >= 30:
        regime = "ai_surplus"
    elif cpu_to_gpu_ratio >= CPU_SURPLUS_RATIO and reserve_deficit > 0:
        regime = "cpu_surplus"
    elif gpu_to_cpu_ratio >= GPU_SURPLUS_RATIO:
        regime = "gpu_surplus"
    else:
        regime = "balanced"

    if repurposing_only or pending_designs_total >= MAX_PENDING_DESIGNS_TOTAL:
        de_novo_quota = 0
    elif regime == "ai_surplus":
        de_novo_quota = 3
    else:
        de_novo_quota = 15

    target_proposal_quota = (
        min(reserve_deficit, 3)
        if (reserve_deficit > 0 and inflight_proposals < MAX_INFLIGHT_PROPOSALS)
        else 0
    )
    if (
        repurposing_only
        and len(validated_ids) < MAX_ATLAS_TARGETS
        and inflight_proposals < MAX_INFLIGHT_PROPOSALS
    ):
        target_proposal_quota = max(
            target_proposal_quota,
            min(2, MAX_INFLIGHT_PROPOSALS - inflight_proposals),
        )

    quotas = {
        "primary_audit": 25,
        "target_peer_review": 10,
        "target_proposal": target_proposal_quota,
        "red_team_audit": 25 if regime == "ai_surplus" else 15,
        "de_novo_design": de_novo_quota,
        "deep_red_team": 15 if regime == "ai_surplus" else 5,
        "synthesis_dossier": 15 if regime == "ai_surplus" else 5,
        "sar_panel": 10 if regime == "ai_surplus" else 5,
        "target_unblock": 10,
        "pk_cmax_audit": 25 if repurposing_only else 0,
        "otc_expansion": 10 if repurposing_only else 0,
    }

    saturated_design_targets = sorted(
        tid
        for tid, cnt in pending_designs_by_target.items()
        if int(cnt) >= MAX_PENDING_DESIGNS_PER_TARGET
    )

    # Safe policy recommendations (never touch manually paused targets with enabled=False or priority=0)
    policy_recommendations: list[dict[str, Any]] = []
    for row in policy_rows:
        tid = str(row.get("target_id") or "")
        if tid not in validated_ids:
            continue
        if not bool(row.get("enabled")) or int(row.get("priority") or 0) <= 0:
            continue
        if bool(row.get("gpu_enabled")):
            continue
        t_obj = targets_by_id[tid]
        docked = int(row.get("docked_total") or 0)
        cap = int(row.get("docked_cap") or 0)
        if repurposing_only:
            merged_rows: list[dict[str, Any]] = list(t_obj.get("pearls", []))
            seen_pids = {str(p.get("id") or "") for p in merged_rows}
            for h in t_obj.get("top_hits", []):
                hid = str(h.get("id") or "")
                if hid and hid not in seen_pids:
                    merged_rows.append(h)
                    seen_pids.add(hid)
            non_rejected_clinical = 0
            for p in merged_rows:
                if not _is_clinical_phase(p.get("phase")):
                    continue
                pid = str(p.get("id") or "")
                verdict = (audited_map.get(pid) or {}).get("verdict") or p.get("audit_verdict") or ""
                if verdict != "REJECTED_CLINICAL_SAFETY":
                    non_rejected_clinical += 1
            if non_rejected_clinical >= 1:
                policy_recommendations.append(
                    {
                        "target_id": tid,
                        "patch": {"gpu_enabled": True},
                        "reason": (
                            f"Auto-enable GPU MD (repurposing): {non_rejected_clinical} clinical/OTC candidate(s), "
                            f"docked={docked}, regime={regime}"
                        ),
                    }
                )
        else:
            non_rejected_pearls = 0
            for p in t_obj.get("pearls", []):
                pid = str(p.get("id") or "")
                verdict = (audited_map.get(pid) or {}).get("verdict") or p.get("audit_verdict") or ""
                if verdict != "REJECTED_CLINICAL_SAFETY":
                    non_rejected_pearls += 1
            if non_rejected_pearls >= 3 and (
                docked >= 5000 or (cap > 0 and docked >= cap) or regime == "gpu_surplus"
            ):
                policy_recommendations.append(
                    {
                        "target_id": tid,
                        "patch": {"gpu_enabled": True},
                        "reason": (
                            f"Auto-enable GPU MD: {non_rejected_pearls} non-rejected pearls, "
                            f"docked={docked}, regime={regime}"
                        ),
                    }
                )

    if len(reserve_targets) == 0:
        enabled_capped = [
            row
            for row in policy_rows
            if str(row.get("target_id") or "") in validated_ids
            and bool(row.get("enabled"))
            and int(row.get("priority") or 0) > 0
            and int(row.get("docked_cap") or 0) > 0
            and int(row.get("docked_total") or 0) >= 0.90 * int(row.get("docked_cap") or 0)
        ]
        # Only bump if all active enabled targets with a cap are near saturation
        all_enabled_active = [
            row
            for row in policy_rows
            if str(row.get("target_id") or "") in validated_ids
            and bool(row.get("enabled"))
            and int(row.get("priority") or 0) > 0
        ]
        if enabled_capped and len(enabled_capped) == len(all_enabled_active):
            ranked = sorted(
                enabled_capped,
                key=lambda r: (
                    float(targets_by_id[str(r["target_id"])].get("auroc") or 0.0),
                    int(r.get("priority") or 0),
                ),
                reverse=True,
            )
            for row in ranked[:2]:
                cur_cap = int(row.get("docked_cap") or 0)
                if cur_cap < 50000:
                    new_cap = min(50000, cur_cap + 15000)
                    policy_recommendations.append(
                        {
                            "target_id": str(row["target_id"]),
                            "patch": {"docked_cap": new_cap},
                            "reason": f"Reserve empty: bump docked_cap {cur_cap} -> {new_cap} while awaiting CI target",
                        }
                    )

    return {
        "regime": regime,
        "repurposing_only": bool(repurposing_only),
        "active_nodes": {
            "cpu": active_cpu,
            "gpu": active_gpu,
            "agent": active_agent,
            "cpu_cores": active_cpu_cores,
        },
        "ratios": {
            "ai_to_compute": ai_to_compute_ratio,
            "cpu_to_gpu": cpu_to_gpu_ratio,
            "gpu_to_cpu": gpu_to_cpu_ratio,
        },
        "reserve": {
            "targets": reserve_targets,
            "count": len(reserve_targets),
            "desired": desired_reserve,
            "inflight_proposals": inflight_proposals,
            "deficit": reserve_deficit,
            "blacklisted_count": len(rejected),
        },
        "backpressure": {
            "pending_submissions": int(tel.get("pending_submissions") or 0),
            "pending_designs_total": pending_designs_total,
            "max_pending_designs_total": MAX_PENDING_DESIGNS_TOTAL,
            "max_pending_designs_per_target": MAX_PENDING_DESIGNS_PER_TARGET,
            "pending_designs_by_target": pending_designs_by_target,
            "saturated_design_targets": saturated_design_targets,
            "design_throttle_active": de_novo_quota <= 3,
            "proposals_throttled": target_proposal_quota == 0,
        },
        "quotas": quotas,
        "policy_recommendations": policy_recommendations,
    }


def build_balanced_ai_tasks(
    plan: dict[str, Any],
    interleaved_unaudited: list[dict[str, Any]],
    targets_out: list[dict[str, Any]],
    pending_proposals: list[dict[str, Any]] | None,
    rejected_targets: list[dict[str, Any]] | None,
    telemetry: dict[str, Any] | None,
    repurposing_only: bool = False,
) -> list[dict[str, Any]]:
    """Build the ordered 8-tier perpetual AI queue honoring autobalance quotas and caps."""
    tel = telemetry if isinstance(telemetry, dict) else {}
    quotas = plan.get("quotas") or {}
    saturated_targets = set((plan.get("backpressure") or {}).get("saturated_design_targets") or [])
    proposals = list(pending_proposals or [])
    rejected = list(rejected_targets or [])
    report_counts = {
        str(k): int(v or 0) for k, v in (tel.get("report_counts_by_candidate") or {}).items()
    }
    synthesis_done = {str(x) for x in (tel.get("synthesis_done_candidates") or []) if x}
    sar_done = {str(x) for x in (tel.get("sar_panel_done_candidates") or []) if x}
    pk_done = {str(x) for x in (tel.get("pk_done_candidates") or []) if x}
    otc_done = {str(x) for x in (tel.get("otc_themes_done") or []) if x}

    tasks_out: list[dict[str, Any]] = []

    # Tier 1: primary_audit (always top priority)
    tier1_pool = (
        [c for c in interleaved_unaudited if _is_clinical_phase(c.get("phase") or c.get("clinical_phase"))]
        if repurposing_only
        else interleaved_unaudited
    )
    for cand in tier1_pool[: int(quotas.get("primary_audit", 25))]:
        t_item = {
            "task_key": f"primary_audit:{cand['id']}",
            "task_type": "primary_audit",
            **cand,
        }
        if _is_clinical_phase(cand.get("phase") or cand.get("clinical_phase")):
            t_item["clinical_audit_checklist"] = CLINICAL_REPURPOSING_CHECKLIST
        tasks_out.append(t_item)

    # Tier 2: target_peer_review (adversarial review before spending CI benchmark compute)
    peer_review_tasks: list[dict[str, Any]] = []
    for p in proposals:
        if (p.get("status") or "pending_review") != "pending_review":
            continue
        pid = str(p.get("proposal_id") or "")
        if not pid:
            continue
        rev_idx = int(p.get("approvals_count") or 0) + int(p.get("rejections_count") or 0) + 1
        peer_review_tasks.append(
            {
                "task_key": f"target_peer_review:{pid}:r{rev_idx}",
                "task_type": "target_peer_review",
                "proposal_id": pid,
                "target_id": p.get("target_id"),
                "name": p.get("name"),
                "gene": p.get("gene"),
                "pillar": p.get("pillar"),
                "uniprot": p.get("uniprot"),
                "chembl_target_id": p.get("chembl_target_id"),
                "aging_rationale": p.get("aging_rationale"),
                "inhibition_evidence": p.get("inhibition_evidence"),
                "box_size": p.get("box_size"),
                "conformations": p.get("conformations") or [],
                "approvals_count": int(p.get("approvals_count") or 0),
                "rejections_count": int(p.get("rejections_count") or 0),
                "proposer_node_name": p.get("node_name", ""),
                "reviewer_node_names": p.get("reviewer_node_names") or [],
                "review_checklist": [
                    "Verify catalytic INHIBITION (not activation) is pro-longevity without cytotoxic liability like NAMPT.",
                    "Confirm both PDB conformations are <= 2.8 A holo structures with non-solvent, non-covalent ligands.",
                    "Confirm >= 15 ChEMBL human IC50 <= 1 uM actives exist and target is not a duplicate or blacklisted.",
                ],
            }
        )
    tasks_out.extend(peer_review_tasks[: int(quotas.get("target_peer_review", 10))])

    # Tier 3: target_proposal (only emitted when reserve capacity runs low)
    n_prop_slots = int(quotas.get("target_proposal") or 0)
    if n_prop_slots > 0:
        existing_ids = sorted(str(t.get("target_id")) for t in targets_out if t.get("target_id"))
        existing_uniprots = sorted(str(t.get("uniprot")) for t in targets_out if t.get("uniprot"))
        blacklisted_summary = [
            {
                "target_id": r.get("target_id"),
                "uniprot": r.get("uniprot"),
                "chembl_target_id": r.get("chembl_target_id"),
                "reason": r.get("reason"),
            }
            for r in rejected
        ]
        for slot_i in range(1, n_prop_slots + 1):
            tasks_out.append(
                {
                    "task_key": f"target_proposal:reserve_slot_{slot_i}",
                    "task_type": "target_proposal",
                    "slot": slot_i,
                    "existing_target_ids": existing_ids,
                    "existing_uniprots": existing_uniprots,
                    "rejected_targets": blacklisted_summary,
                    "requirements": {
                        "pdb_count": 2,
                        "max_resolution_A": 2.8,
                        "min_chembl_actives_ic50_1um": 15,
                        "must_be_inhibition_longevity": True,
                        "non_covalent_holo_pocket": True,
                    },
                }
            )

    # Tier 4 / 5 / 6 / 7 pools from validated targets
    red_team_pool: list[tuple[int, int, int, float, dict[str, Any]]] = []
    design_pool: list[tuple[int, float, dict[str, Any]]] = []
    deep_red_pool: list[tuple[int, int, int, float, dict[str, Any]]] = []
    synthesis_pool: list[tuple[int, int, float, dict[str, Any]]] = []
    sar_pool: list[tuple[int, int, float, dict[str, Any]]] = []

    for t in targets_out:
        if not t.get("benchmark_passed"):
            continue
        tid = str(t["target_id"])
        for p in t.get("pearls", []):
            pid = str(p.get("id") or "")
            if not pid:
                continue
            av = p.get("audit_verdict")
            mdv = p.get("md_verdict")
            sc = float(p.get("consensus_kcal") if p.get("consensus_kcal") is not None else 0.0)
            rep_cnt = report_counts.get(pid, 0)
            phase_val = p.get("phase") or p.get("clinical_phase") or ""
            is_clin = _is_clinical_phase(phase_val)
            if repurposing_only and not is_clin:
                continue
            clin_rank = _clinical_tier_rank(phase_val)

            if av in ("PROMISING_NOVEL", "UNCERTAIN_NEEDS_DATA"):
                # Prioritize clinical repurposing + PROMISING_NOVEL without MD yet before GPU work
                has_md = 1 if mdv else 0
                is_uncertain = 1 if av != "PROMISING_NOVEL" else 0
                rt_item: dict[str, Any] = {
                    "task_key": f"red_team_audit:{pid}",
                    "task_type": "red_team_audit",
                    "candidate_id": pid,
                    "target_id": tid,
                    "target_name": t["name"],
                    "mol_id": p["mol_id"],
                    "name": p["name"],
                    "smiles": p["smiles"],
                    "phase": phase_val,
                    "prior_verdict": av,
                    "prior_reason": p.get("audit_reason", ""),
                    "consensus_kcal": p.get("consensus_kcal"),
                    "md_verdict": mdv,
                    "md_rmsd_mean_A": p.get("md_rmsd_mean_A"),
                }
                if is_clin:
                    rt_item["clinical_audit_checklist"] = CLINICAL_REPURPOSING_CHECKLIST
                red_team_pool.append((clin_rank, is_uncertain, has_md, sc, rt_item))

            if tid not in saturated_targets and av in ("REJECTED_CLINICAL_SAFETY", "UNCERTAIN_NEEDS_DATA"):
                design_pool.append(
                    (
                        0 if mdv in ("STABLE_BINDER", "STABLE_EXPLICIT") else 1,
                        sc,
                        {
                            "task_key": f"de_novo_design:{pid}",
                            "task_type": "de_novo_design",
                            "parent_id": pid,
                            "target_id": tid,
                            "target_name": t["name"],
                            "target_chembl_id": t["chembl_target_id"],
                            "pearl_cutoff_kcal": t.get("pearl_cutoff"),
                            "parent_name": p["name"],
                            "parent_smiles": p["smiles"],
                            "parent_consensus_kcal": p.get("consensus_kcal"),
                            "residues": p.get("residues", ""),
                            "flaw_to_fix": p.get("audit_reason", ""),
                        },
                    )
                )

            if av == "PROMISING_NOVEL" and (rep_cnt >= 1 or mdv in ("STABLE_BINDER", "STABLE_EXPLICIT")) and rep_cnt < 3:
                round_idx = rep_cnt + 1
                drt_item: dict[str, Any] = {
                    "task_key": f"deep_red_team:{pid}:r{round_idx}",
                    "task_type": "deep_red_team",
                    "candidate_id": pid,
                    "target_id": tid,
                    "target_name": t["name"],
                    "target_chembl_id": t["chembl_target_id"],
                    "mol_id": p["mol_id"],
                    "name": p["name"],
                    "smiles": p["smiles"],
                    "phase": phase_val,
                    "review_round": round_idx,
                    "prior_reports_count": rep_cnt,
                    "consensus_kcal": p.get("consensus_kcal"),
                    "md_verdict": mdv,
                    "focus": [
                        "Patent / freedom-to-operate & prior-art search",
                        "ChEMBL close-analog selectivity (>= 0.70 Tanimoto)",
                        "AMES/hERG/DILI/hERG toxicity & PK liability flags",
                    ],
                }
                if is_clin:
                    drt_item["clinical_audit_checklist"] = CLINICAL_REPURPOSING_CHECKLIST
                deep_red_pool.append(
                    (
                        clin_rank,
                        rep_cnt,
                        0 if mdv == "STABLE_EXPLICIT" else (1 if mdv == "STABLE_BINDER" else 2),
                        sc,
                        drt_item,
                    )
                )

            if (
                pid not in synthesis_done
                and av == "PROMISING_NOVEL"
                and mdv in ("STABLE_EXPLICIT", "STABLE_BINDER")
            ):
                synthesis_pool.append(
                    (
                        clin_rank,
                        0 if mdv == "STABLE_EXPLICIT" else 1,
                        sc,
                        {
                            "task_key": f"synthesis_dossier:{pid}",
                            "task_type": "synthesis_dossier",
                            "candidate_id": pid,
                            "target_id": tid,
                            "target_name": t["name"],
                            "mol_id": p["mol_id"],
                            "name": p["name"],
                            "smiles": p["smiles"],
                            "phase": phase_val,
                            "consensus_kcal": p.get("consensus_kcal"),
                            "md_verdict": mdv,
                            "md_rmsd_mean_A": p.get("md_rmsd_mean_A"),
                            "deliverables": [
                                "Verified CAS / PubChem vendor catalog sourcing (<= 1 week delivery)",
                                "Clinical PK/dose & unbound Cmax vs IC50 feasibility check (chronic vs pulse regimen)",
                                "Biochemical IC50/Ki assay protocol & wet-lab test pitch vs reference inhibitor",
                            ] if is_clin else [
                                "Concise retrosynthetic route (<= 5 steps) or verified catalog sourcing",
                                "Commercial building-block availability / CAS / vendor check",
                                "Biochemical IC50/Ki assay protocol & wet-lab test pitch",
                            ],
                        },
                    )
                )

            if (
                pid not in sar_done
                and av == "PROMISING_NOVEL"
                and mdv in ("STABLE_EXPLICIT", "STABLE_BINDER")
            ):
                sar_pool.append(
                    (
                        clin_rank,
                        0 if mdv == "STABLE_EXPLICIT" else 1,
                        sc,
                        {
                            "task_key": f"sar_panel:{pid}",
                            "task_type": "sar_panel",
                            "candidate_id": pid,
                            "target_id": tid,
                            "target_name": t["name"],
                            "mol_id": p["mol_id"],
                            "name": p["name"],
                            "smiles": p["smiles"],
                            "phase": phase_val,
                            "residues": p.get("residues", ""),
                            "consensus_kcal": p.get("consensus_kcal"),
                            "md_verdict": mdv,
                            "deliverables": [
                                "4-5 matched commercially purchasable close analogs (CAS / PubChem CIDs)",
                                "1 matched negative-control analog (blocks key polar contact or clashes in pocket)",
                                "Testable SAR hypothesis explaining predicted potency cliff",
                            ],
                        },
                    )
                )

    red_team_pool.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    design_pool.sort(key=lambda x: (x[0], x[1]))
    deep_red_pool.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    synthesis_pool.sort(key=lambda x: (x[0], x[1], x[2]))
    sar_pool.sort(key=lambda x: (x[0], x[1], x[2]))

    tasks_out.extend(x[4] for x in red_team_pool[: int(quotas.get("red_team_audit", 15))])
    tasks_out.extend(x[2] for x in design_pool[: int(quotas.get("de_novo_design", 15))])
    tasks_out.extend(x[4] for x in deep_red_pool[: int(quotas.get("deep_red_team", 5))])
    tasks_out.extend(x[3] for x in synthesis_pool[: int(quotas.get("synthesis_dossier", 5))])
    tasks_out.extend(x[3] for x in sar_pool[: int(quotas.get("sar_panel", 5))])

    # Tier 8: target_unblock
    unblock_tasks: list[dict[str, Any]] = []
    for t in targets_out:
        if t.get("benchmark_passed"):
            continue
        unblock_tasks.append(
            {
                "task_key": f"target_unblock:{t['target_id']}",
                "task_type": "target_unblock",
                "target_id": t["target_id"],
                "target_name": t["name"],
                "gene": t["gene"],
                "uniprot": t["uniprot"],
                "chembl_target_id": t["chembl_target_id"],
                "auroc": t.get("auroc"),
                "ef10": t.get("ef10"),
                "n_known_actives": t.get("n_known_actives"),
                "current_conformations": [c.get("pdb_id") for c in t.get("conformations", [])],
            }
        )
    tasks_out.extend(unblock_tasks[: int(quotas.get("target_unblock", 10))])

    # Tier 10: pk_cmax_audit (human PK, unbound Cmax, oral %F, BBB & ClinicalTrials cross-check)
    n_pk = int(quotas.get("pk_cmax_audit") or 0)
    if n_pk > 0:
        pk_pool: list[tuple[int, int, float, dict[str, Any]]] = []
        for t in targets_out:
            if not t.get("benchmark_passed"):
                continue
            tid = str(t["target_id"])
            merged_rows: list[dict[str, Any]] = list(t.get("pearls", []))
            seen_ids = {str(x.get("id") or "") for x in merged_rows}
            for h in t.get("top_hits", []):
                hid = str(h.get("id") or "")
                if hid and hid not in seen_ids:
                    merged_rows.append(h)
                    seen_ids.add(hid)
            for p in merged_rows:
                pid = str(p.get("id") or "")
                if not pid or pid in pk_done:
                    continue
                phase_val = p.get("phase") or p.get("clinical_phase") or ""
                if not _is_clinical_phase(phase_val):
                    continue
                if p.get("audit_verdict") == "REJECTED_CLINICAL_SAFETY":
                    continue
                mdv = str(p.get("md_verdict") or "")
                sc_raw = p.get("consensus_kcal") if p.get("consensus_kcal") is not None else p.get("score_kcal")
                sc = float(sc_raw if sc_raw is not None else 0.0)
                pk_pool.append(
                    (
                        _clinical_tier_rank(phase_val),
                        0 if mdv in ("STABLE_EXPLICIT", "STABLE_BINDER") else 1,
                        sc,
                        {
                            "task_key": f"pk_cmax_audit:{pid}",
                            "task_type": "pk_cmax_audit",
                            "candidate_id": pid,
                            "target_id": tid,
                            "target_name": t["name"],
                            "mol_id": p.get("mol_id") or pid,
                            "name": p.get("name") or pid,
                            "smiles": p.get("smiles") or "",
                            "phase": phase_val,
                            "consensus_kcal": sc_raw,
                            "md_verdict": mdv or None,
                            "deliverables": [
                                "Verify typical human oral/OTC/clinical dosing regimen and oral bioavailability (%F).",
                                "Extract human peak plasma Cmax (total & unbound nM/uM) and BBB penetration from FDA/EMA labels or PubMed PK papers.",
                                "Compare unbound human Cmax vs predicted target IC50/potency and check ClinicalTrials.gov aging/age-related trials.",
                                "Conclude verdict: PK_REACHABLE_CHRONIC | PK_PULSE_ONLY | PK_LOW_EXPOSURE | PK_SAFETY_BLOCK.",
                            ],
                        },
                    )
                )
        pk_pool.sort(key=lambda x: (x[0], x[1], x[2]))
        tasks_out.extend(x[3] for x in pk_pool[:n_pk])

    # Tier 11: otc_expansion (perpetual multi-wave sourcing of edible OTC supplements & phytobioactives)
    n_otc = int(quotas.get("otc_expansion") or 0)
    if n_otc > 0:
        otc_tasks: list[dict[str, Any]] = []
        wave = 1
        while len(otc_tasks) < n_otc and wave <= 50:
            wave_has_uncompleted = False
            for theme_id, theme_desc in OTC_EXPANSION_THEMES:
                tkey = f"otc_expansion:{theme_id}:w{wave}"
                if tkey in otc_done:
                    continue
                wave_has_uncompleted = True
                otc_tasks.append(
                    {
                        "task_key": tkey,
                        "task_type": "otc_expansion",
                        "target_id": "otc_atlas",
                        "wave": wave,
                        "theme_id": theme_id,
                        "theme_description": theme_desc,
                        "constraints": {
                            "must_be_edible_or_otc": True,
                            "forbid_industrial_dyes_packaging_metals": True,
                            "mw_range": [180, 560],
                            "max_rotb": 9,
                            "pains_count": 0,
                            "min_verified_molecules": 10,
                            "require_pubchem_cid_and_canonical_smiles": True,
                        },
                        "deliverables": [
                            "10-15 curated edible OTC supplements / phytobioactives / safe endogenous metabolites matching the theme.",
                            "For each: exact Name, PubChem CID, verified isomeric SMILES, dietary/OTC source, and oral absorption note.",
                            "Exclude any industrial dyes (C.I./FD&C/D&C), plasticizers, or heavy-metal complexes.",
                        ],
                    }
                )
                if len(otc_tasks) >= n_otc:
                    break
            if not wave_has_uncompleted and wave > 1:
                wave += 1
                continue
            wave += 1
        tasks_out.extend(otc_tasks[:n_otc])

    return tasks_out
