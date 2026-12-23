<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318216 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL3318216 (CHEMBL3318216)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 24285644 (synonyms: CHEMBL3318216, AKOS034540924, Z728882300); EuropePMC (`"CHEMBL3318216" OR "ZWYDYLRYGAOYST-UHFFFAOYSA-N" OR "Z728882300"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical coumarin-3-acylamino phenol with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=309.32 Da, ALogP=2.47, TPSA=79.54 A^2, HBD=2, HBA=4, RotB=4, FormalCharge=0, Ro5_violations=0, QED=0.7256
- **Formula / InChIKey:** `C18H15NO4` | `ZWYDYLRYGAOYST-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: cumarine
- **ChEMBL Structural Alerts:** 1 (cumarine [Dundee])
- **ADME implications:** Ro5-compliant (`MW=309.32`, `ALogP=2.47`, `TPSA=79.54 A^2`, `QED=0.7256`, `0` PAINS). Triggers RDKit Brenk `cumarine` and ChEMBL Dundee `cumarine` scaffold alerts; coumarin lactone hydrolysis/CYP7A6 metabolism and phenolic glucuronidation may limit oral `%F`.

#### 3. Verified ChEMBL Bioactivities & Literature
- No relevant target (`CHEMBL2362975`, N/A): Inhibition N/R [`CHEMBL3377001`; `CHEMBL3352361`, PMID:25011038] — Antioxidant activity assessed as protection against Cu2+/GSH-induced DNA oxidation at 150 uM up to 180 mins by TBARS method
- No relevant target (`CHEMBL2362975`, N/A): TIME = 0.02133 hr [`CHEMBL3377000`; `CHEMBL3352361`, PMID:25011038] — Antioxidant activity assessed as inhibition time period for protection against AAPH-induced DNA oxidation at 37 degC by TBARS method
- No relevant target (`CHEMBL2362975`, N/A): Activity = 76.4 % [`CHEMBL3377002`; `CHEMBL3352361`, PMID:25011038] — Antioxidant activity assessed as OH-induced DNA oxidation at 150 uM by TBARS method
- No relevant target (`CHEMBL2362975`, N/A): Activity = 33.3 microM/s [`CHEMBL3377003`; `CHEMBL3352361`, PMID:25011038] — Antioxidant activity assessed as reaction rate at time zero for ABTS+ scavenging activity at 20 uM after 10 to 30 mins
- No relevant target (`CHEMBL2362975`, N/A): K = 25.66 /nM/s [`CHEMBL3377004`; `CHEMBL3352361`, PMID:25011038] — Antioxidant activity assessed as rate constant for ABTS+ scavenging activity at 20 uM after 10 to 30 mins
- **Synthesis & Risk Summary:** Source paper `CHEMBL3352361` (`PMID:25011038`, *Eur J Med Chem* 2014) reports 5 non-target antioxidant/radical-scavenging measurements (ABTS+ at `20 uM`, DNA oxidation protection at `150 uM`, `76.4%` OH-scavenging), with 0 potent mammalian enzyme/receptor off-target or cytotoxicity records. Redox phenol reactivity requires orthogonal non-NADH 15-PGDH confirmation.