<!-- task_key=evidence_refresh:otc:pumpkin_seed_oil_cucurbita_pepo:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 Confirmed (`pumpkin_seed_oil_cucurbita_pepo`)

Live NCBI PubMed E-utilities verification (`esearch`, `esummary`, `efetch`, 2024–2027) supports **confirming Tier 3** for OTC Pumpkin Seed Oil (*Cucurbita pepo*). No newly published standalone oral RCT or human safety alert alters the current clinical profile or warrants re-tiering.

### Baseline Evidence Already Tracked (`current_pmids`)
- **BPH meta-analysis (`43018017`, 2026, *Acta Cir Bras*)**: 8 RCTs (n = 2,170 men). Versus placebo, *C. pepo* yielded only a small sub-clinical IPSS reduction at 3 months (MD −0.62, 95% CI −1.15 to −0.09), not maintained at 6 months; no difference vs alpha-blockers (1.91, 95% CI −0.24 to 4.07); fewer adverse events vs alpha-blockers in one head-to-head trial (OR 0.21, 95% CI 0.07–0.63). Certainty was low to very low; equivalence not established.
- **AGA network meta-analysis (`41561175`, 2025, *Front Nutr*)**: 19 RCTs (n = 1,658). PSO improved hair density vs placebo and ranked favorably on blinded physician assessments, with good tolerability; authors called for larger high-quality RCTs.
- **Hyperlipidemia RCT (`42955537`, 2026 Oct, *Ir J Med Sci*, NCT07123844)**: 107 randomized, 89 completed (30 g/d seeds n = 29, 15 g/d PSO n = 33, control n = 27) over 4 weeks on a low-cholesterol diet. Triglycerides fell within the seed/PSO arms, but between-group differences were not statistically significant.

### Newly Identified Human RCTs (`new_pmids`, Multi-Ingredient Blends)
Three randomized hair-loss trials incorporating *C. pepo* were identified outside `current_pmids`. All test **combination formulas**, preventing attribution of efficacy to pumpkin seed oil alone:
- **`43197375` (2026 Dec 16, *Dermatol Ther (Heidelb)*, Morgado-Carrasco et al., NCT07358403 — retrospectively registered)**: 24-week double-blind placebo-controlled RCT (n = 264; 84.1% women, mean age 44.7 ± 12.2 yr) evaluating *Serenoa repens*, *C. pepo*, *Humulus lupulus*, *Boswellia serrata*, vitamins, and micronutrients. Placebo-adjusted total hair density change at 24 weeks was +8.26 hairs/cm² (95% CI 3.97–12.54, p < 0.001) for capsules (AGA +10.50, p < 0.001; CTE +6.02, p = 0.074) and +7.85 hairs/cm² (95% CI 3.96–11.73, p < 0.001) for the drinkable format; no serious adverse events.
- **`40853071` (2025 Sep, *J Cosmet Dermatol*, Milani & Alfano, ISRCTN-19671217)**: 6-month multicenter randomized assessor-blinded trial (n = 225 AGA/FAGA) comparing AGA-P (*S. repens*, *C. pepo* extract, L-cystine, vitamin C) plus standard drug (n = 106) vs drug alone (n = 119); great improvement 36.5% vs 25% (p = 0.04).
- **`39911983` (2025 Feb, *Skin Appendage Disord*, Piquero-Casals et al.)**: 6-month double-blind placebo-controlled RCT (n = 80, ages 18–60, CTE/AGA) using L-cystine, *S. repens*, *C. pepo*, *Pygeum africanum*, and micronutrients; hair density rose +9.9 hairs/cm² (3 mo) and +12.3 hairs/cm² (6 mo) vs placebo, with no moderate/severe adverse events.

### Other Pre-Fetched Records, Integrity & Safety Watch
- **Low-certainty hormonal report (`42525871`, 2026 Nov–Dec, *J Am Nutr Assoc*, Jayaraj & Thankam)**: Reports PSO in early-stage male gynecomastia (ages 18–50) with testosterone 513 ± 35 to 539 ± 35 ng/dL (+5.07%), estradiol 30.8 ± 3.5 to 26.4 ± 3.0 pg/mL (−14.16%), symptom scores 2.5–3.0 to ~1.2, and 85% reporting no adverse effects. Omitted from `new_pmids` because the abstract lacks sample size, exact dose, duration, control arm, blinding, and trial registration (and contains editing artifacts).
- **Retraction notice (`41956948`, 2026 Aug, *Regul Toxicol Pharmacol*)**: Retracts PMID `28694170` (2017 dermal sunprotective formulation combining melatonin + PSO). Not in `current_pmids` and unrelated to oral OTC supplementation; logged for literature-integrity awareness.
- **Safety / Allergenicity**: No oral hepatotoxicity, bleeding, drug-interaction, or FDA/EFSA/EMA warning surfaced in PubMed (2023–2027). Pediatric IgE-mediated pumpkin **seed** allergy/anaphylaxis case reports (`42343505`, `41078333`) reflect whole-seed protein allergenicity rather than refined oral oil.
- **Preclinical / non-clinical (excluded from tiering)**: `42551171` (rat splenic injury model), `41839057` (in vitro nasal epithelial cells), `42423014` (fluted pumpkin seed oil busulfan carrier in rats), and `42121545` (commercial *C. moschata* oil characterization).

*Methodology note: Live web search returned HTTP 429 during this check; verification relied on direct NCBI PubMed E-utilities queries.*

```json
{
  "new_pmids": [
    "43197375",
    "40853071",
    "39911983"
  ]
}
```