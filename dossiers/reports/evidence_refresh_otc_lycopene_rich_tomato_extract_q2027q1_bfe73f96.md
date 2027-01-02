<!-- task_key=evidence_refresh:otc:lycopene_rich_tomato_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch: Lycopene-Rich Tomato Extract (OTC)

**Verdict: `CONFIRMED` at Tier 3.**  
Although the pre-fetched 2024–2026 query returned zero hits, targeted live NCBI PubMed verification (`esearch`/`esummary`/`efetch`) identified several relevant 2025–2026 human reviews, RCTs, regulatory opinions, and product-quality analyses. None report hard clinical endpoint breakthroughs or regulatory safety recalls justifying a tier change from Tier 3.

#### Comparison Against Current Dossier (`current_pmids`)
The existing dossier already captures core human domains and updated EU exposure data: cardiovascular risk factors (`37496241`, 34 RCTs: reduced MDA, null lipids/glycemic endpoints), endothelial function (`42588128`, Aug 2026 SR/MA: FMD MD +1.36%, 95% CI 0.20–2.51, p = 0.02, n = 182), UV-induced skin photoprotection (`36606553`, 21 trials), plasma bioavailability (`9846845`), liver-enzyme safety (`41437050`, Dec 2025 SR/MA of 15 carotenoid RCTs, n = 757: non-significant ALT/AST/ALP/GGT changes), and EFSA's ADI context (`37207273`, 2023; `41972196`, Apr 2026).

#### Newly Verified Evidence Added (`new_pmids`)
- **PMID `41369612` (*Food Funct*, Jan 2026) — Umbrella review of CV intervention SRs/MAs:** Across 9 SRs (7 MAs; 5 moderate-to-high-quality MAs synthesized), tomato-derived lycopene (5–30 mg/day) lowered blood pressure with GRADE high certainty, while lipid effects remained inconsistent (very low certainty for HDL-C due to heterogeneity). Because outcomes are surrogate risk markers and combine dietary tomato and supplemental matrices, this corroborates rather than upgrades Tier 3.
- **PMID `40013157` (*Front Nutr*, 2025) — Cancer dose-response MA (prospective cohorts):** Across 121 cohorts (119 in MA; 108,574 cases, 10,375 deaths), high vs. low lycopene intake (RR 0.95, 95% CI 0.92–0.98) and blood levels (RR 0.89, 95% CI 0.84–0.95) tracked modestly lower overall cancer risk, with a borderline linear inverse prostate-cancer association (RR 0.99, 95% CI 0.97–1.00, p = 0.045) and inverse cancer-mortality associations (intake RR 0.84; blood RR 0.76, high heterogeneity I² 70.9–86.5%). Observational data cannot establish causal benefit for OTC extracts.
- **PMID `40507061` (*Nutrients*, May 2025) — Mental health RCT SR:** Across 6 RCTs (1.35–27.8 mg/day), none of the 4 placebo-controlled comparisons detected between-group differences; all 3 low-risk-of-bias trials were null.
- **PMID `42121526` (*Foods*, May 2026) — Commercial supplement quality & safety evaluation:** HPLC analysis found lycopene up to 70% above label claims and trace methomyl (0.059 mg/kg; not EU-approved, below MRL) in one commercial product, while heavy metals and microbiological purity met regulatory limits. This flags OTC quality-control variability rather than clinical toxicity.

#### Additional Verified Context (Not Added to `new_pmids`)
- **PMID `40936452` (*Food Funct*, Sep 2025):** 12-week double-blind RCT (72 analyzed) of tomato juice (15.0 mg) and high-lycopene tomato juice (26.7 mg) vs. placebo (0.7 mg) improved FMD (6.1% and 7.0% vs. 5.4%, p < 0.001) without oxidative stress or NO changes; whole-juice matrix, likely captured by `42588128`.
- **PMID `40566597` (*Life (Basel)*, Jun 2025):** SR/MA (25 studies pooled) linked lowest serum lycopene with MAFLD (OR 1.39, 95% CI 1.02–1.89, p = 0.0388); null for HbA1c, diabetes history, and weight status.
- **PMID `40371319` (*EFSA J*, May 2025):** NDA Panel cleared *yellow* tomato extract (low-lycopene, ≤0.4%; ≤0.4 mg/day at 100 mg/day adult supplement dose, ~1.1% of the 0.5 mg/kg bw/day ADI) as a novel food — distinct from lycopene-rich red tomato extracts, whose cumulative intake can double background exposure in supplement users (`41972196`).
- **PMID `42765324` (*Food Funct*, Oct 2026) & `40872563` (*Pharmaceuticals (Basel)*, Aug 2025):** Exploratory plasma miRNA modulation (n = 22 RCT) and early bone-tissue review (6 clinical, 15 preclinical studies); insufficient to change clinical tiering.

#### Safety & Regulatory Note
No new FDA/EFSA safety alerts or hepatotoxicity signals affect standard tomato-derived lycopene extracts; EFSA's ADI remains **0.5 mg/kg bw/day** from all combined sources, and third-party analytical testing is advisable given `42121526`.

#### Conclusion
Retain **Tier 3** (`CONFIRMED`) and attach the 4 newly verified PMIDs (`41369612`, `40013157`, `40507061`, `42121526`).

```json
{
  "new_pmids": [
    "41369612",
    "40013157",
    "40507061",
    "42121526"
  ]
}
```