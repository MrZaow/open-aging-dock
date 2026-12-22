<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03282 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PD-118057 -> 15-PGDH (`15pgdh_BROAD_03282`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK and Exposure Gaps
- **Clinical Status**: Strictly preclinical anthranilic acid tool (`CHEMBL521083`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human PK (`%F`, `Cmax`, `fu`, `t1/2`, CSF/BBB)** data exist. Only chronic oral dosing in `Tg2576` mice (`200 mg/kg/day PO`, `44%` plaque load reduction, `PMID:19121939`) is recorded in ChEMBL without plasma `Cmax` or `%F`. Lipophilicity is high (**`ALogP 6.22`**, `1` Ro5 violation; `MW 386.28`, `PSA 49.33 A^2`, `HBD 2`, `QED 0.53`).

## 2. ChEMBL Potency, Cardiac Arrhythmia (hERG1 Agonism), and Toxicity
- **ChEMBL Bioactivity (`2` potent records)**: Inhibited `A-beta(1-40)` ThT aggregation (`IC50 = 2,000 nM`, `pChEMBL = 5.70`, `PMID:19121939`; inactive `>100,000 nM` in radioassay), with weak qHTS hits (`11.2–39.8 uM`). Zero experimental `15-PGDH` bioactivity; docking `-10.514 kcal/mol` (unverified MD).
- **Disqualifying hERG1 (`Kv11.1`) Pro-Arrhythmic Activity**: `PD-118057` is a canonical **Type-2 `hERG1` (`I_Kr`) potassium channel activator** binding the pore-helix/S6 hydrophobic pocket (`F619`/`L646`), attenuating fast inactivation and boosting peak outward/tail `I_Kr` current by **`+44.8%` at `3 uM` and `+111.1%` to `+136%` at `10 uM`** (`PMID:15976038`, `PMID:19892732`, `PMID:24638994`). In arterially perfused rabbit ventricular wedges (`PMID:15976038`) and ex vivo zebrafish hearts (`PMID:31664867`), `PD-118057` **concentration-dependently abbreviates cardiac action potential duration (APD) and QT interval**. Crucially, in coronary-perfused canine right atrial preparations (`20 uM`, `PMID:20042373`), `PD-118057` doubled spatial dispersion of repolarization (`27 -> 51 ms`, `p=0.002`), modeled Short QT Syndrome 1 (`SQT1`), and **precipitated inducible atrial fibrillation in `93%` (`26/28`) of preparations**.
- **Mitochondrial ROS Liability**: Pharmacological `Kv11.1` activation with `PD-118057` also triggers **mitochondrial ROS production, mitochondrial fragmentation, and ER stress** requiring `NRF2` compensation to prevent lethality in cancer cells (`PMID:34147842`).

## 3. Audit Rationale
- **Conclusion**: Absent human PK, `ALogP 6.22`, and potent **`hERG1` channel agonism** causing Short-QT APD abbreviation (`PMID:15976038`), `93%` atrial fibrillation induction (`PMID:20042373`), and mitochondrial ROS toxicity (`PMID:34147842`) enforce `PK_SAFETY_BLOCK`.