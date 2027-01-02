<!-- task_key=evidence_refresh:otc:cycloastragenol_ta_65_astragalus_derived_telomer:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Cycloastragenol / TA-65 (Tier 3, OTC)

**Verdict: CONFIRMED (Tier 3 retained)**

Pre-fetched NCBI calls hit HTTP 429; live E-utilities searches (`esearch`, `esummary`, `efetch`) were completed for 2024–early 2027 (plus an all-time RCT/meta-analysis/retraction sweep yielding 11 records) alongside regulatory checks for FDA/EFSA safety alerts.

#### 1. Comparison Against Current Anchor Evidence
The existing atlas entry already indexes the two most consequential 2025–2026 papers:
- **PMID 41286474** (Su et al., *Cell Biol Toxicol*, Nov 2025): PRISMA meta-analysis of 8 RCTs (n = 750, mean age 63.3 y). TA-65 showed moderate leukocyte telomere elongation (SMD = 0.47, 95% CI 0.31–0.62, p < 0.00001; age >60 y SMD = 0.63 vs 0.36, p = 0.03), with significant industry-funding inflation (SMD = 0.63 vs 0.40, p = 0.03), **no functional frailty improvement** (SPPB/grip/6MWT SMD = 0.09, p = 0.15), and **no pooled hs-CRP/IL-6 benefit** (SMD = −0.11, p = 0.07). Safety (n = 487, 12 mo): mild GI toxicity 12.4% (nausea 7.1%, abdominal discomfort 5.3%), no short-term oncogenesis or severe AEs; long-term carcinogenic risk remains unaddressed.
- **PMID 42107731** (Luo et al., *Arch Biochem Biophys*, Oct 2026): In vitro human liver microsome CYP450 inhibition — **CYP3A4** non-competitive (IC50 = 13.40 µM, Ki = 6.61 µM) and **time-dependent** (KI = 3.54 µM, Kinact = 0.028/min), **CYP2E1** competitive (IC50 = 15.00 µM, Ki = 7.56 µM), and **CYP2C19** competitive (IC50 = 18.46 µM, Ki = 8.91 µM).
- **PMID 37086366** (*GeroScience*, Aug 2023): Post-MI pilot RCT (n = 90 >65 y, TA-65 16 mg/day × 12 mo) remained null on its primary CD8+ TEMRA % endpoint despite secondary rises in total lymphocytes (+285 cells/µL, p < 0.004) and lower hsCRP (1.1 vs 2.9 mg/L).

#### 2. Newly Verified PubMed Records Added (`new_pmids`)
- **PMID 40922000** (Muscari et al., *GeroScience*, Jun 2026 — PBAR pilot RCT): Randomized, double-blind, placebo-controlled 2-year NT-proBNP ("proBNPage") methodological pilot in 120 healthy older adults (71.7 ± 4.6 y). Arm B (**resveratrol 350 mg bid + TA-65 100U**) was halted at month 5 due to significant LDL-cholesterol elevation, attributed by the authors probably to high-dose resveratrol. Because TA-65 was co-administered and stopped early, this trial provides neither isolated efficacy nor an independent TA-65 lipid-toxicity signal.
- **PMID 41609484** (*Cells*, Jan 2026 — Retraction Notice): Formally retracts Ikram et al. 2021 (PMID 34685699) on cycloastragenol in neurodegenerative conditions. (PMID 34685699 is not in `current_pmids`, noted for literature hygiene.)
- **PMID 41601951** (Zhao et al., *Front Pharmacol*, 2025 — Review): Synthesizes multi-target anti-inflammatory mechanisms (NF-κB, Nrf2, NLRP3) and highlights poor bioavailability and the need for human safety verification.
- **PMID 42654154** (*Pharmaceutics*, Aug 2026 — Preclinical PK): Demonstrates higher plasma and cochlear exposure for oral CAG versus intact astragaloside IV (AS-IV) and confirms AS-IV biotransformation into CAG.

Other screened 2025–2027 records were preclinical or broader botanical reviews without decision-changing human outcomes (e.g., *Astragalus* skincare systematic review PMID 41493245, *C. elegans* lifespan PMID 42722052, mouse stroke recovery PMID 42854901).

#### 3. Regulatory & Safety Status
No new FDA emergency safety alert, withdrawal, or EFSA acute-toxicity ban targeting cycloastragenol/TA-65 was identified for 2024–2026. Purified cycloastragenol remains restricted/unauthorized as a Novel Food under EU Regulation 2015/2283, and US marketing remains constrained by FDA supplement structure/function rules. Existing CYP450 interaction cautions (PMID 42107731) and long-term oncogenic uncertainty (PMID 41286474) stay central to the Tier 3 risk-benefit profile.

#### 4. Conclusion
No new standalone human RCT, independent meta-analysis, or acute regulatory safety alert justifies upgrading or downgrading Tier 3. Retain Tier 3 and append the 4 verified PMIDs above.

```json
{
  "new_pmids": [
    "40922000",
    "41609484",
    "41601951",
    "42654154"
  ]
}
```