<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Atlas Expansion Rationale — `cardiovascular_metabolic` (Wave 8, Rx)

With 287 slugs already in the atlas—including established regional cardiometabolic generics seen in `existing_sample` (e.g., Azelnidipine, Beraprost, Calcium Dobesilate, Efonidipine, Epalrestat, Maxacalcitol, Miglitol, Mitiglinide, Sarpogrelate, Temocapril, Urapidil)—Wave 8 targets 12 deeper off-patent European, Japanese, and Australian Rx generics spanning all five sub-domains of the theme, avoiding core Western staples and withdrawn drugs.

Every candidate PMID below was retrieved and verified live via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi` XML).

| Candidate | Domain / Mechanism | Verified PMID | Human Trial Snapshot |
| :--- | :--- | :--- | :--- |
| **Indobufen** | CV / reversible COX-1 antiplatelet | `36335890` | OPTION RCT (*Circulation*, 2023; n=4,551): noninferior net outcome vs aspirin+clopidogrel with fewer BARC 2/3/5 bleeds (HR 0.63; P=0.002). |
| **Triflusal** | CV / COX-1 antiplatelet | `10681486` | Multicenter double-blind RCT post-AMI (*Eur Heart J*, 2000; n=2,124): similar primary composite vs aspirin, fewer nonfatal cerebrovascular events and CNS bleeds. |
| **Picotamide** | CV / dual TxA2 synthase & receptor inhibitor | `15474700` | DAVID double-blind RCT (*Eur Heart J*, 2004; n=1,209 T2D+PAD): 2-year all-cause mortality 3.0% vs 5.5% aspirin (RR 0.55; 95% CI 0.31–0.98). |
| **Trapidil** | CV / triazolopyrimidine vasodilator | `16598591` | Multinational double-blind RCT (*Clin Res Cardiol*, 2006; n=648): noninferior to ISDN on exercise time responder rate with less headache (19.3% vs 34.1%). |
| **Pentaerithrityl Tetranitrate** | CV / organic nitrate vasodilator | `20812862` | RCT vs ISDN (*Antioxid Redox Signal*, 2011; n=36 CAD): raised CD34+/KDR+ EPCs (P=0.02) and doubled colony formation without impairing endothelial function. |
| **Perhexiline** | Metabolic / myocardial energetics modulator | `25650370` | Double-blind RCT (*JACC Heart Fail*, 2015; n=50 DCM HF): +30% myocardial PCr/ATP ratio (P<0.001) and better NYHA class; no 1-month LVEF or substrate-uptake shift. |
| **Celiprolol** | Antihypertensive / beta-1 blocker & beta-2 agonist | `20825986` | BBEST open blinded-endpoint RCT (*Lancet*, 2010; n=53 vEDS): arterial dissections/ruptures 20% vs 50% control (HR 0.36; P=0.040), stopped early for benefit. |
| **Delapril** | Antihypertensive / ACE inhibitor | `21931073` | DEMAND RCT (*Hypertension*, 2011; n=380 T2D): null on GFR decline (primary), but monotherapy reduced neuropathy odds (OR 0.52) and stabilized glucose disposal. |
| **Manidipine** | Antihypertensive / DHP CCB | `27885840` | AMANDHA RCT analysis (*Future Cardiol*, 2017): greater 6-month urinary albumin excretion reduction than amlodipine despite similar BP lowering. |
| **Etofibrate** | Lipid / clofibrate-niacin hybrid ester | `11175492` | Double-blind RCT (*Braz J Med Biol Res*, 2001; n=25): reduced Lp(a) by 26% and LDL-C by 23% over 16 weeks, unlike controlled-release niacin. |
| **Colestilan (Colestimide)** | Lipid & glycemic / anion-exchange resin | `26184491` | Randomized withdrawal RCT (*Nephron*, 2015; n=245/169 CKD 5D): lowered serum phosphorus, LDL-C, total cholesterol, uric acid, and elevated baseline HbA1c. |
| **Gliquidone** | Glycemic / short-acting sulfonylurea | `9105542` | Single-blind crossover RCT (*Arzneimittelforschung*, 1997; n=32 T2D): lowered plasma glucose profiles up to 15% vs placebo (P<0.005) over 8–10 hours. |

### Evidence Caveats & Prioritization
- **Primary-endpoint nuances**: Delapril (`21931073`) was neutral on its primary GFR slope outcome; Perhexiline (`25650370`) showed no 1-month LVEF gain or cross-heart substrate shift despite large PCr/ATP and symptom improvements; Picotamide (`15474700`) was nonsignificant on the combined mortality/morbidity endpoint despite lower all-cause mortality.
- **Safety / monitoring notes for atlas entries**: Perhexiline requires therapeutic drug monitoring; Etofibrate and Gliquidone rely on smaller RCTs (`n=25` and `n=32`) and merit lower evidence-grade tags relative to Indobufen (`n=4,551`), Triflusal (`n=2,124`), and Picotamide (`n=1,209`).
- **Backlog hygiene**: All 12 candidates are distinct from `existing_sample` and avoid duplicating common statins, SGLT2i, standard ACEi/ARBs, or metformin.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Indobufen",
      "pmid": "36335890",
      "rationale": "Off-patent reversible COX-1 antiplatelet alternative to aspirin; in the randomized OPTION trial of 4,551 drug-eluting stent patients (Circulation, 2023), indobufen plus clopidogrel was noninferior to aspirin plus clopidogrel for 1-year net"
    },
    {
      "name": "Triflusal",
      "pmid": "10681486",
      "rationale": "Off-patent antiplatelet generic evaluated in a 2,124-patient double-blind multicenter RCT after acute myocardial infarction (Eur Heart J, 2000). It matched aspirin on the 35-day primary composite endpoint (OR 0.882, 95% CI 0.634-1.227)"
    },
    {
      "name": "Picotamide",
      "pmid": "15474700",
      "rationale": "Off-patent dual thromboxane A2 synthase inhibitor and receptor antagonist; in the double-blind DAVID RCT of 1,209 adults with type 2 diabetes and peripheral arterial disease (Eur Heart J, 2004), 2-year all-cause mortality was lower with"
    },
    {
      "name": "Trapidil",
      "pmid": "16598591",
      "rationale": "Off-patent triazolopyrimidine anti-anginal generic with non-nitrate vasodilation; in a 648-patient multinational double-blind RCT in stable angina (Clin Res Cardiol, 2006), trapidil was noninferior to isosorbide dinitrate on exercise-time"
    },
    {
      "name": "Pentaerithrityl Tetranitrate",
      "pmid": "20812862",
      "rationale": "Off-patent organic nitrate used in Europe; in a 14-day RCT of 36 patients with coronary artery disease (Antioxid Redox Signal, 2011), pentaerithrityl tetranitrate increased circulating CD34+/KDR+ endothelial progenitor cells (P=0.02) and"
    },
    {
      "name": "Perhexiline",
      "pmid": "25650370",
      "rationale": "Off-patent metabolic modulator requiring level monitoring; in a 1-month double-blind RCT of 50 nonischemic dilated cardiomyopathy heart failure patients (JACC Heart Fail, 2015), perhexiline raised myocardial phosphocreatine/ATP ratio by"
    },
    {
      "name": "Celiprolol",
      "pmid": "20825986",
      "rationale": "Off-patent cardioselective beta-1 antagonist with beta-2 agonist activity; in the multicenter randomized BBEST trial of 53 vascular Ehlers-Danlos patients (Lancet, 2010), stopped early at mean 47 months, celiprolol reduced arterial"
    },
    {
      "name": "Delapril",
      "pmid": "21931073",
      "rationale": "Off-patent ACE inhibitor peer to temocapril; in the 3-year double-blind DEMAND RCT of 380 hypertensive type 2 diabetic patients (Hypertension, 2011), delapril monotherapy did not slow GFR decline (primary endpoint) but reduced 3-year"
    },
    {
      "name": "Manidipine",
      "pmid": "27885840",
      "rationale": "Off-patent dihydropyridine calcium channel blocker peer to azelnidipine and efonidipine; in the 6-month AMANDHA RCT analysis of diabetic patients with uncontrolled hypertension and microalbuminuria (Future Cardiol, 2017), manidipine"
    },
    {
      "name": "Etofibrate",
      "pmid": "11175492",
      "rationale": "Off-patent hybrid ester combining clofibrate and niacin; in a 16-week double-blind RCT of 25 patients with type IIb dyslipidemia and elevated Lp(a) (Braz J Med Biol Res, 2001), etofibrate reduced Lp(a) by 26% and LDL cholesterol by 23%"
    },
    {
      "name": "Colestilan (Colestimide)",
      "pmid": "26184491",
      "rationale": "Off-patent anion-exchange polymer (colestilan/colestimide) acting as a bile acid sequestrant and phosphate binder; in a multicenter randomized placebo-controlled withdrawal trial in dialysis patients (Nephron, 2015"
    },
    {
      "name": "Gliquidone",
      "pmid": "9105542",
      "rationale": "Off-patent short-acting sulfonylurea used in Europe and Asia; in a single-blind placebo-controlled crossover RCT of 32 type 2 diabetic patients (Arzneimittelforschung, 1997), a single 30 mg pre-breakfast dose lowered mean plasma glucose"
    }
  ]
}
```