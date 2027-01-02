<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 6 Expansion Rationale: Endocrine, Bone Density & Sarcopenia Generics

This wave adds 12 novel, off-patent prescription small molecules and peptide analogs targeting bone remodeling, parathyroid/vitamin D signaling, selective estrogen/progestogen receptor modulation, skeletal muscle anabolism, adrenal cortisol synthesis, and pancreatic insulin secretion. Every candidate is distinct from the 30-item `existing_sample` (including Oxandrolone, Etidronate, Minodronate, Strontium ranelate, Desmopressin, and Methyltestosterone + esterified estrogens) and from common core staples (alendronate, zoledronate, raloxifene, calcitriol, metformin, and TRT). All 12 PMIDs were retrieved and verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

#### 1. Bone Remodeling & Mineral Homeostasis
- **Neridronate** (PMID 22571408): Third-generation amino-bisphosphonate (EU/Italy Rx) shown in a 118-adult phase 2 RCT (NCT01140321) to raise lumbar spine and total hip BMD and reduce back pain. Pilot data in women aged 65–80 yr (PMID 15952402) corroborate elderly feasibility.
- **Tiludronate** (PMID 8573425): Oral non-nitrogen bisphosphonate; a 139-patient multicenter RCT reduced serum alkaline phosphatase by 58% at 24 weeks (400 mg/day × 12 weeks). Oral human products are off-patent globally, though commercially inactive in the US.
- **Elcatonin** (PMID 29986611): Off-patent synthetic eel calcitonin analog (Japan/Asia Rx). Over 3 years in 869 postmenopausal women, weekly 20 U IM injections raised lumbar BMD from week 24 onward without lowering vertebral or non-vertebral fracture incidence.
- **Slow-Release Sodium Fluoride** (PMID 7639438): Historic off-patent oral anabolic mineral regimen; cyclic 25 mg BID + calcium citrate lowered individual vertebral fracture rates vs placebo (0.064 vs 0.205 per patient-year, p = 0.002).
- **Sevelamer** (PMID 23975746): FDA/EMA generic cross-linked polymer phosphate binder; in normophosphatemic CKD stage 3–4 (n = 40), sevelamer-HCl lowered serum FGF-23, sclerostin, and leptin while raising bone ALP compared with calcium acetate.

#### 2. Vitamin D / Parathyroid & Sex-Hormone Axes
- **Doxercalciferol** (PMID 42564695): Off-patent 1α-hydroxyvitamin D2 prohormone; a 24-month RCT (NCT07660536, n = 55) prevented femoral neck (+2.2%) and spine (+2.4%) bone loss in postmenopausal osteopenia, with mild hypercalcemia (5 events) and hypercalciuria (16 episodes) requiring monitoring.
- **Paricalcitol** (PMID 9808145): FDA/EMA generic selective VDR activator (19-nor-1α,25-(OH)2D2) reducing PTH by 60% in double-blind trials while maintaining normal mean serum calcium.
- **Toremifene** (PMID 22014807): FDA generic triphenylethylene SERM; in men under 80 yr on androgen deprivation therapy (n = 847), 80 mg/day reduced new vertebral fractures by 79.5% (p < 0.005) and improved lipid profiles in interim phase III analysis (PMID 18398147), balanced by VTE risk particularly at age ≥ 80 yr.
- **Dydrogesterone** (PMID 30690446): EU/global generic retroprogesterone; in a 2-year RCT (n = 123 randomized), conjugated equine estrogen plus dydrogesterone increased BMD by 4.15% (p < 0.01), though short-term marker data (PMID 11238508) suggest progestogen attenuation of early formation-to-resorption ratios.

#### 3. Muscle Anabolism, Cortisol & Insulin Modulation
- **Oxymetholone** (PMID 12388137): Off-patent controlled oral androgen; in 31 men aged 65–80 yr over 12 weeks, 50–100 mg/day increased lean body mass (+3.3 to +4.2 kg) and 1-RM chest press strength (+8.2% to +13.9%), but lowered HDL (−19 to −23 mg/dL) and raised ALT (+72 U/L at 100 mg/day).
- **Metyrapone** (PMID 40966724): Off-patent 11β-hydroxylase inhibitor; in the prospective PROMPT study (n = 49 evaluable adults), 46.9% normalized 24-h urinary free cortisol at week 12 (80.9% responder rate), with nausea, fatigue, and headache most common.
- **Diazoxide** (PMID 9626118): Off-patent oral K_ATP channel opener (distinct from newer branded diazoxide choline ER). In an 8-week RCT of 24 obese hyperinsulinemic adults, diazoxide (up to 200 mg/day) increased weight loss (9.5% vs 4.6%, p < 0.001) and body fat reduction (p < 0.01).

