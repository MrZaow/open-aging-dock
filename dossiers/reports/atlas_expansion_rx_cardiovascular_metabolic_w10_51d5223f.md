<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 10 Expansion Strategy (`rx` / `cardiovascular_metabolic`)

With 335 existing Rx entries (already spanning niche Japanese and European generics such as alacepril, bunazosin, cicletanine, niceritrol, and mesoglycan), wave 10 targets **12 regionally established, off-patent cardiovascular, lipid, antihypertensive, diabetic-vascular, and metabolic generics** with distinct mechanisms of action and PubMed-verified human clinical evidence. None appear in `existing_sample` or overlap with mainstream core staples (e.g., statins, metformin, SGLT2i, standard ACEi/ARBs, or aspirin).

### Portfolio Coverage & Verified Human Evidence

| Candidate | Sub-Domain & Mechanism | Anchor PMID | Key Verified Human Finding |
| :--- | :--- | :--- | :--- |
| Colestimide (Colestilan) | Lipid — non-absorbed anion-exchange resin | `25079861` | Double-blind RCT in dialysis patients: LDL-C reduction non-inferior to simvastatin (-29.5% vs -28.9%) and superior to placebo on withdrawal (+4.4% vs +41.7%, p<0.001). |
| Clinofibrate | Lipid — fibric acid derivative | `8301936` | 24-week trial (n=12, CAPD uremia): serum TG -36%, VLDL-TG -48%, apo C-II/C-III ratio +38% without drug accumulation. |
| Efonidipine | Antihypertensive — dual T-/L-type CCB | `19498438` | 18-month RCT (n=60): sustained plasma aldosterone suppression and LVMI regression (121±25 to 114±21 g/m², p<0.05) vs amlodipine. |
| Nipradilol | Antihypertensive — NO-releasing beta-blocker | `8565030` | Long-term trial (n=70): casual BP response in 68%, 24-h ABPM efficacy on twice-daily dosing without bradycardia. |
| Tertatolol | Antihypertensive — renal-sparing beta-blocker | `7903212` | TIMS 1-year study (n=230 enrolled): 88.5% DBP control (56.3% monotherapy); monotherapy reduced serum creatinine when baseline >100 μmol/L. |
| Piretanide | Antihypertensive — loop diuretic | `9366100` | Eurevie 6-month RCT (n=899 randomized): lowered BP without 1-month hypokalemia, electrolyte shifts, or glycemic/lipid disturbance. |
| Canrenone | Heart failure — oral MRA (spironolactone metabolite) | `31364027` | Network meta-analysis (14 RCTs, n=12,213 HF): all-cause mortality HR 0.50 (0.17–1.45) vs placebo/standard care; wide CI limits standalone certainty. |
| Perhexiline | Cardiometabolic — substrate metabolism modulator | `20921440` | RCT in symptomatic HCM (n=46): improved PCr/ATP (1.27 to 1.73, p=0.003), diastolic filling (p=0.03), peak VO2 (+2.1 mL/kg/min, p=0.003), and NYHA class. |
| Pentaerythritol Tetranitrate | Vascular — long-acting organic nitrate | `11527645` | 7-day RCT (n=30 healthy volunteers): unlike continuous nitroglycerin, PETN avoided tolerance (p<0.05) and lipid peroxidation (isoprostanes 38 vs 59 μg/mL, p<0.005). |
| Picotamide | Glycemic-vascular — dual TXA2 synthase/receptor inhibitor | `15474700` | DAVID 24-month RCT (n=1,209 T2DM + PAD): 2-year overall mortality 3.0% vs 5.5% with aspirin (RR 0.55, 95% CI 0.31–0.98). |
| Indobufen | Cardiovascular — reversible antiplatelet alternative | `36335890` | OPTION RCT post-DES: indobufen + clopidogrel reduced 1-year net clinical events (HR 0.73, p=0.015) and BARC 2/3/5 bleeding (2.97% vs 4.71%, p=0.002) vs aspirin-based DAPT. |
| Calcium Dobesilate | Glycemic-microvascular — vasoprotective agent | `23335852` | 3-month RCT (n=90 DR): lowered median hsCRP (2.2 vs 3.7 mg/L, p=0.01) and endothelin-1 (0.69 vs 0.86 pg/mL, p=0.01); meta-analysis `25528255` supports retinal and viscosity gains. |

### Evidence Caveats & Prioritization

