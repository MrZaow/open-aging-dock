<!-- task_key=pk_cmax_audit:rock2_CHEMBL513856 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Oxendolone -> ROCK2 (`rock2_CHEMBL513856`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `OXENDOLONE` (`TSAA-291`, `16β-ethyl-19-nortestosterone`, `CHEMBL513856`, PubChem CID `443947`) is an unapproved steroidal antiandrogen / partial androgen receptor (AR) modulator (`SARM` activity reported in `PMID:26335395`; `max_phase=2.0`, `oral=false`, `first_approval=None` in ChEMBL).
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov searches (`OXENDOLONE`, `TSAA-291`) returned **`0` studies**.
- **Human PK Gaps**: Retrieved EuropePMC literature (`PMID:26335395`, `PMID:41079187`, `PMID:30503797`, `PMID:33672087`) covers preclinical mouse cofactor/levator-ani assays and general SARM reviews (note: unrelated MLK3/HGK inhibitor *Prostetin/12k* in `PMID:42422504`/`PMID:37247505` shares the trade synonym *Prostetin*). **Human dose, `%F`, total & unbound `Cmax`, `fu`, `t1/2`, and CSF PK were completely absent** (`MW 302.46`, `ALogP 4.13`, `PSA 37.30 Å²`).

## 2. ChEMBL Properties, Potency, and Endocrine Considerations
- **ChEMBL (`CHEMBL513856`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.79`, `0` drug warnings, and `0` potent (`pChEMBL >= 5`) bioactivities across `10` total records (**zero ROCK2 potency**; docking `-9.882 kcal/mol`).
- **Endocrine Class Caveats**: As a `19-nortestosterone` steroidal AR modulator lacking estrogenic conversion, chronic systemic SARM exposure carries uncharacterized endocrine/bone/lipid risks (`PMID:41079187`, `PMID:33672087`).

## 3. Audit Conclusion
- With zero OpenFDA records, zero CT.gov trials, zero published human `Cmax`/`%F`/`fu` PK metrics, and zero ROCK2 potency data, exposure cannot be verified (`PK_LOW_EXPOSURE`).