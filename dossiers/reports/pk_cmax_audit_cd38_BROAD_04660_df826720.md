<!-- task_key=pk_cmax_audit:cd38_BROAD_04660 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: VU1545 -> CD38 (`cd38_BROAD_04660`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical CDPPB-series tool compound (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative rodent PK/BBB data** are published in EuropePMC (`9` total hits), ChEMBL, or CT.gov (`PMID:16722652` reported only in vitro SAR). Physicochemical profile (`MW 402.39`, `ALogP 4.84`, `PSA 90.06 A^2`, `HBD 1`, `0` Ro5 violations, `QED 0.38`) approaches high lipophilicity (`ALogP ~ 5`) and `90 A^2` PSA.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL210846`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.38`, `0` hERG records.
- **Targets vs. CD38**: Potent **metabotropic glutamate receptor 5 (`mGluR5`, `CHEMBL2564`) positive allosteric modulator (PAM)** (`EC50 = 9.6 +/- 1.9 nM` glutamate-induced Ca2+ flux in rat cortical astrocytes; `[3H]methoxyPEPy Ki = 156–160 nM` in HEK293; `PMID:16722652`). Zero experimental `CD38` bioactivity (`2` potent ChEMBL records); docking `-10.534 kcal/mol` (`STABLE_BINDER`, `2.232 A` RMSD).
- **Safety / Structural Alert**: Contains a **para-nitrobenzamide (`-NO2`) moiety**, a well-known medicinal-chemistry structural alert for nitroreductase-mediated mutagenicity/hepatotoxicity, and ChEMBL Incucyte viability shows negative growth rate in **human fibroblasts (`-0.14`)** and reduced `HEK-293T` growth (`0.17`). Additionally, excessive `mGluR5` Ca2+ potentiation carries CNS excitotoxicity/seizure risk (`PMID:23489026`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Complete absence of human and in vivo PK (`Cmax`/`%F`/`fu`), `9.6 nM` `mGluR5` PAM potency, and nitroaromatic structural alert yield `PK_LOW_EXPOSURE`.