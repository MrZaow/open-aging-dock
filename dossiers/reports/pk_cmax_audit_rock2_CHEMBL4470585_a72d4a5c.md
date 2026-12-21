<!-- task_key=pk_cmax_audit:rock2_CHEMBL4470585 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK2798745 -> ROCK2 (`rock2_CHEMBL4470585`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral PK, and Human Plasma Exposure
- **Clinical Regimen**: Investigational oral TRPV4 channel blocker (`CHEMBL4470585`, `max_phase=2.0`, OpenFDA label not found) dosed at **`2.4 mg` PO QD** (or `4.8 mg` Day-1 load -> `2.4 mg QD`, `NCT02497937`, `NCT02925546`, `NCT03372603`) and linear up to `12.5 mg` QD (`NCT02119260`, `PMID:30637626`).
- **Total Plasma Cmax & Clearance**:
  - In Phase 1/2 (`NCT03372603`, `PMC8326712` Table 5): Day 1 (`4.8 mg`) geometric mean **`Cmax = 17.862 ng/mL` (`38.8 nM` at MW `460.54`)**, `Tmax = 2.5 h`; Day 7 (`2.4 mg QD`) **`Cmax = 10.959 ng/mL` (`23.8 nM`)**, **`C24 = 2.418 ng/mL` (`5.25 nM`)**.
  - Elimination **`t1/2 ≈ 13 h`** with `<2-fold` QD accumulation and minor high-fat food effect (`+14% AUC`, `+9% Cmax`, `PMID:30637626`). A major hydroxylated metabolite accounts for `~50%` of plasma drug-related material (`PMID:34531959`). Human absolute `%F` and `PPB`/`fu` are unpublished.
- **BBB & Target Engagement**: High polarity (**`PSA = 117.16 Å²`**, `ALogP 3.90`, `0` Ro5 violations) moderates passive CNS entry, though peripheral dosing reduced rat CSF hypersecretion (`PMID:41877239`). Clinical ex vivo PK/PD confirmed TRPV4 `IC50 = 2.9 nM` (`≥78%` endothelial inhibition at `2.4 mg QD`, `PMID:33376150`).

## 2. ChEMBL Properties and Safety Profile
- **Targets vs. ROCK2**: Selective **TRPV4 (`CHEMBL2775`)** antagonist (rat `IC50 = 1.6 nM`, `pChEMBL = 8.80`; human PK/PD `2.9 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.456 kcal/mol`.
- **Clinical Tolerability**: Generally well tolerated across HV/HF (`NCT02497937`: `1/11` SAE orthostatic hypotension vs `0/11` placebo, `0` deaths), chronic cough (`NCT03372603`: `0` SAEs, `44%` vs `18%` headache), LPS challenge (`NCT03511105`), and DME (`NCT04292912`: `0` SAEs, `0` deaths).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` trials (`0` aging-filtered); `3` terminated solely for lack of efficacy/futility (`NCT04292912`, `NCT03511105`, `NCT03372603`).
- **Conclusion**: Although well tolerated, low clinical `Cmax` (`23.8–38.8 nM` total; single-digit-nM unbound) and `PSA 117.2 Å²` cannot meaningfully engage unvalidated ROCK2 while saturating TRPV4 (`1.6–2.9 nM`), yielding `PK_LOW_EXPOSURE`.