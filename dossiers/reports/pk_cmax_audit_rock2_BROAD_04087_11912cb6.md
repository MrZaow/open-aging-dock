<!-- task_key=pk_cmax_audit:rock2_BROAD_04087 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Spiperone -> ROCK2 (`rock2_BROAD_04087`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Regulatory Status, and Human PK/BBB Profile
- **Regulatory & Dosing Status**: Typical butyrophenone antipsychotic never approved by the US FDA (`OpenFDA 404`; ChEMBL `CHEMBL267930` `max_phase=2.0`, `oral=false`, `first_approval=null`), used historically in Japan (`Spiropitan`) and today predominantly as a CNS PET radioligand (`[18F]spiperone`, `[11C]N-methyl-spiperone`; PMID:8987805, PMID:21479533).
- **%F, Cmax, and Protein Binding**: Quantitative human oral `%F`, steady-state `Cmax`, and plasma protein binding `%` are absent from retrieved EuropePMC/PubMed clinical PK abstracts (`MW 395.48`).
- **BBB Penetration**: High passive CNS penetration (`ALogP 3.22`, `PSA 52.65 Å²`, `HBD 1`) directly confirmed by human brain `[18F]spiperone` PET striatal D2 receptor imaging (PMID:8987805).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL267930`)**: `MW 395.48`, `ALogP 3.22`, `PSA 52.65`, `0` Ro5 violations, `QED 0.76`, `black_box_warning=0`, `withdrawn_flag=false`.
- **Targets vs. ROCK2**: Picomolar **Dopamine D2 receptor (`DRD2`)** antagonist (human `Ki = 0.06–0.089 nM`, rat `Ki = 0.015–0.058 nM`, `pChEMBL = 10.05–10.82`) and potent **`5-HT2A`** antagonist (PMID:9178960, PMID:33353947). Zero experimental `ROCK2` bioactivity in ChEMBL (`125` records); docking `-10.032 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Fast `D2R` association drives **`250-fold` proximal membrane rebinding accumulation** and severe **extrapyramidal symptoms (EPS), parkinsonism, dystonia, and tardive dyskinesia** (PMID:43113751, PMID:42404720), alongside hyperprolactinemia and **antipsychotic class Black Box mortality/BBB-hypersensitivity risk in older adults with dementia** (PMID:43065708).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` genuine interventional trials (`ct_all` returned `2` false-positive non-drug sleep studies `NCT00487292`, `NCT03322358`; `ct_aging=0`).
- **Conclusion**: Picomolar `D2R` blockade (`0.06 nM`) with `250×` rebinding EPS/parkinsonism, geriatric antipsychotic mortality risk, non-FDA-approved status, and zero `ROCK2` evidence mandate `PK_SAFETY_BLOCK`.