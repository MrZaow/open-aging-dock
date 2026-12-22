<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17533 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL17533 -> 15-PGDH (`15pgdh_CHEMBL17533`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL17533`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL17533` and InChIKey `AGFZARUDZBXHDL-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`AGFZARUDZBXHDL-UHFFFAOYSA-N`)**: `MW = 398.43`, `ALogP = 4.79`, `TPSA (PSA) = 59.06 Å²`, `HBD = 1`, `HBA = 4`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.6281`, formal charge `0` (Quinolinylmethylthio-phenyl trifluoromethanesulfonamide).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`3` records, doc `CHEMBL1124479`, `PMID:2498516`)**: In **Cavia porcellus (`CHEMBL369`)** (and mapped human **Cysteinyl leukotriene receptor `CHEMBL2094254`**), `25 mg/kg` inhibited LTD4-induced bronchoconstriction by `85.0%` (intraduodenal) and `97.0%` (oral), and ovalbumin-induced bronchoconstriction by `59.0%` (oral). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 14548135`)**: `4` ChEMBL-imported records (`AID 76252`, `76254`, `76447`); no hERG or cytotoxicity alerts.
- **Literature & PK Gaps**: `PMID:2498516` (1989) characterized ether analog Wy-48,252 (`16`), whereas thioether `CHEMBL17533` has `0` direct PubMed/EuropePMC hits (`AGFZARUDZBXHDL-UHFFFAOYSA-N`) and zero quantitative human/animal `Cmax`, `%F`, `fu`, or `t1/2`.
- **Target Docking Context**: Docking consensus `-10.133 kcal/mol` (`max_tanimoto = 0.1481`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No cytotoxic, hERG, PAINS (`0`), Brenk (`0`), or NIH (`0`) alerts; benign leukotriene pharmacology.

## 4. Audit Rationale
- **Conclusion**: Preclinical guinea-pig LTD4 tool compound with zero human trials, zero OpenFDA records, and zero human PK (`Cmax`, `fu`, `%F`) -> `PK_LOW_EXPOSURE`.