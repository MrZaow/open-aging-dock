<!-- task_key=evidence_refresh:otc:beta_lactolin_fermented_dairy_whey_tetrapeptide:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Refresh Scope & Search Coverage
- **Candidate**: Beta-Lactolin (fermented-dairy whey tetrapeptide, Gly-Thr-Trp-Tyr / GTWY), OTC, current **Tier 3**.
- **PubMed check (2024–2027)**: `esearch` returned **3 records** matching beta-lactolin / β-lactolin / Gly-Thr-Trp-Tyr / GTWY / lactolin: `42785177` (new), `39560119` (indexed), and `39379481` (indexed). Filtering for safety, adverse events, meta-analyses, systematic reviews, or RCT publication types returned 3 indexed records (`39560119`, `39379481`, `33814437`) and no new independent systematic reviews or meta-analyses beyond the previously indexed 2022 integrated analysis (`35166303`).
- **Regulatory/safety check (2025–2026)**: No FDA safety alerts, bans, or EFSA toxicological warnings specific to β-lactolin were identified.

### 2. Newly Verified Publication (Added to `new_pmids`)
- **PMID `42785177`** — Mizukami N, Miwa K, Umeda K, Fukuda T, Takano N (*Biochem Biophys Res Commun*, 2026 Oct 29; Tokyo Medical University). **Preclinical / in vitro mechanistic study** in human neuroblastoma SH-SY5Y cells identifying prohibitin 2 (PHB2) as a direct binding partner of GTWY. GTWY increased prohibitin complex abundance on blue native PAGE without changing PHB1 or PHB2 expression, and PHB2 knockdown abolished GTWY's mitochondrial protective effect. This adds mechanistic plausibility for mitochondrial protection, but provides no new human clinical efficacy or safety evidence.

### 3. Re-verification of Recent Indexed Human RCTs (`current_pmids`)
- **PMID `39560119`** (*Nutr Neurosci*, 2025 Jul; Kirin Central Research Institute): 24-week RDBPCT in 48 adults aged ≥50 y with mild cognitive impairment (MMSE-J 24–28, CDR 0.5) receiving 1.8 mg/day β-lactolin vs placebo. **Primary inter-group outcomes (MMSE-J and MoCA-J) were not statistically significant.** Exploratory intra-group delayed recall (MoCA-J: `p = 0.0256` at 12 w; `p = 0.0175` at 24 w) and a female-only subgroup analysis of total MoCA-J at 24 w (`p = 0.0253`) reached significance, but recruitment was lower than planned (48 enrolled of 422 screened), leaving efficacy in MCI inconclusive.
- **PMID `39379481`** (*Sci Rep*, 2024 Oct 8; Kirin Central Research Institute): 6-week RDBPCT in 60 healthy adults (45–64 y) with relatively low psychological health receiving 1.6 mg/day β-lactolin vs placebo. Inter-group changes significantly favored β-lactolin on STAI trait anxiety (`p = 0.046`) and Perceived Stress Scale (`p = 0.043`), alongside improvements in SF-36 vitality and mental health summary scores and higher salivary IgA; the 45–54 y subgroup showed lower subjective stress and salivary prostaglandins.

### 4. Earlier Indexed Evidence Base (Verified via `esummary`)
All 6 prior entries remain valid: cognitive RCTs in healthy adults (`30011836`, *Nutrients* 2018, n = 101) and older adults (`31068787`, *Front Neurosci* 2019, n = 114); DLPFC cerebral blood flow RCTs (`32989176`, *Aging* 2020; `33525551`, *J Clin Med* 2021); P300 event-related potential RCT (`33814437`, *J Alzheimers Dis* 2021); and the integrated RCT analysis (`35166303`, *J Nutr Health Aging* 2022).

### 5. Verdict Rationale (`CONFIRMED`, Tier 3)
The evidence remains consistent with **Tier 3**: promising but modest human signals in healthy adults (memory, prefrontal activation, subjective stress/anxiety), yet dominated by small, manufacturer-affiliated (Kirin) trials lacking independent replication. The only MCI trial (`39560119`) missed its primary inter-group endpoints, no safety alerts arose, and the single newly published paper (`42785177`) is in vitro mechanistic work. Maintaining Tier 3 while indexing `42785177` is warranted.

```json
{
  "new_pmids": [
    "42785177"
  ]
}
```