<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 2 Expansion Summary — Off-Patent Anti-Inflammatory, Immunomodulatory, Antifibrotic & Senomorphic Rx Generics

Twelve novel, off-patent small-molecule Rx candidates were selected for `inflammation_immune_senolytics` wave 2, deliberately avoiding all 30 items in `existing_sample` (including salsalate, ketotifen, low-dose doxycycline, montelukast, pirfenidone, and sulfasalazine) and core longevity staples (e.g., rapamycin/sirolimus, everolimus, metformin, colchicine, low-dose aspirin, LDN, methotrexate, hydroxychloroquine, statins, ACEi/ARBs, and SGLT2i). Every candidate carries a live-verified human clinical trial PMID checked via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` abstracts.

### Mechanistic Coverage (12 Non-Overlapping Pathways)
- **Metabolic & neuroinflammation kinases / PDEs**: Amlexanox (`28683283`, IKKε/TBK1), Ibudilast (`30157388`, PDE/MIF/TLR4), Roflumilast (`19716960`, selective PDE4).
- **Antifibrotic & tissue-remodeling pathways**: Tranilast (`16820373`, TGF-β1/collagen), Diacerein (`30687994`, IL-1β/hepatic stiffness), Bosentan (`20805294`, dual endothelin receptor antagonism).
- **Adaptive / innate immune & eicosanoid modulation**: Dimethyl Fumarate (`36401339`, Nrf2/immunomodulation), Zileuton (`9563738`, upstream 5-LOX leukotriene synthesis, distinct from montelukast), Leflunomide (`26268935`, DHODH/pyrimidine synthesis), Dapsone (`25213055`, neutrophil/sulfone pathway), Auranofin (`3092712`, oral gold salt).
- **Non-salicylate senomorphic / chemopreventive NSAID**: Sulindac (`8385741`, FAP colorectal adenoma regression, distinct from salsalate).

### Regulatory Status & Key Safety / Evidence Caveats
- **Regional generic availability**: Amlexanox (oral Rx in Japan; topical paste previously approved in US), Ibudilast (oral Rx in Japan), Tranilast (oral Rx in Japan/South Korea), and Diacerein (oral Rx in EU/Asia/Latin America) are off-patent internationally rather than uniformly generic as oral US drugs. Roflumilast, Dimethyl Fumarate, Bosentan, Leflunomide, Zileuton, Dapsone, Auranofin, and Sulindac are established off-patent Rx molecules in US/EU markets.
- **Mixed or nuanced trial evidence**: Diacerein reduced liver stiffness in a 24-month T2D/NAFLD RCT (`30687994`), yet showed only small, possibly non-clinically meaningful pain relief in the 2014 Cochrane OA meta-analysis (`24515444`) and did not improve knee pain in a 2026 multicenter knee OA effusion-synovitis RCT (`41770553`, -1.3 mm vs placebo; diarrhea 38.6% vs 22.3%). Bosentan reduced new digital ulcers in RAPIDS-2 (`20805294`) without improving healing of existing ulcers. Sulindac (`8385741`) produced incomplete adenoma regression with partial rebound after cessation.
- **Monitoring & tolerability**: GI adverse events are frequent with roflumilast, ibudilast, dimethyl fumarate, and diacerein; hepatotoxicity/aminotransferase monitoring applies to bosentan, leflunomide, and zileuton; methemoglobinemia/hemolysis precautions apply to systemic (and misused topical, `31876314`) dapsone; renal/hematologic monitoring applies to auranofin; small sample sizes limit Tranilast (`16820373`), Dapsone (`25213055`), Amlexanox (`28683283`), and Sulindac (`8385741`).

### Verification Audit
All 12 candidate PMIDs (`28683283`, `30157388`, `19716960`, `30687994`, `16820373`, `36401339`, `9563738`, `20805294`, `25213055`, `26268935`, `3092712`, `8385741`) returned valid human clinical trial records via live NCBI `esummary.fcgi` and `efetch.fcgi` checks.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Amlexanox",
      "pmid": "28683283",
      "rationale": "In a double-blind, placebo-controlled RCT (n=42) of obese adults with type 2 diabetes and NAFLD, oral amlexanox (an IKKε/TBK1 inhibitor) significantly reduced HbA1c and fructosamine"
    },
    {
      "name": "Ibudilast",
      "pmid": "30157388",
      "rationale": "In the 96-week Phase 2 SPRINT-MS RCT (n=255) in progressive multiple sclerosis, oral ibudilast (PDE/MIF/TLR4 inhibitor) slowed brain atrophy progression versus placebo (BPF rate -0.0010 vs -0.0019/year, P=0.04"
    },
    {
      "name": "Roflumilast",
      "pmid": "19716960",
      "rationale": "In a pooled analysis of two Phase 3 COPD RCTs (n=3,091), oral roflumilast (selective PDE4 inhibitor) increased prebronchodilator FEV1 by 48 mL (p<0.0001) and reduced moderate-to-severe exacerbations by 17% versus placebo (1.14 vs"
    },
    {
      "name": "Diacerein",
      "pmid": "30687994",
      "rationale": "In a 24-month double-blind, placebo-controlled RCT (n=69) in type 2 diabetes with NAFLD, diacerein (100 mg/day; oral IL-1β inhibitor off-patent in EU/Asia/LatAm) reduced liver stiffness by 1.6 kPa versus placebo (95% CI -2.6 to -0.5,"
    },
    {
      "name": "Tranilast",
      "pmid": "16820373",
      "rationale": "In a 1-year RCT in early-stage diabetic nephropathy, oral tranilast (TGF-β1/collagen-synthesis antifibrotic off-patent in Japan/South Korea) significantly decreased urinary albumin (279 to 191 mg/gCr, P=0.049) and urinary type IV collagen"
    },
    {
      "name": "Dimethyl Fumarate",
      "pmid": "36401339",
      "rationale": "In a multicenter double-blind RCT (n=87) in radiologically isolated syndrome, oral dimethyl fumarate (off-patent Nrf2-activating immunomodulator) markedly reduced the 96-week risk of a first clinical demyelinating event versus placebo (HR"
    },
    {
      "name": "Zileuton",
      "pmid": "9563738",
      "rationale": "In a 6-week double-blind placebo-controlled crossover RCT (n=40) of aspirin-intolerant asthma, zileuton (600 mg QID; selective 5-LOX inhibitor distinct from montelukast) inhibited urinary LTE4 excretion, improved FEV1 and nasal"
    },
    {
      "name": "Bosentan",
      "pmid": "20805294",
      "rationale": "In the 24-week RAPIDS-2 multicenter double-blind RCT in systemic sclerosis, oral bosentan (dual endothelin receptor antagonist) reduced new digital ulcers by 30% versus placebo (1.9±0.2 vs 2.7±0.3, p=0.04) without improving healing of"
    },
    {
      "name": "Dapsone",
      "pmid": "25213055",
      "rationale": "In a 6-week double-blind placebo-controlled RCT (n=22) of antihistamine-refractory chronic idiopathic urticaria, oral dapsone (off-patent sulfone anti-inflammatory) improved itch (P=0.047) and VAS scores (P=0.04) versus placebo, with ≥50%"
    },
    {
      "name": "Leflunomide",
      "pmid": "26268935",
      "rationale": "In a 24-week multicenter RCT (n=244) in early rheumatoid arthritis, oral leflunomide (DHODH-inhibiting immunomodulator) significantly lowered DAS28-ESR from baseline in both weekly 50 mg (4.41 to 2.94) and daily 10 mg (4.52 to 3.02)"
    },
    {
      "name": "Auranofin",
      "pmid": "3092712",
      "rationale": "In a 12-month double-blind RCT (n=90) in rheumatoid arthritis, oral auranofin (6 mg/day; off-patent gold-salt immunomodulator) significantly improved quantitative disease-activity measures with fewer withdrawals for adverse effects,"
    },
    {
      "name": "Sulindac",
      "pmid": "8385741",
      "rationale": "In a 9-month double-blind placebo-controlled RCT (n=22) in familial adenomatous polyposis, oral sulindac (150 mg BID; non-salicylate NSAID distinct from salsalate) reduced mean colorectal polyp count to 44% (P=0.014) and diameter to 35%"
    }
  ]
}
```