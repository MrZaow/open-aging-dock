<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Scope & Novelty Screening

This wave (`cardiovascular_metabolic_w1`) expands `generics_atlas` with **12 off-patent prescription generics** across **12 non-overlapping pharmacologic mechanisms** with peer-reviewed human clinical trial or systematic review/meta-analysis evidence. None appear in the 29-item `existing_sample` or core staples (statins, ACE inhibitors such as ramipril/perindopril, ARBs such as telmisartan, SGLT2 inhibitors, GLP-1 receptor agonists, fibrates, metformin, acarbose, pioglitazone, ezetimibe, bempedoic acid, amlodipine, nebivolol, low-dose aspirin, clopidogrel, or PDE5 inhibitors). Every PMID below was retrieved from EuropePMC and live-verified via NCBI PubMed `esummary.fcgi`.

### Evidence Highlights by Domain

**Antihypertensive, Heart Failure & Vascular Outcomes**
- **Indapamide** (thiazide-like diuretic; PMID `18378519`, *N Engl J Med* 2008) anchored HYVET in adults aged ≥80 years, demonstrating lower all-cause mortality and heart failure incidence (perindopril could be added for BP target).
- **Eplerenone** (selective MRA; PMID `21073363`, *N Engl J Med* 2011) lowered cardiovascular death/HF hospitalization and all-cause death in EMPHASIS-HF, with hyperkalemia monitoring required.
- **Hydralazine + Isosorbide Dinitrate** (arterial vasodilator + nitrate; PMID `15533851`, *N Engl J Med* 2004) reduced all-cause mortality in A-HeFT among self-identified Black patients with NYHA III–IV HF; generalizability to broader populations requires separate evidence.
- **Cilostazol** (PDE3 inhibitor; PMID `31122494`, *Lancet Neurol* 2019) cut recurrent ischemic stroke without increasing severe bleeding in CSPS.com, though early termination is a notable caveat.

**Cardiometabolic & Glycemic Remodeling**
- **Ranolazine** (late sodium current inhibitor; PMID `19349325`, *Circulation* 2009) produced clinically meaningful HbA1c reductions alongside its anti-ischemic profile in MERLIN-TIMI 36.
- **Colesevelam** (bile acid sequestrant; PMID `32406601`, *Diabetes Obes Metab* 2020) lowered both LDL-C and HbA1c in statin-treated T2D in GOAL-RCT, trading smaller LDL-C reductions and higher GI discontinuations against ezetimibe.
- **Salsalate** (non-acetylated salicylate; PMID `23817699`, *Ann Intern Med* 2013) improved HbA1c and inflammatory markers in TINSAL-T2D, offset by modest LDL-C/weight increases and reversible albuminuria.
- **Verapamil** (non-DHP CCB; PMID `29988125`, *Nat Med* 2018) repurposed an established antihypertensive via TXNIP suppression to preserve endogenous beta-cell C-peptide in recent-onset adult T1D.

**Sympathetic, Myocardial Energetics, Renoprotection & Urate Benchmarks**
- **Rilmenidine** (I1 imidazoline agonist; PMID `15881482`, *Curr Med Res Opin* 2005) matched lisinopril for 24-hour ambulatory BP with lower heart rate and favorable metabolic shifts in a small (n=51) metabolic syndrome trial; widely available as an Rx generic outside the US.
- **Trimetazidine** (fatty-acid oxidation inhibitor; PMID `38719498`, *Open Heart* 2024) showed large pooled reductions in CV mortality and HF hospitalizations across 28 small, mostly open-label RCTs, highlighting the need for a definitive large trial; primarily available outside the US.
- **Pentoxifylline** (hemorheologic/non-selective PDE inhibitor; PMID `24970885`, *J Am Soc Nephrol* 2015) slowed eGFR decline and reduced albuminuria on top of RAS blockade in PREDIAN (open-label, n=169).
- **Allopurinol** (xanthine oxidase inhibitor; PMID `36216006`, *Lancet* 2022) returned null major CV event results in ALL-HEART (n=5,721) among non-gout ischemic heart disease patients—an essential negative-evidence entry balancing surrogate endothelial claims.

### Prioritization Notes