#### Key Risks & Monitoring Notes
Regional availability varies (Elcatonin, Neridronate, and Dydrogesterone are approved outside the US; Tiludronate human oral products are discontinued in the US). Class-specific monitoring is essential: hepatotoxicity/dyslipidemia for Oxymetholone, VTE for Toremifene, hypercalciuria/hypercalcemia for Doxercalciferol, and adrenal insufficiency/electrolyte shifts for Metyrapone.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Neridronate",
      "pmid": "22571408",
      "rationale": "Off-patent EU/Italy-approved amino-bisphosphonate evaluated in a phase 2 multicenter RCT (n=118 adults, NCT01140321), where 100 mg IV every 90 days significantly increased lumbar spine and total hip BMD at 6 and 12 months while lowering"
    },
    {
      "name": "Tiludronate",
      "pmid": "8573425",
      "rationale": "Off-patent oral non-nitrogen bisphosphonate tested in a 139-patient multicenter double-blind RCT for Paget's disease of bone, where 400 mg/day for 12 weeks reduced serum alkaline phosphatase by 58% at week 24 and normalized levels in 35%"
    },
    {
      "name": "Elcatonin",
      "pmid": "29986611",
      "rationale": "Off-patent synthetic eel calcitonin analog (approved in Japan/Asia) studied in a 3-year multicenter double-blind RCT of 869 postmenopausal women; weekly 20 U IM dosing significantly increased lumbar BMD from week 24 onward, though"
    },
    {
      "name": "Slow-Release Sodium Fluoride",
      "pmid": "7639438",
      "rationale": "Off-patent cyclic oral bone-forming mineral formulation tested in a placebo-controlled RCT of postmenopausal osteoporosis (25 mg BID, 12 months on / 2 months off plus calcium citrate), reducing the vertebral fracture rate to 0.064 vs 0.205"
    },
    {
      "name": "Sevelamer",
      "pmid": "23975746",
      "rationale": "FDA- and EMA-generic non-calcium phosphate binder that, in an 8-week randomized trial post hoc analysis of 40 normophosphatemic CKD stage 3–4 patients, lowered serum FGF-23, sclerostin, and leptin while raising bone alkaline phosphatase"
    },
    {
      "name": "Doxercalciferol",
      "pmid": "42564695",
      "rationale": "Off-patent 1alpha-hydroxyvitamin D2 prohormone assessed in a 24-month double-blind RCT of postmenopausal osteopenic women (n=55, NCT07660536), showing significant prevention of bone loss vs placebo at the femoral neck (+2.2%, p<0.017) and"
    },
    {
      "name": "Paricalcitol",
      "pmid": "9808145",
      "rationale": "FDA- and EMA-generic selective VDR activator (19-nor-1alpha,25-dihydroxyvitamin D2) shown in double-blind multicenter trials of secondary hyperparathyroidism to suppress PTH by 60% while keeping mean serum calcium within the normal range."
    },
    {
      "name": "Toremifene",
      "pmid": "22014807",
      "rationale": "Off-patent FDA-generic triphenylethylene SERM evaluated in a phase III RCT post hoc analysis of 847 men under 80 years receiving androgen deprivation therapy, where 80 mg/day for up to 24 months cut new vertebral fractures by 79.5%"
    },
    {
      "name": "Dydrogesterone",
      "pmid": "30690446",
      "rationale": "Off-patent EU/global generic retroprogesterone studied in a 2-year RCT of postmenopausal hormone therapy (n=123 assigned, 96 followed), where 10 mg dydrogesterone plus 0.625 mg conjugated equine estrogen increased BMD by 4.15% at 2 years"
    },
    {
      "name": "Oxymetholone",
      "pmid": "12388137",
      "rationale": "Off-patent oral androgenic-anabolic steroid (FDA generic, controlled) tested in a 12-week RCT of 31 community-dwelling men aged 65–80 years; 50–100 mg/day increased lean body mass (+3.3 to +4.2 kg, p<0.001) and 1-RM chest press strength"
    },
    {
      "name": "Metyrapone",
      "pmid": "40966724",
      "rationale": "Off-patent oral adrenal 11beta-hydroxylase inhibitor evaluated in the international prospective PROMPT trial (n=49 evaluable adults with endogenous Cushing's syndrome), achieving 24-hour urinary free cortisol normalization in 46.9% at week"
    },
    {
      "name": "Diazoxide",
      "pmid": "9626118",
      "rationale": "Off-patent oral K_ATP channel opener inhibiting insulin secretion (generic oral suspension, distinct from newer branded diazoxide choline ER); in an 8-week RCT of 24 obese hyperinsulinemic adults on a hypocaloric diet, diazoxide (up to 200"
    }
  ]
}
```