## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DELOCAMTEN` (`CHEMBL6068426`, ChEMBL `CHEMBL6068426`, PubChem CID `146586175`, CAS `2417411-02-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.951 kcal/mol`, QED `0.8427`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.53 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL6068426`, `CID 146586175`, `CAS 2417411-02-8`, `ALogP = 2.38`, `Ro5 = 0`, `PSA = 76.12 A^2`, `bbw=0`, `wd=False`), KEGG (`D12949`), ClinicalTrials (`NCT05405543`, `NCT05304533`, `NCT06577259` completed), and EuropePMC (`PMID:39347697`, `PMID:40867543`) identify **Delocamten** (`MYK-224`, `BMS-986435`) as a next-generation selective **cardiac myosin inhibitor (`MYH6/7`)** in Phase 2 for `Cardiomyopathy, Hypertrophic` and `Heart Failure` (HFpEF, where EMBARK-HFpEF established reversible, manageable LVEF modulation with zero deaths). Combines top-tier drug-likeness (`QED = 0.8427 >= 0.65`, `Ro5 = 0`), clean Phase 1 PK/DDI tolerability, and `STABLE_BINDER` MD stability (`1.53 A`, `100.0%` persistence). Requires experimental `ROCK2` (`CHEMBL2973`) IC50 and `hERG` (`CHEMBL240`) confirmation.

## Verdict
**PROMISING_NOVEL**: Oral Phase 2 cardiac myosin inhibitor (Delocamten / MYK-224, QED=0.8427, bbw=0, wd=False, ALogP=2.38, Ro5=0, STABLE_BINDER 1.53 A) — clean non-oncology cardioprotective lead.