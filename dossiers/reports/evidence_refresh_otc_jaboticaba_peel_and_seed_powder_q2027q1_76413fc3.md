<!-- task_key=evidence_refresh:otc:jaboticaba_peel_and_seed_powder:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Verdict: CONFIRMED (Tier 3)

**Scope checked:** Live queries across NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), Europe PMC (MED), and ClinicalTrials.gov API v2 through January 2, 2027 (note: external web search was unavailable due to a transient quota limit, so regulatory portals outside PubMed were not independently queried).

#### 1. Verification of Pre-Fetched 2026 RCTs (Already Indexed)
Both pre-fetched 2026 records are already present in `current_pmids` and remain accurately reflected by Tier 3:
- **PMID 42023516** (*Food Funct*, 2026 May 12; RCT, n = 23 normoweight adults): Randomized crossover trial comparing 3 g non-hydrolyzed jaboticaba peel and seed powder (JPSP) vs acid-hydrolyzed JPSP (14-day washout). Acid hydrolysis provided 3.2-fold more free ellagic acid (57.1 mg vs 17.8 mg) and increased urinary urolithin excretion by up to 69% (0–48 h) and 50% (0–72 h), with urolithin A 3/8-glucuronide representing 54% (JPSP) and 57% (HJPSP) of 72 h excretion.
- **PMID 41794475** (*Food Res Int*, 2026 Apr 30; epub 2026 Feb 4; RCT, n = 59 Brazilian adults): Three-week crossover trial showing JPSP increased total urolithin excretion in normoweight participants but not in overweight/obese participants. Most volunteers (66%) kept their baseline metabotype (32.2% UM-A, 52.5% UM-B, 15.3% UM-0), and observed shifts were unrelated to JPSP.

Both trials reinforce early biomarker/pharmacokinetic interest and substantial inter-individual variability without establishing hard clinical longevity or disease outcomes.

#### 2. Newly Verified PubMed Records Not Yet in `current_pmids`
No new completed human clinical-outcome RCTs or human meta-analyses were identified in the 90-day watch window. Four verified PMIDs are recommended for bibliographic enrichment:
- **PMID 42961368** (*Food Funct*, 2026 Nov 30): Most recent PubMed publication; ex vivo human fecal fermentation of anthocyanin-rich jabuticaba peel extract across lean, overweight, and obese donors showed 48.39 ± 7.48%, 50.34 ± 9.45%, and 52.77 ± 13.52% cyanidin-3-glucoside metabolism at 48 h, supporting BMI-context microbiota investigation rather than clinical efficacy.
- **PMID 42290511** (*Br J Nutr*, 2026 May 26): Published study protocol (no outcome data yet) for a randomized controlled crossover trial in hemodialysis CKD patients (n = 30; 3.3 g/d jaboticaba peel extract, 650 mg/d phenolics vs corn starch placebo). This aligns with active trial **NCT06394531** (`ACTIVE_NOT_RECRUITING`, last updated 2026-11-25).
- **PMID 41553359** (*Food Funct*, 2026 Feb 9; Systematic Review, PROSPERO CRD42024599910): PRISMA systematic review of 21 in vivo high-fat diet animal studies; notes promising metabolic and gut effects while explicitly concluding that protocol heterogeneity limits comparability and human safety, efficacy, and bioavailability studies remain needed.
- **PMID 38888158** (*Food Funct*, 2024 Jul 1; double-blind RCT, n = 24 healthy adults): Six-day jaboticaba berry juice supplementation (250 mL/d, ~1,300 mg total polyphenols) mitigated eccentric-exercise declines in blood GSH (P < 0.001), brachial FMD (P = 0.005), StO2 reperfusion slope (P = 0.018), and blood flow (P = 0.012). *(Note: berry juice formulation, analogous to already-indexed PMID 40770134, not peel and seed powder directly.)*

*(Excluded from `new_pmids`: PMID 43137576, 2026 Dec, concerns agricultural pruning-waste extracts tested on tomato seeds; PMID 40742030 is an in vivo animal systematic review of multiple Brazilian berries; remaining 2026 hits are preclinical, in vitro, food-packaging, or processing studies.)*

#### 3. Safety Watch
Targeted PubMed queries for case reports, hepatotoxicity/DILI, nephrotoxicity, anaphylaxis, adverse events, drug interactions (including warfarin), EFSA, and FDA returned only 2 older records (PMID 33509514, 2021 preclinical mouse study; PMID 31704077, 2020 composition review). No new human safety alerts were indexed in PubMed. Existing toxicological caveats (in vitro/preclinical peel/seed data in PMIDs 32360045 and 34875975) remain unchanged.

#### 4. Conclusion
Maintain **Tier 3**. Current human evidence remains small, short-term, formulation-heterogeneous, and biomarker-focused. Re-evaluate tier when **NCT06394531** / PMID **42290511** reports completed clinical results or when larger multi-week RCTs report hard cardiometabolic or safety endpoints.

```json
{
  "new_pmids": [
    "42961368",
    "42290511",
    "41553359",
    "38888158"
  ]
}
```