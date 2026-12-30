<!-- task_key=evidence_refresh:otc:bergamot_phytosome_bpf_phyto:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (Q4 2026)

Because pre-fetched PubMed queries returned HTTP 429, live verification was performed directly via NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024–2026, alongside web checks for FDA/EFSA safety alerts.

#### Why Tier 3 Remains Confirmed
- **No new standalone phytosome RCTs**: No 2024–2026 randomized trial specifically isolated lecithin-formulated Bergamot Phytosome (`BPF Phyto`) beyond the already-indexed studies (PMIDs `30501605`, `33188552`, `35010984`).
- **Low-to-very-low certainty in the latest CVD meta-analysis**: Already-indexed Chambari et al. (*Food Sci Nutr*, Sep 2026, PMID `42746152`; 9 RCTs, n=615) reported pooled reductions in LDL-C (-39.53 mg/dL), total cholesterol (-44.69 mg/dL), triglycerides (-52.47 mg/dL), glucose (-12.12 mg/dL), HOMA-IR (-0.38 units), SBP (-2.09 mmHg), and waist circumference (-0.96 cm), plus HDL-C +5.63 mg/dL. However, 6/9 trials were rated poor risk of bias (2 fair, 1 good) and GRADE certainty was **low to very low** across all outcomes, explicitly cautioning against claiming established clinical efficacy.
- **Replication in an East Asian cohort**: Already-indexed Yu et al. (*J Exp Pharmacol*, 2026, PMID `42592560`; n=108, 375 mg/day extract / 150 mg flavonoids, 4 months) showed modest reductions in TC (-7.3%) and LDL-C (-7.0%) without clinically relevant hepatic or renal safety changes.

#### Newly Verified 2024–2026 PubMed Records (`new_pmids`)
- **PMID `41572527`** — Pujia et al. (*Obes Rev*, Jul 2026): Systematic review and meta-analysis of 11 RCTs (`PROSPERO: CRD42023465541`) evaluating *Citrus bergamia*-containing nutraceuticals on body composition. Pooled effects showed lower body weight (SMD -0.64; 95% CI -1.15 to -0.13; p=0.01; I²=90%), BMI (SMD -0.85; 95% CI -1.35 to -0.35; p=0.0008; I²=90%), and waist circumference (SMD -0.41; 95% CI -0.65 to -0.16; p=0.001; I²=49%), with no significant effect on waist-to-hip ratio or body fat percentage. Extreme heterogeneity (I²=90%) and pooled non-phytosome/multi-ingredient formulations preclude a tier upgrade.
- **PMID `42670966`** — Yündem et al. (*J Med Food*, Dec 2026): 12-week 3-arm RCT (n=61 dyslipidemic adults) comparing diet-only, supplement-only (150 mg bergamot flavonoids + 800 mg plant sterols/day), and combined diet + supplement. The combined group outperformed either alone for TC (-53.9 mg/dL; -19.8%), LDL-C (-42.6 mg/dL; -23.3%), and triglycerides (-57.2 mg/dL; -29.7%) (p<0.05); HDL-C, ALT, and AST remained unchanged. Co-formulation prevents attributing effects solely to bergamot.
- **PMID `40147213`** — Stonehouse et al. (*Atherosclerosis*, Apr 2025): 4-month double-blind placebo-controlled RCT (n=42 mild hypercholesterolemia, low CVD risk) evaluating Bergavit40™ (375 mg) + Altilix™ (150 mg) + phytosterols (1.8 g) + Hydrovas10™ (50 mg). **Null findings**: LDL-C adjusted mean difference vs placebo -0.12 mmol/L (95% CI -0.34 to 0.11; p=0.307), with no significant differences in secondary lipids, ApoB, ox-LDL, HbA1c, blood pressure, or safety markers. Important counter-evidence reinforcing Tier 3.
- **PMID `39682955`** — Spina et al. (*Foods*, Nov 2024): 4-month double-blind placebo-controlled RCT (n=64 hypercholesterolemia; 150 mg/day standardized bergamot flavonoids, non-phytosome). TC fell 8.8%, LDL-C 11.5%, and ox-LDL 2.0%, while PON1 increased 6.5% (HDL-C +5.5% trend); secondary safety endpoints (weight, blood pressure, hepatic and renal markers) were unchanged.

#### Additional Verified Context (Excluded from `new_pmids` Cap)
- Dry bergamot + artichoke blend RCT (`38892519`, Fogacci et al., May 2024, n=90) improved lipids, hs-CRP, and fatty liver index vs placebo; a diluted bergamot-based beverage (<=25% juice) in healthy adults (`38767145`, Maggiolo et al., Jun 2024, n=45) showed no between-arm cardiometabolic benefit.

#### Safety & Regulatory Watch (2024–2026)
- No FDA or EFSA hepatotoxicity or specific clinical safety alerts targeting *Citrus bergamia* oral extracts or bergamot phytosome were identified in 2024–2026; included trials reported neutral hepatic and renal markers.
- Historical FDA warning letters concern unauthorized disease claims rather than toxicological signals. Topical essential oil photosensitivity (bergapten) remains distinct from furocoumarin-depleted oral extracts, while CYP3A4 interaction caution (already cited PMID `22344702`) remains prudent.

```json
{
  "new_pmids": [
    "41572527",
    "42670966",
    "40147213",
    "39682955"
  ]
}
```