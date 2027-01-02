<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 11 Expansion Overview (`rx` / `cardiovascular_metabolic`)

This batch proposes **12 novel, off-patent prescription generics** spanning all five sub-domains of `cardiovascular_metabolic`, with zero overlap against the 30-entry `existing_sample` or core staples (e.g., metformin, atorvastatin, ramipril, perindopril, dapagliflozin, acarbose). Every cited PMID was retrieved and checked live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts).

#### Sub-Domain & Mechanistic Coverage
- **Lipid & lipoprotein modulation (2):** `Etofibrate` (slow-release fibrate + nicotinic acid ester) and `Tiadenol` (non-fibrate hypolipidemic targeting lipoprotein biosynthesis rather than catabolism).
- **Antihypertensive, vascular aging & renal protection (3):** `Temocapril` (ACE inhibitor studied in normotensive elderly carotid stiffness), `Delapril` (ACE inhibitor evaluated in 3-year diabetic nephroprotection), and `Tertatolol` (nonselective beta-blocker with renal-sparing hemodynamic profile).
- **Anti-ischemic & antiplatelet cardiovascular (3):** `Trapidil` (triazolopyrimidine vasodilator/non-nitrate antianginal), `Indobufen` (reversible COX-1 inhibitor for post-PCI DAPT), and `Triflusal` (COX-1-sparing salicylate-class antiplatelet).
- **Microvascular / endothelial diabetic care (1):** `Calcium Dobesilate` (oral vasoprotective agent evaluated in early diabetic kidney disease).
- **Glycemic & prandial control (3):** `Voglibose` (alpha-glucosidase inhibitor), `Mitiglinide` (rapid-acting meglitinide evaluated by CGM), and `Gliquidone` (short-acting sulfonylurea).

#### Key Evidence Nuances & Limitations
- **Aging-relevant standout:** `Temocapril` (`16675905`) improved carotid stiffness parameter beta (7.0 to 4.9) and MDA-modified LDL (73.2 to 61.3 U/L) in normotensive elderly adults (mean age 86±9 years, n=24) without lowering blood pressure, though sample size was small and open-label vs untreated control.
- **Primary vs. secondary outcomes:** In DEMAND (`21931073`), `Delapril` alone or combined with manidipine did **not** significantly slow 3-year GFR decline versus placebo (primary endpoint neutral: P=0.53 and P=0.87); benefits were observed in secondary endpoints (peripheral neuropathy odds for delapril alone; CV events, retinopathy, neuropathy, and preserved insulin sensitivity for the combination).
- **Bleeding-sparing antiplatelets:** Both `Indobufen` (`41502153`, 2026 meta-analysis of 5 studies) and `Triflusal` (`29866011`, Phase IV ASTERIAS trial, n=1,119) showed comparable ischemic/composite event rates to aspirin with roughly half the clinically relevant bleeding burden.
- **Older/smaller or combination-arm trials:** `Tiadenol` (`6365105`, n=27, 1983), `Tertatolol` (`7903217`, 3-month RCT), `Gliquidone` (`9105542`, n=32 single-dose crossover), and `Mitiglinide` (`24866329`, n=29) require larger modern outcome trials for longevity endpoints. `Voglibose` (`41979234`, n=399, Phase IV open-label) and `Mitiglinide` (`24866329`) evaluated fixed-dose or add-on regimens alongside metformin/glimepiride or acarbose, respectively. Note also that the `30476916` abstract contains a textual inconsistency regarding NO direction in its penultimate sentence, so only urinary albumin/protein, cystatin C-GFR stability, and inflammatory/VEGF/ET-1 reductions are cited here.
- **Optional reserve:** `Clinofibrate` (PMID `8301936`, 1993 *Kidney Int* trial in 12 uremic CAPD patients; serum TG −36%, VLDL-TG −48%, apoC-II/C-III +38%) was also verified live and held in reserve to avoid duplicating fibric-acid class coverage alongside `Etofibrate`.

