<!-- task_key=evidence_refresh:otc:black_soybean_seed_coat_extract_c3g_anthocyanins:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Verdict: CONFIRMED (Tier 3)

**Scope:** OTC — Black Soybean Seed Coat Extract (C3G Anthocyanins) (`black_soybean_seed_coat_extract_c3g_anthocyanins`)  
**Review date:** 2027-01-02 (90-day PubMed watch; pre-fetched payload hit HTTP 429, so live NCBI E-utilities `esearch`/`esummary`/`efetch` verification plus web safety checks were executed directly).

#### 1. Newly Verified PubMed Evidence (2024–2026)

1. **New 12-week Human Dry-Eye RCT — PMID `42626912`** (*Food Funct*, 2026 Sep 21; 17(18):8089–8100; doi:10.1039/d6fo03012b; Lee Y, Hwang H, Park J)
   - **Design:** Randomized, double-blind, placebo-controlled trial in 100 adults (1:1) with dry eye symptoms and ocular fatigue; per-protocol (PP) analysis included **n = 81** (19% excluded/attrition). Publisher metadata identifies the intervention as standardized small black soybean extract (SSBS, green-cotyledon *EYESOY®* line from WiLab Co. Ltd; 225 mg twice daily / 450 mg/day).
   - **Outcomes (Week 12):** Primary endpoint tear film break-up time (TBUT) improved more than placebo (**+0.35 ± 1.54 vs −0.33 ± 1.46 s**, p = 0.0457; ANCOVA p = 0.0397). Secondary endpoint OSDI total score decreased more than placebo (**−22.41 ± 23.16 vs −12.65 ± 14.59**, p = 0.0252; ANCOVA p = 0.0359), with improvement in the ocular symptoms subscale. Exploratory subgroups suggested larger symptom changes with severe baseline symptoms and high digital device exposure.
   - **Safety:** No clinically meaningful safety concerns identified.
   - **Critical appraisal:** Modest between-group TBUT difference (~0.68 s), PP-only reported efficacy in the abstract (n = 81/100), sponsor-affiliated lead author (WiLab Co. Ltd), and whole standardized extract rather than purified C3G. Supports ocular surface symptom comfort as a preliminary adjunct signal, not a systemic aging upgrade.
   - Preclinical precursor from the same group: **PMID `38856074`** (*Curr Eye Res*, 2024 Oct; 49(10):1021–1029; doi:10.1080/02713683.2024.2357599), showing EYESOY® preserved tear volume, goblet cells, and mucin integrity in a BAC-induced rodent dry-eye model.

2. **Anthocyanin & Adiponectin Systematic Review/Meta-Analysis — PMID `42982344`** (*Adv Nutr*, 2026 Dec; 17(12):100762; doi:10.1016/j.advnut.2026.100762; PMC13850344)
   - Included **65 studies** (4 human clinical trials, 37 rodent, 24 in vitro; in vitro included purified C3G).
   - **Mixed human result:** Plasma adiponectin increased in **2 of 4 clinical trials** and was unchanged in **2**. Pooled meta-analysis was performed in rodents only (n = 5; SMD = 1.02, 95% CI: 0.28–1.75; high-fat diet subgroup SMD = 2.15, p = 0.009). Highlights the ongoing translational gap between preclinical C3G data and human cardiometabolic outcomes.

3. **Contextual Review — PMID `39267191`** (*Compr Rev Food Sci Food Saf*, 2024 Sep): Comprehensive overview of black soybean bioactive compounds and health implications. Recent animal papers (e.g., gut tumorigenesis `39594801`, aging muscle mixture `40176811`) remain strictly preclinical.

#### 2. Existing Evidence Base & Safety Check

All 8 `current_pmids` (`40501501`, `38294791`, `27809637`, `32927677`, `22915990`, `23604435`, `28825651`, `34977111`) were re-verified live on PubMed, spanning small East Asian RCTs on sleep quality (12 wk, n = 64, UMIN000051261), endothelial function/NO (2 wk, n = 24), visceral fat/lipids (8 wk, n = 63), and vascular crossover (4 wk, n = 22), plus C3G PK/metabolism and broader anthocyanin vascular/CV meta-analyses.

**Regulatory & Safety (2024–2026):** No FDA or EFSA safety alerts, recalls, bans, or toxicity warnings specific to black soybean seed coat extract or cyanidin-3-O-glucoside were found; newly published RCTs (`40501501`, `42626912`) reported favorable short-term tolerability.

#### 3. Why Tier 3 Remains Appropriate

New 2026 evidence adds a relevant dry-eye symptom RCT (`42626912`), but modest effect size, per-protocol attrition, industry affiliation, and extract heterogeneity—paired with mixed human adiponectin trials (`42982344`)—do not meet Tier 2 replication/clinical-impact criteria. **Verdict: CONFIRMED at Tier 3**; add the 4 verified PMIDs to the reference record.

```json
{
  "new_pmids": [
    "42626912",
    "42982344",
    "39267191",
    "38856074"
  ]
}
```