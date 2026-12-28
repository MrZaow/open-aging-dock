<!-- task_key=evidence_refresh:otc:boswellia_serrata:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Assessment — Boswellia serrata (OTC, Tier 2)

**Verdict: CONFIRMED (Tier 2 unchanged).** Because the pre-fetched NCBI PubMed query returned HTTP 429, recent literature (2024–2026) was screened via Europe PMC and all cited new PMIDs were verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`. The already-indexed Oct 2025 network meta-analysis (PMID `41082950`, 20 RCTs, n = 1,633) already captures the core knee osteoarthritis (KOA) efficacy signal; newly verified studies expand context without meeting the threshold for Tier 1 upgrade or Tier 3 downgrade.

#### 1. New Positive Human RCTs & Meta-Analyses (2024–2026)
- **Early/mild KOA — BOSMAX® (PMID `41220252`, *J Med Food*, Nov 2025):** Double-blind RCT (n = 150, ages 40–75, 90 days). Total WOMAC fell −6.28 (day 30), −15.24 (day 60), and −24.55 (day 90; P < .05 vs placebo), alongside Lequesne (−4.53), TNF-α (−104.75 ng/L), and hs-CRP (−5.67 ng/mL) reductions. SF-36 was unchanged; one mild unrelated AE occurred.
- **180-day KOA + MRI — SN13108F / Aflapin® (PMID `39700461`, *J Am Nutr Assoc*, Jul 2025 / epub Dec 2024):** Double-blind RCT (n = 80, Kellgren–Lawrence II–III, 100 mg/day × 180 days). Reported improvements in WOMAC, VAS, LFI, 6MWT, and stair climb, plus MRI increases in cartilage volume, thickness, and joint space width (p < 0.001 vs placebo) and lower hs-CRP, MMP-3, Fibulin-3, and CTX-II with unaltered routine labs. Single proprietary-extract study awaiting independent replication.
- **Additional corroborating trials (not added to `new_pmids` to keep cap at 4):**
  - **OLNP-27 water-dispersible extract** (PMID `42760675`, *Medicine*, Sep 2026; n = 60, 100 mg/day × 8 weeks): WOMAC, VAS, and hs-CRP improved vs placebo from day 7; well tolerated.
  - **Boswellin® Super** (PMID `39092235`, *Front Pharmacol*, Jul 2024; n = 105, 150/300 mg BID × 90 days, CTRI/2022/11/047397): day-5 pain onset; 90-day WOMAC improved 68.5%/73.6% and VAS −45.3%/−61.9%, with lower TNF-α, hs-CRP, and IL-6.
  - **Exercise recovery pilot** (PMID `39917273`, *Front Sports Act Living*, Jan 2025; n = 50 men, LI51202F1 60 mg/day × 10 days): lower post-downhill-running soreness (day-10 VAS −8.0 ± 1.6 mm, p < 0.001), faster 1RM leg-extension recovery, and lower CRP/IL-6.
  - **Earlier 2024 meta-analyses:** Aflapin®/OA review (PMID `38365549`, 9 RCTs, n = 712; VAS MD −10.71) and T2DM cardiometabolic meta-analysis (PMID `39449720`, 5 studies, n = 287; HbA1c SMD −1.01, TC −0.44, TG −0.42, LDL −0.43; FBG borderline p = 0.05).

#### 2. Null / Counterbalancing Human Data (Why Tier 1 Is Not Warranted)
- **Independent ATLAS trial (PMID `42331134`, *Osteoarthritis Cartilage*, Oct 2026 / epub Jun 2026; ACTRN12623000380695):** Australian double-blind RCT (n = 84, KL ≥2, 12 weeks) testing a combination containing *B. serrata* 250 mg/day (+ pine bark, MSM, curcumin, piperine) vs placebo. Null primary outcome: VAS change 20.1 vs 20.3 mm (difference 0.16 mm, 95% CI −6.81 to 7.12). While multi-ingredient, it tempers expectations regarding clinical pain superiority outside industry-led extract trials.
- **Experimental pain pilot (PMID `42356227`, *Nutrients*, Jun 2026):** Crossover RCT (n = 12 healthy volunteers, 300 mg BID × 28 days, capsaicin model). No significant difference in spontaneous pain (VAS 43 ± 21 vs 47 ± 17; d = 0.18; p = 0.539).

#### 3. Safety & Regulatory Watch (2024–2026)
- **Novel AKI case report (PMID `42409315`, *Pract Radiat Oncol*, Jul 2026):** First published report of acute kidney injury in a 72-year-old woman taking high-dose *B. serrata* capsules for 8 days for radiation necrosis; resolved after stopping the supplement and ED care.
- **Broader surveillance:** No FDA or EFSA safety alerts or LiverTox hepatotoxicity linkages were identified for *B. serrata* in 2024–2026. Overall adverse-event rates in OA RCTs remain comparable to placebo, but clinicians should advise supervision with high-dose or off-label use.

#### 4. Recommended Additions (`new_pmids`)
Four newly verified, balanced PMIDs added: `41220252` (largest new KOA RCT), `39700461` (180-day MRI KOA RCT), `42331134` (independent null combo RCT), and `42409315` (first AKI case report).

```json
{
  "new_pmids": [
    "41220252",
    "39700461",
    "42331134",
    "42409315"
  ]
}
```