## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `bictegravir` (`BROAD_00695`, ChEMBL `CHEMBL3989866`, PubChem CID `90311989`, CAS `1611493-60-7`)
- **Atlas Metrics**: Phase `Launched`, Consensus Docking `-10.332 kcal/mol`, QED `0.7422`, MD `None (docking only)`.

## Verified ChEMBL Pharmacology & Safety
- **Regulatory Metadata**: `bbw=0`, `withdrawn_flag=False`, `oral=True`, `first_approval=2018`
- **Evidence**: Bictegravir (`CHEMBL3989866`, `CAS 1611493-60-7`, `CID 90311989`, approved 2018, `oral=True`, `bbw=0`, `wd=False`, `QED 0.7422`, `PSA 100.87 A^2`) potently inhibits HIV-1 integrase (`IC50 = 7.5 nM`, `EC50 = 1.0-3.1 nM`; `PMID 39685490`) via a `Mg2+`-chelating carbamoylpyridone core. Requires direct `ROCK2` enzyme assay (to exclude chelator docking artifact), `hERG` check, and CoM patent FTO review.

## Clinical PK & Delivery Assessment
Evaluated against human oral bioavailability, primary mechanism selectivity, and chronic geroprotective safety window.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral approved HIV-1 integrase inhibitor (IC50=7.5 nM, bbw=0, oral=True, QED 0.7422) lacking ROCK2 selectivity and hERG counter-screen.