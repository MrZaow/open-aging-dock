<!-- task_key=pk_cmax_audit:ephx2_CHEMBL277100 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Temafloxacin (`CHEMBL277100`, MW 417.39 g/mol, `max_phase = 4.0`, **`withdrawn_flag = True`**) is a discontinued fluoroquinolone antibacterial formerly dosed orally at **300–600 mg twice daily** (PMID:2120178, PMID:1318680). Human single-dose mass-balance/PK studies (`100–1,000 mg` PO; PMID:2039194) recovered **57 +/- 11%** of the dose unchanged in urine plus 5–8% metabolites, consistent with high/near-complete oral absorption (pig PK assumed ~95% `%F`; PMID:1328135). Food slightly enhanced absorption (PMID:1319871), whereas aluminum/magnesium antacids reduced `Cmax` to 44.6% and AUC to 39.8% (PMID:1319875).

### Plasma Cmax & Unbound Fraction vs Target Exposure
In healthy volunteers after single 600 mg PO (`PMID:2039194`), mean `Cmax` was **3.87 +/- 0.64 ug/mL** (`3.95 +/- 1.02 mg/L` in PMID:1319870) at `Tmax = 1.25–3.5 h` with `t1/2 = 7.7 h` (8.4 h at steady state; PMID:1318680). Multiple dosing at 600 mg BID reached serum **`Cmax = 6.0 mg/L`** (`~1.0 ug/mL per 100 mg`; PMID:2120178, PMID:1318680). At `MW = 417.39 g/mol`, total `Cmax` corresponds to **9.27 uM (single 600 mg) to 14.38 uM (600 mg BID)**. Quantitative human PPB `%` was not stated in retrieved abstracts (`PMID:1318680` notes glomerular filtration of unbound drug predominates). No EPHX2/sEH activity is present in ChEMBL (`-11.305 kcal/mol` docking, `md_verdict = null`).

### BBB Penetration & Tissue Distribution
Temafloxacin achieves broad peripheral tissue penetration (respiratory, prostate, bone, bile; PMID:1319872, PMID:1328135), but **less marked CNS penetration** (`PSA = 74.57 A^2`, `ALogP = 2.90`; PMID:1662889), reaching **~1 mg/L (~2.4 uM)** in human CSF (PMID:1319872).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (`0` aging trials). **Hard safety disqualification**: Temafloxacin was **withdrawn worldwide 4 months after US approval** (`withdrawn_flag = True` in ChEMBL) due to **"Temafloxacin Syndrome"** — an immune-complex-mediated reaction documented in **95 FDA cases** (mean onset 6.4 days; PMID:8086558): **hemolytic anemia** (mean Hb drop 42 g/L, nadir 97 g/L), **acute renal dysfunction in 57%** (54/95, requiring **dialysis in 63%** of renal cases), **hepatic dysfunction in 51%** (48/95), **coagulopathy in 35%** (33/95), CNS complications (4 cases), and **fatalities** (2 deaths in that series), alongside fluoroquinolone-class risks (PMID:36986665).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Despite high oral absorption and `9.3–14.4 uM` total plasma `Cmax`, temafloxacin is **globally withdrawn** (`ChEMBL withdrawn_flag=True`) due to fatal multi-organ **Temafloxacin Syndrome** (hemolysis, renal failure, coagulopathy, hepatotoxicity; PMID:8086558) and is strictly contraindicated for repurposing.