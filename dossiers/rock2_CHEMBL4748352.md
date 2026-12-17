## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LXE-408` (`CHEMBL4748352`, ChEMBL `CHEMBL4748352`, PubChem CID `None`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.984 kcal/mol`, QED `0.4439`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.655 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL4748352`, `ALogP = 4.16`, `Ro5 = 0`, `PSA = 111.10 A^2`) and EuropePMC (`PMID:42875406`) document **LXE-408** as a kinetoplastid proteasome inhibitor for `Leishmaniasis, Visceral` (`Leishmania donovani EC50 = 40.0 nM`) with clean **`hERG` (`CHEMBL240`) patch-clamp (`IC50 > 30000.0 nM`)**. Low QED (`0.4439`), lacks `ROCK2` (`CHEMBL2973`) IC50, and requires human 20S proteasome off-target counter-screening.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 Leishmania proteasome inhibitor (LXE-408, EC50=40 nM, clean hERG IC50>30 uM, QED=0.4439) — lacks ROCK2 IC50 & human proteasome selectivity.