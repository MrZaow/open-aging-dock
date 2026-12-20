<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL2079587 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Stanozolol -> 11β-HSD1 (`hsd11b1_CHEMBL2079587`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human Plasma Exposure
- **Market Status**: First approved in `1962` (`CHEMBL2079587`), **discontinued on the US market** (`OpenFDA` drug label query returned no active human label for `stanozolol`).
- **Clinical Oral Dosing**: Historical oral regimens of **`2 mg/day` to `6 mg/day`** (`2 mg TID` in HAE or `5 mg/day` in osteoporosis/aplastic anemia; PMID:2915439, PMID:9284885, PMID:3333017, PMID:42411645).
- **PK Parameters (%F, Cmax, Protein Binding)**: 17α-alkylation confers oral resistance to hepatic first-pass inactivation (PMID:37948000, PMID:2915439), followed by extensive Phase I hydroxylation and Phase II glucuronidation/sulfation (`3'-OH-stanozolol glucuronide` detectable `10 days` after a `2 mg` oral dose, PMID:23374366, PMID:27714936). However, modern human quantitative **`%F`, `Cmax`, and `fu` are absent** from retrieved literature (animal plasma `0.02–0.40 ng/mL` in boar at `0.33 mg/kg` p.o., PMID:36441233; `7.75 ng/mL` in rat serum at `5 mg/kg` i.p., PMID:23259549).
- **BBB / CSF Penetration**: Lipophilic (`ALogP 4.12`, `PSA 48.91 Å²`, `HBD 2`), weakly associated with drug-induced intracranial hypertension (PMID:31741184); human CSF PK is uncharacterized.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2079587`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 328.50`, `ALogP 4.12`, `PSA 48.91`, `0` Ro5 violations, `QED 0.75`.
- **Known Targets vs. 11β-HSD1**: **AR (`CHEMBL3072`)** agonist (`Ki = 15 nM`, `IC50 = 22 nM`), **ER (`CHEMBL206`)** (`Ki = 32 nM`), and **CYP2C19 (`CHEMBL3622`)** (`IC50 = 48 nM`). Zero `HSD11B1` (`CHEMBL4235`) bioactivity across `713` ChEMBL records; docking `-11.309 kcal/mol` (`STABLE_BINDER 2.55 Å`).
- **Severe Hepatotoxicity & Cardiometabolic Blockers**:
  1. **Cholestatic DILI, Hepatic Necrosis & Adenoma**: Distinctive cholestatic liver injury (`n=18`, mean latency `55 days`, marked hyperbilirubinemia, PMID:40040852), fatal sub-massive hepatic necrosis (PMID:37948000), and β-catenin-activated hepatocellular adenoma after chronic oral therapy (PMID:40909442).
  2. **Profound Dyslipidemia & Cardiotoxicity**: Oral `6 mg/day` reduces **HDL-C by `33%–49%`** (`HDL2 -71% to -90%`, `ApoA-I -40%`), raises LDL `+29%` and hepatic lipase `+123%–277%` (PMID:2915439, PMID:9284885), and carries AAS cardiomyopathy risk (PMID:42881983).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: Only `1` trial (`NCT05024877`, MDS); `0` aging trials.
- **Conclusion**: US market discontinuation, unquantified human `Cmax`/`%F`, and severe 17α-alkylated hepatotoxicity, hepatic tumorigenesis, and dyslipidemia constitute an unequivocal `PK_SAFETY_BLOCK`.