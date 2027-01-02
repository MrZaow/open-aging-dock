<!-- task_key=evidence_refresh:otc:bergamot_phytosome_citrus_bergamia:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Verdict Rationale — Tier 3 CONFIRMED
A live NCBI PubMed search covering 2024-01-01 to 2027-01-05 (plus regulatory web verification) supports keeping **Bergamot Phytosome (*Citrus bergamia*)** at **Tier 3**. No new standalone human RCT of the phospholipid-formulated phytosome (Vazguard™) appeared in 2024–2026, and no hard cardiovascular outcome trials exist. Newly indexed standardized-extract trials and a 2026 body-composition meta-analysis remain consistent with modest surrogate biomarker effects, counterbalanced by null findings and very-low-to-low GRADE certainty.

### 2. Baseline Anchor Already Cited (`current_pmids`)
- **PMID 42746152** (*Food Sci Nutr*, Sep 2026; systematic review & meta-analysis, 9 RCTs, n = 615): Already included in `current_pmids`. Reported statistically significant pooled changes in LDL-C (−39.53 mg/dL), total cholesterol (−44.69 mg/dL), triglycerides (−52.47 mg/dL), glucose (−12.12 mg/dL), HOMA-IR (−0.38), insulin (−2.93 IU/L), SBP (−2.09 mmHg), waist circumference (−0.96 cm), and HDL-C (+5.63 mg/dL). Crucially, risk of bias was poor in 6 trials, fair in 2, and good in 1; **GRADE certainty was low to very low for every outcome**, with authors cautioning against interpreting results as established clinical efficacy.

### 3. Key New 2024–2026 Evidence (`new_pmids`)
- **PMID 41572527** (*Obes Rev*, Jul 2026; SR/meta-analysis, 11 RCTs, PROSPERO CRD42023465541): Nutraceuticals containing *C. bergamia* reduced body weight (SMD −0.64; 95% CI −1.15 to −0.13; p = 0.01; I² = 90%), BMI (SMD −0.85; p = 0.0008; I² = 90%), and waist circumference (SMD −0.41; p = 0.001; I² = 49%), with no significant effect on other body composition indices. Extreme heterogeneity (I² = 90%) limits precision.
- **PMID 42592560** (*J Exp Pharmacol*, 2026; DB-RCT, n = 108 East Asian adults, 4 months): First reported double-blind trial outside Caucasian cohorts; 375 mg/day standardized extract (150 mg/day flavonoids) lowered TC by 7.3% and LDL-C by 7.0% without clinically relevant hepatic, renal, weight, or BP safety changes.
- **PMID 40147213** (*Atherosclerosis*, Apr 2025; DB-RCT, n = 42, 4 months): Important null finding. A combination containing 375 mg Bergavit40™, 150 mg Altilix™, 1.8 g phytosterols, and 50 mg Hydrovas10™ did not significantly lower LDL-C vs. placebo (adjusted MD −0.12 mmol/L; 95% CI −0.34 to 0.11; p = 0.307) or improve secondary lipid/oxidative markers.
- **PMID 39682955** (*Foods*, Nov 2024; DB-RCT, n = 64, 4 months): Standardized bergamot extract (150 mg/day flavonoids) reduced TC by 8.8%, LDL-C by 11.5%, and ox-LDL by 2.0%, increased PON1 by 6.5%, and showed a trending +5.5% HDL-C shift; hepatic and renal markers were unchanged.

### 4. Additional Context & Safety Watch
- **Other 2024–2026 studies:** Combination trials showed lipid/vascular benefits with artichoke + bergamot (PMID 38892519, *Nutrients* 2024, n = 90) and bergamot + plant sterols ± diet (PMID 42670966, *J Med Food* 2026, n = 61; AST/ALT unchanged), while a bergamot-based beverage (≤25% juice) showed no between-group cardiometabolic benefit in healthy adults (PMID 38767145, *Food Funct* 2024, n = 45). A 2026 MASLD network meta-analysis (PMID 42597704) noted lower AST with bergamot + artichoke (MD −17.83). A May 2026 *in vitro* study of Vazguard™ (PMID 42193436, *Biomedicines*) suggested GLP-1R-associated cAMP signaling (~60% of agonist II) without DPP4 or GLUT4 effects, remaining purely preclinical. Pilot data also examined BPFG + L-citrulline in athletes (PMID 40218864, *Nutrients* 2025).
- **Safety / Regulatory:** No 2024–2026 PubMed hepatotoxicity/DILI case reports and no FDA safety alerts, recalls, or new EFSA hazard warnings were identified for oral *C. bergamia* extracts; recent RCTs consistently report unchanged hepatic and renal safety markers.

**Conclusion:** Keep Tier 3 unchanged and append the four highest-priority newly verified PMIDs (`41572527`, `42592560`, `40147213`, `39682955`) to refine generalizability, body-composition synthesis, and null-trial balance.

```json
{
  "new_pmids": [
    "41572527",
    "42592560",
    "40147213",
    "39682955"
  ]
}
```