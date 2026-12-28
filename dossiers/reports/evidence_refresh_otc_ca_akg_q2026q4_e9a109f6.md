<!-- task_key=evidence_refresh:otc:ca_akg:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

A targeted 90-day PubMed and clinical/regulatory review for **Ca-AKG (calcium alpha-ketoglutarate)** through December 2026 identified **no published primary efficacy outcomes from human randomized controlled trials (RCTs)** and **no human safety alerts, FDA recalls, or EFSA restrictions**. Accordingly, **Tier 3** remains appropriate, though newly indexed preclinical and observational publications materially temper enthusiasm and should be closely tracked until the ABLE trial reports primary endpoints.

### Pre-Fetched Record Assessment
- **PMID 41764984** (*Animal*, Mar 2026; Duan et al.): 9-week diet trial in 18 fattening Hu lambs comparing 0.5% AKG and 0.5% Ca-AKG on growth, digestibility, and rumen microbiota. Veterinary livestock nutrition study; not relevant to human longevity evidence or tiering.

### Newly Verified PubMed Evidence (2025–2026)
1. **Null multi-site lifespan replication — PMID 41843349** (*GeroScience*, Jun 2026; Korstanje et al., `doi:10.1007/s11357-026-02201-2`): The NIA Interventions Testing Program (ITP) evaluated 11 compounds, including alpha-ketoglutarate, in genetically heterogeneous UM-HET3 mice across three sites. None significantly extended lifespan in either males or females. Authors highlight timing, dosing, and the need for cautious interpretation of single-site/single-strain results such as the baseline C57BL/6 mouse study (**PMID 32877690**, *Cell Metab*, Sep 2020). Note: the PubMed abstract reports "alpha-ketoglutarate" without specifying salt form or dose.
2. **Observational epigenetic cohort — PMID 42166733** (*Aging Cell*, Jun 2026; Pabis et al., `doi:10.1111/acel.70517`): Cross-sectional cohort of 4,260 health enthusiasts using a proprietary 9-CpG saliva methylation clock (MAE 5.4 years). Delayed-release Ca-AKG + vitamin ("Rejuvant") showed a 1.8-year lower adjusted Age Residual cross-sectionally, whereas regular AKG was smaller and non-significant; in a longitudinal subset, odds of lower Age Residual with delayed-release Ca-AKG were **not statistically significant after multivariate correction**. Authors note healthy-user and recruitment bias.
3. **ABLE RCT operational updates (no primary endpoints yet) — PMID 42789532** (*PLOS Digit Health*, Sep 2026; Lu et al., `doi:10.1371/journal.pdig.0001691`) and **PMID 40819772** (*Exp Gerontol*, Oct 2025; Lim et al., `doi:10.1016/j.exger.2025.112867`): Both report feasibility metrics from the double-blind, placebo-controlled **ABLE** RCT (`NCT05706389`; 1 g/day sustained-release Ca-AKG vs. placebo for 6 months + 3-month follow-up in 120 middle-aged adults aged 40–60 years; n=59 AKG, n=61 placebo; >90% supplement adherence, 17% dropout). **Neither paper reports primary DNA methylation age or clinical efficacy outcomes.**
4. **Preclinical sex-dependent oncology nuance — PMID 42776841** (*Cell Rep*, Oct 2026; Alcaraz et al., `doi:10.1016/j.celrep.2026.118052`): In a mouse lung adenocarcinoma model, dietary Ca-AKG reduced tumor area and repressive histone marks (H3K27me3, H3K9me3) in female mice, but **increased tumor area and elevated H3K27me3 in male mice**. Preclinical only (not a human safety alert), warranting sex-stratified monitoring in human trials.
5. **Non-gerotherapeutic systematic review — PMID 41504365** (*J Burn Care Res*, May 2026; Niederegger et al.): PRISMA review of 15 studies (1984–2024) on α-KG/ornithine α-ketoglutarate (OKG) in severe burn care; distinct clinical indication and predominantly OKG salt.

### Regulatory Status & Next Trigger
No FDA or EFSA safety alerts or bans specific to dietary supplement Ca-AKG were identified as of late 2026. Retain **Tier 3**, index the four newly verified PMIDs (`41843349`, `42166733`, `42789532`, `42776841`), and trigger a full `UPDATED` review once peer-reviewed primary outcomes from **ABLE (`NCT05706389`)** are published—at which point atlas copy should also explicitly reflect the null NIA ITP lifespan replication (`41843349`) and sex-dependent mouse LUAD signal (`42776841`).

```json
{
  "new_pmids": [
    "41843349",
    "42166733",
    "42789532",
    "42776841"
  ]
}
```