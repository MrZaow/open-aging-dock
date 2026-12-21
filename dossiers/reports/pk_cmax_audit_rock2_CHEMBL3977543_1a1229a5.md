<!-- task_key=pk_cmax_audit:rock2_CHEMBL3977543 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Belvarafenib -> ROCK2 (`rock2_CHEMBL3977543`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Exposure
- **Clinical Dosing Regimen**: Administered orally at **`450 mg` twice daily (`900 mg/day`)** in the melanoma Expanded Access Program (`PMID:38470950`, `n=16`) and dosed continuously BID in Phase 1/2 oncology trials (`NCT04835805`, `NCT02405065`, `NCT03118817`).
- **PK & BBB Penetration**: Exact human `%F`, plasma `Cmax`, `t1/2`, and `fu` values were not numerically reported in retrieved EuropePMC abstracts or CT.gov records (no trials posted results; OpenFDA `404`). Clinical CNS activity is actively under investigation in `NCT07688356` (Phase 2 primary/metastatic brain tumors) and pediatric BRAF-fusion glioma studies (`PMC10259911`, `PMC11184030`), despite `PSA 105.82 Å²` and `ALogP 5.92`.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3977543`)**: `max_phase=2.0`, `first_approval=None`, `MW 478.94`, `ALogP 5.92`, `PSA 105.82`, `HBD 3`, `1` Ro5 violation, `QED 0.30`.
- **Multi-Kinase Targets vs. ROCK2**: Potent Type II **pan-RAF dimer inhibitor** (`CRAF IC50 = 5.0–23.0 nM`, `BRAF IC50 = 7.0–9.0 nM`), plus **CSF1R** (`IC50 = 10.0 nM`), **DDR1** (`IC50 = 23.0 nM`), and **DDR2** (`IC50 = 44.0 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL (`11` records); docking `-10.036 kcal/mol`.
- **Oncology Toxicity & Resistance Liabilities**:
  1. **Normal-Tissue MAPK Toxicity**: Pan-RAF + MEK combinations trigger MEK-feedback-amplified normal-tissue toxicity requiring dose reductions (`PMID:42810411`) and narrow mutant-specific synergy windows (`PMID:39199684`).
  2. **Mutational Escape & Immunosuppression**: Induces dimer-active `ARAF` kinase domain resistance mutations in melanoma patients (`PMID:33953400`) and potently inhibits `CSF1R` (`10 nM`) macrophage signaling.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `7` oncology trials (`NCT02405065`, `NCT03118817`, `NCT03284502`, `NCT04835805`, `NCT04589845`, `NCT07449754`, `NCT07688356`); `0` geroprotective trials.
- **Conclusion**: High-dose (`450 mg` BID) pan-RAF/CSF1R multi-kinase inhibition with MAPK normal-tissue toxicity and unvalidated ROCK2 potency enforces `PK_SAFETY_BLOCK`.