<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02219 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Imatinib -> NLRP3 (`nlrp3_BROAD_02219`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `400 mg/day` orally (`Ph+` CML-CP, GIST; `600–800 mg/day` in AP/BC/DFSP) with a meal and large glass of water (OpenFDA).
- **Bioavailability (%F) & Clearance**: Mean **absolute oral bioavailability `%F = 98%`** (`Tmax = 2–4 h`, `t1/2 = 18 h` parent / `40 h` active metabolite `CGP74588`, `1.5–2.5×` steady-state accumulation, `68%` fecal / `13%` urine excretion, `CYP3A4` major pathway; OpenFDA, PMID:16122278).
- **Total & Unbound Plasma Cmax**: At `400 mg` QD steady state, mean **`Cmax = 2.6 ± 0.8 µg/mL` (`5.27 µM` at MW `493.62`)** and `Ctrough = 1.2 ± 0.8 µg/mL` (`2.43 µM`) (PMID:16122278). Plasma protein binding is **`~95%`** (`fu ≈ 0.05` to albumin and AGP; OpenFDA), yielding **unbound `Cmax ≈ 263 nM`**.
- **BBB / CSF Penetration**: Severely restricted by ABCB1/ABCG2 efflux (`PSA 86.28 Å²`). In `32` paired plasma/CSF samples (PMID:42315664), **plasma imatinib was `189-fold` higher than CSF** (`max CSF = 63 ng/mL` = `128 nM`; `CGP74588` `273-fold` lower).

## 2. ChEMBL Properties, Potency, and Mechanism Conflict
- **ChEMBL (`CHEMBL941`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, approved `2001`, `MW 493.62`, `ALogP 4.59`, `PSA 86.28`, `0` Ro5 violations, `QED 0.39`.
- **Targets vs. NLRP3**: Potent `ABL1` (`Kd = 2.2–14 nM`, `Ki = 13 nM`, `pChEMBL = 7.62–8.66`), `ABL2` (`13 nM`), and `PDGFRB` (`28 nM`) inhibitor. Zero `NLRP3` inhibition in ChEMBL (`828` records); docking `-9.618 kcal/mol` (`STABLE_BINDER`, `RMSD 1.651 Å`). **Direct Mechanism Paradox**: Live EuropePMC studies show imatinib **activates** the `NLRP3` inflammasome and pyroptosis in macrophages/DCs via lysosomal permeabilization (PMID:41871455) and in skin via TBX6/OR51B5 mitochondrial Ca2+ overload (PMID:43008464).
- **Safety Blockers**: OpenFDA Warnings/ARs include **fluid retention/effusions, grade 3/4 myelosuppression, congestive heart failure/LV dysfunction (PMID:43053278), hepatotoxicity, hemorrhage, GI perforation, hypothyroidism**, and `3.8-fold` clearance increase with CYP3A inducers.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `780` total (`68` aging/older leukemia/PAH: `NCT00408460`, `NCT06917196`, `NCT04794088` terminated ARDS); zero NLRP3 inhibition trials.
- **Conclusion**: Systemic oncology TKI toxicities (CHF, cytopenias, hepatotoxicity), `1:189` CSF exclusion, and experimental NLRP3 *activation* compel `PK_SAFETY_BLOCK`.