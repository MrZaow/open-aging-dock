<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03367 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PF-3845 -> 15-PGDH (`15pgdh_BROAD_03367`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical piperidine-urea FAAH probe (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, plasma `Cmax`, `t1/2`, or human `fu` data** exist. In preclinical rodents (`PMID:19389627`), `PF-3845` exhibits **`>80%` oral bioavailability** (`MED = 3 mg/kg p.o.` in rat CFA inflammatory pain; active `10–30 mg/kg p.o.`), and after `10 mg/kg i.p.` in mice, crosses the BBB to maintain `>75%` brain FAAH inactivation and `>10-fold` elevated brain anandamide/PEA/OEA for up to `24 h` (`PMID:19389627`, `PMID:21506952`). High lipophilicity (`ALogP 5.77`, `1` Ro5 violation; `MW 456.47`, `PSA 67.35 A^2`) implies high plasma protein binding and low unbound `fu`.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1651524`)**: `max_phase=null`, `oral=false` (metadata gap), `black_box_warning=0`, `withdrawn_flag=false`, `1` Ro5 violation (`ALogP 5.77`), `QED 0.53`, `0` hERG records.
- **Targets vs. 15-PGDH**: Potent **irreversible covalent `FAAH1` inhibitor** (carbamylates catalytic serine nucleophile; human `FAAH1 IC50 = 2.0–2.6 nM`, rat `IC50 = 11.5 nM`, `kinact/Ki = 5,230 M^-1 s^-1` for alkyne analog; `PMID:19389627`). Zero experimental `15-PGDH` bioactivity (`3` potent ChEMBL records); docking `-10.64 kcal/mol` (`MD=None`).
- **Safety / Toxicity**: ChEMBL records **HepG2 cytotoxicity (`IC50 = 12,700 nM` [`12.7 uM`], CellTiter-Glo)**; ABPP showed minimal liver carboxylesterase off-targets at `10 mg/kg` (`PMID:19389627`), though irreversible endocannabinoid modulation (`2 nM` `FAAH` saturation) and `ALogP 5.77` limit unbound escalation.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Absence of human PK (`Cmax`/`fu`), `ALogP 5.77` lipophilicity, `2 nM` covalent `FAAH` saturation, and `12.7 uM` HepG2 cytotoxicity with unvalidated `15-PGDH` potency confirm `PK_LOW_EXPOSURE`.