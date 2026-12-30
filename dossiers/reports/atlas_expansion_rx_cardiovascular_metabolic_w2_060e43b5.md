<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Atlas Expansion — Cardiovascular & Metabolic Rx Generics (Wave 2)

This wave adds **12 genuinely novel, off-patent prescription generics** spanning complementary cardiovascular, lipid, antihypertensive, urate, and glycemic pathways not covered in the supplied `existing_sample` (e.g., Fenofibrate, Clopidogrel, Cilostazol, Colesevelam, Eplerenone, Hydralazine + Isosorbide Dinitrate, Indapamide, Pentoxifylline, Ranolazine, Rilmenidine, Salsalate, Trimetazidine, Verapamil) or core staples (Metformin, statins, ACEi/ARBs, SGLT2i, Acarbose, Pioglitazone, Allopurinol). Every PMID was verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

#### Candidate Overview & Evidence Strength

| Candidate | Primary Mechanism | Key Trial (PMID) | Design / N | Headline Human Outcome |
| :--- | :--- | :--- | :--- | :--- |
| Ivabradine | Selective If current inhibitor | SHIFT (`20801500`) | Double-blind RCT, n=6,558 | CV death or HF hosp HR 0.82 (p<0.0001) |
| Bezafibrate | Pan-PPAR (α/γ/δ) agonist | BIP (`10880410`) | Double-blind RCT, n=3,090 | HDL-C +18%, TG -21%; primary P=0.26 (TG>=200 subgroup -39.5%) |
| Nicorandil | K-ATP opener / nitrate donor | IONA (`11965271`) | Double-blind RCT, n=5,126 | Coronary composite HR 0.83 (p=0.014) |
| Febuxostat | Non-purine XO inhibitor | FAST (`33181081`) | Non-inferiority RCT, n=6,128 | Adjusted CV HR 0.85 vs allopurinol (p<0.0001 non-inf.) |
| Amiloride | ENaC blocker diuretic | PATHWAY-2 (`29655877`) | Substudy 3, n=146 | Clinic SBP -20.4 vs -18.3 mm Hg (spironolactone) |
| Torsemide | Loop diuretic | TRANSFORM-HF (`36648467`) | Pragmatic RCT, n=2,859 | Mortality HR 1.02; hosp/death HR 0.92 |
| Chlorthalidone | Thiazide-like diuretic | DCP (`36516076`) | Pragmatic RCT, n=13,523 | Primary CV HR 1.04 vs HCTZ (P=0.45); more hypokalemia |
| Aliskiren | Direct renin inhibitor | ATMOSPHERE (`27043774`) | Double-blind RCT, n=7,016 | Noninferiority vs enalapril not met; combo added harm |
| Dipyridamole | PDE / adenosine reuptake inhibitor | ESPRIT (`16714187`) | Open RCT/blinded audit, n=2,739 | Vascular composite HR 0.80 with aspirin vs aspirin |
| Gliclazide (Modified Release) | Second-gen sulfonylurea | ADVANCE (`18539916`) | Multicenter RCT, n=11,140 | Combined events HR 0.90 (P=0.01); nephropathy HR 0.79 |
| Acetazolamide | Carbonic anhydrase inhibitor | ADVOR (`36027559`) | Double-blind RCT, n=519 | Decongestion RR 1.46 (P<0.001) |
| Repaglinide | Short-acting meglitinide | Circulation (`15197140`) | Single-blind RCT, n=175 | CIMT regression 52% vs 18% glyburide (P<0.01) |

