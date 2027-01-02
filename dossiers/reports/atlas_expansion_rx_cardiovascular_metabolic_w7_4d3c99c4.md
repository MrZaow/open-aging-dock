<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Scope & Selection Criteria
All 12 proposed candidates are off-patent, clinically approved Rx generics (EU, Japan, Australia/UK, or US markets) targeting cardiovascular, antihypertensive, lipid, microvascular, myocardial-energetic, or glycemic/metabolic pathways. None appear in the provided 30-item `existing_sample` (which already covers acipimox, celiprolol, cilnidipine, eprosartan, lacidipine, moxonidine, nitrendipine, sevelamer, sulodexide, voglibose, zofenopril, and diazoxide) or core staples (metformin, rapamycin, statins, common ACEi/ARBs, SGLT2i). Every primary PMID below was retrieved and checked live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

### Class Diversity & Live-Verified Evidence Summary
- **Myocardial energetics (CPT-1 inhibitor) — Perhexiline (PMID 25650370):** Double-blind RCT in dilated cardiomyopathy systolic HF (n=50; NCT00841139) showing 30% higher myocardial PCr/ATP ratio (P < 0.001) and improved NYHA class (P = 0.036) at 1 month, though LVEF and cross-heart substrate uptake did not shift early.
- **Antioxidant lipid/atherosclerosis — Probucol (PMID 16613215):** Post hoc elderly analysis of the 2-year FAST RCT (n=246; n=76 aged ≥75 y). Significant carotid IMT reduction in both age strata; wide 95% CIs crossed unity for all-cause mortality (RR 0.15, 0.02–1.28) and major coronary events (RR 0.12, 0.02–1.04) in ≥75 y patients.
- **Dual T/L-type CCB — Efonidipine (PMID 19498438):** 18-month RCT (n=60) switching amlodipine to efonidipine 40 mg/day on ACEi/ARB background; sustained aldosterone suppression and LVMI regression (121±25 to 114±21 g/m², P < 0.05) without BP difference.
- **Arterial stiffness DHP CCB — Azelnidipine (PMID 21241987):** J-CORE PROBE RCT (n=207) on olmesartan; add-on azelnidipine produced greater aortic PWV and MAP reductions with lower aldosterone rise than HCTZ.
- **Biliary-excreted ACEi — Temocapril (PMID 10218721):** 6-week double-blind RCT (n=30 T2DM HTN); reduced supine BP and microalbuminuria (79±17 to 49±10 mg/24 h, P < 0.01) with neutral insulin sensitivity, lipids, and fibrinogen.
- **Direct NO donor — Molsidomine (PMID 19002405):** Multicenter double-blind RCT (n=528 stable angina); once-daily 16 mg improved exercise capacity and cut anginal episodes/rescue nitrate use without meaningful tolerance over 2 weeks.
- **Alpha-1/5-HT1A antihypertensive — Urapidil (PMID 26164864):** Multicenter RCT (n=72 elderly multifactor HF with HTN and diabetes); lowered systolic BP and NT-proBNP and raised ejection fraction and cardiac index vs nitroglycerin (P < 0.05).
- **5-HT2A antagonist — Sarpogrelate (PMID 12660685):** RCT (n=79 elective coronary stenting) reduced 6-month restenosis (4.3% vs 28.6%) with aspirin plus ticlopidine. Context: the later multicenter open-label ESPALIER trial in femoropopliteal disease (PMID 27456034, n=186) was neutral for 1-year primary patency (66% vs 56%, P = 0.33).
- **Oral prostacyclin analog — Beraprost (PMID 25959199):** 1-year open-label RCT (n=26 diabetic nephropathy with arteriosclerosis obliterans); preserved eGFR (35.8±10.8 to 38.7±14.4 mL/min/1.73 m²) vs decline on RAS inhibitor alone (43.9±26.1 to 34.0±24.6, P = 0.004).
- **Vasoprotective microangiopathy agent — Calcium Dobesilate (PMID 25528255):** Fixed-effects meta-analysis in diabetic retinopathy showing lower retinal microaneurysms (RR 0.62), hemorrhages (RR 0.39), exudates (RR 0.31), blood/plasma viscosity, cholesterol, and IOP. Supported by a 3-month DKD RCT (PMID 30476916, n=100).
- **Aldose reductase inhibitor — Epalrestat (PMID 16801576):** 3-year multicenter ADCT RCT (n=594 analyzed); slowed median MNCV decline by 1.6 m/s (P < 0.001) and preserved MFWL/VPT, with a non-significant favorable trend in cardiovascular autonomic function.
- **Systemic alpha-glucosidase inhibitor — Miglitol (PMID 22721642):** 12-week RCT in drug-naive metabolic syndrome (n=111 recruited; 42 vs 43 analyzed); cut CT visceral fat area (188 to 161 cm², P < 0.0001), body weight (5.1%), systolic BP, LDL-C, triglycerides, and hs-CRP while raising adiponectin.

