<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00320 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AMG-837 -> NLRP3 (`nlrp3_BROAD_00320`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status**: Although reviews note `AMG 837` entered early clinical evaluation for type 2 diabetes (`PMID:26648068`, `PMID:24234912`, `PMID:26620255`), it carries **`max_phase = null`** in ChEMBL (`CHEMBL1829173`), **no US FDA label** (OpenFDA `404`), and **`0` registered studies on ClinicalTrials.gov** (`AMG 837` / `AMG-837`).
- **%F, Plasma Cmax, Protein Binding**: **Zero human clinical doses, `%F`, `Cmax`, `t1/2`, or human plasma protein binding (`fu`) data** are published in EuropePMC, PubMed, ChEMBL, or CT.gov (`PMID:22217876` and `PMID:24900872` cover rodent PK and medicinal-chemistry backup discovery).
- **BBB Penetration & CNS Liability**: High lipophilicity (`ALogP 6.53`, `PSA 46.53 A^2`, `MW 438.45`) resulted in **undesired CNS penetration**, prompting Amgen to replace `AMG 837` with polar backups (`AM-4668`, `AM-3189`) displaying minimal CNS penetration (`PMID:24900872`, `PMID:26620255`). Critically, `PMID:35216375` (`2022`) showed `AMG 837` **disrupts endothelial tight/adherens junction proteins** and increases rat BBB permeability (Evans Blue and sodium fluorescein extravasation) via FFA1 activation.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1829173`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `1` Ro5 violation (`ALogP 6.53 > 5`), `QED 0.43`.
- **Targets vs. NLRP3**: Ultra-potent **Free Fatty Acid Receptor 1 (`FFAR1`/`GPR40`, `CHEMBL4422`) partial agonist** (`EC50 = 1.3 nM`, `Kd = 1.9 nM`, `Ki = 2.2 nM`; `MIN6 EC50 = 4.8 nM`). Zero `NLRP3` bioactivity (`29` potent ChEMBL records); docking `-9.384 kcal/mol` (`MARGINAL_BINDER`, `3.039 A` RMSD).
- **Safety**: Unlike phase-III-terminated `TAK-875` (`fasiglifam`), `AMG 837` did not cause acute liver injury in a comparative mouse transcriptome study (`PMID:30243991`), though phenylpropanoic acid GPR40 agonists face class acyl-glucuronide/DILI scrutiny (`PMID:36386134`) and `AMG 837` carries BBB-disruption (`PMID:35216375`) and CNS-penetration liabilities (`PMID:24900872`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`0` aging trials).
- **Conclusion**: Complete absence of human PK (`Cmax`/`%F`/`fu`), clinical trial data, or approval—paired with `ALogP 6.53` lipophilicity, `1.3 nM` GPR40 saturation, rat BBB junction disruption, and `MARGINAL_BINDER` NLRP3 docking—yields `PK_LOW_EXPOSURE`.