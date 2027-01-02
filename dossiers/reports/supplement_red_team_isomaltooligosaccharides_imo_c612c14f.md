<!-- task_key=supplement_red_team:isomaltooligosaccharides_imo | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

# Red-Team Audit — Isomaltooligosaccharides (`isomaltooligosaccharides_imo`, Tier 4)

## Verdict: `APPROVE` (with non-blocking refinements)

Tier 4 (insufficient evidence) is appropriate. The staged entry makes no overhyped anti-aging or disease-prevention claims, correctly flags industry funding, small sample sizes, uncontrolled designs, and partial digestibility, and reports zero fabricated citations or limits.

---

## 1. PMID Verification (Live NCBI PubMed `esummary`/`efetch`)

All **7/7 staged PMIDs** resolve cleanly and match their stated authors, journals, and conclusions:

- **PMID `29510490`** (Gourineni et al., *Nutrients* 2018): Confirmed DB placebo-controlled crossover. Study 1 (`n=26`, BIOLIGO IL5040 syrup matched to 50 g carbohydrate in 237 mL water): GI score 1.38 vs 1.42 (`p=0.322`), glycemic response (`p=0.662`), 24 h breath hydrogen (`p=0.319`). Authors are current/former **Ingredion Inc.** employees (COI confirmed). *Minor omission*: Study 2 (`n=10`, IL5040/IL7010 vs dextrose) is unmentioned.
- **PMID `35079895`** (Chegeni et al., *Eur J Nutr* 2022, NCT03630445 retrospective): Confirmed 5-arm DB crossover (`n=20`, 26 g carb in 300 g yogurt). Gastric half-emptying moderately increased (`p<0.05`; 11 responders, 9 non-responders); no effect on subjective appetite.
- **PMID `36506824`** (Wijaya, *Contemp Clin Trials Commun* 2022): Confirmed repeated single-arm trial (`n=13`, 2 wk HPD then 2 wk HPD+IMO, 4 wk total, no parallel control). Order/time confounding and caloric restriction preclude causal attribution to IMO.
- **PMID `35919567`** (Sunarti, *Prev Nutr Food Sci* 2022): Confirmed controlled study (`n=53`, 86 g cookies/day, 4 wk). Abstract provides no quantitative results, p-values, or randomization/blinding details, and commercial FiberCreme cookies (5.78% fiber) were compared with coconut cream cookies (4.69% fiber), confounding ingredient attribution.
- **PMID `31409363`** (Grubic et al., *J Int Soc Sports Nutr* 2019): Confirmed open-label crossover pilot (`n=12` trained men). Lower 30-min glucose (0.8 vs 3.1 mmol/L, `p=0.001`) and no GLM lifting-volume interaction. **Confounding note**: the bar contained **20 g whey protein + 7 g fat** alongside 25 g IMO (vs dextrose alone), so the glycemic difference cannot be attributed solely to IMO.
- **PMID `38322231`** (EFSA NDA Panel, *EFSA J* 2024): Confirmed. DP 3–9 glucose oligomers + mono-/disaccharides; extension to foods and food supplements for >10 years old; adult tolerability up to 120 g/day; conservative 95th-percentile adolescent intake estimates reach **112 g/day** (foods) and **142 g/day** (with supplements). EFSA concludes no safety concern under proposed conditions of use.
- **PMID `38974594`** (Rini et al., *Prev Nutr Food Sci* 2024): Confirmed review drawing heavily on HFD obesity and colitis animal models.

---

## 2. Missed Human Evidence & Overhype Checks

A targeted PubMed search (`humans` + clinical trial/crossover) retrieved only **8 total records** (several animal/vitro or tangential), confirming genuine scarcity of human trials — and the pre-fetched 2025–2026 hits (`42084768`, `41208033`, `35088457`) are piglet studies. Three relevant human papers missing from the staged entry sharpen the Tier 4 rationale:

- **PMID `15585783`** (Bouhnik et al., *Am J Clin Nutr* 2004, DB parallel RCT; Phase 1 `n=64`, 8/group, 10 g/d × 7 d): **IMOs were NOT bifidogenic**, unlike scFOS, soybean oligosaccharides, GOS, and resistant starch type III. This directly counters commercial "prebiotic" positioning.
- **PMID `20624673`** (Yen et al., *Nutrition* 2011; `n=13` constipated elderly, mean age 82.5 ± 1.9 y, sequential 4 wk placebo → 8 wk IMO 10 g/d → 4 wk post): improved bowel frequency, +24% wet fecal mass, bifidobacteria/lactobacilli counts, and lower total/LDL cholesterol vs placebo/post. Aging-relevant geriatric symptom data, but still very small and non-parallel.
- **PMID `37942526`** (*Gut Microbes* 2023; longitudinal crossover, 15 g/d Vitafiber IMO vs inulin vs Fibremax × 1 wk): inulin drove the most consistent SCFA/taxa response; IMO did not share this signature.
- **Review caution — PMID `40449625`** (Naseem et al., *Diabetes Res Clin Pract* 2025): Review claims IMO "can lower HbA1c by 0.5%" without citing trial parameters in the abstract. Should not be echoed without primary RCT verification.

---

## 3. Regulatory & Safety Verification

- **EFSA / Official Upper Limits**: Correctly noted as no official UL/ADI. Clarify in future edits that **120 g/day** is an adult tolerability-study dose, not an ADI/UL, and add the exact adolescent 95th-percentile estimates (112 g/d foods; 142 g/d with supplements).
- **FDA GRAS**: Multiple FDA GRAS "no questions" notices exist (e.g., **GRN 674**, **GRN 779**, **GRN 818**), consistent with general food-ingredient safety.
- **LiverTox / Hepatotoxicity**: IMO is **not listed** in NIH LiverTox as a cause of drug-induced liver injury, with no clinical hepatotoxicity signals in regulatory dossiers. Updating "non vérifiées" is optional but helpful.
- **Clinical caveats**: Partial small-intestine digestibility (grade-dependent mono-/disaccharide content) justifies the diabetes glycemic warning already present in `staged_entry`.

## Recommended Non-Blocking Improvements
1. Cite **PMID `15585783`** (null bifidogenic RCT), **PMID `20624673`** (elderly constipation, `n=13`), and **PMID `37942526`** (crossover vs inulin).
2. Note macronutrient/matrix confounding in **PMID `31409363`** (whey+fat) and **PMID `35919567`** (5.78% vs 4.69% fiber).
3. Record exact EFSA adolescent p95 estimates (112 / 142 g/day), FDA GRAS notices (GRN 674/779/818), and LiverTox absence of listing.