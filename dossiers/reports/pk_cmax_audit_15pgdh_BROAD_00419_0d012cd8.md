<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00419 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AR-12 (OSU-03012) -> 15-PGDH (`15pgdh_BROAD_00419`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, PK Gaps, and BBB Profile
- **Development & Trials**: Unapproved, stalled Phase 1 celecoxib-derived kinase/chaperone inhibitor (`OSU-03012`; OpenFDA not found). Only **1** clinical trial of AR-12 (`NCT00978523`, Phase 1 in advanced/recurrent solid tumors or lymphoma, `n=35`, COMPLETED, `hasResults=False`; `74` broad CT.gov hits from `"AR-12"` were unrelated Augmented Reality/Androgen Receptor studies).
- **Human PK Gaps**: **Zero quantitative human plasma `Cmax`, `AUC`, oral `%F`, `t1/2`, `fu`/PPB, or CSF PK parameters** are published in EuropePMC or ClinicalTrials.gov (`NCT00978523`). In preclinical cell models (`PMID:25736380`), AR-12 combined with sildenafil downregulated `ABCB1`/`ABCG2` efflux pumps and *disrupted the blood-brain barrier*, while `PMID:42077878` (2026) explicitly notes newer analogs have *"improved mammalian cytotoxicity and pharmacology relative to AR-12."* No human oral exposure or BBB PK has been established.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1650595`)**: `max_phase=1.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 460.46`, **`ALogP 5.76`** (`1` Ro5 violation), `PSA 72.94 Å²`, `HBD 2`, **`QED 0.33`**.
- **Targets vs. 15-PGDH**: Annotated **PDK1 (`CHEMBL2534`) inhibitor** and **GRP78/BiP/HSP70/HSP90 ATPase** / fungal acetyl-CoA synthetase inhibitor, with `200–600 nM` antimicrobial/antiviral cell potencies in ChEMBL (`35` records). Zero experimental `15-PGDH` bioactivity (`STABLE_BINDER` docking `-10.208 kcal/mol`, `RMSD 1.387 Å`) and zero `hERG` or FDA warning records, though preclinical ER-stress/CD95 cytotoxicity (`PMID:25103559`) and high lipophilicity (`ALogP 5.76`) limit systemic tolerability.

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `1` verified AR-12 trial (`NCT00978523`), `0` aging trials.
- **Conclusion**: Stalled Phase 1 asset with zero published human `Cmax`/`%F`/`t1/2`/`fu`, poor lipophilic pharmacology (`ALogP 5.76`, `QED 0.33`), and zero `15-PGDH` potency -> `PK_LOW_EXPOSURE`.