Top immediate atlas additions based on trial rigor and longevity relevance: Indapamide, Eplerenone, Ranolazine, Cilostazol, Colesevelam, Verapamil, and Allopurinol (negative CVOT benchmark). Note regional Rx availability for Rilmenidine and Trimetazidine and fixed-dose/background co-therapy nuances for Indapamide (HYVET) and Hydralazine + Isosorbide Dinitrate (A-HeFT).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Indapamide",
      "pmid": "18378519",
      "rationale": "In the HYVET RCT (n=3,845 adults aged ≥80 years; median follow-up 1.8 years), sustained-release indapamide 1.5 mg (with perindopril added if needed to reach 150/80 mm Hg) reduced all-cause mortality by 21% (P=0.02), stroke death by 39%"
    },
    {
      "name": "Eplerenone",
      "pmid": "21073363",
      "rationale": "In the EMPHASIS-HF double-blind RCT (n=2,737; median follow-up 21 months), eplerenone up to 50 mg/day reduced cardiovascular death or heart failure hospitalization (18.3% vs 25.9%"
    },
    {
      "name": "Verapamil",
      "pmid": "29988125",
      "rationale": "Beyond antihypertensive calcium-channel blockade, a 12-month double-blind phase 2 RCT in adults with recent-onset type 1 diabetes (NCT02372253) showed oral verapamil preserved mixed-meal-stimulated C-peptide AUC at 3 and 12 months versus"
    },
    {
      "name": "Ranolazine",
      "pmid": "19349325",
      "rationale": "In a prospective glycometabolic evaluation inside the MERLIN-TIMI 36 RCT (n=4,918 patients with acute coronary syndrome), ranolazine reduced HbA1c at 4 months versus placebo (change -0.30 vs -0.04 percentage points; P<0.001)."
    },
    {
      "name": "Cilostazol",
      "pmid": "31122494",
      "rationale": "In the CSPS.com multicenter open-label RCT (n=1,879 analyzed; median follow-up 1.4 years) in high-risk non-cardioembolic ischemic stroke, adding cilostazol 100 mg twice daily to aspirin or clopidogrel cut recurrent ischemic stroke versus"
    },
    {
      "name": "Colesevelam",
      "pmid": "32406601",
      "rationale": "In the 24-week pragmatic GOAL-RCT (n=200 with type 2 diabetes; 97% on statins), colesevelam 3.75 g/day achieved non-inferior composite LDL-C (≤2.0 mmol/L) and HbA1c (≤7.0%) goal attainment versus ezetimibe 10 mg/day (14.6% vs 10.5%"
    },
    {
      "name": "Salsalate",
      "pmid": "23817699",
      "rationale": "In the 48-week placebo-controlled TINSAL-T2D RCT (n=286 randomized, 283 analyzed), salsalate 3.5 g/day lowered mean HbA1c by 0.37 percentage points versus placebo (95% CI -0.53% to -0.21%"
    },
    {
      "name": "Rilmenidine",
      "pmid": "15881482",
      "rationale": "In a 12-week randomized open-label blinded-endpoint trial in hypertensive women with metabolic syndrome (n=51), rilmenidine 1 mg/day lowered 24-hour ambulatory BP (-11.9/-7.7 mm Hg"
    },
    {
      "name": "Hydralazine + Isosorbide Dinitrate",
      "pmid": "15533851",
      "rationale": "In the A-HeFT double-blind RCT (n=1,050 self-identified Black patients with NYHA class III–IV heart failure), adding fixed-dose isosorbide dinitrate plus hydralazine to standard therapy lowered all-cause mortality by 43% (6.2% vs 10.2%"
    },
    {
      "name": "Trimetazidine",
      "pmid": "38719498",
      "rationale": "In a 2024 systematic review and meta-analysis of 28 RCTs (2,552 unique patients, mostly HFrEF; mean follow-up 6 months), trimetazidine lowered cardiovascular mortality (OR 0.33, 95% CI 0.21–0.53) and heart failure hospitalizations (OR"
    },
    {
      "name": "Pentoxifylline",
      "pmid": "24970885",
      "rationale": "In the 2-year PREDIAN open-label RCT (n=169 randomized: 82 pentoxifylline 1,200 mg/day vs 87 control on RAS blockade) in type 2 diabetes with stage 3–4 CKD, pentoxifylline slowed eGFR decline (-2.1 vs -6.5 mL/min/1.73 m²"
    },
    {
      "name": "Allopurinol",
      "pmid": "36216006",
      "rationale": "In the ALL-HEART multicenter RCT (n=5,721 mITT adults ≥60 years with ischemic heart disease and no gout; mean follow-up 4.8 years), allopurinol up to 600 mg/day did not reduce nonfatal MI, nonfatal stroke, or cardiovascular death versus"
    }
  ]
}
```