### Key Limitations & Translational Caveats
Several trials are modest in size, open-label, or conducted predominantly in single regions (notably East Asia), and a few older compounds have narrower jurisdictional availability (e.g., perhexiline requires therapeutic monitoring in named-patient/regional settings, while probucol and epalrestat are approved mainly in Asia). Before promoting any candidate beyond atlas backlog status, verify full-text adverse-event profiles, drug-interaction monitoring needs, and non-overlap against the full 253-slug atlas table.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Perhexiline",
      "pmid": "25650370",
      "rationale": "Double-blind multicenter RCT in 50 patients with nonischemic dilated cardiomyopathy heart failure (NCT00841139) showed 1 month of perhexiline 200 mg increased myocardial PCr/ATP ratio by 30% (p<0.001 vs -3% placebo) and improved NYHA"
    },
    {
      "name": "Probucol",
      "pmid": "16613215",
      "rationale": "In the 2-year FAST RCT elderly post hoc analysis (246 hypercholesterolemic patients, 76 aged >=75 years), probucol 500 mg/day significantly reduced carotid intima-media thickness in both older and younger strata."
    },
    {
      "name": "Efonidipine",
      "pmid": "19498438",
      "rationale": "In an 18-month RCT of 60 essential hypertension patients on ACEi/ARB plus amlodipine, switching to efonidipine 40 mg/day produced sustained plasma aldosterone suppression from 6 to 18 months without altering blood pressure."
    },
    {
      "name": "Azelnidipine",
      "pmid": "21241987",
      "rationale": "In the J-CORE prospective randomized open-label blinded-endpoint study (n=207 hypertensive patients on olmesartan for 24 weeks), add-on azelnidipine reduced aortic pulse wave velocity and mean arterial pressure more than"
    },
    {
      "name": "Temocapril",
      "pmid": "10218721",
      "rationale": "In a 6-week double-blind placebo-controlled RCT of 30 hypertensive type 2 diabetes patients, temocapril 20 mg/day lowered supine blood pressure (162/98 to 152/92 mmHg, p<0.01) and microalbuminuria (79+/-17 to 49+/-10 mg/24 h, p<0.01)."
    },
    {
      "name": "Molsidomine",
      "pmid": "19002405",
      "rationale": "In a multicenter double-blind placebo-controlled RCT of 528 stable angina patients (261 Hungarian, 267 Polish), once-daily 16 mg molsidomine improved exercise capacity at initiation and maintained benefit after 2 weeks without meaningful"
    },
    {
      "name": "Urapidil",
      "pmid": "26164864",
      "rationale": "In a multicenter RCT of 72 elderly patients with multifactor heart failure complicated by hypertension and diabetes, urapidil lowered systolic blood pressure and NT-proBNP more than nitroglycerin (p<0.05)."
    },
    {
      "name": "Sarpogrelate",
      "pmid": "12660685",
      "rationale": "In a prospective RCT of 79 stable angina patients undergoing elective coronary stenting, adding oral sarpogrelate to aspirin and ticlopidine lowered 6-month restenosis rates (4.3% vs 28.6%) with no major adverse cardiovascular or"
    },
    {
      "name": "Beraprost",
      "pmid": "25959199",
      "rationale": "In a 1-year prospective randomized open-label study of 26 patients with diabetic nephropathy and arteriosclerosis obliterans, adding beraprost 120 ug/day to a RAS inhibitor prevented declines in eGFR (35.8+/-10.8 to 38.7+/-14.4 mL/min/1.73"
    },
    {
      "name": "Calcium Dobesilate",
      "pmid": "25528255",
      "rationale": "A fixed-effects systematic review and meta-analysis of diabetic retinopathy trials found calcium dobesilate reduced retinal microaneurysms (RR 0.62, p=0.01), hemorrhages (RR 0.39, p=0.02), and exudates (RR 0.31, p=0.02)."
    },
    {
      "name": "Epalrestat",
      "pmid": "16801576",
      "rationale": "In the 3-year multicenter ADCT RCT (594 analyzed patients), epalrestat 150 mg/day prevented deterioration of median motor nerve conduction velocity (between-group difference 1.6 m/s, p<0.001), F-wave latency, and vibration perception"
    },
    {
      "name": "Miglitol",
      "pmid": "22721642",
      "rationale": "In a 12-week RCT of drug-naive metabolic syndrome patients (n=111 recruited; 42 miglitol 50 mg tid + lifestyle vs 43 lifestyle alone), miglitol reduced body weight by 5.1% and CT-measured visceral fat area (188 to 161 cm^2, p<0.0001)."
    }
  ]
}
```