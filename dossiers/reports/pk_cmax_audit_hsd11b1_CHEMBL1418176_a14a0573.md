<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL1418176 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Methandrostenolone -> 11β-HSD1 (`hsd11b1_CHEMBL1418176`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Regulatory Withdrawal**: First marketed as an oral 17α-alkylated anabolic-androgenic steroid (`17β-hydroxy-17α-methyl-androsta-1,4-dien-3-one`, metandienone), **methandrostenolone is WITHDRAWN (`withdrawn_flag=true` in ChEMBL)** across the **United States, United Kingdom, France, and Germany (`1982`)** due to drug misuse/off-label abuse (`ChEMBL drug_warnings`). Exact OpenFDA search returned not found.
- **Dosing & Metabolism**: Investigated in human urinary biomarker/doping studies at `10 mg` oral dose (`9` GC-HRMS phase I/II metabolites detected in urine, `PMID:41992740`; `11` hepatic metabolites in `PMID:39226915`), with oral C17α-alkylation conferring resistance to immediate hepatic inactivation (`PMID:41898445`).
- **PK Parameters (%F, Cmax, fu, BBB)**: Quantitative human oral `%F`, plasma `Cmax`, plasma protein binding `%`, and human CSF PK were not reported in retrieved EuropePMC abstracts. Physicochemically lipophilic (`MW 300.44`, `ALogP 4.05`, `PSA 37.30 Å²`, `HBD 1`), consistent with passive membrane/BBB permeation.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1418176`)**: Phase `4`, `oral=false` (unflagged historical oral), `black_box_warning=0`, **`withdrawn_flag=true`**, `MW 300.44`, `ALogP 4.05`, `PSA 37.30`, `0` Ro5 violations, `QED 0.73`.
- **Targets vs. 11β-HSD1**: Annotated **Androgen Receptor (`CHEMBL1871`) agonist** (`Prelamin-A/C 316.2 nM`, `MAPT 1,000 nM` in ChEMBL; `52` total records). Zero experimental `HSD11B1` bioactivity; docking `-10.767 kcal/mol` (`MARGINAL_BINDER`, `RMSD 3.777 Å`).
- **Safety Blockers**:
  1. **17α-Alkylated Hepatotoxicity**: Induces severe **cholestatic jaundice / DILI** (`PMID:42299185`) and direct hepatocyte toxicity (`1 µg/mL` reduced HepG2 viability to `88.01%` and increased apoptosis from `4.94%` to `25.08%`, altering `221` metabolic/inflammatory genes and elevating ALT/AST with steatosis in mice at `0.1 mg/g/day`, `PMID:42286859`).
  2. **Endocrine & Cardiovascular Toxicity**: Suppresses `CYP19A1`/estradiol (`PMID:41836328`), drives HPG-axis suppression, erythrocytosis, dyslipidemia, hypertension, prolonged repolarization, and myocardial hypertrophy/fibrosis (`PMID:43027978`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`ctgov_all total=0`, `ctgov_aging total=0`).
- **Conclusion**: Regulatory withdrawal since `1982`, C17α-alkylated hepatotoxicity, and systemic androgenic/cardiovascular risks enforce `PK_SAFETY_BLOCK`.