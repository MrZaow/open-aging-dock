<!-- task_key=atlas_expansion:otc:bioavailable_forms:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 10 Discovery Overview (`bioavailable_forms` / OTC)

This wave proposes 12 distinct, non-duplicated OTC bioavailable delivery forms and standardized extracts outside the core staple roster and the 40-item `existing_sample`. All cited PMIDs were live-verified on NCBI PubMed via `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` XML with `Humans` MeSH indexing confirmed for every entry (11 RCTs and 1 double-blind human crossover bioavailability study).

### Coverage by Delivery Mechanism

- **Phytosome (1):** `Bergamot Phytosome (Citrus bergamia)` (PMID 33188552) — phospholipid complex evaluated in overweight/mildly hypercholesterolemic adults (n=64, 12 wk), demonstrating reduced visceral adipose tissue, total cholesterol, and LDL-C vs placebo at day 30 without glycemic or HDL/triglyceride shifts.
- **Sucrosomial / Co-Ultramicronized Lipid Matrices (3):**
  - `Sucrosomial Magnesium` (PMID 29630135) — encapsulated formulation compared head-to-head against magnesium oxide, citrate, and bisglycinate (350 mg single-day double-blind crossover) with higher 24-h blood and urine magnesium increases vs magnesium oxide.
  - `Sucrosomial Iron` (PMID 33263170) — oral encapsulation designed to bypass conventional intestinal absorption pathways, studied in a multicenter RCT vs intravenous sodium ferrigluconate in sideropenic anemia refractory/intolerant to iron sulfate.
  - `Co-Ultramicronized PEA-Luteolin` (PMID 36455453) — co-ultramicronized palmitoylethanolamide/luteolin (700 mg + 70 mg BID, 8 wk, n=39 post-COVID patients) restoring cortical GABA(B)-ergic inhibition (LICI) and LTP-like plasticity vs placebo.
- **Chelates & Stabilized Mineral Complexes (2):**
  - `Calcium Fructoborate` (PMID 21607703) — organic boron chelate complex tested in a 2-week pilot RCT (60 completers) in primary knee osteoarthritis, modulating CRP, fibrinogen, and ESR vs placebo with no serious adverse events.
  - `Choline-Stabilized Orthosilicic Acid (ch-OSA)` (PMID 18547426) — bioavailable orthosilicic acid complex (3, 6, 12 mg Si/d + Ca/Vit D3, 12 mo, 136 completers) elevating serum PINP at 6 and 12 mg Si without clear dose-response or overall lumbar spine BMD change; a separate knee OA RCT (PMID 28056936) showed no overall effect but a male-subgroup WOMAC signal.
- **Dihydro / Reduced & Active Metabolite Forms (2):**
  - `Dihydrocapsiate` (PMID 20826626) — non-pungent capsinoid (3 or 9 mg/d, 28 d, n=78 healthy adults); pooled active arms slightly raised resting metabolic rate (+53 vs −1 kcal/d placebo, p=0.04) with no fat-oxidation change.
  - `Natural S-Equol (SE5-OH)` (PMID 21252728) — reduced daidzein metabolite stereoisomer (10 mg/d, 12 mo, n=93 non-equol-producing postmenopausal women) lowering urinary deoxypyridinoline (−23.94% vs −2.87%, p=0.020) and preserving whole-body BMD without altering sex/thyroid hormones. Supporting PK RCT (PMID 19776178, n=12) showed 8-h half-life and 82% urinary recovery at 10 and 30 mg.
- **Standardized Extracts (4):**
  - `Standardized Lemon Eriocitrin (Eriomin)` (PMID 31183921) — 12-wk RCT (n=103 prediabetic adults, 200–800 mg/d) lowering glucose (−5%), HbA1c (−2%), hsCRP (−12%), IL-6 (−13%), and raising GLP-1 (+15%) and adiponectin (+19%), reversing prediabetes in 24%; replicated in a 200 mg/d crossover RCT (PMID 35796695).
  - `White Mulberry Leaf Extract (Reducose)` (PMID 38892603) — crossover RCT (n=37 healthy adults, 200/225/250 mg) blunting post-meal glucose iAUC 120 by 30%–33% and insulin iAUC 120 significantly across all three doses.
  - `French Oak Wood Extract (Robuvit)` (PMID 32230721) — *Quercus robur* extract (≥40% ellagitannins, 300 mg/d, 4 wk) improving SF-36 general/mental health and lowering oxidative stress and MMP-9 post-hysterectomy vs placebo (differences converged by week 8).
  - `Maqui Berry Extract (Delphinol)` (PMID 26400431) — standardized anthocyanin extract (n=42, age 45–65, 4 wk) lowering Ox-LDL and urinary F2-isoprostanes vs baseline, with effects resolving by 40-day follow-up and no lipid/BP changes.

