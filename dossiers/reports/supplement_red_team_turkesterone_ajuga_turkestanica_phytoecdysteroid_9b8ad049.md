<!-- task_key=supplement_red_team:turkesterone_ajuga_turkestanica_phytoecdysteroid | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: APPROVE (Tier 4)

The staged entry for **turkesterone (*Ajuga turkestanica* phytoecdysteroid)** appropriately classifies it at **Tier 4**, avoids overhyped efficacy claims, declines to recommend a dosage, and clearly separates turkesterone from 20-hydroxyecdysone (20E/ecdysterone). All 8 staged PMIDs are real and accurately represented; several non-blocking regulatory, caveat, and housekeeping updates are recommended before or after publication.

---

### 1. PMID Verification (8/8 Valid)

- **PMID 40757520** (2024, *Muscles*, PMC12121319) — Verified. Preliminary randomized, **single-blinded**, placebo-controlled **crossover** trial in 11 healthy men (acute single doses of 1000 mg and 2000 mg commercial turkesterone, ≥7-day washout). No significant condition, time, or interaction effects on IGF-1, RMR, lipid, or carbohydrate metabolism (p > 0.05); favorable hemodynamic/GI tolerability.
  - *Minor parity note:* `human_evidence_fr` correctly calls it "essai croisé" (crossover), while `human_evidence_en` omits "crossover".
- **PMID 31123801** (2019, *Arch Toxicol*) — Verified. 10-week *controlled* (not RCT-indexed) trial in 46 young men using **ecdysterone (20E)**, reporting larger gains in muscle mass and 1-RM bench press with no liver/kidney biomarker elevation. Correctly labeled as a related compound.
- **PMID 40781783** (2025, *JISSN*) — Verified. 12-week double-blind RCT in 28 resistance-trained men (24 completed) testing a commercial 20E + diosgenin supplement: training time effect only, **no group effect**. LC-MS/MS found **<1% claimed 20E** and **10.4% claimed diosgenin**; zero C2C12 activity.
- **PMID 40026058** (2025, *J Cachexia Sarcopenia Muscle*) — Verified. SARA-INT phase 2b RCT in 233 sarcopenic older adults using **BIO101** (investigational purified 20E, ≥97% purity per phase 1): 400MWT gait speed +0.07 m/s in FAS (non-significant) and +0.09 m/s in PP (p = 0.008) at 350 mg bid; related TEAEs 16.0% (placebo), 13.3% (175 mg), 13.5% (350 mg).
  - *Recommended caveat:* Note that **55% of on-site end-of-treatment efficacy assessments were lost due to COVID-19**, reducing statistical power, and explicitly clarify BIO101 is drug-grade purified 20E (not OTC *Ajuga* extract or turkesterone).
- **PMID 37057316** (2023, *J Cachexia Sarcopenia Muscle*) — Verified. Phase 1 SAD (100–1400 mg) / 14-day MAD (350 qd, 350 bid, 450 bid) of BIO101: mild-to-moderate AEs, less than dose-proportional exposure, mean t½ 2.4–4.9 h, Rac 1.31, metabolites 14-deoxy-20-hydroxyecdysone and 14-deoxypoststerone.
- **PMID 34207569** (2021, *Metabolites*) — Verified. Single 50 mg ecdysterone dose (n = 12): ~18% excreted unchanged in urine (plus 2.3% and 1.5% for metabolites), t½ ~3 h, detectable >2 days; confirms WADA Monitoring Program context.
- **PMID 41485968** (2025, *J Nutr Sci Vitaminol*) — Verified. 12-week double-blind RCT in 20 males (30 mg/day asparagus-derived 20E vs placebo).
  - *Recommended precision:* Only **arm fat reduction** (p < 0.05) and fat oxidation at 40% VO2peak (p < 0.05) differed **between groups**; insulin/FFAs/QUICKI changes reported in the abstract were within-group. Add to `refs`.
- **PMID 38732627** (2024, *Nutrients*) — Verified narrative review (*Ecdysterone and Turkesterone*). **Orphaned entry:** present in `pmids` but unused in body text and `refs`. Cite neutrally as an exploratory review or remove.

---

### 2. Safety, Regulatory & Quality Gaps (Recommended Additions)

1. **EU Novel Food Status (Regulation (EU) 2015/2283):** *Ajuga turkestanica* Regel and its extracts (turkesterone) are classified as an **unauthorized Novel Food** in the EU Novel Food Status Catalogue (no significant consumption history before 15 May 1997) and cannot legally be marketed in EU food supplements without authorization (RASFF enforcement alerts documented). Important omission for FR/EU readers.
2. **NIH ODS & LiverTox:** Confirmed **no dedicated LiverTox (NIH/NIDDK) monograph** for turkesterone or *Ajuga turkestanica* (human DILI risk uncharacterized, not proven absent) and **no official EFSA or NIH ODS Tolerable Upper Intake Level (UL)**.
3. **Anti-Doping:** **Ecdysterone** remains on the WADA Monitoring Program (2025–2026) under anabolic agents (monitored, not prohibited). **Turkesterone** is not listed separately, though tested athletes still face label-error and cross-contamination risks.
4. **Supplement QC & Adulteration (verified PubMed additions):**
   - **PMID 41976134** (2026, *Molecules*): LC-MS profiling of 13 commercial supplements (incl. *A. turkestanica*) found multiple "80–95% standardized" products far below claimed 20E (<LOD to ~50 mg/cap; non-standardized up to ~105 mg/cap) and variable turkesterone content.
   - **PMID 35420509** (2022, *Food Addit Contam Part A*): Screening of 60 international supplements detected ecdysterone (3/60) and **5α-hydroxylaxogenin** (14/60, FDA-unapproved, up to 44.4 mg/g).
5. **Supporting Negative Aging Data:** **PMID 33418916** (2021, *Int J Environ Res Public Health*) found no anabolic effect or Akt/p70S6k activation from *A. turkestanica* extract or 20E in sedentary aging mice (28 days).
6. **Grey Literature Note:** An unindexed PMC conference abstract (`PMC12379694`, 4 weeks of turkesterone supplementation) also reported null effects on body composition and handgrip strength, so phrasing *"the only trial found"* in `verdict` should be narrowed to *"the only standalone PubMed-indexed trial found"*.

---

### 3. Clinical Framing Check
No overhyped claims, no unverified PMIDs, and no unsafe recommendations. Tier 4 is fully justified and should be **APPROVED**, incorporating the EU Novel Food, LiverTox/UL, COVID-19 missing-data, QC/adulteration, and `refs` cleanup notes in the next editorial pass.