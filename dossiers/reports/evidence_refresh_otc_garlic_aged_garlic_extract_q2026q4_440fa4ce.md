<!-- task_key=evidence_refresh:otc:garlic_aged_garlic_extract:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (Q4 2026) — Garlic (Aged Garlic Extract)

**Verdict: CONFIRMED (Tier 2, OTC)**

Live NCBI PubMed `esearch`/`esummary`/`efetch` verification (2024–2026 window; pre-fetch hit HTTP 429) confirms that **Tier 2** remains accurate. The atlas already captures the two most material 2026 updates—the post-2020 blood-pressure meta-analysis (`PMID 43092979`) and the retraction notice (`PMID 42527229`) for the 2024 Saadh et al. meta-analysis (`PMID 39437887`). Newly verified 2025–2026 literature reinforces modest cardiometabolic biomarker effects without hard clinical-event data or new regulatory safety bans.

#### 1. Existing 2026 Anchor Studies (Already in `current_pmids`)
- **PMID 43092979 (Nov 2026, *Nutrients*)**: Systematic review and meta-analysis of whole aged garlic extract (AGE) RCTs published Jan 2020–Sep 2026. Only 3 independent trials contributed to BP pooling: SBP MD −2.01 mmHg (95% CI: −5.46 to 1.44; p = 0.254) and DBP MD −0.04 mmHg (95% CI: −2.25 to 2.18; p = 0.975)—neither statistically significant. Exercise evidence relied primarily on a single RCT and was deemed insufficient for firm conclusions.
- **PMID 42527229 (Sep 2026, *Prostaglandins Other Lipid Mediat*)**: Retraction notice for `PMID 39437887` (2024 BP meta-analysis in hypertensive patients). Excluded from `new_pmids`.

#### 2. Four New Verified Citations (`new_pmids`)
- **PMID 40628369 (Dec 2025, *Phytother Res*)** — *AGE-specific*: Dose-response GRADE-assessed SR/MA of 19 RCTs (search to May 2024). Aged garlic reduced SBP (WMD −2.49 mmHg; 95% CI: −4.02 to −0.95; I² = 29.76%) and LDL (−4.41 mg/dL; 95% CI: −8.28 to −0.54; I² = 55.78%), with borderline TC (−4.74 mg/dL; 95% CI: −9.49 to 0.01) and null DBP/HDL. Stronger SBP and TG signals appeared in CVD subgroups.
- **PMID 40084199 (Apr 2025, *Exp Ther Med*)** — *AGE-specific RCT*: 12-week double-blind placebo-controlled trial (`ACTRN12620000340932`, n = 75 adults aged 40–65 y with elevated arterial stiffness; 1.2 g/d or 2.4 g/d Kyolic AGE powder delivering 1.2–2.4 mg/d SAC). Improved VO2max, aerobic power, lactate threshold, recovery time, pulse wave velocity, and exploratory urinary CVD proteomic markers vs placebo.
- **PMID 40580481 (Jan 2026, *Nutr Rev*)** — *All garlic formulations*: Updated SR/MA of 108 RCTs (n = 7,137; search to Jun 2024). Reported modest improvements in SBP (−3.71 mmHg), DBP (−1.97 mmHg), LDL (−5.90 mg/dL), TG (−5.82 mg/dL), TC (−10.21 mg/dL), HDL (+2.18 mg/dL), FBG (−2.77 mg/dL), CRP (−1.6 mg/L), and TNF-α (−3.94 pg/mL), with no effect on ApoB, ApoA-1, ALT, IL-6, BMI, or weight. Not AGE-exclusive.
- **PMID 42398591 (Sep 2026, *Diabetes Res Clin Pract*)** — *All garlic formulations*: GRADE-assessed SR/MA of 27 RCTs (n = 1,619; search to Jan 2026; PROSPERO `CRD420261298302`). Modest reductions in FBG (−2.76 mg/dL; 95% CI: −5.11 to −0.41) and HbA1c (−0.53%; 95% CI: −0.86 to −0.20), with null effects on insulin and HOMA-IR.

#### 3. Secondary Context & Safety / Retraction Watch
- **Additional human trial**: An 18-month dose-response RCT of AGE in adults with periodontitis (`PMID 40083603`, Apr 2025, *Biomed Rep*, n = 300) reported reduced periodontal pocket depth vs placebo.
- **Safety & regulatory status**: No new FDA or EFSA bans, recalls, or emergency hepatotoxicity/bleeding alerts for standardized AGE were identified for 2024–2026. In `PMID 41393949` (2025, *Front Nutr*, 10 hypertension RCTs), adverse event rates were not statistically higher than control (primarily GI discomfort and odor). Standard antiplatelet/perioperative bleeding and antihypertensive/hypoglycemic interaction precautions remain appropriate, alongside existing warfarin context (`PMID 16484565`).
- **Editorial hygiene**: Two additional garlic-related retractions appeared in 2024–2025—a 2024 *Heliyon* aged-garlic bowel-disorder review (`PMID 41395062`, Oct 2025) and a garlic pre-eclampsia RCT (`PMID 39471241`, Dec 2024)—reinforcing conservative grading.

#### 4. Tier Rationale
Neither an upgrade to Tier 1 (still no hard CVD-event or mortality RCTs; `PMID 43092979` highlights modest/uncertain post-2020 BP pooled effects) nor a downgrade to Tier 3 (consistent modest surrogate cardiometabolic signals in `PMID 40628369`, `PMID 40084199`, `PMID 40580481`, plus earlier plaque/BP trials `PMID 26764322` and `PMID 37686723`) is warranted. **Tier 2 stays confirmed.**

```json
{
  "new_pmids": [
    "40628369",
    "40084199",
    "40580481",
    "42398591"
  ]
}
```