#### Exclusions, Generic Status & Interpretation Notes
- **Excluded patented formulation:** Quick-release bromocriptine (Cycloset) was evaluated and excluded because active Orange Book formulation/method-of-use patents extend to April 2032, despite standard bromocriptine 2.5 mg being off-patent.
- **Regional generic availability:** Ivabradine (US generics launched mid-2024; EU long off-patent), Febuxostat (US generics since 2019; EU off-patent), and Aliskiren (US authorized generic/ANDAs; EU authorization commercially withdrawn) are off-patent in the US; Bezafibrate, Nicorandil, and Gliclazide MR are widely off-patent generics outside the US.
- **Balanced evidence curation:** Null and safety-nuanced landmark trials (TRANSFORM-HF, DCP, ATMOSPHERE, BIP primary endpoint) are intentionally retained so atlas entries distinguish proven outcomes from equivalence, subgroup hypotheses, and combination hazards (e.g., hyperkalemia/renal events with dual RAAS blockade in ATMOSPHERE, hypokalemia with chlorthalidone, severe hypoglycemia with intensive gliclazide MR).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Ivabradine",
      "pmid": "20801500",
      "rationale": "Selective sinus-node If current inhibitor (off-patent in the EU and US generics since mid-2024) reduced CV death or HF hospitalization by 18% (HR 0.82, 95% CI 0.75-0.90, p<0.0001) in 6,558 HFrEF patients over 22.9 months in SHIFT."
    },
    {
      "name": "Bezafibrate",
      "pmid": "10880410",
      "rationale": "Off-patent pan-PPAR agonist (distinct from PPAR-alpha-selective fenofibrate; widely generic outside the US) raised HDL-C by 18% and lowered triglycerides by 21% in 3,090 CHD patients over 6.2 years in BIP."
    },
    {
      "name": "Nicorandil",
      "pmid": "11965271",
      "rationale": "Off-patent ATP-sensitive potassium channel opener and nitrate donor (generic in EU/UK/Asia) reduced the composite of CHD death, nonfatal MI, or unplanned cardiac chest-pain hospitalization (13.1% vs 15.5%"
    },
    {
      "name": "Febuxostat",
      "pmid": "33181081",
      "rationale": "Non-purine selective xanthine oxidase inhibitor (off-patent generic in the US since 2019 and EU) proved non-inferior to optimized allopurinol for the primary CV composite in 6,128 gout patients >=60 years with CV risk factors in FAST (1.72"
    },
    {
      "name": "Amiloride",
      "pmid": "29655877",
      "rationale": "Off-patent ENaC blocker potassium-sparing diuretic (distinct from mineralocorticoid receptor antagonist eplerenone) reduced clinic SBP by 20.4 mm Hg (10 mg/day) versus 18.3 mm Hg with spironolactone (25 mg/day) in PATHWAY-2 substudy 3"
    },
    {
      "name": "Torsemide",
      "pmid": "36648467",
      "rationale": "Classic off-patent loop diuretic evaluated head-to-head against furosemide in TRANSFORM-HF (n=2,859 hospitalized HF patients, median 17.4-month follow-up). All-cause mortality did not differ (26.1% vs 26.2%"
    },
    {
      "name": "Chlorthalidone",
      "pmid": "36516076",
      "rationale": "Long-acting off-patent thiazide-like diuretic compared with hydrochlorothiazide in 13,523 adults >=65 years over median 2.4 years in the Diuretic Comparison Project. Major CV events and non-cancer death did not differ (10.4% vs 10.0%"
    },
    {
      "name": "Aliskiren",
      "pmid": "27043774",
      "rationale": "Direct renin inhibitor (off-patent in the US via authorized generic and ANDAs; EU license commercially withdrawn) targeting upstream RAAS activation was tested versus and alongside enalapril in 7,016 HFrEF patients over 36.6 months in"
    },
    {
      "name": "Dipyridamole",
      "pmid": "16714187",
      "rationale": "Off-patent phosphodiesterase inhibitor and adenosine reuptake blocker added to aspirin reduced vascular death, nonfatal stroke, nonfatal MI, or major bleeding versus aspirin alone (13% vs 16%"
    },
    {
      "name": "Gliclazide (Modified Release)",
      "pmid": "18539916",
      "rationale": "Off-patent second-generation sulfonylurea (widely generic outside the US) anchored intensive glycemic control (achieved HbA1c 6.5% vs 7.3%) in 11,140 T2DM patients over 5 years in ADVANCE."
    },
    {
      "name": "Acetazolamide",
      "pmid": "36027559",
      "rationale": "Classic off-patent carbonic anhydrase inhibitor added to IV loop diuretics (500 mg/day) increased 3-day successful decongestion in 519 acute decompensated HF patients in ADVOR (42.2% vs 30.5%; RR 1.46, 95% CI 1.17-1.82, P<0.001)."
    },
    {
      "name": "Repaglinide",
      "pmid": "15197140",
      "rationale": "Off-patent short-acting meglitinide compared with glyburide for 12 months in 175 drug-naive T2DM patients achieved lower postprandial glucose peaks (148 vs 180 mg/dL, P<0.01) at identical HbA1c reduction (-0.9%)."
    }
  ]
}
```