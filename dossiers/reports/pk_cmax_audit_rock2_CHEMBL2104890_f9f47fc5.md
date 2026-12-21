<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104890 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Taprostene -> ROCK2 (`rock2_CHEMBL2104890`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Unapproved Phase 2 stable **prostacyclin (PGI2)** analogue (`CG-4203`, `CHEMBL2104890`, `max_phase=2.0`, `oral=false`; `OpenFDA` `404`, `0` FAERS, **`0` CT.gov trials**).
- **Route, Clinical Dosing & PK Gaps**: Developed strictly for **intravenous (IV) infusion**, never oral chronic dosing (`%F` unknown/unapplicable):
  - **PARTNER Phase 2 CLI RCT (`N=111`, `74` taprostene vs `37` placebo, `PMID:21427652`)**: IV infusion twice daily over two `2-hour` periods for `4 weeks`; failed to show statistically significant benefit on rest-pain relief, ulcer healing, or 6-month amputation-free survival (`43%` vs `38%`).
  - **Hemodialysis (`N=5`, `PMID:3061692`, `PMID:3045018`)**: Continuous IV infusion of **`25–35 ng/kg/min` for `2–5 hours`** (`~105–735 µg` total over `5 h` for `70 kg`) yielded `~50%` inhibition of ADP-induced platelet aggregation during infusion, decaying rapidly to `~20%` by `30 min` post-infusion (`PMID:3061692`).
  - Quantitative human `Cmax` (`ng/mL`), `t1/2`, and `fu` were **not reported** in retrieved EuropePMC abstracts; microgram-rate IV dosing (`ng/kg/min`) yields low-nanomolar systemic exposure.
- **BBB Penetration**: Anionic carboxylic-acid prostanoid (`MW 398.50`, `ALogP 4.01`, `PSA 86.99 Å²`, `HBD 3`, `0` Ro5 violations); poor passive CNS penetration and zero CSF/brain PK data.

## 2. ChEMBL Properties, Potency, and Safety Flags
- **ChEMBL (`CHEMBL2104890`)**: `black_box_warning=0`, `withdrawn_flag=false`, **`0` experimental bioactivities** (`0` ROCK2 hits; docking `-10.432 kcal/mol`).
- **Pharmacology & Safety**: Partial agonist at **prostanoid IP receptors** (`PMID:15167273`). In humans, `25 ng/kg/min` IV extended in vitro bleeding time **`>800 µL`** (`PMID:3045018`) and caused transient falls in platelets and leukocytes (`PMID:3061692`). Cochrane meta-analysis of prostanoids in CLI (`PMID:29318581`) confirms significantly increased adverse events (`RR 2.11`: headache, nausea, vomiting, diarrhea, flushing, hypotension).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials; negative Phase 2 PARTNER RCT (`PMID:21427652`).
- **Conclusion**: IV-only microgram-scale (`25–35 ng/kg/min`) administration with rapid `30-min` post-infusion PD loss, absent oral `%F`/human `Cmax`/`fu`, bleeding/prostanoid AE liabilities, and zero `ROCK2` potency dictate `PK_LOW_EXPOSURE`.