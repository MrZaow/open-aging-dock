<!-- task_key=pk_cmax_audit:rock2_CHEMBL3621969 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Fipaxalparant (`HZN-825` / `SAR100842`) -> ROCK2 (`rock2_CHEMBL3621969`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral PK, and Quantitative Exposure Gaps
- **Clinical Development & Regimen**: Investigational oral negative allosteric modulator of **LPAR1** (`CHEMBL3621969`, `max_phase=2.0`; OpenFDA returned not found). Evaluated in Phase I at `150, 300, 450 mg` single doses and `300 / 450 mg` BID (`PMID:38757472`, `n=36`; `300 mg` DDI study `PMID:41253600`), and in Phase IIb at **`300 mg` PO QD and BID with food** (`NCT05032066` IPF, `NCT04781543` dcSSc).
- **Absorption, Food Effect, and Transporter DDIs**:
  - Exposure increased **less than dose-proportionally** from `150` to `450 mg` fasted; a high-fat meal increased `Cmax` by **`~1.9-fold`** and `AUC` by **`~2.1-fold`** (`PMID:38757472`).
  - Not a clinically relevant P-gp substrate in vivo (`itraconazole 400 mg` had no effect) and no mutual DDIs with pirfenidone/nintedanib, but **OATP inhibition (`rifampin 600 mg`) increased `Cmax` `1.48-fold` and `AUC0-inf` `1.86-fold`** (`PMID:41253600`).
- **Missing PK Metrics**: **Exact numerical human plasma `Cmax`, oral `%F`, `fu`/protein binding, `t1/2`, and CSF/BBB PK** were not printed in the retrieved abstracts or ClinicalTrials.gov results (`MW 445.52`, `ALogP 3.98`, `PSA 84.86 Å²`, `HBD 2`).

## 2. ChEMBL Properties, Clinical Futility, and Safety Notes
- **ChEMBL (`CHEMBL3621969`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 445.52`, `ALogP 3.98`, `PSA 84.86`, `0` Ro5 violations, `QED 0.55`. Potency recorded only for rat `LPA1/LPA3` (`IC50 < 100 nM`) and inactive vs SARS-CoV-2 (`IC50 > 20 µM`). **Zero `ROCK2` bioactivity** (docking `-10.002 kcal/mol`).
- **Phase 2b Futility & Safety (`NCT05032066`, `NCT04781543`, `NCT05626751`)**: Both Phase IIb trials **terminated for futility** (`NCT05032066` IPF `n=153`: FVC % predicted `-4.13` QD / `-3.38` BID vs `-2.99` placebo; `NCT04781543` dcSSc `n=301`: mRSS `-9.3` QD / `-10.7` BID vs `-8.8` placebo; `NCT05626751` OLE `n=174`, explicitly *"not stopped due to safety reasons"*). Well tolerated in healthy Phase I volunteers (`PMID:38757472`, `PMID:41253600`), though IPF Phase IIb saw numerical SAE/mortality imbalance (`20.4%` QD / `26.9%` BID vs `17.3%` placebo SAEs; `7` active deaths vs `2` placebo, including MI/cardiac arrest/AF).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `4` trials under `HZN-825`/`SAR100842` (`NCT05032066`, `NCT04781543`, `NCT05626751`, `NCT01651143`).
- **Conclusion**: Unquantified human `Cmax`/`%F`/`fu`/BBB, Phase 2b futility terminations, less-than-proportional absorption, and zero `ROCK2` potency establish `PK_LOW_EXPOSURE`.