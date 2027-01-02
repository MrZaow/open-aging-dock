<!-- task_key=evidence_refresh:otc:citrus_bergamot_phytosome:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) and regulatory web checks conducted on 2027-01-02 confirm that **Citrus Bergamot Phytosome** (OTC) remains accurately classified at **Tier 3**. *(Note: the pre-fetched feed hit HTTP 429; queries were executed directly against NCBI E-utilities.)*

#### 1. Context from Existing Core Evidence
- **PMID 42746152** (*Food Sci Nutr*, Sep 2026; Chambari et al.; PROSPERO CRD420251127505): Systematic review and meta-analysis of 9 RCTs (n = 615) showing favorable pooled WMDs on LDL-C (-39.53 mg/dL; 95% CI -53.46 to -25.60), TC (-44.69 mg/dL), TG (-52.47 mg/dL), HDL-C (+5.63 mg/dL), fasting glucose (-12.12 mg/dL), HOMA-IR (-0.38), SBP (-2.09 mmHg), and WC (-0.96 cm). Crucially, **6/9 trials were rated poor quality** (2 fair, 1 good), and **GRADE certainty was low to very low for all outcomes**—the authors explicitly caution against interpreting this as established clinical efficacy.
- **PMID 39682955** (*Foods*, Nov 2024; n = 64, 4 months, 150 mg/day standardized flavonoids): Modest standalone reductions in TC (-8.8%) and LDL-C (-11.5%), ox-LDL (-2.0%), and PON1 (+6.5%), with unchanged hepatic/renal markers.

#### 2. Newly Verified Human Evidence (2025–2026; `new_pmids`)
- **PMID 42592560** (*J Exp Pharmacol*, 2026; Yu et al.): First double-blind, placebo-controlled RCT in **108 East Asian adults** (4 months, 375 mg/day standardized *C. bergamia* extract providing 150 mg/day flavonoids). Modest **TC -7.3%** and **LDL-C -7.0%** reductions, with no clinically relevant changes in hepatic/renal biochemistry, weight, or blood pressure. *(Indexed with a publisher metadata quirk listing `Case Reports` alongside `Clinical Trial`, though abstract describes a 108-subject RCT.)*
- **PMID 41572527** (*Obes Rev*, Jul 2026; Pujia et al.; PROSPERO CRD42023465541): SR/MA of **11 RCTs** of *C. bergamia*-containing nutraceuticals (≥4 weeks). Significant pooled reductions in body weight (SMD -0.64; I² = 90%), BMI (SMD -0.85; I² = 90%), and waist circumference (SMD -0.41; I² = 49%), but **no significant effect** on waist-to-hip ratio or body fat percentage. High heterogeneity and inclusion of combination products limit causal inference.
- **PMID 40147213** (*Atherosclerosis*, Apr 2025): Negative/null double-blind RCT (n = 42, 4 months) testing a multi-ingredient formula containing 375 mg Bergavit40, 150 mg artichoke (Altilix), 1.8 g phytosterols, and 50 mg hydroxytyrosol. **No significant LDL-C effect vs. placebo** (adjusted mean difference -0.12 mmol/L; 95% CI -0.34 to 0.11; p = 0.307) and no change in ApoB, oxLDL, MDA, HbA1c, blood pressure, or safety markers.
- **PMID 42670966** (*J Med Food*, Dec 2026; Yündem & Seven Avuk): 12-week 3-arm RCT (n = 61 dyslipidemic adults). Diet + supplement (150 mg bergamot flavonoids + 800 mg plant sterols/day) outperformed single arms on TC (-19.8%), LDL-C (-23.3%), and TG (-29.7%; P < .05); ALT/AST remained unchanged.

#### 3. Other Notable Updates (Not Added to Cap of 4)
- **Phytosome-specific (`Vazguard™`) gap**: No new human RCT on the phytosomal formulation since 2021 (PMIDs 33188552, 35010984). The only new Vazguard study is *in vitro* (**PMID 42193436**, *Biomedicines*, May 2026), showing dose-dependent cAMP biosensor activity (0.31–5 mg/mL; ~60% of positive control GLP-1R agonist II) without DPP4 or GLUT4 effects—strictly hypothesis-generating.
- **Additional combinations/pilots**: Artichoke + bergamot RCTs (**PMID 38892519**, May 2024, n = 90; **PMID 38042043**, Feb 2024, n = 32) and a pilot athlete trial of BPF Gold + L-citrulline (**PMID 40218864**, Mar 2025, n = 90) were consistent with modest surrogate vascular/lipid effects and good short-term tolerability.
- **Retraction check**: **PMID 42347487** (*Pharmaceuticals*, Jun 2026) retracts a 2021 *murine* cadmium-injury study—unrelated to human efficacy or current atlas PMIDs.

#### 4. Safety & Regulatory Check
No FDA or EFSA hepatotoxicity/liver-injury alerts were identified for oral citrus bergamot or phytosome extracts; ALT/AST and renal markers remained stable across the 2024–2026 RCTs. FDA warning letters concern unapproved disease claims, and phototoxicity applies to dermal crude essential oil (bergapten), not standardized oral fruit extract. Caution remains warranted with CYP-metabolized co-medications such as statins.

#### 5. Rationale for Keeping Tier 3
Effect sizes in independent standalone RCTs are modest (-7% to -11.5% LDL-C), a 2025 combination RCT was null, existing meta-analytic certainty is low-to-very-low with high RoB/heterogeneity, no hard cardiovascular endpoints exist, and no new human phytosome RCT has been published. Neither an upgrade to Tier 2 nor a downgrade to Tier 4 is justified.

```json
{
  "new_pmids": [
    "42592560",
    "41572527",
    "40147213",
    "42670966"
  ]
}
```