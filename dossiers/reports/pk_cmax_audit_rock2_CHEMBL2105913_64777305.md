<!-- task_key=pk_cmax_audit:rock2_CHEMBL2105913 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Barmastine -> ROCK2 (`rock2_CHEMBL2105913`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `BARMASTINE` (`R 57959` / `ramastine` / `bermastine`, `CHEMBL2105913`, PubChem CID `71300`) is an unapproved legacy investigational agent annotated as `max_phase=2.0` (`oral=false`, `parenteral=false`, `first_approval=None`) in ChEMBL, with **0 ChEMBL `drug_indication` entries**.
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov searches for `BARMASTINE` / `R 57959` / `ramastine` returned **`0` studies**.
- **Human PK Parameters (%F, Cmax, fu, BBB)**: EuropePMC searches across all synonyms (`barmastine`, `ramastine`, `R 57959`, `R57959`, `99156-66-8`) returned **zero clinical, pharmacokinetic, or animal/human dosing publications**—only recent *in silico* computational docking/GNN repurposing papers (`PMID:42207497`, `PMID:41210757`). Consequently, **human clinical dose, `%F`, total & unbound `Cmax`, `fu`, `t1/2`, and CSF/BBB PK are completely uncharacterized** (`MW 483.58`, `ALogP 3.51`, `PSA 93.49 Å²`, `HBD 1`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2105913`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.38`.
- **Targets vs. ROCK2**: ChEMBL contains only `2` bioactivity records (SARS-CoV-2 `IC50 > 20,000 nM`, `CHEMBL4303835`), with **zero mechanisms, zero drug warnings, zero hERG data, and zero experimental `ROCK2` potency** (docking `-9.985 kcal/mol`, `md_verdict: null`).

## 3. Audit Conclusion
- With zero clinical trials, zero published human dosing or `Cmax`/`%F`/`fu` PK data, and zero verified ROCK2 activity, systemic exposure in humans is completely unestablished (`PK_LOW_EXPOSURE`).