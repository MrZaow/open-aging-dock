<!-- task_key=evidence_refresh:otc:selenium_enriched_yeast_selenized_yeast:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Selenium-Enriched Yeast (Selenized Yeast) — Tier 3 Confirmed

**Scope:** OTC supplement (`selenium_enriched_yeast_selenized_yeast`), comparing current evidence (`current_tier: 3`; 8 indexed PMIDs including Danish PRECISE `29454039`, KiSel-10 12-yr `29641571`, NPC `8971064`/`17620655`, `33053149`, `29974401`, EFSA 2023 UL opinion `36698500`, and `42631762`) against 2024–2026 PubMed human clinical trials, meta-analyses, and safety analyses.

#### 1. Key New Human Evidence Verified (added to `new_pmids`)
- **Long-Term Safety Signal — SELECT Post-Intervention Analysis (PMID `42581651`, *Am J Epidemiol*, Dec 2026):** Secondary follow-up of NCT00006392 (34,887 men aged ≥55; 200 μg/d L-selenomethionine, the primary organic selenium species in selenized yeast; 341,697 person-years through Medicare 2019 / NDI 2024). Lower risk was seen for melanoma and colorectal cancer; lung cancer showed little increase; leukemia, non-Hodgkin lymphoma, and Parkinson's disease were near null. However, higher risk was observed for **Hodgkin lymphoma, multiple myeloma, and amyotrophic lateral sclerosis (ALS)**. Because these excess signals arose from few cases and tested isolated L-selenomethionine rather than whole selenized yeast, they warrant heightened monitoring rather than an immediate Tier 4 downgrade, and strongly reinforce avoiding chronic 200 μg/d supplementation in selenium-replete populations.
- **Glycemic & Oxidative Meta-Analysis (PMID `42958331`, *Nutr J*, Aug 2026; PROSPERO CRD420251124852):** Systematic review, meta-analysis, and dose-response analysis of oral selenium RCTs (52 treatment arms; 10,916 participants; searched through Aug 2025). Supplementation modestly reduced fasting insulin, HOMA-IR, HOMA-β, MDA, hs-CRP, LDL, triglycerides, total cholesterol, and DBP, and raised QUICKI, glutathione, TAC, SOD, GPx, and HDL—yet showed **no clear overall effect on fasting plasma glucose or HbA1c**. Authors explicitly caution that benefits apply mainly to marginal/low baseline selenium status.
- **Thyroid Null RCT — GRASS Trial (PMID `41384622`, *Eur Thyroid J*, Jan 2026; NCT01611896):** Multicenter double-blind RCT in 430 adults with newly diagnosed Graves' hyperthyroidism randomized to 200 μg/d selenium vs placebo for 24–30 months alongside antithyroid drugs. Completely null: non-remission 54.6% vs 53.3% (OR 1.0, 95% CI 0.7–1.5, p = 0.98) and no ThyPRO QoL benefit.
- **Companion DPN Publication (PMID `41504164`, *Int J Vitam Nutr Res*, Dec 2025):** Same triple-blind trial (`IRCT20131009014957N10`, n = 50, 200 μg/d *S. cerevisiae* selenized yeast × 8 weeks) already indexed via `42631762` (glycemic endpoints). Linking both prevents double-counting one small single-center cohort. Unlike the glycemic report, between-group differences were **non-significant** for neuropathy symptoms (MNSI aMD -0.92; 95% CI -1.9 to 0.10) and serum pro-oxidant-antioxidant balance (PAB aMD -32.1; 95% CI -66.02 to 1.87); only sexual satisfaction improved vs placebo (LSSQ aMD 8.51; 95% CI 0.74 to 16.28).

#### 2. Additional Screened Items (Contextual Only; Excluded from `new_pmids`)
- **Cancer supportive care meta-analysis (`42909097`, *Front Nutr*, Oct 2026):** Primary severe oral mucositis outcome inconclusive (RR 0.89, 95% CI 0.50–1.56; very low certainty).
- **Pregnancy/GDM review (`43199692`, *Biol Trace Elem Res*, Dec 2026):** Heterogeneous evidence and potential U-shaped link with gestational diabetes; routine supplementation not supported.
- **Severe acute overdose report (`42620727`, *Front Pharmacol*, Aug 2026):** Occupational ingestion (estimated 40.146 mg Se; blood Se 13,131.8 ng/mL) caused toxic encephalopathy and persistent vision/hearing loss—not representative of OTC dosing, though illustrating narrow toxicity margins.
- Pre-fetched veterinary/livestock records (`43093961`, `42966122`, `42765094`, `42153328`, `41389542`) are non-human and excluded from clinical tiering.

#### 3. Verdict Rationale
**CONFIRMED at Tier 3.** New 2025–2026 human evidence neither upgrades clinical efficacy (large meta-analysis null on FPG/HbA1c; GRASS null; DPN trial small/mixed with duplicate registry ID) nor crosses the threshold to reclassify the existing cautious Tier 3 profile. Ongoing watch should track whether SELECT-derived ALS/hematologic findings (`42581651`) replicate in independent cohorts or alter regulatory upper limits.

```json
{
  "new_pmids": [
    "42581651",
    "42958331",
    "41384622",
    "41504164"
  ]
}
```