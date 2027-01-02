<!-- task_key=evidence_refresh:otc:pentadecanoic_acid_c15_0:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 4)

Because the pre-fetched PubMed feed returned HTTP 429, NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) was queried live for both the 6 indexed PMIDs and 2024–2027 human trials, meta-analyses, mechanistic breakthroughs, and safety reports on pentadecanoic acid (C15:0). Overall evidence remains preliminary and justifies **keeping Tier 4**—there are still no large, long-term independent human RCTs demonstrating causal clinical-event benefits, and no new human safety alerts warranting a downgrade.

### Newly Verified PubMed Records (`new_pmids`)

- **PMID `38035997` (*Am J Clin Nutr*, 2024 Mar — TANGO RCT, NCT05259475):** 12-week double-blind parallel RCT in 88 Chinese women with NAFLD randomized to an Asian-adapted Mediterranean diet with C15:0 (n=31), diet without C15:0 (n=28), or habitual diet control (n=29). Both diet arms reduced weight (5.3% and 4.5% vs 2.1%) and liver PDFF (−33% and −30% vs −10%) vs control; C15:0 supplementation produced additional LDL-cholesterol lowering and increased *Bifidobacterium adolescentis* abundance. Although important to index (published before `39069269`), it is a short-term diet-adjunct trial with surrogate endpoints and does not lift C15:0 out of Tier 4.
- **PMID `42181198` (*Front Endocrinol*, 2026 — PROSPERO CRD420250649341):** Umbrella review and updated meta-analyses of prospective observational cohorts (13 meta-analyses, 133 articles, 1,226,322 participants). Reported an inverse association between C15:0 and incident type 2 diabetes (RR = 0.82, 95% CI: 0.73–0.92), consistent with existing indexed biomarker meta-analyses (`30303968`, `31052447`, `36046138`), without establishing causality.
- **PMID `42844473` (*Nature*, 2026 Dec):** High-impact mechanistic/preclinical study showing gut-microbial *Bacteroides uniformis* produces C15:0, which directly inhibits HMG-CoA reductase, upregulates hepatic LDL receptors, and cuts atherosclerotic plaque burden by ~50% in mice; circulating C15:0 was also markedly depleted in patients with dyslipidemia. Mechanistically congruent with the LDL-C signal in TANGO (`38035997`), yet still preclinical for intervention efficacy.
- **PMID `40436701` (*Nutr Metab Cardiovasc Dis*, 2025 Sep — NCT02961179):** 6-week randomized crossover dairy-intake trial (n=27). Plasma phospholipid C15:0 and C17:0 rose after high dairy intake (>4 servings/day), confirming C15:0 tracks dairy consumption, whereas only C17:0 (not C15:0) correlated inversely with diastolic BP.

### Alignment With Currently Indexed Evidence

- **Indexed RCT `39069269` (*J Nutr*, 2024 Sep, NCT04947176):** Remains the only standalone placebo-controlled supplementation RCT (200 mg/day × 12 weeks, n=30 young adults with overweight/obesity); raised plasma C15:0 (+1.88 μg/mL vs placebo, P=0.003) with no significant adverse events and post-hoc liver-enzyme/hemoglobin shifts above >5 μg/mL.
- **Indexed cohorts & MR `41743064` (*Front Nutr*, 2026):** CARDIA (n=3,196) and ARIC (n=3,889) showed modest inverse associations with SBP/DBP and 10-year hypertension (HR = 0.86), null associations with incident CVD and cardiac echo parameters, and **no evidence of causality** on two-sample Mendelian randomization—reinforcing caution against upgrading the tier.
- **Contextual reviews:** Recent reviews (`41378251`, *World J Biol Chem* Dec 2025; `39395658`, *Biochimie* Dec 2024) emphasize pleiotropic PPARα/δ, AMPK, mTOR, and HDAC6 mechanisms while agreeing that prospective clinical outcome data and "essentiality" claims remain unproven.

### Safety & Regulatory Watch

No new 2024–2026 human adverse-event signals, FDA warnings, or EFSA safety alerts were identified. Preclinical caveats—mild maternal glucose intolerance in offspring/maternal modeling (`39434548`, already indexed) and ER-sheet lipotoxicity under excess C15:0 exposure in fission yeast (`40424131`, *PNAS* Jun 2025)—warrant continued monitoring rather than a tier change. Regulatory flavoring status (FEMA GRAS No. 4334; JECFA no safety concern at flavoring intakes) remains unchanged.

### Reassessment Trigger

Consider upgrading above Tier 4 only if adequately powered, longer-duration (>24-week), independent human RCTs replicate clinically meaningful cardiometabolic, LDL-C, or liver-histology outcomes beyond dairy confounding.

```json
{
  "new_pmids": [
    "38035997",
    "42181198",
    "42844473",
    "40436701"
  ]
}
```