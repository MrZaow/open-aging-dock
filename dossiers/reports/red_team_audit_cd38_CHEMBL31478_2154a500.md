<!-- task_key=red_team_audit:cd38_CHEMBL31478 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini) -->

# Red-Team Audit: cd38_CHEMBL31478 (CHEMBL31478)

## 1. Challenge Summary & Verdict
- **Prior verdict**: `PROMISING_NOVEL`
- **Red-team verdict**: `NEEDS_COUNTER_SCREEN`
- **Core findings**: Live ChEMBL confirms `CHEMBL31478` (`MW = 350.47`, `alogp = 4.01`, `PSA = 41.49`, `QED = 0.82`, `Ro5 = 0`) was inactive (`<50%` inhibition, IC50 not calculable) in guinea pig antiplatelet assays (`PMID 11378363`, `CHEMBL1134079`) and `0/3` active in PubChem (`CID 44279363`). However, the prior audit missed **10 >=70% ChEMBL cousins** with micromolar antiproliferative and antiplatelet activities, as well as a **chemically sensitive C5 N,O-acetal (aminal ether)** moiety with unspecified stereochemistry.

## 2. Verified Live Evidence Missed by Prior Audit
- **Cousin cytotoxicity (NCI-60, `CHEMBL1201862`)**:
  - `CHEMBL288323` (`97.6%` Tanimoto similarity): `GI50 = 24.3 uM` (`UO-31`), `27.4 uM` (`HL-60`), `37.0 uM` (`NCI-H23`), `40.6 uM` (`ACHN`), `45.2 uM` (`SN12C`).
  - `CHEMBL31710` (`85.1%` similarity): `GI50 = 15.8 uM` (`NCI-H23`), `19.3 uM` (`UO-31`), `32.0 uM` (`SN12C`), `38.2 uM` (`ACHN`).
- **Cousin antiplatelet activity (`CHEMBL1134079`, `PMID 11378363`)**:
  - `CHEMBL30742` (`87.2%` similarity): `IC50 = 25 uM` (AA), `60 uM` (collagen).
  - `CHEMBL32040` (`85.1%` similarity): `IC50 = 50 uM` (collagen), `75 uM` (AA).
- **Chemical liability**: The `OC(N1CCCCC1)` motif at C5 of the `[1]benzopyrano[4,3-d]pyrimidine` core is a cyclic **N,O-acetal (aminal ether)** (`chirality = -1`), which risks acid-catalyzed hydrolysis in gastric/endosomal buffers.

## 3. Recommended Counter-Screens
1. Aqueous/acidic buffer stability (pH 2.0 and pH 7.4 LC-MS) of the C5 N,O-acetal prior to cellular assays.
2. Human cell viability counter-screen (`HepG2` / `PBMC`) alongside CD38 enzymatic `IC50`.
3. Chiral separation of the C5 stereocenter if enzymatic activity is confirmed.