<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104852 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Metrenperone -> ROCK2 (`rock2_CHEMBL2104852`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `METRENPERONE` (`R 50970`, `Sinomedol`, `CHEMBL2104852`, PubChem CID `72005`) is an unapproved legacy Janssen `5-HT2` receptor blocker annotated as `max_phase=2.0` (`oral=false`, `parenteral=false`, `first_approval=None`) in ChEMBL with `0` `drug_indication` links.
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov searches (`METRENPERONE`, `R 50970`, `R50970`) returned **`0` studies**.
- **Preclinical-Only Literature & Missing Human PK**: All retrieved EuropePMC studies are **veterinary/preclinical**: `0.025–0.1 mg/kg` IM in calves (`PMID:10030126`, `PMID:8378609`, `PMID:8342355`, `PMID:8807017`, `PMID:8814531`), IV endotoxic shock in piglets (`PMID:2932262`), and oral/topical tendon remodeling in rabbits (`PMID:20130893`, `PMID:19842899`). **Human dose, `%F`, total & unbound `Cmax`, `fu`, `t1/2`, and human CSF PK are completely absent** (`MW 407.49`, `ALogP 3.59`, `PSA 54.68 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104852`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.61`.
- **Targets vs. ROCK2**: ChEMBL contains **`0` experimental bioactivity records, `0` mechanisms, `0` drug warnings, and `0` ROCK2 potency values** (docking `-10.043 kcal/mol`, `md_verdict: null`).

## 3. Audit Conclusion
- Absence of any human clinical trials, human PK/exposure data (`%F`, `Cmax`, `fu`), or experimental ROCK2 potency mandates `PK_LOW_EXPOSURE`.