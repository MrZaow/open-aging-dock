<!-- task_key=evidence_refresh:otc:cistanche_tubulosa:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed Watch Summary (`cistanche_tubulosa`, OTC — Tier 4)

Because the pre-fetched PubMed call hit HTTP 429, live NCBI E-utilities queries (`esearch`, `esummary`, `efetch`) were executed directly alongside web regulatory checks. Across **29** records matching `"Cistanche tubulosa"[Title/Abstract]` (2024–2026, clinical/meta/safety filters) and **9** broader `Cistanche` clinical/review/EFSA records, **no new 2024–2026 human monotherapy RCT or new clinical safety clearance** for *Cistanche tubulosa* was identified beyond what is already tracked. **Verdict: CONFIRMED (Tier 4).**

#### 1. Baseline & Recently Indexed *C. tubulosa* Clinical Trials (Already in `current_pmids`)
- **PMID 38972848** (*Phytother Res*, Aug 2024): 90-day RCT in 100 middle-aged/elderly Chinese adults testing a **combined** *C. tubulosa* + *Ginkgo biloba* (CG) tablet (72 mg echinacoside + 27 mg flavonol glycosides/day). Reported improvements in MMSE (26.5 → 27.1), MoCA (23.4 → 25.3), WHOQOL (81.6 → 84.2; all p < 0.001), memory tests, and blood tau/thyroid biomarkers, with no treatment-related AEs.
- **PMID 41847135** (*Front Pharmacol*, 2026; ChiCTR2400084102): 30-day RCT in 117 healthy adults (30–65 y) testing CG combination tablets vs placebo. Improved multiple memory domains (all p < 0.01) alongside precentral/SMA GMV shifts and increased cerebellar culmen fMRI activity (directional memory p = 0.031; total memory p = 0.007).
- **PMID 33477648** (*Nutrients*, Jan 2021): Remains the key monotherapy human RCT (n = 26 completers, mild locomotive syndrome, 12 weeks), showing modest walking-ability gains >60 y (p = 0.046) with no change in skeletal muscle mass.
- **PMID 34901100** (2021, CG for CFS) and **PMID 25954733** (2015, *C. tubulosa* + *Laminaria japonica* MK-R7 for hair loss) are likewise multi-ingredient.

#### 2. Newly Added Verified PMIDs (`new_pmids`)
- **PMID 33488809** (*EFSA J*, Jan 2021 — **critical missing regulatory PMID**): EFSA NDA Panel assessment of *C. tubulosa* stem water extract (≥70% phenylethanoid glycosides, 25–45% echinacoside) under Regulation (EU) 2015/2283. Across 3 pooled vascular-dementia studies (1,076 patients, 1,800 mg/day), **12 adverse events** were judged possibly/probably/definitely related, including **2 severe events (cerebral haemorrhage and epilepsy)**. Combined with non-GLP/non-OECD repeated-dose and genotoxicity dossier gaps, EFSA concluded safety was **not established**. (Editorial note: ongoing EU enforcement was reflected in **RASFF 2025.5688**, notified by the Netherlands in July 2025, covering unauthorized novel food *C. tubulosa* in US-origin supplements.)
- **PMID 40213691** (*Front Pharmacol*, 2025; Wang et al., INPLASY2024110007): Network meta-analysis of 27 RCTs (n = 2,334; search cutoff Sep 2024). CG (*Cistanche* + *Ginkgo biloba*) ranked first for memory (SUCRA 89.3%), executive function (96.9%), and cognitive flexibility (98.0%). Does not isolate *C. tubulosa* monotherapy.
- **PMID 41561175** (*Front Nutr*, 2025; Zhou et al.): AGA network meta-analysis (19 RCTs, n = 1,658) citing hair-density benefit for the *Cistanche* + *Laminaria* compound MK-R7 (combination-only).
- **PMID 39361172** (*Naunyn Schmiedebergs Arch Pharmacol*, Mar 2025; Baidya et al.): Systematic review of echinacoside chemistry and predominantly preclinical mechanisms (Keap1/RAGE).

#### 3. Species-Conflation Check (Excluded from *C. tubulosa* `new_pmids`)
Recent PubMed RCTs **41010491** (*Nutrients*, Sep 2025; n = 48 males, 8-week resistance training) and **43143331** (*Food Res Int*, Jan 2027 epub; n = 125 men, central obesity + aerobic exercise) tested ***Cistanche deserticola***, not *C. tubulosa*, and should not be credited to this entry.

#### 4. Recommendation
Retain **Tier 4**. All recent human cognition efficacy signals remain confounded by *Ginkgo biloba* co-administration, and no monotherapy replication or safety resolution addresses the EFSA Novel Food signal (PMID 33488809). Recommend flagging EU unauthorized novel food status and RASFF 2025.5688 clearly during the next copy review if not already shown.

```json
{
  "new_pmids": [
    "33488809",
    "40213691",
    "41561175",
    "39361172"
  ]
}
```