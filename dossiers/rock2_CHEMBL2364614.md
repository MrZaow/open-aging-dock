## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LIAFENSINE` (`CHEMBL2364614`, Phase `Phase 2`, Consensus `-10.753 kcal/mol`, QED `0.5691`, MD `STABLE_BINDER 2.571 A`)

## Verified ChEMBL Pharmacology & Safety
- `bbw=0`, `Ro5=0`, `PSA=55.04`, `ALogP=4.46`, `inds=['Depressive Disorder', 'Depressive Disorder, Treatment-Resistant']`, `acts=[['Sodium-dependent serotonin transporter', 'IC50', '1.1'], ['Sodium-dependent noradrenaline transporter', 'IC50', '8.8'], ['Sodium-dependent dopamine transporter', 'IC50', '5.7']]`
- Holds `STABLE_BINDER` (`1x50 ps`, `2.571 A`, `bbw=0`, `Ro5=0`, `ALogP 4.46`, `PSA 55.04 A^2`) while potently inhibiting SERT (`1.1 nM`), DAT (`5.7 nM`), and NET (`8.8 nM`); lacks ROCK2 IC50 and hERG.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Triple monoamine reuptake inhibitor (Liafensine, SERT 1.1 nM / DAT 5.7 nM / NET 8.8 nM, STABLE_BINDER 2.571 A) needing ROCK2 IC50 & hERG/CNS margin.