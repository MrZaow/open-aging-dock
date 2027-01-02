<!-- task_key=evidence_refresh:otc:glycine_free_amino_acid_standalone:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Decision: Tier 3 Confirmed

Current classification (**Tier 3 — standalone oral glycine**) remains accurate following a 90-day / 2024–2026 NCBI PubMed evidence refresh and regulatory safety check. No large, long-term human randomized controlled trials (RCTs) have established geroprotective, lifespan/healthspan, or definitive cardiometabolic outcomes for standalone glycine, nor were major FDA or EFSA safety alerts identified.

### Search & Triage Notes
- The pre-fetched automated PubMed query returned `HTTP 429` (`pubmed_recent_error`). All 6 pre-fetched records in `pubmed_general_rcts` (`43251762`, `43246656`, `43241507`, `43201014`, `43190988`, `43190641`) were off-topic (e.g., sivelestat in ARDS, glyphosate in fish, surfactants, chalazion, HIV antibodies, bitopertin in protoporphyria) and were excluded.
- Direct NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) verified all 5 existing citations (`22529837`, `37851316`, `35975308`, `35821844`, `21936588`). Notably, `37851316` (2024 Feb, *GeroScience*) already captures the systematic review of glycine administration (18 studies in healthy and 34 in diseased adult populations), which concluded that small sample sizes and risk of bias warrant larger, longer-term trials for aging outcomes. Two existing citations (`35975308`, `35821844`) evaluate GlyNAC combinations rather than standalone glycine.

### Newly Verified 2024–2026 Human Evidence (Added to `new_pmids`)
- **PMID `42687500` (2026, *J Diet Suppl*, Scoping Review):** PRISMA-ScR review searching through July 9, 2026 (21 records, 22 unique trials: 14 pharmacokinetic, 3 standalone glycine sleep trials, 5 collagen peptide trials across 4 records). Oral glycine-containing interventions increased circulating glycine in a dose-dependent manner; all 3 standalone glycine sleep trials reported improvement on ≥1 sleep outcome, while authors emphasized that larger mechanistic trials with standardized sleep outcomes are still needed.
- **PMID `41107432` (2025 Oct 17, *Sci Rep*, Clinical Trial, NCT04658134):** Exploratory 2-week study of dietary glycine (100 mg/kg/day) in 19 adults with severe obesity (BMI 38.3 ± 5.3 kg/m²). Supplementation raised plasma glycine and urinary acylglycine excretion, lowered plasma triglycerides and aminotransferases, and improved the glutamate-serine-glycine index (indirect MASLD marker), with no change in body weight or glutathione (GSH). Plasma serine, homocysteine, cysteine, and folate also rose (1-carbon cycle flux).
- **PMID `41109034` (2025 Nov, *Clin Nutr*, RCT, ACTRN12618000409279):** Blinded pilot RCT in 29 mechanically ventilated critically ill patients (placebo n=10; 0.2 g/kg/day n=9; 0.4 g/kg/day n=10; ≤7 days). High-dose enteral glycine raised plasma glycine AUC240 (MD 759.40 μmol/L·min, 95% CI 219.27–1299.54, p=0.008) and muscle glycine (MD 0.16 nmol/mg wet mass, 95% CI 0.08–0.23, p=0.001). Quadriceps thickness attenuation was non-significant (MD 0.11 cm, 95% CI −0.10 to 0.31, p=0.299) and myofiber diameter was unchanged; shorter ICU/hospital admissions were observed.
- **PMID `41189445` (2025 Dec, *Alcohol Clin Exp Res (Hoboken)*, RCT):** Human laboratory trial (n=48 completing alcohol challenge) using oral glycine 0.12 g/kg vs placebo for 5 days. Serum glycine rose 125%, but craving and alcohol consumption did not differ from placebo (peak stimulatory effects were slightly higher; craving–intake coupling was dissociated).

### Additional Context & Safety Signal Check
- Two supporting reviews verified via PubMed (`42939612`, 2026 Oct, *Curr Issues Mol Biol*, MASLD; `39453231`, 2024 Sep, *Sports (Basel)*, performance/recovery) reiterate the scarcity of definitive human RCTs.
- **Safety:** No FDA or EFSA safety alerts, bans, or recalls targeting standalone glycine supplements were found for 2024–2026. Minor monitoring notes include elevated plasma homocysteine during short-term 100 mg/kg/day dosing in severe obesity (`41107432`) and review-level caution that very high doses (>500 mg/kg body mass) could induce cytotoxic effects and acute glutamate toxicity (`39453231`).

### Rationale for `CONFIRMED`
Evidence continues to show good tolerability and modest short-term sleep/PK signals, but remains preliminary and mixed across metabolic, muscle, and CNS endpoints. Tier 3 stands unchanged.

```json
{
  "new_pmids": [
    "42687500",
    "41107432",
    "41109034",
    "41189445"
  ]
}
```