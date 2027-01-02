<!-- task_key=evidence_refresh:otc:panax_ginseng_extract_asian_korean_ginseng:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 — OTC)

No new Phase 3 morbidity, mortality, or long-term aging-endpoint trial shifts *Panax ginseng* extract (Asian / Korean ginseng) out of **Tier 3**, and no recall or definitive human harm signal warrants a downgrade. Existing anchors (`37465522`, `39474788`, `40774237`, `40923100`, `39387709`, `41838185`) remain accurate; note that pre-fetched cancer-fatigue RCT `41838185` (2026 Mar, *Support Care Cancer*, n=65 GI cancer survivors, 250 mg/day for 4 weeks, BFI adjusted MD -1.38, Cohen's d = -1.26) is already included in `current_pmids` and therefore excluded from `new_pmids`.

### Newly Verified Human RCTs (2025–2026)

1. **Blood Pressure — PMID `42943019` (*Nutrients*, 2026 Oct)**  
   12-week double-blind placebo-controlled RCT in n=90 adults with early-stage hypertension (n=30/arm) testing two Rg3-enriched Korean ginseng preparations (~40 mg/day Rg3: vitamin C-treated white ginseng [VTWG] and enzyme-treated red ginseng [ETRG]) vs placebo. SBP fell -7.27 ± 6.15 mmHg (VTWG) and -9.86 ± 6.47 mmHg (ETRG) vs +5.03 ± 6.52 mmHg placebo (both adjusted p < 0.0001); DBP fell -5.27 ± 5.58 and -6.32 ± 5.55 mmHg vs -0.90 ± 6.31 mmHg (adjusted p = 0.006 and 0.0006). No clinically meaningful safety concerns were reported. *Caveats*: small single-center arms, specialized Rg3-enriched extracts, and an atypical +5.03 mmHg placebo SBP rise limit generalizability.

2. **T2DM Adjunct / Metabolic Safety — PMID `42395024` (*J Ginseng Res*, 2026 Jul)**  
   12-week double-blind RCT in n=70 (n=65 efficacy) adults with well-controlled T2DM on stable oral antidiabetics receiving Korean red ginseng (KRG) 2 g/day vs placebo. Improved 120-min OGTT insulin (adjusted MD -6.992, 95% CI -14.205 to -0.222; p = 0.047), ISI(0–120) (+5.400, 0.972 to 9.829; p = 0.018), ox-LDL (-5.645; p = 0.013), MDA (-0.571; p = 0.031), total cholesterol (-12.633; p = 0.041), and LDL-C (-10.171; p = 0.013). However, **FPG, 2-h glucose, and HbA1c did not differ significantly**. No hypoglycemic events; renal and hepatic markers remained stable.

3. **Stress & Cognition — PMID `40289951` (*Nutrients*, 2025 Mar)**  
   3-week double-blind RCT in n=149 moderately stressed adults (72 ginseng, 77 placebo) testing hydroponically grown red *Panax ginseng* (200 mg/day; 24 mg ginsenosides). Significantly larger reductions in PSS and PANAS negative affect plus faster spatial-planning latency (CANTAB OTSC) vs placebo, with a marginally larger BDI drop. Very short duration (21 days) precludes healthspan extrapolation.

4. **6-Month Endocrine & Uterine Safety — PMID `42994854` (*Medicine (Baltimore)*, 2026 Nov)**  
   6-month double-blind RCT in n=69 (61 completers) premenopausal women with uterine leiomyoma randomized to KRG 3 g/day vs placebo. Maximal diameter change showed no significant difference (MD -0.11 cm, 95% CI -0.33 to 0.12; p = 0.34), and reproductive hormones did not differ (Pillai's trace = 0.056; p = 0.68). No treatment-related serious adverse events occurred, though authors explicitly noted that modest sample size, incomplete product characterization, and passive adverse-event ascertainment do **not** establish overall KRG safety.

### Other Screened Pre-Fetched Records

- **`42277690`** (*BMC Cardiovasc Disord*, 2026 Jun): Heart failure network meta-analysis (28 RCTs, n=3,650) across 15 plant extracts including *Panax ginseng* / red ginseng; scarce direct comparisons, and other botanicals ranked highest for NYHA (*Terminalia arjuna*) and 6MWT (*Astragalus*).
- **`38785940`** (*Biomolecules*, 2024 Apr): 14-day RCT (500 mg/day) in male athletes (n=31 race, n=20 lab). Sub-maximal VO₂ decreased (-1.4 mL/min/kg, 95% CI -5.8 to -0.6), but triacylglycerol CIs crossed zero and race time was unchanged.
- Preclinical/in vitro items (`42819301`, `42317874`, `41454762`, `39941974`, `39232284`) offer mechanistic context only and cannot upgrade clinical tier.

### Regulatory & Safety Watch

In August 2025 (closed Aug 21, 2025), the FDA ceased evaluation of **GRN No. 1227** (Korean red ginseng root extract, Korea Ginseng Corporation) at the notifier's request, citing public-domain questions on **long-term use (>6 months)**, animal teratogenicity signals (e.g., ginsenoside Rb1), pregnancy exposure, rare hepatotoxicity/allergy reports, and medication or subpopulation (e.g., T2DM) interactions. Combined with modest trial quality in umbrella review `37465522`, this reinforces cautious short-term OTC Tier 3 positioning.

```json
{
  "new_pmids": [
    "42943019",
    "42395024",
    "40289951",
    "42994854"
  ]
}
```