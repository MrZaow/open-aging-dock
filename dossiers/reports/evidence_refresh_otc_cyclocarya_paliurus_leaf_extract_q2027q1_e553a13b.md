<!-- task_key=evidence_refresh:otc:cyclocarya_paliurus_leaf_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Cyclocarya paliurus Leaf Extract (OTC, Tier 3)

**Verdict:** `CONFIRMED` (Tier 3 retained as of 2027-01-02).

#### 1. Baseline Evidence Still Defining Tier 3
- **Human clinical evidence:** Still rests on a single small open-label RCT (`PMID 37293505`, 2023, *Front Endocrinol (Lausanne)*): 38 Chinese T2DM patients randomized 2:1 for 84 days to *Cyclocarya paliurus* (CP) leaf extract vs. glipizide. CP produced HbA1c, FBG, 2hPBG, and OGTT glucose AUC reductions comparable to glipizide, with greater improvements in TG, HDL-c, and DBP, enriched *Faecalibacterium*/*Akkermansia*, SCFAs, and unconjugated bile acids (depleted *Prevotella_9* and conjugated bile acids), and no significant changes in liver or kidney function markers.
- **Preclinical synthesis:** Meta-analysis and systematic review of animal models (`PMID 33335910`, 2020, *Front Nutr*; 11 studies, 31 reports) reported improvements in blood glucose, OGTT AUC, TC, TG, LDL, and HDL (*P* < 0.001).
- **Pre-fetched 2024 toxicology item:** `PMID 38250584` (2024 Feb, *Toxicol Res (Camb)*) is already included in `current_pmids`. Across 10 batches, HPLC-MS fingerprint similarity exceeded 0.961 (6 quantified compounds, *R*² = 1.000, recoveries 96.25%–102.46%), and 3 genotoxicity assays (Ames, in vitro CHL chromosomal aberration, and mouse bone marrow micronucleus) were negative at the highest tested dose.

#### 2. PubMed Watch Findings (2024–early 2027)
Targeted NCBI PubMed `esearch`/`esummary`/`efetch` checks covering 2024-01-01 to 2027-01-05 identified **no new human RCTs, no human meta-analyses, and no new toxicity or safety signals** for *C. paliurus* leaf extract.

- **Screened out (non-CP intervention):** `PMID 40225325` (2025, *Front Endocrinol (Lausanne)*) is a randomized, double-blind pilot trial (n=72 randomized, 55 completers, 8 weeks) of *Chenpi Jiaosu* (fermented tangerine peel drink), NOT *C. paliurus*; it only cites *C. paliurus* as a natural-product safety comparator in the abstract and is excluded from `new_pmids`.
- **Newly verified preclinical & review additions (4 logged in `new_pmids`):**
  - `PMID 42427207` (2026 Aug, *J Gastroenterol Hepatol*): Crude polysaccharide-enriched *C. paliurus* preparation (CCPP) in HFD male C57BL/6J mice (12 wk) plus FMT (8 wk) reduced weight gain, subcutaneous/visceral fat, TC, LDL-C, and fasting glucose while enriching *Lachnospiraceae*-related taxa and *Ileibacterium*; FMT recapitulated the metabolic benefits.
  - `PMID 38484370` (2024 Mar, *Aging (Albany NY)*): *C. paliurus* leaves in high-sucrose diet-induced obese C57BL/6J and KM mice plus FMT attenuated fat deposition and improved intestinal metabolic disorders (higher bile acids and indole derivatives, lower trimethylamine).
  - `PMID 38303998` (2024, *Curr Res Food Sci*): Sweet triterpenoid glycoside (CPST) from *C. paliurus* improved HFD-induced insulin resistance, serum glucose, TG, TC, LDL-C, HDL-C, OGTT/ITT AUC, and iBAT lipid droplets while downregulating TLR4/MyD88/NLRP3/ASC/caspase-1/IL-18/IL-1β/TXNIP/GSDMD and p-NF-κB/NF-κB signaling.
  - `PMID 41708249` (2026 Feb, *Chin J Nat Med*): Review summarizing major bioactive constituents (terpenoids, flavonoids) and putative biosynthetic pathways/enzymes.
- **Minor housekeeping / non-specific items noted (not added):** `PMID 41791916` (2026 May, *J Ethnopharmacol*) is a corrigendum to a 2022 arjunolic acid diabetic retinopathy paper (*J Ethnopharmacol* 284:114772), not a safety alert; `PMID 41582084` (2026, *Am J Chin Med*) is a broad TCM gut-microbiota/SCFA review rather than a *C. paliurus*-specific study.

#### 3. Safety & Regulatory Check
No new FDA or EFSA safety alerts, hepatotoxicity/nephrotoxicity signals, or recalls were identified. In the EU, *C. paliurus* remains unauthorized on the Novel Food Union List under Regulation (EU) 2015/2283 (no completed EFSA safety authorization). Standard precautions for concomitant hypoglycemic therapy and lack of large, double-blind, long-term human safety data continue to apply.

#### 4. Conclusion
Tier 3 remains appropriate until adequately powered, double-blind, placebo-controlled human RCTs replicate the metabolic effects seen in `PMID 37293505` and establish long-term safety.

```json
{
  "new_pmids": [
    "42427207",
    "38484370",
    "38303998",
    "41708249"
  ]
}
```