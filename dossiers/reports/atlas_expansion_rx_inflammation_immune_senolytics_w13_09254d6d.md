<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w13 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 13 Expansion Summary — `inflammation_immune_senolytics` (`rx`)

This expansion proposes **12 genuinely novel off-patent Rx generics** targeting chronic inflammation, immune dysregulation, tissue/mucosal damage, and microvascular pathology, prioritized outside the 30-item `existing_sample` and core Western longevity/cardiovascular staples. All 12 candidates were checked for compound-patent expiry/generic status (predominantly Japan, Europe, and China pharmacopeias; several lack FDA approval in the United States) and live-verified against NCBI PubMed via `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

### Evidence Overview

| Candidate | Primary Mechanism / Class | Verified Human Study | Key Verified Signal |
| :--- | :--- | :--- | :--- |
| Iguratimod | Small-molecule DMARD (BAFF / B-cell / ESR modulation) | 2021 RCT, pSS, n=66 (`33118847`) | Improved ESSPRI (`p=0.016`), Schirmer's test, ESR, IgG, and BAFF vs placebo; 13.6% AE rate |
| Mizoribine | Oral purine-synthesis immunomodulator | 2025 Ph3 RCT, lupus nephritis (`40085084`) | Noninferior to IV cyclophosphamide across 40 centers; similar AE rates (80.5% vs 78.7%) |
| Bucillamine | Dithiol immunomodulatory DMARD | 1997 RCT, RA, n=46 (`9194208`) | Comparable to D-penicillamine with greater CRP/RF improvements and trend to fewer AEs |
| Suplatast Tosilate | Selective Th2 cytokine synthesis inhibitor | 2002 RCT, asthma, n=28 (`12375715`) | Reduced blood/sputum eosinophils, exhaled NO, and airway hyperresponsiveness |
| Ubenimex (Bestatin) | Oral aminopeptidase inhibitor / immunomodulator | 1993 RCT, ANLL, n=195 (`8347731`) | Prolonged median remission (508 vs 386 days, `p=0.0338`); no survival difference yet |
| Sivelestat | Selective neutrophil elastase inhibitor | 2017 Meta-analysis, 6 RCTs, n=804 (`29162066`) | Neutral on 28–30d mortality (RR 0.94, `p=0.718`); sensitivity analysis improved PaO2/FiO2 (`p<0.001`) |
| Rebamipide | Free-radical-scavenging mucosal anti-inflammatory | 2015 RCT, chronic gastritis, n=178 (`26369655`) | Reduced inflammation (`p<0.05`), intestinal metaplasia (`p=0.017`), CDX2, and TFF3 |
| Irsogladine Maleate | PDE-inhibiting mucosal anti-inflammatory | 2013 Ph2 RCT, mucositis, n=66 (`23152361`) | Cut 5-FU oral mucositis from 73% to 27% (`p<0.001`); no drug-related AEs reported |
| Erdosteine | Thiol antioxidant / anti-inflammatory mucolytic | 2018 Meta-analysis, 10 studies, n=1,278 (`29233650`) | Lowered COPD/chronic bronchitis exacerbation risk, duration, and hospitalizations |
| Thymalfasin (Thymosin Alpha-1) | Synthetic thymic immunomodulatory peptide | 2024 RCT, CRC resection, n=400 (`37248723`) | Lowered perioperative infection, complications, and recurrence; higher immune indices and DFS (`p<0.05`) |
| Doxofylline | Methylxanthine anti-inflammatory bronchodilator | 2025 Meta-analysis, 8 RCTs, n=1,627 (`39264111`) | Reduced adverse reactions (RR 0.71, 95% CI 0.60–0.84) with similar FEV1/FVC vs controls |
| Calcium Dobesilate | Vasoprotective microvascular anti-inflammatory | 2015 Meta-analysis, DR (`25528255`) | Reduced microaneurysms (RR 0.62), hemorrhages (RR 0.39), exudates (RR 0.31), and blood viscosity |

### Key Caveats & Atlas Notes

- **Evidence nuance:** Sivelestat's meta-analysis (`29162066`) did **not** improve short-term mortality, ventilation days, or ICU stay in ALI/ARDS, so any atlas entry should distinguish biomarker/oxygenation signals from hard survival outcomes.
- **Regulatory scope:** All 12 active ingredients have expired primary compound patents with generic or multi-source production in approved jurisdictions (e.g., Japan, China, South Korea, and/or parts of Europe), though several (e.g., iguratimod, mizoribine, suplatast tosilate, ubenimex, sivelestat, irsogladine, erdosteine, doxofylline, calcium dobesilate) lack standard FDA approval in the United States.
- **De-duplication note:** Because only a 30-item sample of the 364 existing atlas slugs was supplied, final de-duplication against the full backlog should be run by the orchestrator prior to ingestion.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Iguratimod",
      "pmid": "33118847",
      "rationale": "Off-patent small-molecule DMARD approved in Japan and China. In a 24-week placebo-controlled RCT of 66 primary Sjögren's syndrome patients, iguratimod significantly improved ESSPRI (p=0.016), Schirmer's test, ESR, and IgG while decreasing"
    },
    {
      "name": "Mizoribine",
      "pmid": "40085084",
      "rationale": "Off-patent oral lymphocyte-proliferation/purine-synthesis immunomodulator approved in Japan and Asia. In a 2025 multicenter phase 3 RCT across 40 centers in China comparing oral mizoribine to intravenous cyclophosphamide (with"
    },
    {
      "name": "Bucillamine",
      "pmid": "9194208",
      "rationale": "Off-patent dithiol immunomodulatory DMARD approved in Japan and South Korea. In a randomized controlled trial in 46 rheumatoid arthritis patients, bucillamine matched D-penicillamine overall (27% vs 33% response), outperformed it on tender"
    },
    {
      "name": "Suplatast Tosilate",
      "pmid": "12375715",
      "rationale": "Off-patent selective Th2 cytokine synthesis inhibitor approved in Japan. In a 28-day randomized trial of 28 mild-to-moderate asthma patients (100 mg t.i.d.), oral suplatast tosilate significantly reduced blood and sputum eosinophils,"
    },
    {
      "name": "Ubenimex (Bestatin)",
      "pmid": "8347731",
      "rationale": "Off-patent oral aminopeptidase inhibitor and immunomodulator developed in Japan. In a multicenter randomized trial of 195 adults with acute nonlymphocytic leukemia in complete remission, daily oral ubenimex (30 mg) significantly prolonged"
    },
    {
      "name": "Sivelestat",
      "pmid": "29162066",
      "rationale": "Off-patent selective neutrophil elastase inhibitor approved in Asian markets for acute lung injury. A 2017 meta-analysis of 6 RCTs (804 ALI/ARDS patients) found no significant effect on 28-30-day mortality (RR 0.94, p=0.718), ventilation"
    },
    {
      "name": "Rebamipide",
      "pmid": "26369655",
      "rationale": "Off-patent quinolone-derived free-radical scavenger and mucosal anti-inflammatory approved in Japan and Asia. In a 26-week RCT of 178 chronic gastritis patients (0.1 g t.i.d.), rebamipide significantly improved symptoms (p=0.0001), mucosal"
    },
    {
      "name": "Irsogladine Maleate",
      "pmid": "23152361",
      "rationale": "Off-patent phosphodiesterase-inhibiting mucosal protective and anti-inflammatory drug approved in Japan. In a double-blind, placebo-controlled phase II RCT of 66 patients receiving 5-fluorouracil chemotherapy, irsogladine (4 mg/day for 14"
    },
    {
      "name": "Erdosteine",
      "pmid": "29233650",
      "rationale": "Off-patent thiol-bearing antioxidant and anti-inflammatory mucolytic approved across European and international markets. A 2018 meta-analysis of 10 studies (1,278 chronic bronchitis/COPD patients) found erdosteine improved clinical scores"
    },
    {
      "name": "Thymalfasin (Thymosin Alpha-1)",
      "pmid": "37248723",
      "rationale": "Off-patent synthetic thymic peptide immunomodulator marketed globally outside the US. In a prospective RCT of 400 colorectal cancer resection patients receiving XELOX chemotherapy, adjunctive thymalfasin (1.6 mg twice or thrice weekly)"
    },
    {
      "name": "Doxofylline",
      "pmid": "39264111",
      "rationale": "Off-patent methylxanthine bronchodilator and anti-inflammatory agent marketed internationally. A 2025 meta-analysis of 8 RCTs (1,627 asthma patients) reported comparable FEV1 and FVC versus controls alongside significantly fewer adverse"
    },
    {
      "name": "Calcium Dobesilate",
      "pmid": "25528255",
      "rationale": "Off-patent vasoprotective and microvascular anti-inflammatory agent widely prescribed outside the US. A systematic review and fixed-effects meta-analysis of diabetic retinopathy trials showed significant reductions in retinal"
    }
  ]
}
```