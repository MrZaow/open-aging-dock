## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `FIPAXALPARANT` (`CHEMBL3621969`, ChEMBL `CHEMBL3621969`, PubChem CID `44481866`, CAS `1195941-38-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.002 kcal/mol`, QED `0.548`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.849 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Idiopathic Pulmonary Fibrosis', 'Scleroderma, Diffuse', 'Scleroderma, Systemic']`, `mechs=[]`, `hERG=[]`, `acts=[['Lysophosphatidic acid receptor 1/lysophosphatidic acid receptor 3', 'IC50', '<', '100.0'], ['SARS-CoV-2', 'IC50', '>', '20000.0'], ['SARS-CoV-2', 'IC50', '>', '19952.62']]`, `ROCK2_lit_hits=5`
- **Evidence**: ChEMBL (`CHEMBL3621969`, `CAS 1195941-38-8`, `CID 44481866`, `bbw=0`, `wd=False`, `Ro5=0`, `ALogP=3.98`, `PSA 84.86 A^2`) annotates **Fipaxalparant** (`HZN-825` / `SAR100842`) as an `LPA1/LPA3` antagonist (`IC50 < 100.0 nM`) evaluated to Phase 2 in `Idiopathic Pulmonary Fibrosis` (halted for missed efficacy endpoints rather than safety) and `Systemic Sclerosis`. Holds `1.849 A` MD stability (`5` EuropePMC fibrosis reviews co-mention ROCK2/LPA1 separately without direct ROCK2 binding data); requires direct `ROCK2 IC50` and `hERG` counter-screening.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 LPA1/LPA3 antagonist (Fipaxalparant / SAR100842, IC50<100 nM, QED 0.548, STABLE_BINDER 1.849 A) lacking direct ROCK2 IC50 & hERG data.