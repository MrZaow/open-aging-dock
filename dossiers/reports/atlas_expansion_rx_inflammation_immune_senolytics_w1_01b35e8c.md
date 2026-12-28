<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Expansion Rationale (`inflammation_immune_senolytics`, Wave 1)

This wave adds **12 genuinely novel off-patent Rx generics** targeting chronic inflammaging, fibrosis, protease/SASP activity, immune dysregulation, and neuroinflammation. None duplicate the 29 listed `existing_sample` entries or core staples (statins, ARBs/ACEis, SGLT2 inhibitors, metformin, rapamycin, D+Q, colchicine, LDN, low-dose aspirin). All 12 PMIDs were live-verified via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi`).

### Portfolio Coverage & Critical Evidence Grading

- **Antifibrotic & Klotho/Renal Axis**: **Pirfenidone** (`24836312`, *N Engl J Med* 2014 ASCEND, n=555) is a landmark oral TGF-β/antifibrotic agent with EMA centralized generics and FDA generic ANDAs; in HFpEF, the PIROUETTE adherence/instrumental-variable analysis (`36921885`, *J Card Fail* 2023) linked each extra day of exposure to reduced myocardial extracellular volume (-0.004%, P=0.007). **Pentoxifylline** (`24970885`, *J Am Soc Nephrol* 2015 PREDIAN, n=169) slowed 2-year eGFR decline (+4.3 mL/min/1.73 m² advantage, P<0.001) and reduced urine TNF-α, with a post hoc analysis (`29866645`, *Diabetes Care* 2018) showing increased serum and urinary Klotho.
- **NF-κB, COX-2 & Protease/MMP Modulation**: **Salsalate** (`23817699`, *Ann Intern Med* 2013, n=283 analyzed) lowered HbA1c (-0.37%, P<0.001) and circulating leukocyte counts over 48 weeks, though weight, LDL cholesterol, and reversible albuminuria rose (legacy US unapproved-drug regulatory status; not EMA-authorized). **Low-Dose Doxycycline** (`18672990`, *J Periodontol* 2008, n=128) reduced collagenase activity (P=0.01) and MMP-8 odds by 60% (P=0.006) over 2 years without antibiotic side effects. **Celecoxib** (`35234840`, *Eur Heart J Cardiovasc Pharmacother* 2022, n=24,081) showed lower cardiorenal composite risk vs ibuprofen (HR 0.67, P=0.001) and fewer on-treatment renal events than ibuprofen or naproxen (P<0.001).
- **Neuroinflammation & Mast Cell Axes**: **Minocycline** (`41628627`, *Lancet* 2026 EMPHASIS, n=1,724) improved 90-day functional independence (mRS 0–1: 52.6% vs 47.4%, adjusted RR 1.11, P=0.0061) after acute ischemic stroke; earlier MS CIS data (`28564557`, *N Engl J Med* 2017, n=142) showed reduced 6-month (P=0.01) but not 24-month conversion. **Montelukast** (`43201740`, *Alzheimers Dement (N Y)* 2026, n=59) tested a mucoadhesive formulation in AD dementia: ITT primary was non-significant, while per-protocol 30 mg BID improved NTB composite score (P=0.036, effect size 0.71) without MMSE benefit. **Ketotifen** (`25704652`, *J Diabetes Complications* 2015, n=48) improved glycemic and inflammatory markers at 1 mg BID in obese T2DM (oral tablets are Rx outside the US; ophthalmic drops are OTC in the US).
- **Balanced Negative & Mixed Landmark Trials (High Atlas Value)**: **Low-Dose Methotrexate** (`30415610`, *N Engl J Med* 2019 CIRT, n=4,786) failed to lower IL-1β, IL-6, CRP, or CV events (HR 0.96, 95% CI 0.79–1.16) while increasing liver enzymes, cytopenias, and non-basal-cell skin cancers. **Sulfasalazine** (`22496207`, *Vasc Med* 2012, n=32 completers) blunted PBMC NF-κB p50 at 4 days but failed to improve FMD over 6 weeks with poor GI tolerability. **Allopurinol** (`21719783`, *J Am Soc Nephrol* 2011, n=53 completers) regressed LVH and improved FMD in stage 3 CKD, whereas ALL-HEART (`38551218`, *Health Technol Assess* 2024, n=5,721) showed no CV benefit in non-gout ischemic heart disease (HR 1.04, P=0.65). **Hydroxychloroquine** (`28970215`, *Ann Rheum Dis* 2018) meta-analysis associated use with better lipids and lower diabetes risk (HR 0.59) in RA, while an 8-week crossover RCT (`24470436`, *Arthritis Care Res* 2014, n=23) showed lipid lowering without insulin-sensitivity change.

### Deferred Near-Misses

Febuxostat (`33181081`, *Lancet* 2020 FAST, non-inferior CV safety vs allopurinol) was deferred to avoid dual xanthine-oxidase duplication in Wave 1; Tranilast was deferred because it lacks general FDA/EMA systemic marketing authorization.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Salsalate",
      "pmid": "23817699",
      "rationale": "Off-patent non-acetylated salicylate (IKKβ/NF-κB modulator); in a 48-week multicenter RCT in T2DM (n=283 analyzed), salsalate 3.5 g/d lowered HbA1c by 0.37% (P<0.001) and reduced leukocyte, neutrophil, and lymphocyte counts, alongside"
    },
    {
      "name": "Pentoxifylline",
      "pmid": "24970885",
      "rationale": "Off-patent PDE inhibitor and TNF-α suppressor; in the 2-year PREDIAN RCT in diabetic CKD (n=169), adding pentoxifylline 1,200 mg/d to RAS blockade slowed eGFR decline by 4.3 mL/min/1.73 m² (P<0.001), reduced albuminuria (-14.9% vs +5.7%,"
    },
    {
      "name": "Pirfenidone",
      "pmid": "24836312",
      "rationale": "Off-patent oral antifibrotic generic (EMA/FDA generics approved); in the 52-week Phase 3 ASCEND RCT (n=555), pirfenidone 2,403 mg/d reduced ≥10% FVC decline or death by 47.9% (P<0.001), improved progression-free survival, and lowered"
    },
    {
      "name": "Low-Dose Doxycycline",
      "pmid": "18672990",
      "rationale": "Off-patent subantimicrobial-dose tetracycline acting as a matrix metalloproteinase inhibitor without antibiotic resistance; in a 2-year placebo-controlled RCT in postmenopausal osteopenic women (n=128), it reduced collagenase activity"
    },
    {
      "name": "Allopurinol",
      "pmid": "21719783",
      "rationale": "Off-patent xanthine oxidase inhibitor targeting uric-acid/oxidative vascular stress; in a 9-month double-blind RCT in stage 3 CKD with LVH (n=53 completers), 300 mg/d regressed left ventricular mass (P=0.036) and improved FMD (P=0.009) and"
    },
    {
      "name": "Hydroxychloroquine",
      "pmid": "28970215",
      "rationale": "Off-patent lysosomal/TLR immunomodulator; a 16-study meta-analysis in rheumatoid arthritis linked hydroxychloroquine to lower total/LDL cholesterol and triglycerides, higher HDL (+4.1), and reduced incident diabetes (HR 0.59, 95% CI"
    },
    {
      "name": "Montelukast",
      "pmid": "43201740",
      "rationale": "Off-patent cysteinyl leukotriene receptor antagonist targeting neuroinflammation; in a 26-week Phase 2A RCT of a mucoadhesive formulation in AD dementia (n=59), ITT primary outcome was non-significant, while per-protocol 30 mg BID improved"
    },
    {
      "name": "Low-Dose Methotrexate",
      "pmid": "30415610",
      "rationale": "Off-patent immunomodulatory antimetabolite essential as a negative benchmark; in the CIRT RCT (n=4,786) in stable atherosclerosis with T2DM or metabolic syndrome, 15–20 mg weekly failed to reduce IL-1β, IL-6, CRP, or CV events (HR 0.96,"
    },
    {
      "name": "Sulfasalazine",
      "pmid": "22496207",
      "rationale": "Off-patent NF-κB-inhibiting anti-inflammatory prodrug; in a randomized double-blind crossover trial in coronary artery disease (n=32 completers), 4 days of treatment blunted TNF-α-stimulated PBMC CD69 and NF-κB p50 expression, whereas"
    },
    {
      "name": "Celecoxib",
      "pmid": "35234840",
      "rationale": "Off-patent selective COX-2/PGE2 inhibitor; in the pre-specified cardiorenal analysis of PRECISION (n=24,081 arthritis patients with CV risk), celecoxib had lower composite cardiorenal risk than ibuprofen (HR 0.67, P=0.001) and fewer"
    },
    {
      "name": "Ketotifen",
      "pmid": "25704652",
      "rationale": "Off-patent mast cell stabilizer (oral tablets Rx ex-US); in a 12-week RCT of 48 obese patients with T2DM on glimepiride, adding ketotifen 1 mg twice daily improved measured glycemic and inflammatory biomarkers (except adiponectin), whereas"
    },
    {
      "name": "Minocycline",
      "pmid": "41628627",
      "rationale": "Off-patent anti-neuroinflammatory tetracycline targeting microglial activation; in the 58-hospital Phase 3 EMPHASIS RCT in acute ischemic stroke (n=1,724), oral minocycline (200 mg load, then 100 mg q12h × 4 days) increased 90-day mRS 0–1"
    }
  ]
}
```