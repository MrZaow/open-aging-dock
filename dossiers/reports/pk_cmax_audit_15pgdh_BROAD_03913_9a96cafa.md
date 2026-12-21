<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03913 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SB-243213 -> 15-PGDH (`15pgdh_BROAD_03913`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Oral Bioavailability (%F), and PK Data Gaps
- **Clinical Development**: **Zero** ClinicalTrials.gov studies, **zero** OpenFDA records, and `max_phase=None` in ChEMBL (`CHEMBL14460`), despite `Phase 1` input metadata.
- **Human PK Gaps**: **Zero** published human dose, `%F`, `Cmax`, `AUC`, `t1/2`, or plasma protein binding (`fu`) measurements exist in EuropePMC (`PMID:10737744`, `PMID:11489455`, `PMID:33198169`, `PMID:29541541` are exclusively preclinical rodent pharmacology studies).
- **Preclinical PK & BBB**: Orally active and brain-penetrant in rats, reversing mCPP-induced hypolocomotion with **`ID50 = 0.7–1.1 mg/kg PO`** and duration `>8 h` (`PMID:11489455`, ChEMBL), and modulating basal ganglia c-Fos/STN firing at `1 mg/kg` (`PMID:20004702`, `PMID:33198169`). Lipophilic profile (`MW 428.41`, **`ALogP 5.50`**, `PSA 67.35 Å²`, `HBD 1`, **`1` Ro5 violation**).

## 2. ChEMBL Properties, Potency, and Off-Target Risks
- **ChEMBL (`CHEMBL14460`)**: `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.60`; weak CYP2C9 inhibition (`IC50 = 23 µM`) and `>100 µM` at CYP1A2/2C19/2D6/3A4.
- **Targets vs. 15-PGDH**: High-affinity **5-HT2C receptor (`CHEMBL225`) inverse agonist (`IC50 = 0.7 nM`, `Ki = 1.0 nM`, `pKb = 9.8`)**, with ~`100–160×` selectivity over **5-HT2B (`Ki = 100 nM`)** and **5-HT2A (`Ki = 158.5 nM`, `IC50 = 32.4 nM`)**. Zero `15-PGDH` bioactivity (`14` ChEMBL records); docking `-10.017 kcal/mol` (`STABLE_BINDER`, `RMSD 1.478 Å`).
- **Off-Target Notes**: Potent central `0.7–1.0 nM` 5-HT2C inverse agonism alters basal ganglia dopaminergic tone and potentiates D2-antagonist weight gain in rats (`PMID:19688201`, `PMID:33198169`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered studies.
- **Conclusion**: No verifiable human clinical exposure (`Cmax`, `%F`, `t1/2`, `fu`), `0` CT.gov trials, `ALogP 5.50`, and `0.7 nM` CNS 5-HT2C off-target dictate `PK_LOW_EXPOSURE`.