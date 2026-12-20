<!-- task_key=pk_cmax_audit:rock2_CHEMBL1908364 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dexetimide -> ROCK2 (`rock2_CHEMBL1908364`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK
- **Clinical Regimen & Status**: Legacy Janssen muscarinic antagonist (`R-16470`, `Tremblex`, `Serenone`, `CHEMBL1908364`, `max_phase=2.0`, `oral=false`, OpenFDA not found). Used in historical European trials at **`0.5–1.5 mg/day` orally** for neuroleptic-induced extrapyramidal symptoms and parkinsonism (`PMID:1020682`, `PMID:554448`, `PMID:1683277`). Note: raw CT.gov search matched `729` unrelated escitalopram trials via registry fallback; `0` trials evaluate dexetimide.
- **Human PK Gaps**: **Numerical human oral `%F`, plasma `Cmax`, `fu`/protein binding, and `t1/2` are unpublished** in retrieved EuropePMC abstracts (`PMID:554448` notes a long duration of action qualitatively). Low `0.5–1.5 mg/day` oral dosing limits systemic free concentrations to the low-nanomolar range.
- **BBB Penetration**: High CNS penetration (`MW 362.47`, `ALogP 3.27`, `PSA 49.41 Å²`, `HBD 1`); first-in-human PET with `[18F]fluorobenzyl-dexetimide` (`PMID:34399286`, `PMID:32533449`) confirmed rapid brain entry (`4.2–5%` injected dose) with irreversible cortical/striatal mAChR retention.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1908364`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 362.47`, `ALogP 3.27`, `PSA 49.41`, `0` Ro5 violations, `QED 0.85`.
- **Primary Target vs. ROCK2**: Potent non-selective **muscarinic acetylcholine receptor (`CHEMBL2097162`) antagonist (`IC50 = 3.3 nM`, `pChEMBL = 8.48`)** — `known_primary_target` flagged (`M1/M2` blockade in `PMID:4094621`). Zero `ROCK2` bioactivity in ChEMBL (`5` records); docking `-9.866 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Chronic `3.3 nM` central and peripheral muscarinic blockade in aging/geriatric populations causes **cognitive impairment, delirium, dementia acceleration, tachycardia, urinary retention, blurred vision, and potential exacerbation of tardive dyskinesia** (`PMID:29341071`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` dexetimide interventional trials on ClinicalTrials.gov.
- **Conclusion**: Potent `3.3 nM` pan-muscarinic blockade with severe geriatric anticholinergic CNS/cardiac risk, combined with `0.5–1.5 mg/day` dosing and missing human `Cmax`/`%F`/`fu`, enforces `PK_SAFETY_BLOCK`.