<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 9 Expansion Scope (`endocrine_bone_muscle` — Off-Patent Rx Generics)

All 12 candidates target the endocrine, bone density, sarcopenia/cachexia, and hormone-modulation theme while avoiding duplicates from `existing_sample` and core mainstream staples (e.g., alendronate, zoledronate, raloxifene, teriparatide, denosumab, levothyroxine, spironolactone, metformin, testosterone). Each PMID was live-verified against NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts).

### Domain Coverage Breakdown
- **Vitamin D receptor analogs & calcitonin (3):** Eldecalcitol (2019 active-comparator RCT vs alfacalcidol), Maxacalcitol (Phase III double-blind RCT vs paricalcitol in CKD-MBD/SHPT), and Elcatonin (3-year placebo-controlled RCT showing lumbar BMD gain without fracture reduction).
- **Distinct bisphosphonate generations (3):** Minodronate (3-year Phase III trial/extension, oral 3rd-gen N-BP), Neridronate (Phase II IM RCT with 2-year posttreatment follow-up), and Clodronate (3-year placebo-controlled RCT reducing incident vertebral fractures by 46%).
- **Hormone modulation across sex-steroid, adrenal, and thyroid axes (4):** Toremifene (Phase III RCT cutting vertebral fractures by 50% in ADT-treated men), Dydrogesterone (multicenter RCT combined with 1 mg/day 17β-estradiol), Metyrapone (2025 prospective multicenter PROMPT trial normalizing urinary free cortisol), and Tiratricol (blinded RCT vs levothyroxine demonstrating augmented hepatic/skeletal thyromimetic effects).
- **Sarcopenia, cachexia & bone-sparing anti-catabolic therapy (2):** Formoterol (Phase I/II trial combined with megestrol acetate increasing MRI quadriceps volume in completers) and Deflazacort (78-week double-blind RCT attenuating lumbar/whole-body BMD loss and fat gain relative to prednisone).

### Key Clinical Nuances & Safety Notes
- **Combination / context-dependent evidence:** Dydrogesterone (PMID 11306209) was co-administered with 1 mg/day 17β-estradiol, and Formoterol (PMID 24389826) was tested alongside megestrol acetate in advanced malignancy (with 6/13 withdrawals and tremor/edema/tachycardia reports).
- **Null primary endpoint disclosure:** Once-weekly Elcatonin (PMID 29986611) improved lumbar BMD over 144 weeks but did not significantly reduce vertebral or non-vertebral fractures.
- **Safety trade-offs:** Toremifene increased venous thromboembolic events versus placebo (2.6% vs 1.1%). Metyrapone caused mild-to-moderate AEs (nausea, fatigue, headache) and 6 cases of reversible adrenal insufficiency during titration. Tiratricol enhanced skeletal turnover markers (osteocalcin, urinary cross-links) alongside lipid-lowering effects; note also that orphan-designated EU formulations exist for MCT8 deficiency despite the molecule's legacy chemical status. Deflazacort preserved lumbar/whole-body BMD better than prednisone but still showed ~2.5 kg lean-mass loss in both arms and similar hip BMD decline.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Eldecalcitol",
      "pmid": "31087185",
      "rationale": "In a 12-month double-blind RCT of 265 osteoporotic patients without calcium or vitamin D supplementation, eldecalcitol (0.75 ug/day) increased lumbar spine (+2.05%), total hip (+1.33%), and femoral neck (+1.78%) BMD more than alfacalcidol"
    },
    {
      "name": "Minodronate",
      "pmid": "22134624",
      "rationale": "In a Phase III 2-year trial with a 1-year open-label extension (380 completers), oral minodronate (1 mg/day) sustained lumbar BMD gains and suppressed bone turnover markers through year 3, while patients switched from placebo showed"
    },
    {
      "name": "Elcatonin",
      "pmid": "29986611",
      "rationale": "In a 144-week multicenter double-blind placebo-controlled RCT (n=869 postmenopausal women), once-weekly IM elcatonin (20 units) significantly increased lumbar BMD from week 24 through 3 years, although no significant reduction in vertebral"
    },
    {
      "name": "Neridronate",
      "pmid": "18946626",
      "rationale": "In a 12-month Phase II RCT with 2-year follow-up in 188 postmenopausal osteoporotic women, intramuscular neridronate significantly raised spine and total hip BMD while suppressing bone alkaline phosphatase (40–55%) and serum CTX (58–79%)"
    },
    {
      "name": "Clodronate",
      "pmid": "15068495",
      "rationale": "In a 3-year double-blind placebo-controlled RCT (n=593 osteoporotic women), oral clodronate (800 mg/day) increased spine BMD (+4.35% vs +0.64%, p<0.0001), maintained hip BMD (+0.70% vs -3.03%, p<0.0001), and reduced incident vertebral"
    },
    {
      "name": "Maxacalcitol",
      "pmid": "25363733",
      "rationale": "In a 12-week Phase III double-blind RCT in 255 hemodialysis patients with secondary hyperparathyroidism, IV maxacalcitol achieved target iPTH without hypercalcemia in 30.5% versus 27.7% with paricalcitol (p=0.353"
    },
    {
      "name": "Toremifene",
      "pmid": "20723926",
      "rationale": "In a 2-year Phase III double-blind placebo-controlled RCT of 1,284 men on androgen deprivation therapy, oral toremifene (80 mg/day) reduced new vertebral fractures by 50% (2.5% vs 4.9%, p=0.05) and improved lumbar, hip, and femoral neck"
    },
    {
      "name": "Dydrogesterone",
      "pmid": "11306209",
      "rationale": "In a 1-year multicenter double-blind RCT of 214 postmenopausal women (177 evaluable), continuous dydrogesterone (5, 10, or 20 mg/day) combined with 1 mg/day 17beta-estradiol increased lumbar BMD by 3.6% and femoral neck, Ward's triangle,"
    },
    {
      "name": "Metyrapone",
      "pmid": "40966724",
      "rationale": "In the prospective multicenter PROMPT study of 50 adults (49 evaluable) with endogenous Cushing's syndrome, this 11beta-hydroxylase inhibitor normalized mean 24-hour urinary free cortisol in 46.9% at week 12 (maintained at 52.5% at week 24"
    },
    {
      "name": "Tiratricol",
      "pmid": "9215287",
      "rationale": "In a blinded randomized trial of 24 athyreotic patients titrated to equivalent TSH suppression (<0.1 mU/L), this legacy triiodothyroacetic acid analog lowered LDL cholesterol more than levothyroxine (-23% vs -5%, p=0.0066), raised SHBG"
    },
    {
      "name": "Formoterol",
      "pmid": "24389826",
      "rationale": "In an 8-week Phase I/II trial of 13 patients with cancer cachexia, oral formoterol (80 ug/day) combined with megestrol acetate (480 mg/day) produced major muscle size/function responses in 6 of 7 completers (MRI quadriceps volume: left"
    },
    {
      "name": "Deflazacort",
      "pmid": "9814449",
      "rationale": "In a 78-week double-blind RCT of 24 kidney transplant recipients (17 completed), deflazacort caused less lumbar BMD loss than prednisone (3.0% vs 9.1% at week 24, p<0.05 overall), preserved whole-body BMD, and attenuated fat gain (3.5 vs"
    }
  ]
}
```