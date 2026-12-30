<!-- task_key=evidence_refresh:otc:ginger_extract:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2 — Ginger extract, OTC)

A 90-day living-evidence watch was completed using live NCBI PubMed `esummary.fcgi` verification (six newly identified 2025–2026 PMIDs verified live after overcoming initial HTTP 429 throttling) alongside Europe PMC abstract retrieval and a 2024–2026 regulatory safety check. Current **Tier 2** classification remains accurate: ginger (*Zingiber officinale*) delivers reproducible modest improvements in inflammatory, oxidative-stress, and selected cardiometabolic biomarkers, but heterogeneity remains high, certainty is low-to-moderate, glycemic/lipid effects are inconsistent under stricter pooling, and no hard aging or mortality-endpoint RCTs exist.

### Key Newly Verified Evidence (2025–2026)

- **Anti-inflammatory & antioxidant meta-analysis — PMID `41123858`** (*Inflammopharmacology*, 2025 Dec; 33:7197–7216; Rjabi S et al.): GRADE-assessed dose-response meta-analysis of 29 RCTs updating earlier synthesis (`32763761`). Pooled WMDs showed favorable shifts across all six biomarkers: CRP −0.86 mg/L (95% CI: −1.10, −0.62), TNF-α −1.90 pg/mL (−2.61, −1.18), IL-6 −1.15 pg/mL (−1.90, −0.41; non-linear dose/duration association), TAC +0.22 mmol/L (0.06, 0.38), MDA −0.76 µmol/L (−1.19, −0.33), and SOD +48.12 U/L (30.57, 65.58). High inter-study heterogeneity warrants cautious interpretation.
- **Blood pressure dose-response meta-analysis — PMID `42566667`** (*J Hum Nutr Diet*, 2026 Aug; 39:e70329; Karimi M et al.): Updates `30972845` across 12 unique RCTs (13 SBP / 12 DBP comparisons). Significant reductions in SBP (−5.03 mmHg; 95% CI: −8.49, −1.57; p = 0.004) and DBP (−2.03 mmHg; −3.90, −0.15; p = 0.034), strongest at ≥2000 mg/day, elevated baseline BP, and obesity; non-linear inverse dose-response, no duration effect, no publication bias. **GRADE certainty: low** (downgraded for inconsistency).
- **Healthy-adult reverse cholesterol transport RCT — PMID `42492258`** (*Complement Ther Clin Pract*, 2026 Aug; 64:102074; Ansarifard F et al.): Double-blind, placebo-controlled crossover RCT (n = 35 healthy adults; dried ginger powder 1500 mg/day; 6-week phases, 4-week washout). Increased ex vivo apoB-depleted plasma cholesterol efflux capacity (treatment × period p = 0.001) and lowered copper-oxidized plasma MDA (p = 0.029; inverse correlation r = −0.267, p = 0.027); no changes in paraoxonase arylesterase, standard lipids, weight, or BP.
- **Standardized steamed-extract RCT — PMID `41599979`** (*Nutrients*, 2026 Jan 22; 18; Kwon JE et al.): 12-week double-blind RCT of steamed ginger extract GGE03 (480 mg/day, n = 80 overweight adults, BMI 25.0–29.9 kg/m²) showed significant DEXA body-fat, weight, BMI, waist/hip, triglyceride, and total-cholesterol reductions with no product-related adverse events or clinically significant lab abnormalities.
- **Latest T2DM meta-analysis tempered optimism — PMID `43114039`** (*J Integr Complement Med*, 2026 Nov 30; Zhang W et al.): Across 9 independent T2DM cohorts (589 unique participants; Hartung-Knapp random-effects), fasting blood glucose fell (MD −13.98 mg/dL; 95% CI: −25.15, −2.82; p = 0.0211; I² = 95.7%), whereas HbA1c was non-significant (−0.48 percentage points; 95% CI: −1.13, 0.16; p = 0.1182; I² = 84.8%), with null effects on insulin, HOMA-IR, BMI, and lipids—tempering the broad positive framing of umbrella review `42178586`.

### Safety & Regulatory Watch

- **Novel VKOR-inhibition mechanism — PMID `41512386`** (*Phytomedicine*, 2026 Feb; 151:157777; Yang H et al.): Preclinical screening of 1,931 bioactive compounds identified ginger-derived 6-paradol and 10-gingerol as natural inhibitors of vitamin K epoxide reductase (VKOR), impairing γ-carboxylation in vitro and prolonging prothrombin and tail bleeding times in orally dosed mice. This does not represent a human bleeding alert or justify a tier downgrade, but it reinforces existing clinical caution with warfarin/anticoagulants.
- **Regulatory alerts:** No FDA or EFSA hepatotoxicity alerts or intrinsic-toxicity recalls for pure ginger extract were identified in 2024–2026 (notices concern external supply-chain contaminants such as *Salmonella* or heavy metals in imported ground ginger). Human RCT tolerability (including `41599979` and `42765050`) remains favorable.

### Selected `new_pmids` (4 max, NCBI-verified, non-overlapping)

- `41123858` (29-RCT GRADE anti-inflammatory/antioxidant meta-analysis)
- `42566667` (12-RCT GRADE blood pressure meta-analysis)
- `42492258` (healthy-adult cholesterol efflux & MDA crossover RCT)
- `41512386` (preclinical VKOR/coagulation-interaction mechanism)

*(Existing Tier 2 rationale and core `current_pmids` remain intact; no `atlas_entry` revision required.)*

```json
{
  "new_pmids": [
    "41123858",
    "42566667",
    "42492258",
    "41512386"
  ]
}
```