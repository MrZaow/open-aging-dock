<!-- task_key=pk_cmax_audit:rock2_BROAD_01628 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Enzalutamide -> ROCK2 (`rock2_BROAD_01628`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability, and Human Plasma Exposure
- **Clinical Dosing Regimen**: `160 mg` orally once daily with or without food (PMID:22894553, PMID:24881730, OpenFDA).
- **PK & Accumulation**: Rapid absorption (`Tmax = 1–2 h`); `%F` not determined via IV comparator in humans; accumulates `8.3-fold` to steady state by Day 28 with `t1/2 = 5.8 days` (parent) and `7.8–8.6 days` (active metabolite `N-desmethyl enzalutamide`, M2) (OpenFDA).
- **Total & Unbound Plasma Cmax**: Steady-state mean (`%CV`) **`Cmax = 16.6 µg/mL` (`35.74 µM` at MW `464.44`)** for parent and `12.7 µg/mL` (`28.2 µM`) for M2 (`Cmin = 11.4` and `13.0 µg/mL`, OpenFDA). Plasma protein binding is **`97%–98%`** (`fu = 0.02–0.03`; `95%` for M2), yielding **steady-state unbound parent `Cmax = 715–1,072 nM`** (`0.72–1.07 µM`). Literature also reports `Cmax = 7.7 µM` with `Cmax,unbound = 185–212 nM` (PMID:42057435).
- **BBB Penetration**: Crosses the BBB (`ALogP 3.99`, `PSA 76.44 Å²`) and achieves CNS concentrations sufficient to inhibit off-target **`GABA_A` receptors (`IC50 = 2.6 µM`)** (PMID:42057435).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1082407`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2012`, `MW 464.44`, `ALogP 3.99`, `PSA 76.44`, `0` Ro5 violations, `QED 0.55`.
- **Targets vs. ROCK2**: Potent **Androgen receptor** (`CHEMBL1871`) antagonist (`IC50 = 14 nM`, `Ki = 17 nM`, `pChEMBL 7.77–7.85`). Zero `ROCK2` experimental bioactivity in ChEMBL (`832` records); docking `-10.448 kcal/mol`.
- **Safety & DDI Blockers**:
  1. **CNS Neurotoxicity**: Seizures and posterior reversible encephalopathy syndrome (PRES, PMID:41245095) via `GABA_A` blockade (`PMID:42057435`); doubles fall risk in older men (all-grade falls `RR 2.00`, grade ≥3 falls `RR 2.15` across `12,239` RCT patients, PMID:42177476) and causes cognitive adverse effects in frail patients (`NCT03927391`).
  2. **Endocrine Disruption**: Complete systemic AR antagonism at `~1 µM` unbound drug causes hypogonadism, bone/muscle loss, fatigue, and cardiovascular toxicity (PMID:39524459).
  3. **Severe CYP Induction**: Strong **CYP3A4** and moderate **CYP2C9/CYP2C19** inducer—reduces midazolam AUC `86%`, S-warfarin `56%`, omeprazole `72%` (OpenFDA), oxycodone AUC `44.7%` (PMID:37162620), and predicted DOAC exposure `31–45%` (PMID:37344637).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `463` total trials (`33` in aging/frail prostate cancer searches, e.g., `NCT03927391`, `NCT02677896`); zero ROCK2 or non-oncology aging endpoints.
- **Conclusion**: Despite high unbound exposure (`0.72–1.07 µM`), CNS `GABA_A`-mediated seizures/falls, profound AR endocrine ablation, and severe CYP3A4/2C9/2C19 DDI risks enforce `PK_SAFETY_BLOCK`.