#### Verification Note
All 12 PMIDs (`19644802`, `6365105`, `16675905`, `21931073`, `7903217`, `16598591`, `41502153`, `29866011`, `30476916`, `41979234`, `24866329`, `9105542`) returned valid PubMed records via NCBI `esummary.fcgi` and `efetch.fcgi`.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Etofibrate",
      "pmid": "19644802",
      "rationale": "Slow-release oral hybrid ester combining clofibric acid and nicotinic acid for dyslipidemia. In a 12-month double-blind RCT of 296 patients with type 2 diabetes and non-proliferative diabetic retinopathy, 1000 mg/day improved ocular fundus"
    },
    {
      "name": "Tiadenol",
      "pmid": "6365105",
      "rationale": "Non-fibrate hypolipidemic agent acting primarily on lipoprotein biosynthesis rather than catabolism. In a sequential comparative clinical trial of 27 hyperlipoproteinemic patients, tiadenol significantly reduced LDL cholesterol in type IIa"
    },
    {
      "name": "Temocapril",
      "pmid": "16675905",
      "rationale": "Off-patent angiotensin-converting enzyme inhibitor studied for vascular aging beyond blood-pressure lowering. In a 6-month RCT of 24 normotensive elderly adults (mean age 86±9 years), 1 mg/day lowered carotid arterial stiffness parameter"
    },
    {
      "name": "Delapril",
      "pmid": "21931073",
      "rationale": "ACE inhibitor evaluated in the 3-year multicenter double-blind DEMAND RCT of 380 hypertensive type 2 diabetic patients (manidipine/delapril, delapril 30 mg/day, or placebo)."
    },
    {
      "name": "Tertatolol",
      "pmid": "7903217",
      "rationale": "Nonselective beta-blocker investigated for renal-sparing antihypertensive therapy. In a 3-month RCT in uncomplicated essential hypertension versus enalapril, tertatolol comparably reduced mean arterial pressure (-26±6 mm Hg), left"
    },
    {
      "name": "Trapidil",
      "pmid": "16598591",
      "rationale": "Triazolopyrimidine anti-ischemic vasodilator acting via a non-nitrate mechanism. In a 12-week multinational double-blind RCT of 648 chronic stable angina patients (per-protocol n=529), trapidil 200 mg t.i.d."
    },
    {
      "name": "Indobufen",
      "pmid": "41502153",
      "rationale": "Reversible COX-1 antiplatelet inhibitor used as an aspirin alternative in dual antiplatelet therapy. A 2026 systematic review and meta-analysis of 5 post-PCI studies found no significant difference in MACCE versus aspirin-based DAPT (OR"
    },
    {
      "name": "Triflusal",
      "pmid": "29866011",
      "rationale": "COX-1-inhibiting salicylate-class antiplatelet for secondary atherothrombotic prevention. In the 12-month multicenter Phase IV ASTERIAS equivalence RCT (n=559 triflusal vs n=560 aspirin 100 mg"
    },
    {
      "name": "Calcium Dobesilate",
      "pmid": "30476916",
      "rationale": "Oral microvascular vasoprotective drug widely prescribed for diabetic retinopathy and investigated in diabetic kidney disease. In a 3-month prospective RCT of 100 type 2 diabetic nephropathy patients (500 mg t.i.d.), treatment"
    },
    {
      "name": "Voglibose",
      "pmid": "41979234",
      "rationale": "Alpha-glucosidase inhibitor targeting postprandial glucose excursions in type 2 diabetes. In a 24-week Phase IV active-controlled RCT of 399 adults inadequately controlled on metformin (CTRI/2020/11/029080), voglibose-based regimens"
    },
    {
      "name": "Mitiglinide",
      "pmid": "24866329",
      "rationale": "Rapid-acting meglitinide targeting postprandial hyperglycemia and glycemic variability. In a prospective randomized CGM study of 29 Japanese type 2 diabetic patients on acarbose, adding mitiglinide (n=15) or sitagliptin (n=14) for 4 weeks"
    },
    {
      "name": "Gliquidone",
      "pmid": "9105542",
      "rationale": "Short-acting oral sulfonylurea antihyperglycemic agent. In a single-blind placebo-controlled crossover trial of 32 type 2 diabetes patients, a single 30 mg pre-breakfast dose lowered responder plasma glucose profiles by up to 15% (p<0.005)"
    }
  ]
}
```