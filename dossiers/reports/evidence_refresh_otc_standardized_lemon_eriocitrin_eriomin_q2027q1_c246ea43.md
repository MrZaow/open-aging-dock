<!-- task_key=evidence_refresh:otc:standardized_lemon_eriocitrin_eriomin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Retrieval Note (90-Day Watch, 2024–2026)
The automated PubMed pre-fetch returned `HTTP Error 429: Too Many Requests`. Live fallback queries were therefore executed across Europe PMC (`"eriomin"`, `TITLE_ABS:"eriocitrin"`, and `TITLE:"eriocitrin"` for 2023–2027), web regulatory/clinical-trial search, and direct NCBI E-utilities (`esummary.fcgi` / `efetch.fcgi`) verification of both the 8 existing PMIDs and all newly cited candidates.

### 2. Human Clinical Evidence Status
- **Existing RCT corpus remains complete**: All four published human RCTs of Eriomin® are already tracked in `current_pmids` (`31183921` [2019], `35796695` [2022], `37970408` [2023], and `40904779` [2025]).
- **Latest human RCT check (`40904779`, *Front Nutr* 2025)**: Verified via `efetch.fcgi`. In this 12-week randomized, double-blind, placebo-controlled trial in prediabetic adults on metformin, 250 mg/day citrus flavonoid supplement (vs. placebo) lowered 2-h OGTT glucose by 5%, preserved active GLP-1, reduced TNF-α by 12%, raised FRAP by 7.5%, lowered systolic BP by 4%, and modestly decreased weight, fat mass, and BMI (all p ≤ 0.05).
- **New human trials / meta-analyses (late 2025–2026)**: None identified in PubMed, Europe PMC, or ClinicalTrials.gov beyond `40904779`. No Eriomin®-specific systematic review or meta-analysis has been published, and no multi-center independent replication or hard clinical endpoint data (incident T2DM, cardiovascular events, or mortality) exist.

### 3. Safety, Interactions & Regulatory Watch
- **No new alerts**: No FDA, EFSA, or post-market hepatotoxicity/adverse-event alerts specific to Eriomin® or eriocitrin were identified in 2024–2026.
- **Regulatory baseline**: Eriomin® retains self-affirmed GRAS status (up to 0.84 mg/mL in nutritional beverages) alongside favorable short-term RCT tolerability. Existing mechanistic eryptosis caution (`38139808`) remains unaltered.
- **Interaction context**: Two verified 2025 narrative reviews highlight polyphenol–antidiabetic drug convergence risks/challenges (`39952688`, *Pharmacol Rev* 2025) and dietary CYP3A4 modulation affecting statins and antidiabetic agents (`41011221`, *Pharmaceuticals* 2025; title/metadata verified only). Co-administration monitoring remains prudent in patients taking metformin or narrow-window drugs.

### 4. Newly Verified Preclinical & Review PMIDs (Added to Watchlist)
1. **PMID `40565281`** (*Int J Mol Sci*, 2025 Jun 17): Eriomin® (40 mg/kg/day, 4 wk) in 24-month-old male Wistar rats downregulated pituitary *Pomc* expression (p ≤ 0.05), reduced adrenal/zona fasciculata volume (p ≤ 0.01), and lowered serum corticosterone (p ≤ 0.05). Preclinical only.
2. **PMID `38791260`** (*Int J Mol Sci*, 2024 May 10): Eriomin® (40 mg/kg/day, 4 wk) in 24-month-old male Wistar rats reduced oxidative stress index across liver, jejunum, and ileum (p < 0.05) and lowered hepatic desmosterol and oxysterols without altering serum cholesterol or CYP7A1. Preclinical only.
3. **PMID `39952688`** (*Pharmacol Rev*, 2025 Jan): Review of combining polyphenols with T2DM pharmaceuticals, emphasizing biopharmaceutics, safety/risk balance, and the need for larger clinical studies.
4. **PMID `40695043`** (*Biomed Pharmacother*, 2025 Sep): Review of eriocitrin and derivatives in Alzheimer's disease models (in vitro/in vivo), explicitly concluding that clinical trials are still required.

Additional verified late-2026 preclinical titles (not added to `new_pmids` due to the 4-PMID cap and non-human scope): `42740671` (*Basic Clin Pharmacol Toxicol*, Oct 2026, diabetic cardiomyopathy / SIRT7-YAP-ATP7A) and `42703872` (*Curr Eye Res*, Jan 2027 / Epub Sep 2026, choroidal neovascularization).

### 5. Verdict & Tier Rationale
**CONFIRMED (Tier 3).** Existing human RCT evidence supports short-term surrogate glycemic, GLP-1, and inflammatory improvements in prediabetes (including adjunct to metformin), while all 2024–2026 additions outside `40904779` are preclinical or review-level. Absence of independent multi-center replication, meta-analyses, hard clinical endpoints, or new safety alerts keeps Tier 3 accurate.

```json
{
  "new_pmids": [
    "40565281",
    "38791260",
    "39952688",
    "40695043"
  ]
}
```