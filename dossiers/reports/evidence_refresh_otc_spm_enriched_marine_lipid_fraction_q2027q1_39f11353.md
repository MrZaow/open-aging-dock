<!-- task_key=evidence_refresh:otc:spm_enriched_marine_lipid_fraction:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Review — SPM-Enriched Marine Lipid Fraction (OTC)

**Verdict:** `CONFIRMED` at **Tier 3** (emerging/mixed human evidence).

*(Note: The pre-fetched PubMed batch hit HTTP 429; all existing and candidate PMIDs below were queried and verified live via NCBI E-utilities `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.)*

#### 1. Status of Already-Indexed Anchor Studies (`current_pmids`)
- **ARACOV-02 RCT (PMID `43229165`, *BMC Complement Med Ther*, 2026 Oct 5, Carpallo-Porcar et al.):** Triple-blind RCT in 144 adults with post-COVID-19 condition (12 weeks, SPM-enriched marine oil vs placebo alongside telerehabilitation). **No statistically significant between-group differences** at 12 weeks (p > 0.05) on the primary outcome (EQ-5D-5L) or secondary outcomes; both arms improved within-group.
- **GAUDI Primary & Plasma Analyses (PMID `37386594`, 2023; PMID `42314382`, *Prostaglandins Leukot Essent Fatty Acids*, 2026 Oct, Möller et al.):** Secondary plasma analysis showed a tendency toward IL-1 (p = 0.051) and IL-18 (p = 0.29) reduction vs placebo, with correlations between IL-1/IL-6/IL-8 shifts and pain/QoL scores, but no statistically significant overall between-group inflammatory biomarker differences.
- **Earlier Human PK & Analytical Baseline:** Souza et al. (`31829100`, 2020), Callan et al. (`33087142`, 2020), Al-Shaer et al. (`35349683`, 2022), O'Donnell et al. analytical critique (`37945602`, *Nat Commun*, 2023), and LiverTox Omega-3 monograph (`31644217`).

#### 2. Newly Verified 2024–2026 Literature (`new_pmids`)
1. **PMID `42520986` (*Brain Behav Immun*, 2026 Nov; Iqbal et al., Meta-Analysis):** Systematic review and meta-analysis of 11 RCTs (n = 810) of n-3 PUFA supplementation (not SPM-enriched fractions specifically). Reported robust increases in circulating SPM precursors **18-HEPE** (SMD = 1.05, 95% CI 0.54–1.55, p = 0.0001) and **17-HDHA** (SMD = 0.69, 95% CI 0.19–1.18, p = 0.006), amplified in high inflammatory/metabolic burden cohorts (PAD, CKD, MDD with obesity, pregnancy) but negligible in healthy adults.
2. **PMID `39457534` (*Biomedicines*, 2024 Sep 29; Gracia Aznar et al.):** 12-week study in 53 adults with post-COVID syndrome comparing 500, 1500, and 3000 mg/day SPM-enriched marine oil vs control. Serum 17-HDHA, 18-HEPE, and 14-HDHA rose significantly (p < 0.05) with no dose-response difference across the three doses and only non-definitive trends in fatigue/dyspnea—later tempered by the larger null ARACOV-02 RCT (`43229165`).
3. **PMID `42665162` (*J Lipid Res*, 2026 Oct; Schebb et al., Review):** Critical assessment reinforcing `37945602`—questions whether endogenous SPMs act as canonical resolution mediators via proposed receptors, and highlights LC-MS/MS selectivity shortfalls, non-selective ELISAs, and PUFA autoxidation artefacts.
4. **PMID `40573125` (*Nutrients*, 2025 Jun 16; de Souza et al., Review):** Clarifies that commercial SPM-enriched marine oils contain **monohydroxylated precursors (14-HDHA, 17-HDHA, 18-HEPE) plus low-dose EPA/DHA** rather than preformed active SPMs, with limited clinical translation to exercise recovery.

*(Additional verified context not appended to `new_pmids`: Naicker et al. `41830824` [*PLEFA*, 2026 Jul] demonstrating ELISA false positives vs LC-MS/MS for RvD1/RvD2; Shahabi Nejad et al. `42537440` [*PLEFA*, 2026 Oct] systematic review of SPMs in obesity/overweight; Martindale et al. `41406625` [*Clin Nutr*, 2026 Jan] Delphi enteral nutrition consensus.)*

#### 3. Safety & Regulatory Check
No FDA or EFSA recalls, class-wide bans, or new hepatotoxicity/safety alerts were identified for commercial SPM-enriched marine lipid supplements (e.g., Lipinova, SPM Active) across 2024–2026 surveillance.

#### 4. Tier Rationale
Neither an upgrade to Tier 2 (no new positive confirmatory human clinical-endpoint RCT; ARACOV-02 was null between-group) nor a downgrade to Tier 4 (no safety alert or unequivocal clinical failure across all indications; precursor bioavailability in stressed cohorts is supported) is warranted. **Tier 3 remains accurate.**

```json
{
  "new_pmids": [
    "42520986",
    "39457534",
    "42665162",
    "40573125"
  ]
}
```