<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Discovery Scope & Deduplication

Wave 1 expansion (`atlas_expansion:otc:botanical_adaptogens_mushrooms:w1`) targets **standardized botanical adaptogens, medicinal mushroom beta-glucans/extracts, and herbal RCT candidates** outside the 125 existing atlas entries. Candidates were screened to avoid overlap with `existing_sample` (e.g., *Cordyceps*, Reishi, Turkey Tail, Elderberry, Fenugreek, *Tribulus*, *Pygeum*, Saw Palmetto, Echinacea, Black Seed Oil, Maritime Pine Bark) and widely indexed core staples (e.g., Ashwagandha, *Rhodiola*, *Panax ginseng*, Lion's Mane, Curcumin, Berberine, Resveratrol, Quercetin, Milk Thistle, *Boswellia*).

All 12 primary PMIDs and every corroborating PMID cited below were live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts).

### Candidate Clusters & Evidence Notes

**1. Medicinal Mushroom Extracts & Fungal Glucans (4)**
- **AHCC (*Lentinula edodes* mycelia)** — Phase II double-blind RCT (NCT02405533, PMID 35814366; n=50) showed durable viral clearance vs placebo at 3 g/day, corroborated by a 2026 randomized trial vs folic acid (PMID 43080901; n=200, 60% vs 44% sustained clearance, OR=1.90, p=0.023).
- **Maitake (*Grifola frondosa*)** — Two 2026 double-blind RCTs demonstrate strain specificity: Y10M improved MoCA-J and NK cell activity in adults ≥60 y (PMID 42055721) and reduced selected URTI symptom days and modulated innate immune markers (PMID 42627298), whereas C5304 did not. Note that both 2026 trials used whole mushroom baked in bread (50 g/day), so extract equivalence requires dedicated dosing review.
- **Tremella fuciformis** — 8-week RCT in subjective cognitive impairment (PMID 29319408; n=75) showed cognitive and MRI morphometry shifts at 600–1,200 mg/day with placebo-like tolerability.
- **Agaricus blazei Murill** — Pre-seasonal double-blind RCT of AndoSan in birch-allergic adults (PMID 31581605; n=60) reduced symptoms and specific IgE; inflammatory bowel trials (e.g., PMID 27588816) show only modest systemic cytokine shifts, supporting careful endpoint framing.

**2. Standardized Botanical Adaptogens (4)**
- **Schisandra chinensis** — 12-week double-blind RCT in adults >50 y (PMID 33710261; n=54) improved knee extensor strength alongside walking without altering muscle mass or systemic inflammatory markers.
- **Gynostemma pentaphyllum** — Mechanistic crossover RCT (PMID 38004115; n=16) linked 450 mg/day leaf extract to muscle AMPK Thr172 activation, higher oxygen flux, and lower leptin/glucose; ActivAMP improved DXA body composition over 16 weeks (PMID 34323337; n=117).
- **Sceletium tortuosum (Zembrin)** — Acute 25 mg stress trial showed attenuated anticipatory anxiety during public speaking but null multitasking results (PMID 32761980; n=20); an 8-day trial improved complex reactive agility without mood change (PMID 32740286; n=60).
- **Cistanche tubulosa** — 12-week double-blind RCT (PMID 33477648; n=26) preserved gait speed and step width in locomotive syndrome (>60 y) without altering muscle mass.

