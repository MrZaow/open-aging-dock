<!-- task_key=pk_cmax_audit:rock2_CHEMBL2107772 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Rimacalib (`SMP-114`) -> ROCK2 (`rock2_CHEMBL2107772`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Development & Regimen**: Discontinued oral **ATP-competitive CaMKII inhibitor** (`SMP-114`, `CHEMBL2107772`, `max_phase=2.0`; OpenFDA returned not found). Evaluated at **`120 mg/day` and `240 mg/day` orally** (+ methotrexate) in a `24`-week Phase II rheumatoid arthritis trial (`NCT00296257`, `n=312`), which is **`TERMINATED`** with no posted results (`whyStopped: None`).
- **Human PK Gaps**: Although `PMID:28612156` confirms oral bioavailability in humans/animals, **zero quantitative human plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** metrics are reported across `28` EuropePMC hits (`MW 394.45`, `ALogP 4.31`, `PSA 74.38 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.51`).

## 2. ChEMBL Properties, Pharmacology, and Safety Context
- **ChEMBL (`CHEMBL2107772`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations. **Zero ChEMBL bioactivity, mechanism, or ROCK2 records** exist (docking `-10.087 kcal/mol`, `md_verdict: null`).
- **Primary CaMKII Activity & Safety**: Ex vivo in human atrial and failing left ventricular cardiomyocytes (`PMID:28612156`), `SMP-114` suppressed sarcoplasmic reticulum `Ca²⁺` sparks (`0.72` vs `3.02` sparks/100 µm/s atrial; `0.78` vs `1.69` ventricular) without impairing excitation-contraction coupling or SR `Ca²⁺` reuptake. However, no CaMKII inhibitor has reached approval due to isoform conservation (`PMID:40912406`) and potential interference with physiological `CaMKIIα/β` learning/memory signaling (`PMID:35973713`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` trial (`NCT00296257`, Phase 2 RA, `TERMINATED`).
- **Conclusion**: Terminated Phase 2 development with zero published human `Cmax`, `%F`, `fu`, or BBB PK and zero experimental `ROCK2` potency yields `PK_LOW_EXPOSURE`.