<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04051 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SNAP-94847 -> 15-PGDH (`15pgdh_BROAD_04051`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical CNS receptor antagonist (`CHEMBL242004`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF PK** data exist in EuropePMC or ClinicalTrials.gov. Preclinical rodent studies dosed SNAP-94847 orally (`1–10 mg/kg PO` yielding `30–60%` rat striatal MCHR1 occupancy, `PMID:18793675`; `20 mg/kg/day` chronic dosing, `PMID:19027732`; `28`-day PO in mice, `PMID:17237257`) or via IP/intra-brain microinjection (`PMID:22473329`, `PMID:38135278`), without published quantitative human PK.
- **Physicochemical Liabilities**: `MW 478.58`, **`ALogP = 7.04`** (`1` Ro5 violation), `PSA = 41.57 Å²`, `HBA = 3`, `HBD = 1`, `QED = 0.40`—extreme lipophilicity predicting poor aqueous solubility and extensive nonspecific binding.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL242004`)**: `22` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `15-PGDH` bioactivity** (docking `-11.03 kcal/mol`, `md_verdict: null`) and zero `hERG` records.
- **Verified Off-Target Potencies (`PMID:17668922`)**:
  - **MCHR1** (`CHEMBL1075228`, rat): **`Ki = 2.2 nM`** (`pChEMBL = 8.66`), FLIPR `IC50 = 230 nM` (`pChEMBL = 6.64`).
  - **α1A-adrenergic receptor** (`CHEMBL229`, human): **`Ki = 180.0 nM`** (`pChEMBL = 6.75`).
  - **Dopamine D2** (`CHEMBL217`, human): `Ki = 7,400 nM` (`pChEMBL = 5.13`).
- **Class Context**: No MCHR1 antagonist has gained regulatory approval (`PMID:36177357`), and chronic SNAP-94847 alters REM sleep/feeding, prefrontal avoidance extinction, and D2/D3 locomotor sensitization (`PMID:19027732`, `PMID:30149182`).

## 3. Audit Conclusion
- Preclinical MCHR1 tool lacking human PK and clinical trials, with `ALogP 7.04`, `2.2 nM` MCHR1 / `180 nM` α1A off-target activity, and zero `15-PGDH` potency (`PK_LOW_EXPOSURE`).