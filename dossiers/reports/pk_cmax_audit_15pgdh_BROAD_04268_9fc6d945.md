<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04268 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: TC-S-7004 (Mirk-IN-1) -> 15-PGDH (`15pgdh_BROAD_04268`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK and Exposure Gaps
- **Clinical Status**: Strictly preclinical pyrido[2,3-d]pyrimidine tool (`Mirk-IN-1`, `Dyrk1B/1A-IN-9`; `CHEMBL3094448`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human or animal plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** data exist in EuropePMC, PubMed, or ChEMBL (`0` PubMed Title/Abstract hits for `TC-S-7004` / `Mirk-IN-1`; `PMID:24239188` covers discovery SAR only). Physicochemically (`MW 498.33`, `ALogP 3.82`, high **`PSA 126.07 A^2`**, `HBD 3`, `0` Ro5, **`QED 0.37`**), borderline molecular weight (`~500 Da`) and elevated polar surface area disfavor passive BBB penetration and oral permeability.

## 2. ChEMBL Potency, Cytotoxicity, and Off-Target Kinase Risks
- **Primary Kinase Potency (`PMID:24239188`)**: Dual **DYRK1A (`IC50 = 22.0 nM`, `pChEMBL = 7.66`)** and **DYRK1B/Mirk (`IC50 = 68.0 nM`, `pChEMBL = 7.17`)** inhibitor (`CHEMBL3094448`). Zero experimental `15-PGDH` bioactivity in ChEMBL; docking `-11.145 kcal/mol` (unverified MD).
- **Cytotoxicity & Normal-Cell Viability Impact**: Directly exhibits **cytotoxicity against human `SW-620` colon cancer cells (`EC50 = 1,900 nM` = `1.9 uM`, `pChEMBL = 5.72`, `PMID:24239188`)**. Moreover, ChEMBL Incucyte high-content viability profiling (`CHEMBL5058564`) records reduced proliferation and **negative growth rates (`-0.08` to `-0.30`) in human primary fibroblasts** as well as suppressed growth in `U2OS` (`0.28–0.36`) and `HEK-293T` (`0.48`). Dual `DYRK1A`/`DYRK1B` blockade (`22–68 nM`) also perturbs cell-cycle quiescence, endocytic/neuronal signaling (`PMID:36899423`), and hepatic lipid/metabolic pathways (`PMID:42828377`).

## 3. Audit Rationale
- **Conclusion**: Complete absence of human or animal PK, unfavorable `PSA 126.07 A^2`, potent `22 nM` `DYRK1A` / `68 nM` `DYRK1B` inhibition, and verified cellular cytotoxicity (`SW-620 EC50 = 1.9 uM`, `PMID:24239188`; negative human fibroblast growth rate) support `PK_SAFETY_BLOCK`.