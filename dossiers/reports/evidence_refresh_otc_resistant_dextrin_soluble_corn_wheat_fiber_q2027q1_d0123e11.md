<!-- task_key=evidence_refresh:otc:resistant_dextrin_soluble_corn_wheat_fiber:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 3 retained)

A 90-day PubMed watch (`esearch`/`esummary`/`efetch`) and regulatory safety scan (2025–2026) confirm that **Tier 3** remains the appropriate evidence grade for resistant dextrin (soluble corn/wheat fiber, OTC). New human trials broaden plausible surrogate benefits (LDL-C, executive-function reaction time, pediatric bone accrual, stool regularity in blends) and replicate selective *Parabacteroides* enrichment, while tempering expectations for glycemic consistency and showing no hard-endpoint longevity data or new safety signals.

### Baseline Evidence Anchor (already in `current_pmids`)
- **PMID 41787416** (*Nutr J*, Mar 2026; 13 RCTs, n=952): Resistant dextrin reduced FBG (WMD −0.15 mmol/L; 95% CI −0.30 to −0.00; P=0.049; I²=77.5%) and HOMA-IR (WMD −0.51; 95% CI −0.93 to −0.09; P=0.02; I²=25.2%; 7 trials, n=332), while HbA1c (−0.18%, P=0.07) and fasting insulin (P=0.29) were non-significant.
- **PMID 40346635** (*BMC Nutr*, May 2025; 4 T2D RCTs, n=260): Reduced HbA1c (WMD −0.30%; P=0.02; I²=0%); FBS and insulin were non-significant.
- **PMID 40167751** (*Eur J Nutr*, Apr 2025; n=78, 8 wk, 40 g/d NUTRIOSE): Improved 24 h glucose homeostasis.
- **PMID 42245546** (*Front Nutr*, 2026; n=124 men, 4 wk, 15 g/d NUTRIOSE): Increased *Parabacteroides* (5.5% vs 1.4%, P<0.0001) and *P. distasonis* (2.6% vs 0.5%, P<0.0001) across low- and high-fiber diets, with no effect on fecal pH, SCFAs, IgA, or stool frequency/consistency.

### Key New Verified Studies Added to `new_pmids`
- **PMID 42829185** (Cheng Q et al., *Diabetes Res Clin Pract*, Dec 2026 — systematic review & meta-analysis): Corn-derived dietary fibers (including soluble corn fiber and resistant starch; searched through May 2026) reduced TC (WMD −7.93 mg/dL; 95% CI −14.00 to −1.86) and LDL-C (WMD −8.82 mg/dL; 95% CI −14.31 to −3.33), with **no significant pooled effects** on glycemic control, other lipids, anthropometrics, blood pressure, or CRP (all P>0.05). Because resistant starch was pooled with soluble corn fiber, this supports modest adjunct lipid benefit while arguing against upgrading glycemic claims.
- **PMID 41825740** (Alvarado DA et al., *J Nutr*, May 2026 — double-blind crossover RCT, NCT05066425; n=42, healthy adults 45–75 y; 18 g/d SCF × 4 wk): Improved flanker reaction times (congruent β=−9.8 ms, FDR P=0.01; incongruent β=−14.2 ms, FDR P=0.003) and enriched *Parabacteroides* (~4-fold, FDR P<0.001; *P. distasonis* confirmed to ferment SCF in vitro). Mediation analyses did **not** confirm a direct microbiota-to-cognition pathway (moderation only).
- **PMID 41936980** (Palacios C et al., *Am J Clin Nutr*, Jun 2026 — MetA-Bone 1-year RCT, NCT02916862; n=177 randomized, 151 completers, 9–14 y; 12 g/d SCF): Increased 1-year whole-body BMC (+216.3 ± 138.3 g / 18.8% vs +139.9 ± 84.0 g / 12.9%, adjusted P<0.05) and BMD in **girls only**; null in boys and when added to 600 mg/d calcium. Pediatric population limits adult longevity transferability.
- **PMID 42369644** (Di Minno A et al., *Food Sci Nutr*, Jun 2026 — double-blind RCT; n=54 adults with functional constipation, 28 d): Multi-fiber blend MNS-36 (wheat resistant dextrin + pectin + citrus insoluble + oat fibers) improved bowel movements (β=2.43 ± 0.23, P<0.001), normalized Bristol scores from week 2 (P≤0.008), and reduced bloating, distension, heaviness, and flatulence with zero adverse events (confounded by co-formulated fibers).

### Additional Verified Context & Excluded Items
- **Additional trials (not in 4-PMID cap):** Acute exploratory study (**PMID 42280385**, *Nutrients*, May 2026) showed enhanced subjective satiety (30–180 min) with resistant maltodextrin but stronger postprandial glucose/GLP-1 modulation with allulose/1-kestose; SCF + fish oil crossover (**PMID 40754387**, *Am J Clin Nutr*, Aug 2025; n=30, 50–75 y) and konjac + resistant maltodextrin open-label crossover (**PMID 43180239**, *Benef Microbes*, Dec 2026; n=27) are confounded by co-interventions.
- **Upcoming watch trigger:** PRECODE protocol (**PMID 42022545**, *Front Nutr*, 2026; NCT06433037; n=164 older adults 60–79 y with SCD+, 26 wk; BOLD fMRI working-memory primary endpoint) compares resistant dextrin against inulin, seaweed polysaccharide, and placebo — reassess tier upon readout.
- **Excluded pre-fetched records:** Food-processing studies (**PMID 42354413**, **41271338**), unrelated botanical extracts (**PMID 41228506**), and non-specific fermented corn starch review (**PMID 40948673**).

### Safety & Regulatory Watch
A targeted PubMed adverse-event query (2024–2027) returned **0 hits**, and web regulatory checks identified **no active FDA or EFSA safety alerts, recalls, or toxicity warnings** for resistant dextrin, soluble corn fiber, or wheat dextrin. Recent human RCTs (12–40 g/d) report high gastrointestinal tolerance with no serious adverse events.

### Rationale Against Tier Change
- **Not upgraded to Tier 2:** Cognitive RCT is small (n=42) and short (4 wk) with null mediation; bone benefit is pediatric and sex-specific; corn-derived fiber meta-analysis pools resistant starch and shows null glycemic/inflammatory effects; hard clinical longevity endpoints remain absent.
- **Not downgraded to Tier 4:** Pooled glycemic improvements in RD-specific meta-analyses remain modestly positive, lipid-lowering evidence emerged, *Parabacteroides* enrichment replicated independently across two RCTs, and safety remains favorable.

```json
{
  "new_pmids": [
    "42829185",
    "41825740",
    "41936980",
    "42369644"
  ]
}
```