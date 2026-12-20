<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL1627367 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Fluoroestradiol (`CHEMBL1627367`, `[18F]16alpha-fluoro-17beta-estradiol`, Cerianna; MW `290.38 g/mol` [`289.37` as 18F], `max_phase = 4.0`, `oral = False`, `parenteral = True`, `black_box_warning = 0`, `withdrawn_flag = False`, FDA approved `2020`) is a **radioactive positron-emitting diagnostic imaging agent** (`18F` `t1/2 = 109.8 min`; openFDA) for PET detection of ER-positive breast cancer (`PMID:35379454`). There is **no oral formulation or human oral `%F`**. Clinical dosing is a **single intravenous microdose** of `222 MBq` (`6 mCi`, range `111–222 MBq`) in `<=10 mL` over 1–2 min; the entire 40 mL product vial contains **no more than 5 mcg (`<=5 ug`) of total fluoroestradiol mass** (openFDA).

### Plasma Cmax & Unbound Fraction vs Target Exposure
Because the injected chemical mass is **<=1.25–5 mcg** (`<=4.3–17.2 nmol`), immediate dilution in ~3 L of human plasma restricts peak systemic plasma concentration to **<0.42–1.7 ng/mL (`<1.4–5.8 nM` total)**. Moreover, per the FDA label (openFDA), **95% of fluoroestradiol F 18 is bound to plasma proteins** (`fu = 0.05`), yielding an **unbound `Cmax < 0.07–0.29 nM`**. Hepatic clearance and conjugation are extremely rapid: only **~20% of circulating plasma radioactivity remains intact parent at 20 min**, and **<5% of peak** remains at 2 h post-injection (biliary and urinary excretion; openFDA). Against `Kd = 0.13 nM` / `IC50 = 0.085 nM` for estrogen receptor (`MCF-7`, openFDA; ER-alpha RBA `54.9%`, ER-beta RBA `22.0%` in ChEMBL), this tracer microdose cannot produce sustained micromolar or even nanomolar 11beta-HSD1 occupancy (0 ChEMBL records; `-10.447 kcal/mol` docking, `STABLE_BINDER`).

### BBB Penetration & Tissue Distribution
With `MW = 290.38 Da`, `ALogP = 3.56`, and `PSA = 40.46 A^2`, `[18F]FES` crosses the BBB (`PMID:40773017`, `PMID:38902275`, `PMID:41887747`) and shows high uptake in ER-rich brain regions/metastases and pituitary, as well as liver, biliary tract, uterus, and kidneys (openFDA), though solely at trace diagnostic concentrations.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **43 trials** (**0 aging/geroscience trials**), all oncology/ER-imaging PET studies (e.g., `NCT02398773`, `NCT06557148`). Although PET microdosing has low acute AE rates (`PMID:42897359`), therapeutic chronic dosing of a potent fluorinated estrogen (`IC50 = 0.085 nM` ER) would introduce ionizing radiation (if `[18F]`) and potent estrogenic/endocrine liabilities (`SHBG`, `ERalpha/beta`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Fluoroestradiol is approved solely as a **single-dose IV PET microdose (`<=5 mcg`)** with rapid `<2 h` metabolic clearance, 95% PPB, and **sub-nanomolar unbound exposure (`<0.29 nM`)**, rendering systemic 11beta-HSD1 engagement unachievable.