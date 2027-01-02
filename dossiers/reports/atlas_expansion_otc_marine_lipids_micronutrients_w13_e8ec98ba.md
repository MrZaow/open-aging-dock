<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w13 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 13 OTC Expansion — Marine Lipids, Fat-Soluble Vitamins, Trace Minerals & Dietary Sterols

This expansion identifies **12 novel OTC candidates** across all four sub-pillars of `marine_lipids_micronutrients` (657 existing slugs). Every cited identifier was live-verified as a human **Randomized Controlled Trial** via NCBI PubMed `esummary.fcgi` and full-abstract `efetch.fcgi` checks.

### De-duplication & Screening Notes
- **Avoided `existing_sample` overlap:** Excluded Calanus wax esters, herring roe phospholipids, microalgal polar-lipid EPA (AlmegaPL), gamma-tocopherol, Se-methyl-L-selenocysteine (SeMSC), and generic phytosterol-phospholipid complexes, as well as core staples (standard omega-3, vitamin D3, iron salts, selenium, chromium picolinate).
- **Quality filtering:** Screened out a 2026 liposomal vitamin D3 abstract exhibiting suspicious wording and identical bone-density statistics across skeletal sites, selecting the registered `NCT05209425` micellar vitamin D3 RCT (`38892507`) instead. Also excluded colorless tomato carotenoids (`30836363`) because the tested complex was confounded by lycopene, and excluded a SARS-CoV-2 antiviral phase I sodium copper chlorophyllin trial (`41453293`) as lower aging-relevance. Scallop plasmalogens (`28259590`) were held back due to higher collision risk with an existing plasmalogen slug.

### Verified Candidate Matrix

| Sub-Pillar | Candidate | PMID | Design & Year | Core Human Signal & Key Nuance |
| :--- | :--- | :--- | :--- | :--- |
| Marine/n-3 | Cetoleic Acid-Rich Mackerel Oil | 42529937 | DB-RCT, n=49, 4 wk (2026) | Raised plasma ETA/EPA & RBC ETA vs n-3-matched oil; null on lipids, glucose, CRP |
| Marine/n-3 | Self-Emulsifying Omega-3 EE (AquaCelle) | 31637467 | DB-RCT PK, single dose (2020) | 3.7x Cmax & 7.1x AUC0-24h for EPA+DHA under low-fat intake vs plain EE |
| Marine/n-3 | Monoacylglycerol Omega-3 (MAG-EPA/DHA) | 33011737 | DB crossover RCT, n=20 (2021) | 3x EPA & 2.5x DHA peak vs EE; removed sex difference in absorption |
| Marine/n-3 | Alkylglycerol-Rich Shark Liver Oil (Alkyrol) | 34146594 | DB crossover RCT, n=10 (2021) | Enriched plasmalogens/ether lipids; reduced free cholesterol, TG, CRP |
| Marine/n-3 | Green-Lipped Mussel Lipid (PCSO-524) | 23660397 | DB crossover RCT, n=20 (2013) | Blunted post-EVH FEV1 fall; reduced airway leukotrienes & 8-isoprostane |
| Fat-Soluble Vit. | Micellar Vitamin D3 (LipoMicel) | 38892507 | 4-arm DB-RCT, n=35 (2024) | ~6x 25(OH)D iAUC at 1000 IU/d vs standard D3; no difference at 2500 IU/d |
| Trace Mineral | Seaweed Multi-Mineral Complex (Aquamin) | 41359652 | Pilot RCT, n=28, 180 d (2025) | -24% vs +38% cumulative biomarker shift; +7.3% hip strength index |
| Trace Mineral | Choline-Stabilized Orthosilicic Acid | 28056936 | Multicenter DB-RCT, n=166 (2017) | Null overall knee OA outcome; WOMAC & biomarker gains in men only |
| Trace Mineral | Calcium Fructoborate | 25433580 | DB-RCT, 30 d (2015) | 112 mg/d lowered CRP, IL-1beta, MCP-1, LDL, TG, Hcy vs baseline; IL-6 down vs placebo |
| Trace Mineral | Chromium Dinicocysteinate | 22674882 | 3-arm DB-RCT, n=74 (2012) | Lowered HOMA-IR, insulin, TNF-alpha, protein oxidation vs baseline (CP null); HbA1c unchanged |
| Trace Mineral | Sucrosomial Iron (Ferric Pyrophosphate) | 34710946 | Prospective RCT, n=1,000 (2021) | Pre-op 60 mg/d raised Hb +0.67 g/dL & halved transfusions; 98% tolerability |
| Dietary Sterol | Aloe Vera Gel Phytosterols (Aloe Sterol) | 32515040 | DB-RCT, n=122, 12 wk (2020) | Low-dose oral sterol cut TEWL and raised dermal collagen score vs placebo |

