<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Theme Coverage: `marine_lipids_micronutrients` (Wave 1, OTC)

This expansion proposes **12 novel OTC candidates** across all four sub-domains of the theme while avoiding all 40 sampled existing atlas entries (such as *Vitamin E (Mixed Tocopherols)*, *Copper*, *Iodine*, *Silica (Bamboo Extract)*, *Borage Oil*, *Evening Primrose Oil*, *Spirulina*, and *Chlorella*) and core staples (*Omega-3*, *Vitamin D3*, *Magnesium*, *Creatine*, *Resveratrol*, *Quercetin*, *Berberine*).

### 1. Specialized Marine & Omega-3 Lipid Fractions (5)
- **Calanus Oil (Wax Ester Omega-3)** (`PMID 35057577`, Burhop et al., 2022, *Nutrients*): 16-week RCT (n=43, 2 g/day vs paraffin oil) reporting improved fasting insulin, HOMA-IR, and hepatic insulin resistance index at 12 weeks in obese prediabetic adults, with no change in HbA1c or 2-hour OGTT glucose. Supported by `PMID 36960737` (2023, *Lipids*), a 12-week RCT showing equal omega-3 PUFA bioavailability vs fish oil and krill oil.
- **Monoacylglycerol Omega-3 (OM3-MAG)** (`PMID 32272659`, Cuenoud et al., 2020, *Nutrients*): Human comparative trial showing pre-digested OM3-MAG achieved significantly greater absorption than ethyl esters at high doses (2.9 vs 3.1 g/day) and comparable blood levels to triacylglycerols under low-fat conditions. Reinforced by `PMID 33011737` (2021, *Eur J Clin Nutr*) comparing MAG vs ethyl ester pharmacokinetics.
- **Green-Lipped Mussel Oil** (`PMID 23739042`, Zawadzki et al., 2013, *Mar Drugs*): Non-polar *Perna canaliculus* lipid complex (PCSO-524™) demonstrated greater osteoarthritis pain and QoL improvements than standard EPA/DHA fish oil; lacks a placebo arm. Related human context: `PMID 29018060` (2018 OA meta-analysis) and `PMID 37252684` (2023 placebo-controlled RCT in postmenopausal women).
- **Scallop Plasmalogens** (`PMID 28259590`, Fujino et al., 2017, *EBioMedicine*): 24-week multicenter double-blind placebo-controlled RCT (n=328, 1 mg/day) in mild AD/MCI; WMS-R improved in mild AD subgroups (females p=0.017; age <77 p=0.029) and plasma ethanolamine plasmalogens declined less than placebo.
- **SPM-Enriched Marine Lipid Fraction** (`PMID 33087142`, Callan et al., 2020, *J Transl Med*, NCT02683850): 4-week open-label trial (n=44) of a fraction standardized to 17-HDHA and 18-HEPE showing improved QoL, pain, and mood without altering hs-CRP or ESR; placebo-controlled trials remain warranted.

### 2. Fat-Soluble Vitamins & Marine Carotenoids (3)
- **Fucoxanthin** (`PMID 37405785`, López-Ramos et al., 2023, *J Med Food*, NCT03613740): 12-week double-blind placebo-controlled RCT (n=28, 12 mg/day) in metabolic syndrome reporting reductions in weight, BMI, waist circumference, BP, and triglycerides alongside higher insulin secretion indices. Cognitive aging data also emerging (`PMID 39275314`, 2024, *Nutrients*).
- **Delta-Tocotrienol** (`PMID 32951743`, Pervez et al., 2020, *Complement Ther Med*): Chemically distinct from *Mixed Tocopherols*; 24-week RCT (n=71, 300 mg twice daily) in NAFLD lowered FLI, HOMA-IR, hs-CRP, MDA, ALT, AST, and steatosis vs placebo. Bone turnover support from `PMID 29330573` (2018, *Osteoporos Int*).
- **Vitamin K2 (Menaquinone-4)** (`PMID 19172219`, Shiraki et al., 2009, *J Bone Miner Metab*): 6-month open-label RCT (n=109, 45 mg/day menatetrenone vs calcium) in postmenopausal osteoporosis reducing undercarboxylated osteocalcin and increasing Gla-osteocalcin and urinary NTX; retracted review `PMID 23346882` was intentionally excluded.

### 3. Distinct Bioavailable Trace Mineral Forms (2)
- **Zinc L-Carnosine (Polaprezinc)** (`PMID 32984946`, Kitagawa et al., 2021, *Int J Cancer*): Multi-institutional RCT (n=88 analyzed) showing prophylactic lozenges halved Grade ≥2 oral mucositis (22.0% vs 44.7%, p=0.025) during HSCT chemotherapy. Additional RCT context: `PMID 30855449` (2019).
- **Chromium Picolinate** (`PMID 24293292`, Tian et al., 2013, *Cochrane Database Syst Rev*): Cochrane meta-analysis finding insufficient reliable evidence for efficacy/safety in overweight or obese adults (GRADE low quality; serious adverse events noted at 400–1000 µg). Separate PCOS RCT context: `PMID 26663540` (2016).

