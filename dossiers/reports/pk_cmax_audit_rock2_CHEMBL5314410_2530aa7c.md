<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314410 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Theliatinib (HMPL-309 / Xiliertinib) -> ROCK2 (`rock2_CHEMBL5314410`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral `120–300 mg QD` (`NCT02601248`, `N=24`, completed) and `120–500 mg QD` (`NCT02601274`, `N=33`, **TERMINATED** due to *"change of clinical development plan"*) on 28-day oncology cycles (`OpenFDA` not found).
- **Human PK Gaps**: Zero human pharmacokinetic parameters (`%F`, total/unbound `Cmax`, `AUC`, `t1/2`, `fu`, or CSF/BBB exposure) have been published in EuropePMC (`6` hits, led by esophageal PDX study `PMID:28881608`) or ClinicalTrials.gov (`hasResults=False` for both Phase 1 trials).
- **BBB Penetration**: Moderate physicochemical properties (`MW 442.52`, `ALogP 3.53`, `PSA 82.62 Å²`, `HBA 6`, `HBD 2`, `0` Ro5 violations, `QED 0.60`), but human brain penetration is uncharacterized.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314410`)**: Phase `2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, **`1` structural alert (`triple bond [Dundee]`)**.
- **Primary Target vs. ROCK2**: Annotated **Epidermal growth factor receptor (`erbB1` / EGFR, `CHEMBL203`) inhibitor** (`PMID:28881608`), with **`0` ChEMBL bioactivity measurements** (`0` `ROCK2`, `0` `hERG`).
- **Safety Profile**: Oncology wild-type/amplified EGFR tyrosine kinase inhibition carries class epithelial toxicities (acneiform rash, diarrhea, mucositis, transaminitis, interstitial lung disease), and clinical development was terminated (`NCT02601274`) without published human safety or PK datasets.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` Phase 1 solid-tumor trials (`NCT02601248` completed, `NCT02601274` terminated), `0` aging trials.
- **Conclusion**: Terminated oncology EGFR TKI lacking any published human `Cmax`/`%F`/`fu` or `ROCK2` validation, combined with `triple bond` alert and EGFR class toxicity, warrants `PK_SAFETY_BLOCK`.