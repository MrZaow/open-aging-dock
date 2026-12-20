<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02452 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lanabecestat -> NLRP3 (`nlrp3_BROAD_02452`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Pharmacokinetics, and BBB Penetration
- **Clinical Regimen & Trial Termination**: Oral BACE1 inhibitor (`AZD3293` / `LY3314814`, `CHEMBL3989948`, `OpenFDA 404`) tested at **`20 mg` or `50 mg` orally once daily** in Phase 2/3 **AMARANTH** (`NCT02245737`, `n=2,218`, `104 wk`) and Phase 3 **DAYBREAK-ALZ** (`NCT02783573`, `n=1,722`, `78 wk`; extension `NCT02972658`). Both pivotal trials were **terminated early for futility** (PMID:31764959).
- **PK (%F, Cmax, fu) & Clearance**: In Phase 1 SAD/MAD (`1–750 mg` single; `15–150 mg` QD or `70 mg` QW, PMID:27767991), `Tmax = 1–3 h`, **`t1/2 = 16–21 h`** (`15–150 mg` QD), with no notable food effect; exact `%F`, `Cmax` (`ng/mL`), and `fu` were not reported in retrieved abstracts (`50 mg` QD plasma exposure is `<10%` of in vitro P-gp `IC50`, PMID:31853995; minimal BCRP DDI, PMID:31378968).
- **Human BBB / CSF Exposure**: `MW 412.54`, `ALogP 4.24`, `PSA 72.86 Å²`; robust CNS penetration proven by dose-dependent human **CSF Aβ40/42 reductions of `≥51%` (`15 mg` QD) and `≥76%` (`≥50 mg` QD)** (PMID:27767991, PMID:29181490) and brain amyloid plaque clearance on florbetapir PET (PMID:33614894).

## 2. ChEMBL Properties, Potency, and Neurotoxicity Signals
- **ChEMBL (`CHEMBL3989948`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=null`, `0` Ro5 violations, `QED 0.75`.
- **Targets vs. NLRP3**: Sub-nanomolar **BACE1 (`CHEMBL4822`)** inhibitor (`IC50 = 0.6–1.2 nM`, `pChEMBL = 8.92–9.22`; `BACE2 Ki = 372 nM`). **Zero** experimental `NLRP3` (`CHEMBL1741208`) bioactivity across `17` ChEMBL records; docking `-9.912 kcal/mol` (`md_verdict: null`).
- **Clinical Safety & Mechanism Blockers**: In AMARANTH/DAYBREAK-ALZ (`n=3,940` randomized), lanabecestat caused **accelerated whole-brain volume loss (brain atrophy on volumetric MRI)** vs placebo (PMID:33614894) and **higher rates of psychiatric adverse events, weight loss, and hair color changes** (PMID:31764959), consistent with BACE1-inhibition-induced **synaptic vesicle and hippocampal LTP impairment** (PMID:34158621).

## 3. ClinicalTrials.gov & Audit Conclusion
- `16` trials (`5` elderly/AD queries, e.g. `NCT01795339`, `NCT02245737`, `NCT02972658`). Brain atrophy, psychiatric/weight-loss toxicity, synaptic impairment, Phase 3 futility termination, and zero `NLRP3` activity establish `PK_SAFETY_BLOCK`.