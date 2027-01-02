<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 12 Discovery Scope & Selection Criteria

This wave 12 expansion for `generics_atlas` (`target_scope: rx`, `theme_id: cardiovascular_metabolic`, 364 existing entries) prioritizes regionally marketed, off-patent European and Asian small-molecule generics with verified human clinical trials on PubMed, avoiding core staples and all 30 items in `existing_sample` (such as Alacepril, Bunazosin, Cicletanine, Niceritrol, Colestimide, Nipradilol, Canrenone, Dilazep Dihydrochloride, and Pentaerythritol Tetranitrate).

All 12 candidate PMIDs were live-verified directly through NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi` XML abstracts) on 2027-01-02; every quantitative endpoint below reflects the retrieved abstract verbatim, including neutral or comparator-limited findings where reported.

### Therapeutic & Mechanistic Coverage (12 Novel Rx Generics)

1. **Vascular Antiplatelet & Diabetic Mortality (1)**
   - **Picotamide** (PMID 15474700, *Eur Heart J* 2004): Dual thromboxane A2 synthase inhibitor and receptor antagonist evaluated in the 24-month DAVID double-blind multicenter RCT (n=1,209 with T2DM and PAD), showing lower 2-year all-cause mortality vs aspirin (3.0% vs 5.5%; RR 0.55, 95% CI 0.31–0.98%).

2. **Lipid-Lowering Derivatives (3)**
   - **Clinofibrate** (PMID 8301936, *Kidney Int* 1993): Fibric acid derivative reducing serum triglycerides by 36% and VLDL triglycerides by 48% over 24 weeks in uremic CAPD patients (n=12), with an increased apo C-II/C-III ratio (+38%) and no drug accumulation.
   - **Tiadenol** (PMID 6365105, *Atherosclerosis* 1983): Dithioether hypolipidemic tested sequentially vs clofibrate (n=27), lowering LDL-C by 17.6% in type IIa hyperlipoproteinemia and raising HDL-C in type IIb without modifying platelet aggregation.
   - **Etofylline Clofibrate** (PMID 7194061, *Arzneimittelforschung* 1980, German with English abstract): Double-blind crossover RCT (n=20, 8-week arms) matching clofibrate plus beta-pyridylcarbinol efficacy at half the clofibrate mass; improved VLDL/HDL lipids in type IIb and type IV dyslipidemia without reported side effects.

3. **Antihypertensives: CCB & Beta/Alpha-Beta Blockers (4)**
   - **Aranidipine** (PMID 22441301, *J Cardiovasc Pharmacol* 2012): Dihydropyridine CCB in a 10-week multicenter double-blind RCT vs amlodipine (n=236); stable 24-hour BP lowering and comparable safety, though smaller short-term BP reduction than amlodipine.
   - **Arotinolol** (PMID 24678807, *Clin Exp Hypertens* 2014): Dual alpha/beta-blocker in a 1-year RCT (n=152) combined with three CCBs; nifedipine and amlodipine pairings outperformed felodipine on morning peak BP control.
   - **Bopindolol** (PMID 9675624, *Int J Clin Pharmacol Res* 1998): Long-acting prodrug beta-blocker in a 6-month RCT (n=100) vs chlorthalidone and propranolol; ~10% BP reduction across arms with preserved glucose and electrolyte stability (modest triglyceride rise noted).
   - **Tertatolol** (PMID 9509456, *Nephrol Dial Transplant* 1998): Crossover trial (n=12) in cyclosporine-treated renal transplant patients; lowered MAP and heart rate without impairing GFR or renal plasma flow.

4. **Metabolically Sparing Diuretics (2)**
   - **Tripamide** (PMID 3075410, *Fam Pract Res J* 1988): 12-week multicenter RCT (n=159) matching HCTZ BP lowering with attenuated potassium loss (0.2 vs 0.6 mEq/L) and uric acid elevation (0.7 vs 1.2 mg/dL).
   - **Piretanide** (PMID 9366100, *Therapie* 1997): 6-month double-blind Eurevie RCT (899 randomized, 800 completed); slow-release 6 mg lowered BP without 1-month hypokalemia or adverse glucose/lipid changes.

5. **Short-Acting Glycemic Agents (2)**
   - **Gliquidone** (PMID 9105542, *Arzneimittelforschung* 1997): Crossover RCT (n=32 T2DM) reducing 8–10 h plasma glucose profiles by up to 15% vs placebo with short-acting kinetics (dominant t1/2 ~1.2 h, terminal ~8 h).
   - **Mitiglinide** (PMID 19589264, *J Int Med Res* 2009): 20-week multicenter double-blind RCT (n=291 T2DM) demonstrating non-inferior HbA1c lowering vs nateglinide (-0.77% vs -0.71%), including adults aged >=60 years.

### Screening Caveats
Older lipid studies (1980–1993) and smaller crossover trials (n=12–32) provide mechanistic and biomarker evidence rather than modern hard-endpoint outcomes, and `Etofylline Clofibrate` PMID 7194061 is a German-language paper with a full English abstract. All 12 candidates are suitable for downstream atlas monograph scoring and regulatory/off-patent status auditing.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Picotamide",
      "pmid": "15474700",
      "rationale": "In the 24-month multicenter double-blind DAVID RCT (n=1,209 adults aged 40-75 with type 2 diabetes and PAD), picotamide 600 mg twice daily lowered 2-year all-cause mortality versus aspirin 320 mg once daily (3.0% vs 5.5%"
    },
    {
      "name": "Clinofibrate",
      "pmid": "8301936",
      "rationale": "In a 24-week clinical trial in 12 hyperlipidemic uremic patients on CAPD titrated from 200 to 600 mg/day, clinofibrate lowered serum triglycerides by 36% and VLDL triglycerides by 48% while increasing the apo C-II/C-III ratio by 38%."
    },
    {
      "name": "Tiadenol",
      "pmid": "6365105",
      "rationale": "In a sequential comparative clinical trial of clofibrate and tiadenol in 27 patients with hyperlipoproteinemia, tiadenol lowered LDL cholesterol by 17.6% in type IIa patients and raised HDL cholesterol in type IIb patients."
    },
    {
      "name": "Etofylline Clofibrate",
      "pmid": "7194061",
      "rationale": "In a double-blind crossover RCT in 20 patients with type IIb or type IV hyperlipidemia (8-week periods), etofylline clofibrate 750 mg/day matched the efficacy of clofibrate 1,500 mg plus beta-pyridylcarbinol 75 mg/day."
    },
    {
      "name": "Aranidipine",
      "pmid": "22441301",
      "rationale": "In a 10-week multicenter double-blind RCT in 236 Chinese patients with mild-to-moderate essential hypertension, once-daily aranidipine 5-10 mg significantly lowered blood pressure with stable 24-hour action and comparable adverse-event"
    },
    {
      "name": "Arotinolol",
      "pmid": "24678807",
      "rationale": "In a 1-year RCT of 152 Chinese patients with essential hypertension, arotinolol 20 mg/day combined with nifedipine achieved effective blood pressure control in 51 of 53 patients."
    },
    {
      "name": "Bopindolol",
      "pmid": "9675624",
      "rationale": "In a 6-month prospective RCT in 100 outpatients with mild-to-moderate hypertension comparing bopindolol 2 mg/day, chlorthalidone 25 mg/day, and propranolol 120 mg/day, all arms lowered systolic and diastolic blood pressure by approximately"
    },
    {
      "name": "Tertatolol",
      "pmid": "9509456",
      "rationale": "In a 4-week crossover clinical trial in 12 hypertensive renal transplant recipients on cyclosporine A, tertatolol lowered mean arterial pressure (125 +/- 2 vs 132 +/- 4 mmHg washout, P<0.05) and heart rate (55 +/- 2 vs 65 +/- 3 bpm,"
    },
    {
      "name": "Tripamide",
      "pmid": "3075410",
      "rationale": "In a 12-week multicenter RCT in 159 patients with essential hypertension, tripamide 10 mg/day lowered supine and standing blood pressure equally to hydrochlorothiazide 50 mg/day (6/5 vs 5/5 mmHg supine; 8/5 vs 7/6 mmHg standing)."
    },
    {
      "name": "Piretanide",
      "pmid": "9366100",
      "rationale": "In the 6-month double-blind Eurevie RCT (899 randomized, 800 completed) in mild-to-moderate hypertension, slow-release piretanide 6 mg lowered blood pressure with no change in 1-month serum potassium, versus -0.26 mM with"
    },
    {
      "name": "Gliquidone",
      "pmid": "9105542",
      "rationale": "In a single-blind placebo-controlled crossover RCT in 32 patients with type 2 diabetes, a single 30 mg oral dose of gliquidone lowered mean plasma glucose profiles by up to 15% over 8-10 hours versus placebo (P<0.005)."
    },
    {
      "name": "Mitiglinide",
      "pmid": "19589264",
      "rationale": "In a 20-week multicenter double-blind RCT in 291 patients with type 2 diabetes, mitiglinide 10-20 mg three times daily lowered HbA1c by -0.77 +/- 1.06%, comparable to nateglinide 120 mg three times daily (-0.71 +/- 1.12%"
    }
  ]
}
```