<!-- task_key=evidence_refresh:otc:fermented_soybean_dw2009_l_plantarum_c29:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched PubMed batch hit HTTP 429, this watch performed live NCBI Entrez queries (`esearch`, `esummary`, `efetch`, and `elink` citations of PMID `30717153`) plus targeted regulatory web screening (FDA, EFSA, MFDS). No new independent human RCT or safety alert warrants changing Tier 3 for Fermented Soybean DW2009 (*Lactiplantibacillus plantarum* C29).

### 1. DW2009-Specific Evidence (Unchanged)
- **Pivotal RCT (`30717153`, *Nutrients* 2019, already indexed):** 12-week, multicenter, double-blind, placebo-controlled trial in 100 adults with MCI (800 mg/day DW2009 vs placebo). Improved composite cognition (z = 2.36, p for interaction = 0.02) and attention (z = 2.34, p = 0.02), correlating with higher serum BDNF (t = 2.83, p = 0.007).
- **2026 Secondary Analysis (`41926310`, *Curr Alzheimer Res* 2026, already indexed):** Post-hoc subgroup analysis of the **same** n = 100 MCI trial, reporting larger serum BDNF increases in older men (≥ 68 y), lower education (≤ 11 y), frequent exercise (≥ 5×/week), and normal BMI (18.5–22.9 kg/m²). Exploratory; not an independent replication.
- **2026 Toxicology Study (`42388456`, *Toxicol Rep* 2026, already indexed):** Confirmed antibiotic susceptibility; no hemolysis, virulence factors, toxins, biogenic amines, mucin degradation, or genotoxicity; 90-day repeated-dose oral NOAEL = 3,000 mg/kg/day in rats.
- **PubMed Search Coverage:** Live searches for `DW2009`, `DW-2009`, `plantarum C29`, `Lactiplantibacillus C29`, `Lactobacillus C29`, `KCCM10885`, and `C29-fermented` returned no additional 2024–2026 DW2009 human trials (older non-indexed hits were 2012–2021 preclinical papers or errata).

### 2. New Contextual Meta-Analyses & Reviews (2025–2026, citing `30717153`)
Consistent with existing class-level references in this entry (`32048288`, `31504836`, `26565435`), four PubMed-indexed syntheses published in 2025–2026 cite the DW2009 trial and frame its certainty:
- **`42819170` (*Front Nutr* 2026, SR/MA, 24 RCTs, n = 1,809, mean age ≥ 60 y):** Pooled MMSE g = 1.02 (95% CI 0.36–1.68; I² = 90.84%), driven by Alzheimer's disease (g = 1.46; 95% CI 1.14–1.79); non-AD cognitive impairment was non-significant (g = 0.49; 95% CI −0.78 to 1.77), as was RBANS (g = 0.46; 95% CI −0.50 to 1.41). Authors note small evidence base and high heterogeneity preclude firm conclusions.
- **`42137868` (*Front Nutr* 2026, SR/NMA in MCI, 13 RCTs, n = 2,451):** PUFA ranked first (SMD 0.91; 95% CI 0.21–1.61); pooled effects on BDNF and Aβ40 were non-significant (I² = 96%, attenuated after removing high-risk-of-bias studies).
- **`41291638` (*BMC Complement Med Ther* 2025, SR/MA, 34 RCTs, n = 2,390):** At 12 weeks, modest gains on MMSE (MD 4.23; 95% CI 2.77–5.68, I² = 0%), MoCA (MD 1.21; 95% CI 0.06–2.36, I² = 35%), and CFT (MD 3.94; 95% CI 3.20–4.69, I² = 0%), rated low to very low certainty; adverse events RR 0.91 (95% CI 0.65–1.27, very low certainty).
- **`40790243` (*BMC Nutr* 2025, GRADE dose-response MA, 20 RCTs, n = 2,372):** Serum BDNF WMD = 0.18 (95% CI 0.11–0.26; I² = 96%); stronger beyond 10 weeks (WMD = 1.69; 95% CI 1.13–2.26; I² = 46%; non-linear duration p = 0.02); overall GRADE certainty **very low**.
- *Note on non-DW2009 matrix comparator:* `41010462` (*Nutrients* 2025) tested a **non-probiotic** fermented soy powder in 61 cognitively healthy older adults (47 completers; memory p = 0.041), excluded from `new_pmids` because it uses a distinct non-C29 product.

### 3. Safety & Tier Rationale
No FDA, EFSA, or MFDS safety alerts, recalls, or serious human adverse event signals were identified. Preclinical safety (`42388456`) is reassuring. However, DW2009-specific human evidence still rests on a single n = 100 12-week MCI RCT without independent replication, and broader 2025–2026 syntheses show high heterogeneity and low to very low certainty. **Tier 3 remains accurate.**

```json
{
  "new_pmids": [
    "42819170",
    "42137868",
    "41291638",
    "40790243"
  ]
}
```