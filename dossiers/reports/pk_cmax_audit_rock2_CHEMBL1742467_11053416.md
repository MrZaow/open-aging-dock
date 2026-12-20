<!-- task_key=pk_cmax_audit:rock2_CHEMBL1742467 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lidanserin (`ZK 33.839`) -> ROCK2 (`rock2_CHEMBL1742467`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status and Human PK Gaps
- **Clinical Development**: Discontinued legacy Phase 2 vasodilator/antihypertensive (`ZK 33.839` / `ZK-33839`, `CHEMBL1742467`, `max_phase=2.0`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero published human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** data exist in EuropePMC (`4` hits total, all 1988–1991 preclinical rat/rabbit/platelet studies plus a 2018 cereblon ligand-space review `PMID:31459225`). Physicochemical parameters (`MW 454.54`, `ALogP 3.80`, `PSA 67.87 Å²`, `HBD 1`, `QED 0.46`) permit membrane permeation.

## 2. ChEMBL Properties, Off-Target Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1742467`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations. Only `2` ChEMBL bioactivity records exist (SARS-CoV-2 cytotoxicity `IC50 > 19.95 µM`, inactive). **Zero `ROCK2` bioactivity** (docking `-9.836 kcal/mol`, `md_verdict: null`).
- **Cardiovascular & Platelet Safety Blockers (`PMID:2902861`)**: In vitro receptor binding demonstrated low-nanomolar antagonism of **`5-HT2` (`Ki = 2.0 nM`)** and **`α1-adrenergic` (`Ki = 5.2 nM`; rat aortic `pA2 = 9.16`)** receptors, inhibiting 5-HT-induced human platelet aggregation and vascular smooth muscle contraction (`IC50 = 9.0–18.5 nM`) and lowering blood pressure in conscious Dahl-S rats and rabbits via peripheral vasodilation. Chronic systemic `2–5 nM` α1/5-HT2 blockade poses orthostatic hypotension, reflex hemodynamic, and antiplatelet bleeding risks.

## 3. Audit Conclusion
- Low-nanomolar `2.0–5.2 nM` 5-HT2/α1-adrenergic hypotensive and antiplatelet pharmacology, discontinued Phase 2 status, zero human PK, and zero ROCK2 activity enforce `PK_SAFETY_BLOCK`.