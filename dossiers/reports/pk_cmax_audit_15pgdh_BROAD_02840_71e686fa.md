<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02840 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ML297 (`BROAD_02840`) -> 15-PGDH (`15pgdh_BROAD_02840`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical MLPCN probe (`CHEMBL2409106`, PubChem `CID 56642816`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK Gaps**: Across `324` EuropePMC hits (`14` `[tiab]` PK/tox hits), **zero human dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF PK** data exist. Physicochemical parameters (`MW 328.32`, `ALogP 4.10`, `PSA 58.95 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.76`) permit BBB entry in rodents (`PMID:25002517`, `PMID:29499411`), but human PK is entirely uncharacterized.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL2409106`)**: **Zero `15-PGDH` bioactivity** (docking `-9.995 kcal/mol`, `STABLE_BINDER`, `RMSD 1.733 Å`). Selectively activates human **`Kir3.1/Kir3.2` (`GIRK1/2`, `CHEMBL3038489`, `EC50 = 160.0 nM`, `pChEMBL = 6.80`)** with ~11-fold selectivity over **`Kir3.1/Kir3.4` (`GIRK1/4`, `CHEMBL3038488`, `EC50 = 1,800.0 nM`, `pChEMBL = 5.75`)** (`PMID:23838260`, `PMID:25002517`, `PMID:35525275`).
- **Safety & Off-Target Notes**: Minimal cytotoxicity in ChEMBL (`12.4%` Caco-2 inhibition and `-0.17%` Vero-6 at `10 µM`); antiseizure and anxiolytic in mice without overt sedation (`PMID:25002517`). However, systemic `160 nM` neuronal GIRK1/2 activation and `1.8 µM` atrial GIRK1/4 / pancreatic alpha-cell GIRK activation (`PMID:41824458`) carry CNS hyperpolarization, atrial arrhythmia/bradycardia, and glucagon-suppression risks if pushed to micromolar exposures.

## 3. Audit Conclusion
- Preclinical CNS ion-channel probe with zero human PK (`Cmax`, `%F`, `fu`), zero `15-PGDH` potency, and `160 nM` GIRK1/2 off-target pharmacology classifies as `PK_LOW_EXPOSURE`.