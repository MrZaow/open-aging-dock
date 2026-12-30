<!-- task_key=evidence_refresh:otc:dihydrocapsiate:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed surveillance (`esearch`/`esummary`/`efetch`) and regulatory review through 2026 found **no new human randomized controlled trials testing isolated dihydrocapsiate (DHC)** and **no new EFSA or FDA safety alerts**. Existing Tier 3 placement remains well calibrated.

### 1. Direct Dihydrocapsiate Publications (2024–2026)
Querying `"dihydrocapsiate"[All Fields]` for 2024–2026 returned only two preclinical records:
- **PMID 42716229** (*Fitoterapia*, Oct 2026 — Chae et al.): In vitro study reporting that DHC enhances glucose uptake in differentiated myocytes, antagonizes rosiglitazone-induced adipogenesis without altering basal adipogenesis, activates PPARα and NRF2 (negligible PPARγ/LXR activity), and boosts AMPK phosphorylation. Mechanistic only; no human translation yet.
- **PMID 41145631** (*Sci Rep*, Oct 2025 — Andersohn et al.): Mouse study showing intraperitoneal capsinoids (capsiate + DHC mixture) induce TRPV1-dependent mild hypothermia (32–34 °C) via visceral vagal afferents, providing neuroprotection in experimental ischemic stroke. Non-oral, animal-only.

### 2. Broader Capsaicinoid / Capsinoid Meta-Analyses (2025–2026)
Three new systematic reviews/meta-analyses pooled capsaicinoids, capsinoids, and whole-pepper interventions (not DHC alone), so findings cannot be attributed directly to oral DHC:
- **Lipids — PMID 40939866** (*Diabetes Res Clin Pract*, Nov 2025; 12 RCTs): Lowered triglycerides (WMD −14.29 mg/dL, 95% CI −27.01 to −1.58, p = 0.028) and total cholesterol (WMD −9.97 mg/dL, 95% CI −17.41 to −2.52, p = 0.009) in overweight/obese adults; LDL-C and HDL-C were unaffected. Effects were stronger at ≥10 mg/day, ≥12 weeks, or elevated baseline lipids.
- **Exercise — PMID 41505853** (*Nutr Res*, Feb 2026): Acute supplementation yielded small ergogenic effects on resistance performance (SMD = 0.198, p = 0.001), aerobic time-to-exhaustion (SMD = 0.487, p = 0.016), and RPE (SMD = −0.183, p = 0.008), with no overall aerobic effect (SMD = 0.055, p = 0.554). Chronic training benefits were limited (1/3 resistance studies; 0/2 aerobic). This contrasts with the null pure-DHC crossover RCT **PMID 37440417** (12 mg acute dose).
- **Blood pressure/HR — PMID 42148967** (*Food Funct*, Jun 2026; 14 studies, 16 RCT arms): No overall effect on SBP (−0.34 mmHg, p = 0.642) or DBP (−0.38 mmHg, p = 0.205); minor ≥12-week DBP (−0.80 mmHg, p = 0.021) and HR (−1.53 bpm, p = 0.021) shifts judged unlikely clinically meaningful.

A 2024 resistance-training RCT of *capsiate* extract (12 mg/day, 10 weeks, n = 24; **PMID 38141553**) similarly reported no changes in adipose hormones, appetite, body composition, or strength.

### 3. Existing Anchor Evidence & Unlisted Pre-2024 Capsinoid RCTs
- Pure-DHC human RCTs remain modest/mixed: borderline chronic RMR increase at 3 mg/day but not 9 mg/day (**PMID 20826626**, n = 78); post-prandial energy expenditure rise normalized to FFM on a VLCD at 9 mg/day without resting metabolic rate protection (**PMID 20925950**, n = 33); null aerobic exercise EE/fat oxidation (**PMID 35875695**, n = 24) and null neuromuscular performance (**PMID 37440417**, n = 25).
- Meta-analysis **PMID 36513480** (13 trials, n = 838) found no overall anthropometric benefit for capsinoids.
- Two pre-2024 CH-19 Sweet capsinoid RCTs not in `current_pmids` (**PMID 32887379**, n = 40, BAT vascular density +5.8 vs +1.0 µM, overall REE NS; **PMID 31947529**, n = 69, reduced adiposity and improved PA only in inactive subgroup) are consistent with Tier 3.

### 4. Safety & Regulatory Status
No 2024–2026 EFSA or FDA safety alerts were identified. EFSA's 2012 opinion (**PMID 42016072**, NOAEL 300 mg/kg bw/day in rats; adult/elderly P97.5 intake ~34 mg/day) and EU Novel Food Decision 2012/726/EU remain the baseline. Unlike capsaicin (CYP3A4 IC50 21.5 µmol/L), DHC did not inhibit CYP3A4 below 100 µmol/L (**PMID 20388821**).

### Recommended `new_pmids`
`42716229`, `40939866`, `41505853`, `42148967` capture the most relevant verified 2025–2026 literature without altering the Tier 3 rating.

```json
{
  "new_pmids": [
    "42716229",
    "40939866",
    "41505853",
    "42148967"
  ]
}
```