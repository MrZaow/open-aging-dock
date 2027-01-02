<!-- task_key=evidence_refresh:otc:phytosterol_phospholipid_complex:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed Evidence Refresh — Phytosterol-Phospholipid Complex (Tier 2, OTC)

**Search Scope:** The pre-fetched queue returned no hits for the exact phrase `"Phytosterol-Phospholipid Complex"`. Broad live NCBI PubMed E-utilities queries (`esearch`, `esummary`, `efetch`, 2024-01-01 to 2027-12-31) captured lecithin/phospholipid formulations, plant sterol/stanol RCTs, umbrella/meta-analyses, and sitosterolemia/cardiovascular-risk publications. *(Web search returned HTTP 429 during this run; findings below derive strictly from live NCBI PubMed records verified via `esummary.fcgi` and `efetch.fcgi`.)*

### Key Newly Verified Evidence (2026)

1. **Direct Phytosterol + Phospholipid RCT — PMID `41770719`** (*Food Funct*, Mar 2026; Li L et al., vol. 17)
   - Double-blind, placebo-controlled RCT in borderline hyperlipidemia (87 enrolled, 83 completed; 60 days): 2 g/d phytosterols (PS) vs 2 g/d PS + 0.825 g/d phospholipids (PL) vs placebo.
   - At day 60, PS+PL reduced total cholesterol (TC) by **7.8%** and ApoB by **6.4%** (*P* < 0.001) vs baseline; PS-only reduced TC by **6.2%** (*P* < 0.001) vs baseline.
   - Limitations: LDL-C reduction in PS+PL (**−7.7%**, *P* = 0.017 vs baseline) was significant only at day 30, erythrocyte membrane fluidity (ExGP −0.66%) was non-significant at day 60, and the abstract reports within-group changes rather than superiority over PS alone.

2. **Umbrella Review & Dose-Response Meta-Analyses — PMID `42275989`** (*Clin Nutr*, Aug 2026; Zurbau A et al., vol. 63)
   - 14 distinct systematic reviews/meta-analyses (SRMAs) of adult RCTs across foods and supplements (GRADE-assessed).
   - High-certainty evidence for moderate LDL-C lowering (**−0.36 to −0.26 mmol/L**) and TC (**−0.43 to −0.30 mmol/L**), with inverse linear dose-response (≥0.2 mmol/L LDL-C drop from 0.5–1 g/d). Small improvements in apoB (−0.06 g/L) and hs-CRP (−0.25 mg/L); trivial effects on SBP (−1.55 mmHg), DBP (−0.84 mmHg), Lp(a), and BMI; no significant effect on HDL-C, fasting glucose, HbA1c, TNF-α, IL-6, or oxLDL-C.

3. **Endothelial Function Meta-Analysis — PMID `42947265`** (*BMC Nutr*, Jul 2026; Zamanian N et al., vol. 12)
   - 10 RCTs (14 effect sizes; n = 1,278). Null effect on flow-mediated dilation (MD −0.05%, 95% CI −0.61 to 0.51; *P* = 0.857) and VCAM-1 (SMD −0.16, 95% CI −0.34 to 0.03; *P* = 0.098), with no dose or duration trend (*P* > 0.3).

4. **Obesity Crossover RCT — PMID `42887695`** (*Am J Clin Nutr*, Dec 2026; Musto L et al., vol. 124; NCT06481020)
   - n = 23 adults with overweight/class I–III obesity (BMI 36.4 ± 4.2 kg/m²) and mild hypercholesterolemia; 2 g/d PS vs placebo for 8 wk/phase (6-wk washout). No LDL-C difference vs placebo (*P* = 0.632; +0.1 vs +3.9 mg/dL) and no cardiometabolic benefit.

### Additional Contextual & Safety Verification

- **Circulating sterol absorption & oxidation:** Companion paper **PMID `43092873`** (*Nutrients*, Nov 2026; same NCT06481020 cohort) confirmed an FDR-significant rise in serum β-sitosterol (+1.21 µg/mL, 95% CI 0.70–1.72; ratio +0.60 µmol/mmol) without FDR-significant inflammatory/endothelial improvement (nominal VCAM-1 rise +59.08 ng/mL). A 6-wk pilot in 26 statin-treated adults (**PMID `42374719`**, *J Diet Suppl*, 2026; NCT05901246) found 2 g/d PS did not alter plasma cholesterol or cholesterol oxidation products (*p* > 0.05).
- **Genetic absorption risk & sitosterolemia:** **PMID `41478357`** (*J Lipid Res*, Feb 2026; Corogene substudy, n = 363) linked high cholesterol absorption efficiency to higher nonfatal/fatal acute CAD events and worse survival in ACS patients. **PMID `43170221`** (*Curr Opin Lipidol*, 2027 review) reiterates that `ABCG5`/`ABCG8` loss-of-function sitosterolemia remains underdiagnosed—reinforcing existing genetic caveats alongside `current_pmids` `32702746` and `21768544`.
- **Observational dietary contrast:** **PMID `43222060`** (*Food Funct*, Dec 2026; n = 113,476; 9.7-yr median follow-up) linked highest-quintile dietary phytosterol intake to lower incident CVD (HR 0.87, 95% CI 0.81–0.93), though whole-food intake cannot be equated to isolated supplements.

### Verdict Rationale: **CONFIRMED (Tier 2)**

No hard-endpoint CVD outcome RCT justifies promotion to Tier 1, and high-certainty lipid-lowering evidence (including the direct 2026 PS+PL RCT) precludes downgrading. Existing Tier 2 status and `ABCG5`/`ABCG8` hyper-absorber safety framing remain accurate.

```json
{
  "new_pmids": [
    "41770719",
    "42275989",
    "42947265",
    "42887695"
  ]
}
```