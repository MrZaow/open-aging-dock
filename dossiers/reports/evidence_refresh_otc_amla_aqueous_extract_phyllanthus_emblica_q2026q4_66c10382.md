<!-- task_key=evidence_refresh:otc:amla_aqueous_extract_phyllanthus_emblica:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Search Scope & Verification
Because the pre-fetched PubMed call hit HTTP 429, live NCBI E-utilities queries (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) were executed covering 2024–2026 publications across *Phyllanthus emblica*, *Emblica officinalis*, amla, Indian gooseberry, and Amalaki (plus verification of all 8 `current_pmids`), supplemented by targeted web searches for FDA, EFSA, and LiverTox safety signals. No repository files or external systems were modified.

### Baseline Context (`current_tier`: 3)
All 8 baseline PMIDs were verified live on PubMed: two 2023 cardiometabolic/lipid systematic reviews (`39678212`, `36934568`), a 2018 cardiovascular pharmacology review (`30386531`), and five RCTs spanning dyslipidemia (`30670010`), metabolic syndrome/endothelial function (`31060549`), essential hypertension add-on (`33570228`), T2DM oxidative stress/endothelial dysfunction (`23935377`), and healthy-adult crossover safety (`31890983`).

### Key 2024–2026 Human Clinical Findings
- **PMID `40573153` (*Nutrients*, 2025 Jun; NCT06641596)** — 12-week double-blind, placebo-controlled, parallel-arm RCT in 166 sedentary adults (109 completers) with ≥2 metabolic syndrome risk factors starting supervised exercise and diet. Standalone *P. emblica* fruit extract arms (500 mg/d and 1,000 mg/d) and chromium+PE+shilajit arms showed modest or borderline improvements (p < 0.05 or p = 0.05–0.10) vs placebo in PWV, FMD, platelet aggregation, insulin sensitivity, lipids, and body composition, more consistently at 6 weeks than 12 weeks and at PE-1000. High attrition (~34%) and concurrent lifestyle intervention limit strength.
- **PMID `40621119` (*Curr Ther Res Clin Exp*, 2025; CTRI/2017/02/007829)** — 90-day open-label study (n = 39 allocated after a 14-day lifestyle run-in) of Tri-Low® 500 mg twice daily. Reported reductions in TG (p = 0.007), TC (p < 0.001), LDL (p = 0.006), VLDL (p = 0.014), and AIP (p < 0.001), with no significant change in HDL (p = 0.967), FBG (p = 1.00), or CoQ10.
- **PMID `40262554` (*Complement Med Res*, 2025; CTRI/2019/01/017201)** — 90-day randomized, open-label dose comparison (n = 40 obese adults) of AMX-160 (Tri-Low®) 500 mg once or twice daily reporting reductions in visceral/subcutaneous fat, waist circumference, BMI, lipids, and BIA-estimated "body age" (p < 0.05). A 2026 erratum (PMID `42085340`) corrected only the second author's name (Ankita Yadav) with no scientific change.
- **PMID `41887337` (*Complement Ther Med*, 2026 Jun; AMBER trial)** — Double-blind, placebo-controlled RCT (n = 118) of single-dose *E. officinalis* extract 600 mg vs dextromethorphan 60 mg, combination, or placebo during endobronchial ultrasound. Median cough count dropped to 27.0 (IQR 14.0–40.0) vs 61.0 (IQR 26.3–90.8) on placebo (p < 0.05), with no adverse events reported.

### Other Screened Records & Safety Watch
- **Confounded / protocol-only records (excluded from `new_pmids`)**: PMID `39421612` (*Front Nutr* 2024; NCT06187298, retrospective observational cohort, n = 191, amla 1,000 mg + olive 50 mg, no SAEs); PMID `42360298` (*J Diet Suppl* 2026, 9-ingredient liquid nutraceutical RCT, n = 86); PMID `43085720` (*Contemp Clin Trials* 2027 Jan epub ahead of print; NCT04801745, TULIP study protocol only).
- **Meta-analyses**: No new cardiometabolic or longevity meta-analyses were published in 2024–2026 (PMID `43133433` is a periodontitis network meta-analysis).
- **Safety & regulatory status**: No new FDA, EFSA, or LiverTox hepatotoxicity/DILI alerts or clinical liver-injury case reports were identified. Preclinical/functional-food work continues exploring hepatoprotective phenolics (`40081426`) and fruit-part safety (`41829108`).

### Tier Assessment
**CONFIRMED at Tier 3.** New 2024–2026 human data reinforce modest, short-term cardiometabolic effects and favorable tolerability, but high attrition, open-label designs, lack of hard clinical endpoints, and absence of new independent cardiometabolic meta-analyses do not warrant a tier change.

```json
{
  "new_pmids": [
    "40573153",
    "40621119",
    "40262554",
    "41887337"
  ]
}
```