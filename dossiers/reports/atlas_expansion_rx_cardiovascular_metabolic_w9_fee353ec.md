<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 9 Expansion Overview: Cardiovascular, Lipid, Antihypertensive, Glycemic & Metabolic Rx Generics

All 12 candidates below are off-patent, small-molecule or established regional Rx generics selected to avoid overlap with the sampled atlas entries (such as Colestilan, Delapril, Etofibrate, Indobufen, Manidipine, PETN, Picotamide, Trapidil, and Triflusal) and widely covered core staples. Every PMID was live-verified via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi` abstracts) on human clinical studies.

### Candidate Matrix

| Candidate | Sub-Domain | Class / Mechanism | Verified Anchor Study |
| :--- | :--- | :--- | :--- |
| Salsalate | Glycemic / Metabolic | Non-acetylated salicylate (anti-inflammatory) | Phase II multicenter double-blind RCT, n=286, 48 wk (PMID 23817699) |
| Perhexiline | Cardiac Metabolic | CPT-1 substrate metabolism modulator | Double-blind RCT, n=46 HCM, 4.6 mo (PMID 20921440) |
| Calcium Dobesilate | Microvascular / Diabetic | Synthetic vasoprotective agent | Systematic review & meta-analysis, diabetic retinopathy (PMID 25528255) |
| Mesoglycan | Vascular / Metabolic | Glycosaminoglycan endothelial modulator | Double-blind 2:1 RCT, n=30 metabolic syndrome, 90 d (PMID 26520894) |
| Efonidipine | Antihypertensive / Cardiorenal | Dual T-/L-type calcium channel blocker | Active-controlled RCT, n=60 HTN, 18 mo (PMID 19498438) |
| Azosemide | Cardiovascular / HF | Long-acting loop diuretic (10-12 h) | COLD-CHF multicenter RCT, n=98 CHF, 3 mo (PMID 22365947) |
| Cicletanine | Antihypertensive / Pulmonary | Furopyridine prostacyclin enhancer | Double-blind RCT, n=23 secondary PAH, 3-12 mo (PMID 9514180) |
| Alacepril | Antihypertensive / Angina | Sulfhydryl ACE inhibitor (nitrate-tolerance) | Double-blind crossover, n=13 stable angina (PMID 8651088) |
| Bunazosin | Antihypertensive | Selective alpha-1 adrenoceptor blocker | Multicenter double-blind RCT, n=358 HTN, 12 wk (PMID 9140791) |
| Mitiglinide | Glycemic | Rapid-acting meglitinide (K-ATP blocker) | Double-blind RCT, n=225 T2DM, 16 wk (PMID 21895920) |
| Niceritrol | Lipid | Pentaerythritol tetranicotinate (Lp(a)) | Multicenter clinical trial, n=20 elevated Lp(a), 12 mo (PMID 7758061) |
| Clinofibrate | Lipid | Bis-fibric acid derivative (uremia-safe) | Clinical trial, n=12 CAPD hyperlipidemia, 24 wk (PMID 8301936) |

### Key Evidence Synthesis & Translational Caveats

- **Glycemic & Metabolic Signaling:** Salsalate (Ann Intern Med 2013; 48 wk, 3.5 g/d) reduced HbA1c (-0.37% vs placebo, P<0.001) and lowered inflammatory leukocyte counts, fasting glucose, uric acid, and triglycerides while raising adiponectin; however, weight, LDL-C, and reversible urinary albumin increased (eGFR unchanged), requiring explicit safety framing. Mitiglinide matched nateglinide on glycemic endpoints (PMID 21895920; corroborated by n=291 multicenter RCT PMID 19589264) with zero recorded hypoglycemia episodes in the 16-week trial.
- **Cardiac Energetics, Vascular & Microvascular Aging:** Perhexiline (Circulation 2010) improved myocardial PCr/ATP ratio, diastolic filling, and peak VO2 in nonobstructive HCM; atlas curation must flag therapeutic drug monitoring requirements due to CYP2D6-dependent accumulation and historical neuropathy/hepatotoxicity risks. Mesoglycan improved FMD acutely (+52% peak at 2 h) and sustained arterial compliance improvements over 90 days in metabolic syndrome, though sample size was small (n=30). Calcium dobesilate reduced retinal microvascular lesions and blood/plasma viscosity in a fixed-effects meta-analysis; random-effects replication and rare hematologic safety notes remain appropriate.
- **Antihypertensive, Cardiorenal & Lipid Niche:** Efonidipine lowered aldosterone and LVMI independently of BP change over 18 months on top of ACE-I/ARB therapy. Azosemide lowered BNP and ANP versus furosemide in COLD-CHF without worsening renal markers. Cicletanine lowered mean pulmonary artery pressure (-15%) and total pulmonary resistance (-20%) over 3-12 months (consistent with its PGI2/PGE2 mechanism shown in PMID 9234829). Alacepril's angina data reflect an acute single-dose crossover (n=13), and Niceritrol (n=20) and Clinofibrate (n=12, CAPD uremia) rely on smaller open-label cohorts requiring cautious effect-size grading.

### Coverage Check
All five target sub-domains are represented with mechanistically distinct, non-withdrawn off-patent Rx generics and zero duplication against the provided sample or standard first-line staples.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Salsalate",
      "pmid": "23817699",
      "rationale": "In a 48-week multicenter double-blind Phase II RCT (n=286 randomized, 283 analyzed; Ann Intern Med 2013), salsalate 3.5 g/d lowered mean HbA1c by 0.37% versus placebo (95% CI -0.53% to -0.21%"
    },
    {
      "name": "Perhexiline",
      "pmid": "20921440",
      "rationale": "An off-patent CPT-1 metabolic modulator shifting cardiac substrate utilization; in a double-blind RCT of 46 symptomatic nonobstructive hypertrophic cardiomyopathy patients (4.6 months"
    },
    {
      "name": "Calcium Dobesilate",
      "pmid": "25528255",
      "rationale": "An off-patent synthetic vasoprotective Rx agent; in a systematic review and fixed-effects meta-analysis of diabetic retinopathy trials (Sci China Life Sci 2015), calcium dobesilate reduced retinal microaneurysms (RR 0.62, P=0.01),"
    },
    {
      "name": "Mesoglycan",
      "pmid": "26520894",
      "rationale": "An off-patent European glycosaminoglycan vascular drug; in a double-blind 2:1 placebo-controlled RCT in 30 metabolic syndrome patients (Atherosclerosis 2015), acute intramuscular mesoglycan (60 mg) increased brachial flow-mediated dilation"
    },
    {
      "name": "Efonidipine",
      "pmid": "19498438",
      "rationale": "A Japanese off-patent dual T-/L-type dihydropyridine calcium channel blocker; in an 18-month RCT of 60 essential hypertension patients on ACE-I/ARB plus amlodipine (Hypertens Res 2009), switching amlodipine 5 mg/d to efonidipine 40 mg/d"
    },
    {
      "name": "Azosemide",
      "pmid": "22365947",
      "rationale": "A long-acting (10-12 h) off-patent loop diuretic; in the 3-month multicenter COLD-CHF RCT (n=98 outpatients on furosemide plus an ACE-I; J Cardiol 2012), switching to azosemide significantly reduced body weight, plasma BNP, and ANP"
    },
    {
      "name": "Cicletanine",
      "pmid": "9514180",
      "rationale": "An off-patent European furopyridine antihypertensive that enhances endogenous prostacyclin synthesis; in a double-blind placebo-controlled trial in secondary pulmonary hypertension due to chronic obstructive lung disease (n=11 vs n=12"
    },
    {
      "name": "Alacepril",
      "pmid": "8651088",
      "rationale": "An off-patent Japanese sulfhydryl ACE inhibitor; in a double-blind crossover trial in 13 men with stable effort angina on chronic isosorbide dinitrate (80 mg/d; Am J Cardiol 1996), single oral alacepril 50 mg improved treadmill exercise"
    },
    {
      "name": "Bunazosin",
      "pmid": "9140791",
      "rationale": "An off-patent quinazoline selective alpha-1 adrenoceptor blocker; in a 12-week multicenter double-blind RCT of 358 mild-to-moderate essential hypertension patients (J Hum Hypertens 1996), bunazosin matched nitrendipine in DBP (-6.1 vs -6.9"
    },
    {
      "name": "Mitiglinide",
      "pmid": "21895920",
      "rationale": "An off-patent benzylsuccinic rapid-acting meglitinide for postprandial glycemia; in a 16-week double-blind RCT of 225 newly diagnosed type 2 diabetes patients (Diabetes Obes Metab 2012), mitiglinide 5-20 mg/meal achieved comparable FBG,"
    },
    {
      "name": "Niceritrol",
      "pmid": "7758061",
      "rationale": "An off-patent Japanese pentaerythritol tetranicotinate lipid-lowering agent; in a 12-month multicenter clinical trial of 20 outpatients with elevated lipoprotein(a) (>20 mg/dL"
    },
    {
      "name": "Clinofibrate",
      "pmid": "8301936",
      "rationale": "An off-patent Japanese bis-fibric acid derivative; in a 24-week clinical trial of 12 hyperlipidemic uremic patients on continuous ambulatory peritoneal dialysis (200-600 mg/d"
    }
  ]
}
```