### Key Limitations & Screening Notes

None of the proposed entries appear in `existing_sample` (verify deduplication against all 564 backlog slugs server-side). Several candidates rest on pilot or short-duration RCTs (e.g., `Calcium Fructoborate`, `Robuvit`, `Delphinol` within-group primary shift), modest effect sizes (`Dihydrocapsiate`), or specialized clinical indications (`Sucrosomial Iron`, `Co-Ultramicronized PEA-Luteolin`); downstream evidence grading should reflect those constraints rather than extrapolating long-term lifespan outcomes.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Bergamot Phytosome (Citrus bergamia)",
      "pmid": "33188552",
      "rationale": "Phospholipid-complexed Citrus bergamia extract tested in a 12-week RCT of 64 overweight or class I obese adults with mild hypercholesterolemia (500 mg tablets twice daily)."
    },
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "29630135",
      "rationale": "Encapsulated magnesium delivery matrix compared against magnesium oxide, citrate, and bisglycinate (350 mg doses) in a single-day double-blind repeated crossover study in healthy adults."
    },
    {
      "name": "Sucrosomial Iron",
      "pmid": "33263170",
      "rationale": "Oral encapsulated iron formulation designed to bypass conventional intestinal absorption pathways and improve gastrointestinal tolerability. Evaluated in a multicenter RCT against intravenous sodium ferrigluconate in patients with"
    },
    {
      "name": "Co-Ultramicronized PEA-Luteolin",
      "pmid": "36455453",
      "rationale": "Co-ultramicronized palmitoylethanolamide/luteolin composite (700 mg + 70 mg twice daily for 8 weeks) evaluated in an RCT of 39 post-COVID-19 patients with persistent cognitive difficulties and fatigue."
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "21607703",
      "rationale": "Organic boron-fructose chelate complex tested in a 2-week double-blind placebo-controlled pilot RCT in primary knee osteoarthritis (72 enrolled, 60 completed). Supplementation beneficially modulated systemic inflammatory markers (CRP,"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "18547426",
      "rationale": "Stabilized bioavailable silicon complex (3, 6, or 12 mg Si/day alongside calcium and vitamin D3) assessed in a 12-month RCT of osteopenic women (184 randomized, 136 completed)."
    },
    {
      "name": "Dihydrocapsiate",
      "pmid": "20826626",
      "rationale": "Reduced non-pungent capsinoid analog evaluated in a 28-day double-blind parallel RCT of 78 healthy adults receiving 0, 3, or 9 mg/day. Combined active doses produced a small increase in resting metabolic rate versus placebo (53 vs -1"
    },
    {
      "name": "Natural S-Equol (SE5-OH)",
      "pmid": "21252728",
      "rationale": "Bioavailable reduced daidzein metabolite stereoisomer tested in a 1-year double-blind RCT of 93 non-equol-producing postmenopausal Japanese women (2, 6, or 10 mg/day vs placebo)."
    },
    {
      "name": "Standardized Lemon Eriocitrin (Eriomin)",
      "pmid": "31183921",
      "rationale": "Standardized citrus flavonoid extract (200, 400, or 800 mg/day for 12 weeks) studied in an RCT of 103 prediabetic adults. All doses yielded similar significant improvements in blood glucose (-5%), HbA1c (-2%), hsCRP (-12%), IL-6 (-13%),"
    },
    {
      "name": "White Mulberry Leaf Extract (Reducose)",
      "pmid": "38892603",
      "rationale": "Standardized mulberry leaf extract assessed at 200, 225, and 250 mg in a double-blind, placebo-controlled crossover RCT of 37 healthy adults consuming a complex bread meal."
    },
    {
      "name": "French Oak Wood Extract (Robuvit)",
      "pmid": "32230721",
      "rationale": "Standardized Quercus robur wood extract containing at least 40% ellagitannin polyphenols (300 mg/day for 4 weeks) evaluated in a double-blind pilot RCT in women recovering from hysterectomy."
    },
    {
      "name": "Maqui Berry Extract (Delphinol)",
      "pmid": "26400431",
      "rationale": "Standardized anthocyanin-rich Aristotelia chilensis extract (162 mg anthocyanins, three times daily for 4 weeks) evaluated in an RCT of 42 adults aged 45-65 years. Supplementation reduced plasma Ox-LDL and urinary F2-isoprostanes versus"
    }
  ]
}
```