<!-- task_key=evidence_refresh:otc:piceatannol_passion_fruit_seed_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed surveillance (`esearch`, `esummary`, `efetch`) across 2024–early 2027 (plus targeted safety queries without date restriction) confirms that **Tier 3** remains appropriate for **Piceatannol (Passion Fruit Seed Extract)** (OTC). The pre-fetched 429 error on recent hits was resolved directly via throttled E-utilities queries.

### 1. Human Clinical Trials & Meta-Analyses
No new standalone human RCT or meta-analysis on passion fruit seed extract or isolated piceatannol was found beyond the clinical studies already indexed in `current_pmids`:
- **Already cited positive/mechanistic RCTs**: `42131241` (2026, *Front Nutr*; UMIN000056580; 86 enrolled / 82 analyzed Japanese women aged 30–59; 10 mg/day passion fruit seed-derived piceatannol for 8 weeks improved facial stratum corneum hydration and wrinkle grades vs placebo), `38792610` (2024, *Life (Basel)*; 100 mg/day for 2 weeks upregulated SIRT1 in human whole blood), plus earlier trials `29057795` (2017, *Nutrients*) and `29491276` (2018, *J Nutr Sci Vitaminol (Tokyo)*).
- **Already cited null short-term crossover studies**: `41508641` (2025 Dec, *Phys Act Nutr*; n=8 young healthy men, 10 mg/day × 7 days: no improvement in endothelial function at rest or post-exercise) and `40777816` (2025 Jul, *J Clin Biochem Nutr*; n=8 physically active men, 10 mg/day × 7 days: no effect on fat metabolism at rest, during, or after 60 min exercise at 30% VO2max).
- **New adjacent multi-ingredient RCT (`41305713`, 2025 Nov, *Medicine (Baltimore)*)**: 90-day double-blind, placebo-controlled trial (n=96 obese participants) testing *Cyperus rotundus* extract (500 mg twice daily, standardized to 6–8% stilbenes: scirpusin A, scirpusin B, and piceatannol) combined with piperine (5 mg twice daily) alongside diet and exercise. Reported significant reductions in body weight, BMI, waist/hip circumference, improved lipid profiles and ApoB-100 vs placebo, with no adverse events and normal lab parameters. Because it combines multiple stilbenes plus piperine in a different botanical matrix, it cannot justify upgrading isolated passion fruit seed piceatannol.

### 2. Reviews & Preclinical Longevity Signals
- **Translational review (`42074094`, 2026 Apr, *Int J Mol Sci*)**: Synthesizes *Passiflora edulis* seed-waste piceatannol for skin aging and explicitly concludes that human clinical data remain limited and methodologically inconsistent, recommending standardization (e.g., ≥0.3% w/w piceatannol) and biomarker-correlated trials. This directly supports retaining Tier 3.
- **Senotherapeutic murine study (`42448671`, 2026 Jul, *Cell Death Discov*)**: In a sublethal X-ray radiation-induced murine mild-aging model, oral piceatannol reduced circulating SASP factors (IGFBP4, IGFBP5, IGFBP7), renal/cardiac senescent cell burden (p53/p21), CD68+ inflammatory foci, and fibrotic remodeling, improving motor coordination and spatial memory without detectable toxicity. Preclinical only.
- **Other notable 2026 preclinical items (not added to cap of 4)**: `43227630` (2026 Dec, *Int Immunopharmacol*; attenuated age-related thymic involution via Keap1/Nrf2/ARE in aged mice), `42265708` (2026 Jun, *Biol Direct*; thoracic aortic aneurysm progression via STK33), and published erratum `42884186` (2026 Sep, *Int J Mol Sci*, correcting Ambrosino et al. 2025 senolysis report).

### 3. Safety, Drug Interactions & Regulatory Watch
- **No new human safety alerts**: PubMed searches returned zero human DILI case reports, serious adverse-event signals, or PubMed-indexed FDA/EFSA safety warnings. Preclinical data in alcohol-induced liver injury (`40885093`, 2025 Nov, *Int Immunopharmacol*) show hepatoprotective rather than hepatotoxic signaling.
- **Existing interaction flag**: `32446839` (2020, *Toxicol In Vitro*, already cited) remains the key mechanistic caution (in vitro inhibition of human UGT enzymes).
- **New endocrine review (`41482630`, 2026 Apr, *J Appl Toxicol*)**: Summarizes preclinical/in vitro steroidogenic effects of grape polyphenols including piceatannol (inhibition of ovarian granulosa/thecal cell progesterone, estradiol, and androstenedione; stimulation of adrenal cortical aldosterone/progesterone alongside inhibition of cortisol and testosterone). Preclinical mechanistic watchpoint rather than a clinical toxicity alert.
- **Search limitation**: Live web search returned HTTP 429 quota exhaustion during this run, so non-PubMed regulatory portals (e.g., EFSA OpenEFSA, FDA GRAS/CAERS) were not directly polled.

### Recommendation
Keep **Tier 3** and append the 4 verified PMIDs (`41305713`, `42448671`, `42074094`, `41482630`). Re-evaluate only if larger multi-center, longer-duration (>12 weeks) RCTs using standardized isolated passion fruit seed piceatannol replicate metabolic, vascular, or aging-biomarker benefits in humans.

```json
{
  "new_pmids": [
    "41305713",
    "42448671",
    "42074094",
    "41482630"
  ]
}
```