**3. Standardized Herbal RCT Candidates (4)**
- **Amla (*Phyllanthus emblica*)** — Meta-analysis of 5 RCTs (PMID 36934568) reported consistent improvements in CRP, fasting glucose, and lipid fractions across 3–12 weeks.
- **Terminalia chebula (AyuFlex)** — 84-day RCT (PMID 28969626; n=105) improved joint mobility/discomfort and 6-minute walk distance; a separate 12-week T2D RCT (PMID 32618037; n=60) improved endothelial reflection index and lipids.
- **Terminalia arjuna** — 28-day triple-blind add-on RCT (PMID 42753288; n=44 on telmisartan 40 mg/day) lowered BP and lipids; conversely, a larger 12-week CHF RCT (PMID 26988798; n=100) was neutral on LVEF despite preserved RBC catalase, warranting indication-specific grading.
- **Alpinia galanga (E-AG-01)** — Crossover RCT (PMID 28910196; n=59) supported acute alertness and sustained attention with or without caffeine; longer-term trials in older adults are still lacking.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "AHCC (Standardized Lentinula edodes Extract)",
      "pmid": "35814366",
      "rationale": "Phase II double-blind placebo-controlled RCT (NCT02405533, n=50 women >30 y with persistent high-risk HPV) found 3 g/day oral AHCC for 6 months cleared HPV RNA/DNA in 63.6% (14/22) vs 10.5% (2/19) on placebo, with 64.3% durable clearance 6"
    },
    {
      "name": "Maitake Mushroom (Grifola frondosa)",
      "pmid": "42055721",
      "rationale": "An 18-week randomized, double-blind, placebo-controlled trial in 47 healthy older Japanese adults (aged >=60 y) found daily maitake strain Y10M (50 g/day in bread) significantly improved MoCA-J cognitive scores and NK cell activity vs"
    },
    {
      "name": "Tremella fuciformis Extract (Snow Mushroom)",
      "pmid": "29319408",
      "rationale": "An 8-week randomized, double-blind, placebo-controlled trial in 75 adults with subjective cognitive impairment (600 or 1,200 mg/day vs placebo) reported significantly greater improvements in subjective memory complaints, short-term memory,"
    },
    {
      "name": "Agaricus blazei Murill Extract (AndoSan)",
      "pmid": "31581605",
      "rationale": "A 7-week pre-seasonal randomized, double-blind, placebo-controlled trial in 60 birch-pollen-allergic blood donors found oral Agaricus blazei-based extract (AndoSan) significantly reduced allergy/asthma symptoms, medication use, and"
    },
    {
      "name": "Schisandra chinensis Extract",
      "pmid": "33710261",
      "rationale": "A 12-week randomized, double-blind, placebo-controlled trial (NCT03402308, n=54 adults >50 y doing regular low-intensity walking) showed 1 g/day Schisandra chinensis extract significantly increased right (+10.2 Nm, p=0.003) and left (+6.7"
    },
    {
      "name": "Gynostemma pentaphyllum Extract (Jiaogulan)",
      "pmid": "38004115",
      "rationale": "A 4-week randomized, double-blind, placebo-controlled crossover trial in 16 healthy untrained males found 450 mg/day dried leaf extract significantly lowered plasma leptin and blood glucose, improved 20 km cycling time-trial performance"
    },
    {
      "name": "Sceletium tortuosum Extract (Zembrin)",
      "pmid": "32761980",
      "rationale": "Two double-blind, placebo-controlled studies of a single 25 mg standardized dose (Zembrin) in 20 young healthy volunteers showed significantly reduced prestress subjective anxiety and a significant treatment-by-time heart rate interaction"
    },
    {
      "name": "Cistanche tubulosa Extract",
      "pmid": "33477648",
      "rationale": "A 12-week randomized, double-blind, placebo-controlled study in 26 adults with pre-symptomatic or mild locomotive syndrome showed oral Cistanche tubulosa extract significantly improved step width (two-step test) and gait speed (5 m walking"
    },
    {
      "name": "Amla Extract (Phyllanthus emblica)",
      "pmid": "36934568",
      "rationale": "A systematic review and meta-analysis of 5 randomized controlled trials (adults typically aged 40-58 y, 3-12 week interventions) found Amla supplementation significantly reduced CRP (p=0.002), fasting blood glucose (p<0.001), LDL-C"
    },
    {
      "name": "Terminalia chebula Extract (AyuFlex)",
      "pmid": "28969626",
      "rationale": "An 84-day randomized, double-blind, placebo-controlled trial (NCT02589249, n=105 healthy overweight adults aged 35-70 y) found standardized aqueous Terminalia chebula extract (250 or 500 mg twice daily) significantly improved mKOOS global"
    },
    {
      "name": "Terminalia arjuna Bark Extract",
      "pmid": "42753288",
      "rationale": "A 28-day triple-blind randomized, placebo-controlled add-on trial (CTRI/2022/03/041534, n=44 patients aged 30-70 y with stage-1 hypertension on telmisartan 40 mg/day) found oral Terminalia arjuna (3 g/day divided) significantly reduced"
    },
    {
      "name": "Alpinia galanga Extract (E-AG-01)",
      "pmid": "28910196",
      "rationale": "A randomized, double-blind, double-dummy, placebo-controlled crossover trial in 59 healthy adults (18-40 y) showed proprietary Alpinia galanga extract (E-AG-01) significantly increased mental alertness scores at 3 h vs placebo (p=0.042),"
    }
  ]
}
```