### Downstream Grading Priorities
1. **Formulation/PK vs outcome trials:** AquaCelle, MAG-EPA/DHA, and LipoMicel prove superior human exposure rather than hard longevity endpoints and should be scored accordingly.
2. **Small-n and subgroup caveats:** Alkyrol (n=10), PCSO-524 (n=20), and Aquamin (n=28) are small exploratory RCTs; ch-OSA's knee OA efficacy rests on a sex-stratified subgroup after a null primary ITT result.
3. **Statistical framing:** Both Calcium Fructoborate (`25433580`) and Chromium Dinicocysteinate (`22674882`) report several key reductions relative to baseline, requiring careful effect-size extraction during full dossier synthesis.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Cetoleic Acid-Rich Mackerel Oil",
      "pmid": "42529937",
      "rationale": "A 4-week double-blind RCT in 49 healthy adults (Br J Nutr, 2026) found mackerel oil rich in cetoleic acid raised plasma 20:4n-3 and EPA, increased erythrocyte 20:4n-3, and reduced PBMC ELOVL5 expression versus an n-3-matched control oil."
    },
    {
      "name": "Self-Emulsifying Omega-3 Ethyl Esters (AquaCelle)",
      "pmid": "31637467",
      "rationale": "A single-dose (680 mg oil: 272 mg EPA EE, 204 mg DHA EE) randomized double-blind PK trial under low-fat conditions (Eur J Nutr, 2020) showed AquaCelle increased total EPA+DHA Cmax 3.7-fold and AUC0-24h 7.1-fold versus unformulated ethyl"
    },
    {
      "name": "Monoacylglycerol Omega-3 (MAG-EPA/DHA)",
      "pmid": "33011737",
      "rationale": "In a double-blind randomized crossover PK trial in 20 adults given a single 3 g n-3 dose (Eur J Clin Nutr, 2021), predigested monoacylglycerol omega-3 yielded 3-fold higher peak plasma EPA and 2.5-fold higher DHA than ethyl esters."
    },
    {
      "name": "Alkylglycerol-Rich Shark Liver Oil (Alkyrol)",
      "pmid": "34146594",
      "rationale": "A double-blind placebo-controlled crossover RCT in 10 overweight/obese men taking 4 g/day Alkyrol for 3 weeks (J Lipid Res, 2021) enriched plasma and leukocyte plasmalogens and related ether lipids."
    },
    {
      "name": "Green-Lipped Mussel Lipid Fraction (PCSO-524)",
      "pmid": "23660397",
      "rationale": "In a double-blind placebo-controlled crossover RCT in 20 asthmatics over 3 weeks (Respir Med, 2013), this stabilized Perna canaliculus marine lipid fraction attenuated maximal post-hyperpnea FEV1 decline (-8.4% vs -22.5% placebo, p <"
    },
    {
      "name": "Micellar Vitamin D3 (LipoMicel)",
      "pmid": "38892507",
      "rationale": "A 60-day four-arm double-blind pilot RCT in 35 healthy adults (Nutrients, 2024; NCT05209425) showed micellar vitamin D3 (1000 IU/day) increased incremental 25(OH)D AUC(5-60) roughly 6-fold versus standard cholecalciferol (992 vs 177"
    },
    {
      "name": "Seaweed Multi-Mineral Complex (Aquamin)",
      "pmid": "41359652",
      "rationale": "In a 180-day NIH-funded randomized pilot biomarker trial in 28 ulcerative colitis patients (PLoS One, 2025; NCT03869905), Aquamin reduced cumulative pre-post disease biomarkers by 24% versus a 38% increase on placebo (p = 0.0284)."
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "28056936",
      "rationale": "A 12-week multicenter double-blind placebo-controlled RCT in knee osteoarthritis (211 randomized, 166 analyzed; BMC Musculoskelet Disord, 2017; ISRCTN88583133) found no overall difference across the full cohort."
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "25433580",
      "rationale": "A 30-day double-blind placebo-controlled RCT in healthy adults (Biol Trace Elem Res, 2015; ISRCTN90543844) found 112 mg/day calcium fructoborate lowered CRP by 31.3%, IL-1beta by 29.2%, MCP-1 by 31%, LDL by 9.8%, triglycerides by 9.1%, and"
    },
    {
      "name": "Chromium Dinicocysteinate",
      "pmid": "22674882",
      "rationale": "A 3-month three-arm double-blind placebo-controlled RCT in type 2 diabetes (74 completers; Mol Nutr Food Res, 2012) compared chromium dinicocysteinate (CDNC) directly against chromium picolinate and placebo."
    },
    {
      "name": "Sucrosomial Iron (Ferric Pyrophosphate)",
      "pmid": "34710946",
      "rationale": "A prospective randomized study of 1,000 elective heart surgery patients (Surg Technol Int, 2021; NCT03560687) found 1 month of oral sucrosomial iron (60 mg/day) raised admission hemoglobin by 0.67 g/dL versus no treatment (p < 0.001)."
    },
    {
      "name": "Aloe Vera Gel Phytosterols (Aloe Sterol)",
      "pmid": "32515040",
      "rationale": "A 12-week double-blind placebo-controlled RCT in 122 healthy volunteers (J Dermatol, 2020) tested low-dose Aloe sterol (roughly half of a prior 40 mcg/day regimen). Treatment significantly reduced transepidermal water loss and increased"
    }
  ]
}
```