### 4. Dietary Sterols & Steryl-Ferulate Lipids (2)
- **Plant Stanol Esters** (`PMID 27539156`, Han et al., 2016, *Sci Rep*): Meta-analysis of 15 RCTs (n=500) showing stanol- or sterol-enriched diets added to statins further lowered LDL-C and total cholesterol by 0.30 mmol/L (comparative meta-analysis: `PMID 20430133`, 2010).
- **Gamma-Oryzanol** (`PMID 37817285`, Nikooyeh et al., 2023, *Eur J Med Res*, NCT05271045): 12-week 3-arm RCT (n=92) in T2D showing γ-oryzanol-fortified canola oil outperformed unfortified canola and sunflower oils for blood pressure, waist circumference, FBG, HbA1c, and triglycerides (`PMID 30265563`, 2019).

### Verification Note
All 12 primary PMIDs and 10 secondary citations were verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` XML retrieval.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Calanus Oil (Wax Ester Omega-3)",
      "pmid": "35057577",
      "rationale": "A 16-week RCT in 43 obese prediabetic adults found 2 g/day Calanus finmarchicus wax-ester oil improved fasting insulin, HOMA-IR, and hepatic insulin resistance index at 12 weeks compared with paraffin oil placebo, without changing HbA1c or"
    },
    {
      "name": "Monoacylglycerol Omega-3 (OM3-MAG)",
      "pmid": "32272659",
      "rationale": "A comparative human RCT demonstrated that pre-digested sn-1(3)-monoacylglycerol omega-3 (2.9 g/day) achieved significantly greater absorption than omega-3 ethyl esters (3.1 g/day) and matched triacylglycerol blood levels at lower doses"
    },
    {
      "name": "Green-Lipped Mussel Oil",
      "pmid": "23739042",
      "rationale": "A randomized comparative trial of the Perna canaliculus non-polar lipid extract PCSO-524 reported significantly greater pain and quality-of-life improvements than standard EPA/DHA fish oil in osteoarthritis patients, though without a"
    },
    {
      "name": "Scallop Plasmalogens",
      "pmid": "28259590",
      "rationale": "A 24-week multicenter double-blind placebo-controlled RCT (n=328) of 1 mg/day oral scallop-derived plasmalogens showed attenuated plasma plasmalogen decline and improved WMS-R memory scores in mild Alzheimer disease subgroups (females and"
    },
    {
      "name": "SPM-Enriched Marine Lipid Fraction",
      "pmid": "33087142",
      "rationale": "A 4-week open-label clinical trial (n=44, NCT02683850) of a fractionated marine lipid standardized to pro-resolving precursors 17-HDHA and 18-HEPE reported improved quality of life, pain interference, and mood in adults with chronic pain"
    },
    {
      "name": "Fucoxanthin",
      "pmid": "37405785",
      "rationale": "A 12-week double-blind placebo-controlled RCT (n=28, NCT03613740) found 12 mg/day of the marine xanthophyll carotenoid fucoxanthin reduced body weight, waist circumference, blood pressure, and triglycerides while increasing insulin"
    },
    {
      "name": "Delta-Tocotrienol",
      "pmid": "32951743",
      "rationale": "Chemically distinct from mixed tocopherols, 24 weeks of delta-tocotrienol (300 mg twice daily) in a double-blind placebo-controlled RCT (n=71) significantly lowered fatty liver index, HOMA-IR, hs-CRP, MDA, ALT, AST, and steatosis in NAFLD"
    },
    {
      "name": "Vitamin K2 (Menaquinone-4)",
      "pmid": "19172219",
      "rationale": "A 6-month randomized prospective study (n=109) in postmenopausal osteoporosis showed short-chain menaquinone-4 (menatetrenone, 45 mg/day) decreased undercarboxylated osteocalcin and increased gamma-carboxylated osteocalcin and urinary NTX"
    },
    {
      "name": "Zinc L-Carnosine (Polaprezinc)",
      "pmid": "32984946",
      "rationale": "In a multi-institutional RCT (n=88 analyzed), this distinct chelated zinc-dipeptide complex administered prophylactically as lozenges significantly reduced Grade ≥2 oral mucositis incidence (22.0% vs 44.7%, p=0.025) during HSCT"
    },
    {
      "name": "Chromium Picolinate",
      "pmid": "24293292",
      "rationale": "A Cochrane systematic review and meta-analysis found no reliable, firm evidence supporting efficacy or safety of chromium picolinate for weight reduction in overweight or obese adults (low-quality GRADE evidence, with serious adverse"
    },
    {
      "name": "Plant Stanol Esters",
      "pmid": "27539156",
      "rationale": "A systematic review and meta-analysis of 15 RCTs (n=500) showed plant stanol- or sterol-enriched diets added to statin therapy further lowered total cholesterol and LDL-cholesterol by 0.30 mmol/L compared with statins alone, with neutral"
    },
    {
      "name": "Gamma-Oryzanol",
      "pmid": "37817285",
      "rationale": "A 12-week three-arm RCT in 92 adults with type 2 diabetes (NCT05271045) found rice-bran-derived gamma-oryzanol-fortified canola oil outperformed unfortified canola and sunflower oils by significantly reducing blood pressure, waist"
    }
  ]
}
```