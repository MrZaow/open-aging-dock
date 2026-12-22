<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01890 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Funapide (`TV-45070` / `XEN402`, `BROAD_01890`) -> NLRP3 (`nlrp3_BROAD_01890`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Phase Correction, Dosing, and Human Plasma PK
- **Clinical Status**: Input metadata lists `Preclinical`, but ChEMBL (`CHEMBL3707218`, `max_phase=2.0`) and ClinicalTrials.gov (`6` completed Phase 1/2 trials, **OpenFDA = `0`**) establish **Phase 2 topical ointment (`TV-45070` / `XPF-002`, 4–8% BID)**: `NCT02365636` (`n=300` PHN), `NCT02068599` (`n=389` knee OA), `NCT01195636` (`n=70` PHN), `NCT01486446` (`n=8` erythromelalgia), `NCT02215941` (`n=45` PK), plus perineural `FX301` (`NCT04826328`, `n=85`).
- **Human Systemic Plasma `Cmax` (`PMID:28266963` / `PMC5348105`)**: Topical `8%` `TV-45070` (`60–240 mg BID` x 21 days) was formulated to depot in skin (**mean skin concentration `~12,000 ng/g`**) while minimizing systemic exposure: plasma concentrations ranged `<0.1` (LLOQ) to `13.7 ng/mL`, with **mean systemic `Cmax = 2.1–2.2 ng/mL` (`4.9–5.1 nM` total at MW `429.35`)**—insufficient for systemic/CNS target engagement. Quantitative oral `%F`, `fu`, `t1/2`, and CSF PK are unreported (`ALogP 4.25`, `PSA 61.14 Å²`, `QED 0.61`).

## 2. ChEMBL Potencies, Cardiac Nav1.5 Risk, and NLRP3 Gap
- **ChEMBL (`CHEMBL3707218`)**: **Zero `NLRP3` bioactivity** (docking `-9.651 kcal/mol`, `STABLE_BINDER`, `RMSD 1.875 Å`). Ultra-potently blocks **`Nav1.7` (`SCN9A`, `CHEMBL4296`, `IC50 = 3.0 nM`, `Kd = 161 nM`)**, **`Nav1.1`/`SCN7A` (`CHEMBL3585`, `IC50 = 54.0 nM`)**, **cardiac `Nav1.5` (`SCN5A`, `CHEMBL1980`, `IC50 = 84.0 nM`)**, `Nav1.8` (`170 nM`), and `Nav1.2` (`600 nM`).
- **Safety & Efficacy**: Topical `TV-45070` missed primary endpoints in PHN/OA (`NCT01195636`, `NCT02068599`) and lacked drug-related CNS/cardiac TEAEs solely due to its `~5 nM` plasma `Cmax`; pushing systemic exposure risks `84 nM` cardiac `Nav1.5` conduction toxicity.

## 3. Audit Conclusion
- Skin-restricted topical PK (`Cmax 2.1–2.2 ng/mL` / `4.9–5.1 nM` total), lack of systemic oral exposure, cardiac `Nav1.5` (`84 nM`) ceiling, and zero `NLRP3` potency establish `PK_LOW_EXPOSURE`.