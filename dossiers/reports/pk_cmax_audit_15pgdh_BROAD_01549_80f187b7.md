<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01549 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: E-2001 (`CHEMBL601796`) -> 15-PGDH (`15pgdh_BROAD_01549`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Liabilities, and Human PK Gaps
- **Clinical & Regulatory Status**: Obscure preclinical screening compound (`CHEMBL601796`, InChIKey `IRHDACAMQZWOKS-UHFFFAOYSA-N`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or BBB/CSF PK** data exist. Targeted EuropePMC searches for `"CHEMBL601796"`, `"IRHDACAMQZWOKS"`, and `E-2001` antimalarial screening returned **`0` compound-specific papers** (broad `"E-2001"` string hits were unrelated clinical/code noise).
- **Physicochemical Profile**: Poor oral drug-likeness—**`MW 514.65`**, **`ALogP = 6.37`**, `PSA = 57.70 Å²`, `HBA = 5`, `HBD = 1`, **`2` Ro5 violations**, **`QED = 0.25`**—predicting very low aqueous solubility, high nonspecific lipophilic partitioning, and negligible unbound systemic exposure.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL601796`)**: Only `5` bioactivity records exist (`black_box_warning=0`, `withdrawn_flag=false`; zero `15-PGDH` data; `md_verdict: null`; zero `hERG` records).
- **Verified Potencies (`PMID:18579783`)**:
  - *Plasmodium falciparum* W2 proliferation (`CHEMBL364`): `EC50 = 501.0 nM` (`pChEMBL = 6.30`).
  - Human hepatoma `Huh-7` cytotoxicity (`CHEMBL614039`): **`CC50 > 10,000 nM`** (non-cytotoxic up to `10 µM` in the Novartis counter-screen).

## 3. Audit Conclusion
- Uncharacterized preclinical antimalarial hit with `2` Ro5 violations (`ALogP 6.37`, `QED 0.25`), zero human PK, zero clinical trials, and zero `15-PGDH` bioactivity (`PK_LOW_EXPOSURE`).