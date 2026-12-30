<!-- task_key=evidence_refresh:otc:bergamot_polyphenolic_fraction_phytosome:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh — Bergamot Polyphenolic Fraction Phytosome (Q4 2026, OTC)

**Verdict: CONFIRMED (Tier 3 retained)**

The automated 2024–2026 pre-fetch returned zero phytosome-specific records. Live NCBI PubMed searches (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`; 2024-01-01 to 2026-12-31) identified **15 records** matching BPF/phytosome terms, **13 records** for *Citrus bergamia* RCTs/meta-analyses, and **11 records** matching safety/adverse-event terms (no hepatotoxicity case reports or phytosome-specific monotherapy RCTs).

#### 1. Existing Anchor Check (Already in `current_pmids`)
- **PMID 42746152** (*Food Sci Nutr*, Sep 2026; PROSPERO CRD420251127505) — Systematic review & meta-analysis of 9 RCTs (n=615). Significant pooled reductions in LDL-C (WMD −39.53 mg/dL), TC (−44.69 mg/dL), TG (−52.47 mg/dL), glucose (−12.12 mg/dL), HOMA-IR (−0.38), insulin (−2.93 IU/L), SBP (−2.09 mmHg), and waist circumference (−0.96 cm), plus HDL-C +5.63 mg/dL. **Crucially, 6/9 trials were rated poor quality** (2 fair, 1 good), and GRADE certainty was **low to very low** across all outcomes; authors caution these results do not establish clinical efficacy.
- Phytosome-specific human RCTs remain **30501605** (2019), **33188552** (2021), and **35010984** (2021, phytosome + artichoke), plus **35631240** (2022).

#### 2. Newly Verified Human Studies Added (`new_pmids`)
None specifically evaluated BPF Phytosome (Vazguard) monotherapy, so they expand context without upgrading Tier 3:
- **PMID 41572527** (*Obes Rev*, Jul 2026; PROSPERO CRD42023465541) — SR/MA of 11 RCTs on body composition in adults: significant decreases in body weight (SMD −0.64; 95% CI −1.15 to −0.13; p=0.01; I²=90%), BMI (SMD −0.85; 95% CI −1.35 to −0.35; p=0.0008; I²=90%), and waist circumference (SMD −0.41; 95% CI −0.65 to −0.16; p=0.001; I²=49%), with no effect on other body composition endpoints. High heterogeneity and pooling of mixed multi-ingredient formulas limit certainty.
- **PMID 39682955** (*Foods*, Nov 2024) — 4-month DB-RCT (n=64, high cholesterol, 150 mg/day standardized *C. bergamia* flavonoids, non-phytosome): TC −8.8%, LDL-C −11.5%, HDL-C +5.5% (trend), ox-LDL −2.0%, PON1 +6.5%. Hepatic and renal blood markers remained unchanged.
- **PMID 38892519** (*Nutrients*, May 2024) — 12-week DB-RCT (n=90, suboptimal cholesterol, dry artichoke + bergamot extract blend): significant vs-placebo improvements in TC, LDL-C, non-HDL-C, TG, fatty liver index, hs-CRP, and endothelial reactivity (all p<0.05).
- **PMID 42670966** (*J Med Food*, Dec 2026) — 12-week 3-arm RCT (n=61, dyslipidemia, 150 mg bergamot flavonoids + 800 mg plant sterols/day ± diet): combined diet + supplement achieved greater reductions in TC (−53.9 mg/dL; −19.8%), LDL-C (−42.6 mg/dL; −23.3%), and TG (−57.2 mg/dL; −29.7%) vs single-modality arms (p<0.05). ALT/AST remained unchanged.

#### 3. Additional Screened Literature (Context Only)
- **PMID 38767145** (*Food Funct*, Jun 2024): Null 12-week RCT (n=45 healthy adults) using a diluted bergamot-based beverage (≤25% juice) — no between-arm biomarker difference vs control; confirms formulation/population dependence.
- **PMID 40218864** (*Nutrients*, Mar 2025): 3-month pilot RCT (n=90 cyclists) of BPF Gold + L-citrulline combination on NO/RHI and VO2 max.
- **PMID 42193436** (*Biomedicines*, May 2026): *In vitro* study of Vazguard™ showing dose-dependent (0.31–5 mg/mL) GLP-1R-associated cAMP signaling (~60% of positive control) without cytotoxicity, DPP4 inhibition, or GLUT4 effect. Preclinical only; does not justify tier revision.

#### 4. Safety & Regulatory Watch
No FDA or EFSA safety alerts, recalls, or hepatotoxicity case reports for bergamot phytosome/BPF were found for 2024–2026. **PMID 41539918** (*Nutr Metab Cardiovasc Dis*, May 2026) reviews the August 2025 ESC/EAS dyslipidemia guideline update (Class C caution against unsubstantiated supplements) and explicitly notes that EFSA's red yeast rice safety opinion does not extend to bergamot. Standard caution with statins/CYP-metabolized drugs remains appropriate.

#### 5. Rationale for CONFIRMED (Tier 3)
No hard cardiovascular endpoint trials, no new independent phytosome-only RCTs, and low-to-very-low GRADE certainty in **42746152** preclude upgrading to Tier 2. No adverse safety signal or negative phytosome RCT warrants downgrading to Tier 4.

```json
{
  "new_pmids": [
    "41572527",
    "39682955",
    "38892519",
    "42670966"
  ]
}
```