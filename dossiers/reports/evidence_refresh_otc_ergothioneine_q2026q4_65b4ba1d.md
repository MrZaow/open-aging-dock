<!-- task_key=evidence_refresh:otc:ergothioneine:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esummary`/`efetch`) verification was completed directly to recover from the pre-fetch HTTP 429 error. Compared with the existing baseline review (`PMID: 38018890`, *Br J Nutr* 2023), 2024–2026 human data materially strengthen L-ergothioneine's **safety profile** and add modest signals for **sleep** and **pilot cognitive biomarkers**, but do **not** yet meet the threshold for a Tier 2 upgrade (which requires replicated, adequately powered RCTs demonstrating robust primary outcomes on aging/clinical endpoints).

### Key New Human Evidence (2024–2026)

- **MCI 1-year pilot RCT (`PMID: 39544014`, Yau et al., *J Alzheimers Dis* 2024; NCT03641404):** Double-blind, placebo-controlled trial in 19 adults aged ≥60 with mild cognitive impairment receiving 25 mg 3×/week for 1 year. No alterations in blood counts, renal, or liver markers were observed. Active treatment improved learning performance (Rey Auditory Verbal Learning Test) and stabilized plasma neurofilament light chain (NfL) versus an increase with placebo. Encouraging, but severely underpowered (`n=19`).
- **Sleep-quality dose-validation RCT (`PMID: 40475978`, Okumura et al., *Food Sci Nutr* 2025):** Following PBPK modeling using 5 and 10 mg/day over 8 weeks, a double-blind, placebo-controlled trial showed 8 mg/day for 16 weeks significantly improved subjective sleep quality versus placebo (`p < 0.05`). Supportive for subjective sleep, though a modest wellness endpoint.
- **Largest cognition RCT to date (Zajac et al., *Nutraceuticals* 2025; DOI: `10.3390/nutraceuticals5030015`, non-PMID journal record):** 16-week double-blind RCT in 147 older adults (55–79 yr) with subjective memory complaints testing 10 mg/day or 25 mg/day vs placebo. The **primary composite memory outcome (CNS-VS) did not significantly differ from placebo** over 16 weeks (brief week-4 within-group gain only). Secondary/per-protocol analyses favored 25 mg/day for subjective prospective memory and sleep initiation, with reductions in plasma AST/ALT in males and no attributable adverse events.
- **TMAO safety RCT (`PMID: 42510550`, Cheah et al., *Antioxidants (Basel)* 2026):** Directly addressed theoretical cardiometabolic concerns regarding gut microbial conversion to trimethylamine/TMAO. In a randomized, placebo-controlled human trial (25 mg/day × 7 days), EGT markedly raised plasma levels without increasing plasma TMAO; plasma EGT also showed no correlation with TMA or TMAO in a heart failure cohort, and ergothionase genes were far less prevalent than choline trimethylamine lyase.
- **Additional trials & systematic reviews:** A 12-week *Pleurotus* sp. RCT (`n=80` women, delivering 25 mg EGT/day; `PMID: 38887673`, 2024) improved temple moisture (week 8) and wrinkle/texture scores (week 12), though confounded by the whole-mushroom matrix. An open-label, uncontrolled pilot (`n=40` enrolled, 36 completed; 120 mg/day × 3 cycles; `PMID: 42310611`, 2026) reported higher AMH (`1.81 → 2.46 ng/mL`, `p=0.018`) without product-related adverse events, but lacks randomization and uses 4× the EU adult limit. Systematic reviews on cognition/neurodegeneration (`PMID: 40249478`, 2025, 19 studies) and molecular hallmarks of aging (`PMID: 42107722`, *Ageing Res Rev* 2026, 2005–2025) both characterize EGT as an emerging candidate requiring larger, rigorous clinical trials.

### Safety & Regulatory Status

- No safety alerts, recalls, or hepatotoxicity/genotoxicity warnings were identified for 2024–2026.
- **EU (EFSA / Reg. (EU) 2017/2470):** Synthetic L-ergothioneine remains capped at **30 mg/day** in adult food supplements (20 mg/day for children >3 yr; rat NOAEL 800 mg/kg bw/day).
- **U.S. FDA GRAS:** Notices GRN 001191 and GRN 001270 received FDA "no questions" letters (2025–Jan 2026), and GRN 001325 received an agency response letter in Dec 2026.

### Recommendation

Retain **Tier 3** (`CONFIRMED`) and attach the 4 highest-impact newly verified PMIDs (`39544014`, `40475978`, `42510550`, `42107722`). Revisit Tier 2 only if a well-powered confirmatory RCT meets primary cognitive, vascular, or validated aging-biomarker endpoints.

```json
{
  "new_pmids": [
    "39544014",
    "40475978",
    "42510550",
    "42107722"
  ]
}
```