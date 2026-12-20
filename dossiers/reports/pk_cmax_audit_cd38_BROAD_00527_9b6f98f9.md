<!-- task_key=pk_cmax_audit:cd38_BROAD_00527 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AZD2461 -> CD38 (`cd38_BROAD_00527`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Low Oral %F, and BBB Efflux
- **Development & Trials**: Unapproved, discontinued Phase 1 oral olaparib congener (`CHEMBL4098253`; OpenFDA not found). Evaluated in `1` first-in-human dose-escalation study (`NCT01247168`, `n=75`, COMPLETED, `hasResults=False`), with `0` aging trials and no Phase 2 progression.
- **Human PK Gaps & Verified Preclinical PK Liabilities**: **Zero human `Cmax`, `AUC`, `%F`, `t1/2`, or `fu` values** were published from `NCT01247168`. Critically, `PMID:30252484` (2018) proved that **AZD2461 has low oral bioavailability** and **is a substrate of both P-gp (`ABCB1`) and BCRP (`ABCG2`)**, with P-gp restricting brain penetration in vivo (*"not in favor of further development of AZD2461 for treatment of glioblastoma"*). Non-human primate `[18F]`-PET imaging (`PMID:30390553`, 2019) independently confirmed the AZD2461 scaffold is **non-BBB penetrant**.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4098253`)**: `max_phase=1.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 395.43`, `ALogP 2.90`, `PSA 75.29 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.74`.
- **Off-Target PARP1 Potency vs. CD38**: Potent **PARP1 inhibitor (`IC50 = 1.7–5.0 nM`, `pChEMBL = 8.77`)** and **PRAP1 (`7.09 nM`)** binder with lower PARP3 affinity (`PMID:32342268`). Notably, `PMID:27550455` showed AZD2461's mouse bone-marrow tolerability did not translate to rats/humans due to species differences in marrow PARP3 expression. Zero `hERG` data and zero `CD38` bioactivity (`11` ChEMBL records; docking `-10.81 kcal/mol`, `RMSD 1.657 Å`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `1` trial (`NCT01247168`), `0` aging trials.
- **Conclusion**: Proven low oral bioavailability, P-gp/BCRP brain efflux, zero published human `Cmax`/`t1/2`/`fu`, and off-target `1.7 nM` PARP1 trapping without `CD38` activity establish `PK_LOW_EXPOSURE`.