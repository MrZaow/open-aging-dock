<!-- task_key=pk_cmax_audit:cd38_BROAD_04075 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Sotrastaurin (`CHEMBL565612`, `AEB071`; MW `438.49 g/mol`, `max_phase = 2.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is a discontinued oral **pan-PKC inhibitor** (`PKC-theta Ki = 0.631 nM / IC50 = 1 nM`, `PKC-delta IC50 = 1.3 nM`, `PIM2 Ki = 1.585 nM`, `PKC-alpha/beta IC50 = 2.0–2.1 nM`; OpenFDA 404). Transplant and oncology trials used **200–300 mg orally BID** (`PMID:20683390`, `PMID:21157403`, `PMC10288853`, `PMC8583628`). Human absolute `%F` is unpublished, and oral exposure is strongly modulated by CYP3A4 (`ketoconazole` increased AUC `4.6x`; sotrastaurin doubled `tacrolimus` AUC; `PMID:21157403` / `PMC2766477`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
At transplant **`200 mg BID`** steady state (`PMID:20683390`), total **`Cmax` reached `1.6 +/- 0.6 ug/mL` (`3.65 uM`)**, `AUC = 12.2 ug*h/mL`, and `C0 = 0.6 ug/mL` (`300 mg BID` `C0 ~ 900 ng/mL`). In oncology Phase 1b (`PMC10288853`), C1D15 median **`Cmax` was `1,405 ng/mL` (`3.20 uM`) at `200 mg BID`** and **`3,305–3,950 ng/mL` (`7.54–9.01 uM`) at `300 mg BID`**, with `Tmax <= 2 h`, short **`t1/2 = 5.1–5.9 h`** (`PMID:19740395`, `PMC8583628`), and `Racc = 1.0–1.6`. Elevated acute-phase alpha-1-acid glycoprotein (AAG) reduces human free fraction `fu` by **`60%`** (`PMID:21134243`; exact `%` `fu` unpublished). ChEMBL lists **zero CD38 bioactivity** (`-10.771 kcal/mol` docking, `STABLE_BINDER`).

### BBB Penetration & Tissue Distribution
With `PSA = 94.22 A^2` (`HBD = 2`, `ALogP = 2.43`) and extensive AAG binding, CNS penetration is expected to be limited, with no human CSF PK data retrieved.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **21 trials** (**0 aging trials**; includes TQT `NCT01594255`). Development was **prematurely terminated** (`PMID:26919549`, `PMID:25677074`): transplant trials showed inferior efficacy/graft rejection and excess deaths/discontinuations vs standard regimens (`PMID:23659755`, `PMID:25677074`), **tachycardia/elevated heart rate** (`PMID:25677074`, `PMID:23668931`), **`90%` `IL-2` T-cell immunosuppression**, and severe GI toxicity (`diarrhea 94.7%`, `nausea 78.9%`, `vomiting 71.1%`, `76.3%` dose reductions in `PMC10288853` / `PMID:37359242`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Clinical **program termination, severe GI intolerance (`94.7%` diarrhea), tachycardia, potent `IL-2` immunosuppression**, AAG/CYP3A4 liabilities, and zero CD38 bioactivity disqualify chronic repurposing.