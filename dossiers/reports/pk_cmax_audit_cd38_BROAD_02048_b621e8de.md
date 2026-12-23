<!-- task_key=pk_cmax_audit:cd38_BROAD_02048 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK650394 -> CD38 (`cd38_BROAD_02048`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical azaindole kinase probe (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, or human `fu` data** exist in EuropePMC, ChEMBL, or CT.gov. High lipophilicity (`ALogP 6.25`, `1` Ro5 violation; `MW 382.46`, `PSA 65.98 A^2`, `HBD 2`) predicts poor aqueous solubility and extensive plasma protein binding. Preclinical CNS/tumor studies used local, in vitro, or xenograft dosing (`PMID:23650397`, `PMID:29017179`, `PMID:42067867`) without published human-translatable `Cmax`/`%F`/`fu` or brain-to-plasma ratios.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL558642`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `1` Ro5 violation (`ALogP 6.25 > 5`), `QED 0.44`, `0` hERG records.
- **Targets vs. CD38**: Potent **competitive `SGK1`/`SGK2` inhibitor** (`SGK1` FP `IC50 = 13.0 nM`, SPA `IC50 = 62 nM`; `SGK2 IC50 = 103 nM`; M-1 epithelial sodium channel `SCC IC50 = 580–600 nM`; `>30-fold` over `Akt`, `>60-fold` over `PDK1`; `PMID:18794135`). Zero experimental `CD38` bioactivity (`406` potent ChEMBL records); docking `-10.863 kcal/mol` (`STABLE_BINDER`, `2.19 A` RMSD).
- **Safety / Cytotoxicity**: While `M-1` (`LC50 = 41 uM`) and `HeLa` (`LC50 > 100 uM`) XTT toxicity was low (`PMID:18794135`), ChEMBL Sanger viability screens show sub-micromolar/low-uM growth inhibition (`Daoy IC50 = 515.3 nM`, `BB30-HNC = 2.33 uM`, `CAL-12T = 2.71 uM`, `5637 = 3.21 uM`), Incucyte `U2OS`/`HEK293T` growth slowdown (`0.01–0.23`), G2/M arrest and autophagy-dependent apoptosis (`PMID:29017179`), and `1 uM` blockade of megakaryocyte `Orai1`/platelet `SOCE` (`PMID:22031864`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Absence of human PK (`Cmax`/`%F`/`fu`), `ALogP 6.25` Ro5 violation, `13 nM` `SGK1` saturation, and `515 nM` `Daoy` growth inhibition support `PK_LOW_EXPOSURE`.