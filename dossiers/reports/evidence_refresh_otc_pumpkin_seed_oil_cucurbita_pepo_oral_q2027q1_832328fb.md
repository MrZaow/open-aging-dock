<!-- task_key=evidence_refresh:otc:pumpkin_seed_oil_cucurbita_pepo_oral:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Pumpkin Seed Oil (*Cucurbita pepo*, oral)

**Verdict: CONFIRMED (Tier 3 retained)**  
The existing dossier already indexes the pivotal 2025–2026 human evidence driving Tier 3 classification: the BPH systematic review/meta-analysis (PMID 43018017), the 2026 hyperlipidemia RCT (PMID 42955537), and the 2025 androgenetic alopecia (AGA) network meta-analysis (PMID 41561175). Live NCBI PubMed screening (`esearch`/`esummary`/`efetch`) across 2024–early 2027 identified four additional human clinical publications—none strong enough to upgrade or downgrade monotherapy Tier 3—and no new oral safety alerts.

#### 1. Anchor Evidence Already in Atlas (Verified)
- **BPH / LUTS — PMID 43018017** (*Acta Cir Bras*, 2026; 8 RCTs, n = 2,170): Small sub-clinical IPSS reduction vs placebo at 3 months (MD −0.62, 95% CI −1.15 to −0.09), not sustained at 6 months; no difference vs alpha-blockers (MD 1.91, 95% CI −0.24 to 4.07); fewer adverse events in one head-to-head trial (OR 0.21, 95% CI 0.07–0.63). Certainty rated low to very low; equivalence not established.
- **Cardiometabolic — PMID 42955537** (*Ir J Med Sci*, Oct 2026; NCT07123844): 4-week RCT in overweight hyperlipidemic adults on a <100 mg/day cholesterol diet (n = 89 analyzed: seed 30 g/d n = 29, oil 15 g/d n = 33, control n = 27). Triglycerides fell within seed/oil arms only, with **no significant between-group differences** across lipids, transaminases, or anthropometrics vs diet alone.
- **AGA — PMID 41561175** (*Front Nutr*, 2025; 19 RCTs, n = 1,658): Network meta-analysis showing oral PSO improved hair density and blinded physician hair-regeneration scores vs placebo, with good tolerability.

#### 2. Newly Identified Human Clinical Records (Not in `current_pmids`)
- **PMID 43197375** (*Dermatol Ther (Heidelb)*, Dec 2026; NCT07358403, retrospectively registered 22 Jan 2026): 24-week DB-RCT (n = 264; 84.1% women) of a **multi-ingredient** supplement (*Serenoa repens*, *Cucurbita pepo*, *Humulus lupulus*, *Boswellia serrata*, vitamins/micronutrients). Placebo-adjusted total hair density: capsules +8.26 hairs/cm² (95% CI 3.97–12.54; p < 0.001; AGA +10.50, p < 0.001; CTE +6.02, p = 0.074); drinkable +7.85 hairs/cm² (95% CI 3.96–11.73; p < 0.001). No serious AEs. Multi-ingredient blend precludes attributing effects solely to *C. pepo*.
- **PMID 42525871** (*J Am Nutr Assoc*, Nov–Dec 2026): Exploratory study in men aged 18–50 y with early-stage gynecomastia. Reports testosterone 513 ± 35 → 539 ± 35 ng/dL (+5.07%), estradiol 30.8 ± 3.5 → 26.4 ± 3.0 pg/mL (−14.16%), symptom score 2.5–3.0 → ~1.2, and 85% reporting no AEs. **Major reporting gaps:** the abstract omits sample size, dose, duration, control arm, p-values, and trial registration—strictly hypothesis-generating.
- **PMID 40853071** (*J Cosmet Dermatol*, Sep 2025; ISRCTN-19671217): 6-month multicenter assessor-blinded RCT (n = 225) evaluating multi-ingredient AGA-P (*S. repens*, *C. pepo* extract, L-cystine, vitamin C) + minoxidil/finasteride vs drugs alone ("great improvement": 36.5% vs 25%, p = 0.04).
- **PMID 39911983** (*Skin Appendage Disord*, Feb 2025): 6-month DB-RCT (n = 80, AGA/CTE) of multi-ingredient oral capsules (L-cystine, *S. repens*, *C. pepo*, *Pygeum africanum*, vitamins/micronutrients) showing +9.9 hairs/cm² at 3 months and +12.3 hairs/cm² at 6 months vs placebo; no moderate/severe AEs.

#### 3. Safety, Retractions & Excluded Pre-fetched Records
- **PMID 41956948** (*Regul Toxicol Pharmacol*, Aug 2026): Retraction notice for a 2017 *topical* sunprotective melatonin + PSO dermal formulation study; does not affect oral clinical trials.
- **PMID 43150938** (*JAAD Case Rep*, Dec 2026): Case report of severe allergic contact dermatitis to crookneck squash (*Cucurbita pepo*) — topical/dermal allergy only.
- Preclinical/non-oral/wrong-species hits excluded from tiering: **PMID 42551171** (rat/animal colchicine splenic injury), **PMID 42423014** (rat busulfan carriers), **PMID 42121545** (*C. moschata* oil chemistry), and **PMID 41839057** (in vitro nasal epithelial cells).
- *Search note:* External web search for FDA/EFSA notices hit a temporary HTTP 429 rate limit; PubMed screening showed no oral PSO hepatotoxicity, recall, or regulatory toxicity alert.

```json
{
  "new_pmids": [
    "43197375",
    "42525871",
    "40853071",
    "39911983"
  ]
}
```