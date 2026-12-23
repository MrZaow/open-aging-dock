<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01742 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: exo-IWR-1 -> NLRP3 (`nlrp3_BROAD_01742`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical diastereomeric specificity control for `IWR-1` (`IWR-1-exo`; `max_phase=null` in `CHEMBL562310`/`CHEMBL5308386`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative mammalian BBB PK data** are published in EuropePMC, ChEMBL, or CT.gov. In `PMID:19125156`, `IWR-1` was delivered in zebrafish aquarium water (`5–10 uM`) where `exo-IWR-1` was inactive as a negative diastereomeric control; rodent cancer models largely rely on nanoparticle/intratumoral/i.p. delivery (`PMID:42954802`, `PMID:29126913`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL562310` monomer / `CHEMBL5308386`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations (`MW 409.45`, `ALogP 3.80`, `PSA 79.37 A^2`, `HBD 1`), `QED 0.53`, `0` hERG records.
- **Targets vs. NLRP3**: ChEMBL (`CHEMBL562310`) indexes `24` potent records for the `IWR-1` scaffold: **tankyrase-2 (`TNKS2`, `CHEMBL6154`, `IC50 = 38.0–56.0 nM`)**, **tankyrase-1 (`TNKS1`, `CHEMBL6164`, `IC50 = 131.0–151.0 nM`)**, and canonical Wnt3 reporter (`IC50 = 26.0 nM`), though `PMID:19125156` demonstrated `exo-IWR-1` has substantially reduced Wnt potency relative to `endo-IWR-1`. Zero experimental `NLRP3` bioactivity; docking `-9.905 kcal/mol` (`STABLE_BINDER`, `1.607 A` RMSD).
- **Safety / Class Liability**: Systemic Wnt/tankyrase suppression (`IWR-1`) depletes `BrdU+` intestinal crypt progenitor cells, disrupts GI architecture, and causes lethargy/anorexia after >5 days in zebrafish (`PMID:19125156`), reflecting the well-established GI stem-cell toxicity of tankyrase/Wnt inhibitors (`PMID:24981364`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Absence of human PK (`Cmax`/`%F`/`fu`), `38–131 nM` `TNKS1/2` scaffold activity, and Wnt-pathway GI stem-cell toxicity establish `PK_LOW_EXPOSURE`.