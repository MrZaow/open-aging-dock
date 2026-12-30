<!-- task_key=evidence_refresh:otc:anserine_beta_alanyl_1_methyl_l_histidine:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Scope & Verdict
**Verdict: `CONFIRMED` (retain Tier 3, OTC).**  
A live NCBI PubMed audit (`esearch`/`esummary`/`efetch`, 2024–2026) and web screening for regulatory safety alerts (FDA/EFSA) found **no newly published standalone human RCT** of isolated anserine and **no human or regulatory safety alert** that would justify upgrading or downgrading the current Tier 3 rating.

### Pre-Fetched PubMed Triage (2024–2026)
- **Already indexed (`42123986`, *Nutrients*, Apr 2026):** Meta-analysis of 13 studies (12 RCTs, 1 single-arm; 58% of RCTs rated "some concerns" on RoB 2.0) confirming **low strength of evidence** (GRADE) that L-carnosine combined with anserine or antioxidants slows cognitive decline: WMS-LM2 pooled net change 1.70 (95% CI 0.19, 3.2; I² = 58.3%, 3 RCTs from a single research team), MMSE 0.62 (95% CI 0.23, 1.01; I² = 21.3%), and non-significant WMS-LM1 (0.76; 95% CI −0.18, 1.71).
- **Preclinical nanoparticle paper (`43175651`, *Polymers*, Nov 2026):** Anserine-loaded chitooligosaccharide nanoparticles (ANSCOSNPs) showed concentration-dependent developmental toxicity in zebrafish embryos (LC50 37.8 mg/L; approx. 95% CI 29.1–49.1 mg/L at 120 hpf). Because this evaluates a chitosan/Pluronic/sulfate nanoparticle formulation in zebrafish, it does **not** represent a human safety signal for free oral anserine.
- **Excluded noise:** Battery materials (`43229704`), beef/cattle nutrition (`43063654`, `42986106`), heated-meat food chemistry (`42341666`), unrelated energy-drink trial (`42180830`), and pes anserine knee-ultrasound review (`41831592`).

### Newly Verified Human & Evidence-Synthesis Records (`new_pmids`)
1. **`38545720` (*Nutr Rev*, Feb 2025 — SR/MA, PROSPERO CRD42017075354):** Pooled 18 RCTs (n = 776) of mixed histidine-containing dipeptides (HCDs: anserine/carnosine, L-carnosine, β-alanine). Reported reduced BDI depression scores (−0.79; 95% CI −1.24, −0.35; moderate certainty GRADE) and higher SF-36 QoL (0.65; 95% CI 0.00, 1.30; low certainty), with small samples, short follow-up, and moderate-to-high risk of bias.
2. **`38086332` (*Nutr Rev*, Dec 2024 — SR/MA):** Pooled 9 trials (n = 350) of carnosine/HCDs showing reductions in CRP (WMD −0.97 mg/L; 95% CI −1.59, −0.36), TNF-α (−3.60 pg/mL; 95% CI −7.03, −0.18), and MDA (−0.34 μmol/L; 95% CI −0.56, −0.12), plus increased CAT (+4.48 U/mL; 95% CI 2.43, 6.53); no significant effect on IL-6, adiponectin, GSH, SOD, or TAC.
3. **`40077698` (*Nutrients*, Feb 2025 — Narrative Review):** Reviewed anserine, balenine, and ergothioneine for exercise performance; notes anserine may support performance and reduce fatigue in quick, repetitive activities, but study heterogeneity and limitations preclude confirming ergogenic efficacy.
4. **`42457037` (*Am J Clin Nutr*, Sep 2026 — Scoping Review):** Synthesized 32 human trials (2014–2024, adults ≥60 y) targeting cerebral glucose metabolism; characterizes anserine/carnosine evidence for verbal memory and executive function (particularly ≥70 y and *APOE* carriers) as limited.

### Other Notable Preclinical / Observational Context
- `40523653` (*Obes Rev*, Nov 2025): Scoping review (121 studies, predominantly preclinical) calls for adequately powered human RCTs in obesity/T2D.
- `42385859` (*J Hepatol*, Nov 2026), `40107203` (*EBioMedicine*, Apr 2025), and `42942048` (*Int J Mol Sci*, Oct 2026): Translational mouse/computational studies with observational human cohort links (cirrhosis immunity, sepsis/methylglyoxal, diabetic kidney disease)—hypothesis-generating rather than interventional human evidence.

### Conclusion
Existing Tier 3 calibration remains accurate: human signals rely largely on mixed anserine/carnosine formulations and small short-term RCTs from limited research groups, with low-to-moderate certainty and no standalone anserine safety alert.

```json
{
  "new_pmids": [
    "38545720",
    "38086332",
    "40077698",
    "42457037"
  ]
}
```