All 12 PMIDs were live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`). Highest contemporary RCT weight lies with **Indobufen**, **Picotamide**, **Perhexiline**, **Colestimide**, **Efonidipine**, and **Piretanide**, whereas **Clinofibrate** (`8301936`, n=12), **Nipradilol** (`8565030`, open-label), and **Pentaerythritol Tetranitrate** (`11527645`, short-duration volunteer mechanistic RCT) rely on smaller or older cohorts. **Canrenone** shows directionally favorable MRA class data but wide standalone mortality confidence intervals (`31364027`). All candidates remain prescription generics with specific monitoring or regional availability limits (e.g., GI tolerance with colestilan, CK monitoring with fibrates, specialist dosing/monitoring with perhexiline, and regional marketing across Japan, Europe, China, or Australia/NZ).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Colestimide (Colestilan)",
      "pmid": "25079861",
      "rationale": "Non-absorbed bile acid-sequestering anion-exchange resin marketed in Japan; in a double-blind multicenter RCT in dialysis patients with LDL-C >= 100 mg/dL, colestilan 3-12 g/day achieved LDL-C lowering non-inferior to simvastatin (-29.5%"
    },
    {
      "name": "Clinofibrate",
      "pmid": "8301936",
      "rationale": "Off-patent Japanese fibric acid derivative; in a 24-week clinical trial in 12 hyperlipidemic CAPD uremia patients (titrated 200-600 mg/day), clinofibrate lowered serum and VLDL triglycerides by 36% and 48%, raised the apo C-II/C-III ratio"
    },
    {
      "name": "Efonidipine",
      "pmid": "19498438",
      "rationale": "Dual T- and L-type dihydropyridine calcium channel blocker approved in Japan; in an 18-month RCT of 60 essential hypertension patients on ACE-I/ARB therapy, switching from amlodipine to efonidipine 40 mg/day produced equivalent blood"
    },
    {
      "name": "Nipradilol",
      "pmid": "8565030",
      "rationale": "Nitroester-containing beta-blocker with nitric-oxide-donating vasodilating activity developed in Japan; in a long-term clinical trial in 70 patients with mild-to-moderate essential hypertension, twice-daily nipradilol achieved casual BP"
    },
    {
      "name": "Tertatolol",
      "pmid": "7903212",
      "rationale": "Off-patent European non-selective beta-blocker evaluated in the 1-year Tertatolol International Multicentre Study (TIMS; 230 enrolled, 213 entering open follow-up after a 1-month double-blind placebo phase), achieving DBP <= 90 mmHg in"
    },
    {
      "name": "Piretanide",
      "pmid": "9366100",
      "rationale": "Off-patent European loop diuretic; in the 6-month double-blind Eurevie RCT (899 randomized mild-to-moderate hypertensive patients), slow-release piretanide 6 mg lowered blood pressure without altering 1-month serum potassium (unlike HCTZ,"
    },
    {
      "name": "Canrenone",
      "pmid": "31364027",
      "rationale": "Oral mineralocorticoid receptor antagonist (active metabolite of spironolactone) marketed in Europe; in a PRISMA network meta-analysis of 14 RCTs totaling 12,213 symptomatic systolic heart failure patients, canrenone showed a mortality HR"
    },
    {
      "name": "Perhexiline",
      "pmid": "20921440",
      "rationale": "Off-patent metabolic modulator approved in Australia/New Zealand; in a placebo-controlled RCT of 46 symptomatic nonobstructive hypertrophic cardiomyopathy patients (mean 4.6 months), perhexiline 100 mg improved the myocardial PCr/ATP ratio"
    },
    {
      "name": "Pentaerythritol Tetranitrate",
      "pmid": "11527645",
      "rationale": "Long-acting organic nitrate used clinically in Europe; in a 7-day RCT of 30 healthy volunteers comparing continuous nitroglycerin (GTN), oral PETN 60 mg TID, and control, PETN prevented hemodynamic nitrate tolerance (p<0.05) and did not"
    },
    {
      "name": "Picotamide",
      "pmid": "15474700",
      "rationale": "Off-patent dual thromboxane A2 synthase inhibitor and receptor antagonist; in the 24-month double-blind DAVID RCT (1,209 adults with type 2 diabetes and peripheral arterial disease), picotamide 600 mg BID significantly reduced 2-year"
    },
    {
      "name": "Indobufen",
      "pmid": "36335890",
      "rationale": "Reversible COX-1 inhibitor antiplatelet generic used as an aspirin alternative in Europe and Asia; in the OPTION randomized noninferiority trial after coronary drug-eluting stent implantation, indobufen plus clopidogrel reduced 1-year net"
    },
    {
      "name": "Calcium Dobesilate",
      "pmid": "23335852",
      "rationale": "Off-patent vasoprotective Rx agent for diabetic microangiopathy; in a 3-month double-blind placebo-controlled RCT of 90 diabetic retinopathy patients, calcium dobesilate 500 mg/day significantly lowered median hsCRP (2.2 vs 3.7 mg/L,"
    }
  ]
}
```