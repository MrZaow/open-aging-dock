<!-- task_key=evidence_refresh:otc:jaboticaba_peel_extract_plinia_cauliflora:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Review Summary
Live NCBI PubMed searches (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were executed directly to resolve the pre-fetched HTTP 429 rate-limit error, covering `Plinia cauliflora`, `Myrciaria cauliflora`, `Plinia jaboticaba`, `Myrciaria jaboticaba`, and `jaboticaba`/`jabuticaba` (all-time RCT/systematic-review/meta-analysis, June 2025–Dec 2026 publication watch, and all-time safety/toxicology queries), alongside a web search for 2024–2026 FDA/EFSA warnings and safety alerts.

**Verdict: `CONFIRMED` at Tier 3.** The existing evidence base remains exploratory/early-clinical: trials are small (n=16–59), short-term (single meal to 5 weeks), biomarker-focused, and use heterogeneous preparations (peel powder, peel-and-seed powder, whole-berry juice). No human systematic review, meta-analysis, multicenter hard-endpoint trial, or clinical safety alert warrants changing the tier.

### Existing Indexed Evidence (`current_pmids`, all 8 verified)
- **Metabolic & inflammatory RCTs:** `38493538` (May 2024, *Nutr Res*, n=49 MetS, 15 g/d peel powder × 5 wk: improved glucose AUC p=0.025 and IL-6 p=0.045; null for BP, weight, lipids, GLP-1, TNF-α, IL-1β, CRP, insulin resistance); `41215004` (Dec 2025, *Food Res Int*, n=19 healthy crossover, 7 g/d peel powder × 4 wk: 30–40% lower IL-6; null for glucose/insulin/adiponectin/NEFA); `27283622` (Nov 2016, *Food Chem*, pilot crossover: higher serum antioxidant capacity, lower 4-h second-meal insulin).
- **CKD/hemodialysis:** `41375968` (Nov 2025, *Foods*, pilot RCT n=27, 3.3 g/d peel formulation × 3 wk: attenuated IL-1β/IL-17E rises vs control); `42290511` (May 2026, *Br J Nutr*, **protocol only**, n=30 crossover, 3.3 g/d × 2 mo + 2-mo washout).
- **Ellagitannin/urolithin kinetics:** `41794475` (Apr 2026, *Food Res Int*, n=59 crossover × 3 wk JPSP: higher urolithin excretion in normoweight only; 32.2% UM-A, 52.5% UM-B, 15.3% UM-0); `42023516` (May 2026, *Food Funct*, n=23 crossover, 3 g JPSP vs acid-hydrolyzed HJPSP: 3.2× free ellagic acid, 54–57% urolithin A glucuronides).
- **Exercise recovery (juice):** `40770134` (Aug 2025, *Eur J Nutr*, n=24, 250 mL/d juice ≈1,300 mg polyphenols × 7 d: preserved GSH p=0.001, lower DOMS p<0.041, faster strength/muscle-quality recovery).

### Newly Verified PMIDs Added (`new_pmids`)
1. **PMID `38888158`** (Jul 2024, *Food Funct*, double-blind parallel RCT, n=24 healthy): 250 mL/d jaboticaba berry juice (~1,300 mg total polyphenols) for 6 d prevented eccentric-exercise declines in GSH (p<0.001, ES=0.76), brachial artery FMD (p=0.005, ES=0.48), 24-h StO2 reperfusion slope (p=0.018, ES=0.42), and 48-h blood flow (p=0.012, ES=0.42). Companion vascular RCT to `40770134`.
2. **PMID `34776021`** (Oct 2022, *Br J Nutr*, crossover RCT, n=16 healthy): 250 mL jabuticaba juice vs sugar-matched placebo before a carbohydrate meal elevated postprandial GLP-1 AUC (peak 60 min) and antioxidant capacity, without altering glucose, insulin, C-peptide, or appetite.
3. **PMID `41553359`** (Feb 2026, *Food Funct*, PRISMA systematic review): 21 high-fat-diet animal studies confirming metabolic, hepatic steatosis, inflammatory, and microbiota benefits in vivo—highlighting the continued absence of human meta-analyses.
4. **PMID `42961368`** (Nov 30, 2026, *Food Funct*, ex vivo human fecal fermentation): cyanidin-3-glucoside metabolism over 48 h (48.4–52.8%) showed limited BMI separation, higher early SCFAs vs controls, and marked inter-individual variability.

*(Additional verified context not in the 4-ID cap: `39335807` [Sep 2024, *Foods*, peel-flour sourdough bread small glycemic test]; `40742030` [2026, *Crit Rev Food Sci Nutr*, systematic review of 14 in vivo animal gut-health studies].)*

### Safety & Regulatory Watch
No FDA warnings, EFSA safety alerts, or clinical hepatotoxicity/nephrotoxicity/adverse-event case reports were identified in 2024–2026. Preclinical safety pharmacology remains reassuring: `32360045` (Aug 2020, *J Ethnopharmacol*, acute/28-day oral, Ames, comet, micronucleus, uterotrophic/Hershberger: no significant toxicity, endocrine disruption, or genotoxicity) and `31316897` (2019, *Toxicol Rep*, rabbit oral 200/2,000 mg/kg: no CV/respiratory/CNS abnormalities). Monitor `42290511` results upon completion.

```json
{
  "new_pmids": [
    "38888158",
    "34776021",
    "41553359",
    "42961368"
  ]
}
```