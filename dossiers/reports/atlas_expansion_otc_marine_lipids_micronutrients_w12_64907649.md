<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 12 Discovery Summary (`marine_lipids_micronutrients`)

This wave-12 expansion proposes 12 genuinely novel OTC candidates across all four sub-domains of the theme—specialized marine/omega-3 fractions (5), fat-soluble vitamins and carotenoid isomers (2), bioavailable trace minerals (3), and dietary sterols/triterpene lipids (2)—while excluding items present in `existing_sample` (notably `Cetoleic Acid-Rich Mackerel Oil`, `Structured Phospholipid DHA (AceDoPC)`, `Self-Emulsifying Tocotrienols (Tocovid SupraBio)`, `Phytosterol-Phospholipid Complex`, `Crocetin`, and `Diosgenin-Rich Yam Extract`) and core staples (standard fish oil, vitamin D3, magnesium, selenium yeast, generic phytosterols, etc.). Every cited PMID was verified live against NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi`).

### Evidence Profile & Key Nuances

- **Specialized Marine & Omega-3 Fractions (5):** Formulations span salt-stabilized free fatty acids (`AvailOm` L-lysine salt, PMID 39781273, DRKS00029183), DHA-free microalgal polar lipids (`Nannochloropsis oculata`, PMID 23855409; real-world post-market lipid cohort `AlmegaPL`, PMID 38379539, NCT05267301), phospholipid-rich fish roe (`Romega`, PMID 27151222; plaque psoriasis RCT, PMID 32378724, NCT03359577), pro-resolving mediator precursors (17-HDHA/18-HEPE fraction, PMID 33087142, NCT02683850), and ether phospholipids (scallop-derived plasmalogen, PMID 28259590, UMIN000014945). Evidence caveats: the SPM fraction trial was open-label and showed no hs-CRP/ESR change, the plasmalogen trial was null on overall ITT primary and secondary endpoints (significant only in mild AD subgroups), and the herring roe crossover matched fish oil on 2-week fasting plasma PC EPA+DHA despite higher acute 0–12 h iAUC.
- **Fat-Soluble Vitamins & Carotenoid Isomers (2):** `Dunaliella bardawil` 9-cis beta-carotene (PMID 23529989, n = 34) demonstrated a larger week-6 PASI decline versus placebo in mild plaque psoriasis without liver or lipid changes, though DLQI was non-significant. Gamma-tocopherol-enriched vitamin E (PMID 28736267, n = 15 mild asthma crossover) attenuated eosinophilic and LPS-induced neutrophilic airway inflammation at 1,200 mg/day for 14 days, warranting larger trials.
- **Trace Minerals & Bioavailable Forms (3):** Sucrosomial iron improved preoperative hemoglobin and cut transfusion rates in a 1,000-patient elective heart surgery RCT (PMID 34710946, NCT03560687), corroborated by a phase III chemotherapy-anemia RCT (PMID 35678882). Chromium histidinate showed higher 48-hour urinary chromium excretion than chromium picolinate in a small 6-subject absorption study (PMID 15564651) and therefore warrants larger clinical efficacy trials. Vanadyl sulfate (150 mg/day for 6 weeks in 11 T2D patients, PMID 11238540) lowered FPG, HbA1c, EGP, and LDL-C, but represents an older, small, open-label pharmacological-dose study requiring careful safety appraisal during monograph grading.
- **Dietary Sterols & Triterpene Lipids (2):** Shea nut triterpene concentrate (`SheaFlex70`, PMID 20013816, n = 89) lowered cartilage degradation marker CTX-II versus placebo over 15 weeks, with stronger biomarker shifts in the upper-quartile baseline subgroup. Plant stanol esters (PMID 17225918, meta-analysis of 4 double-blind RCTs, n = 199; clinical dose-response review PMID 23088653) reduced LDL-C by 4.9% at 2 g/day in low-fat dairy matrices.

### Verified Runner-Ups Held for Future Waves

Three additional live-verified candidates were held back to preserve theme balance and avoid overloading marine omega-3 delivery forms in a single wave: self-emulsifying omega-3 ethyl ester `AquaCelle` (PMID 31637467), liposomal vitamin D3 (PMID 35346834), and sugarcane wax acids `D-003` (PMID 21716593).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "L-Lysine Omega-3 Free Fatty Acid Salt (AvailOm)",
      "pmid": "39781273",
      "rationale": "In a randomized three-way crossover study in 21 healthy adults (DRKS00029183), EPA+DHA L-lysine salt showed 9.33-fold (0-12 h) and 8.09-fold (0-24 h) higher bioavailability than ethyl esters and 1.57-fold (0-12 h) and 1.44-fold (0-24 h)"
    },
    {
      "name": "Nannochloropsis oculata Polar-Lipid EPA Oil",
      "pmid": "23855409",
      "rationale": "This DHA-free marine microalgal oil supplies EPA conjugated to phospholipids and glycolipids. In a randomized crossover study in 10 healthy men, a single dose (1.5 g EPA) produced higher peak plasma EPA (p = 0.010), AUC (p = 0.020), and"
    },
    {
      "name": "Phospholipid-Rich Herring Roe Oil (Romega)",
      "pmid": "27151222",
      "rationale": "In a randomized single-blind crossover trial in 32 adults with mildly elevated triglycerides (100-399 mg/dL), phospholipid-rich herring roe oil yielded significantly higher 0-12 h plasma phosphatidylcholine incremental AUC for EPA, DHA,"
    },
    {
      "name": "SPM-Enriched Marine Lipid Fraction (17-HDHA/18-HEPE)",
      "pmid": "33087142",
      "rationale": "Standardized to specialized pro-resolving mediator precursors 17-HDHA and 18-HEPE, this fractionated marine lipid was evaluated in a 4-week open-label clinical trial in 44 adults with chronic pain (NCT02683850)."
    },
    {
      "name": "Scallop-Derived Purified Plasmalogen",
      "pmid": "28259590",
      "rationale": "In a 24-week multicenter randomized double-blind placebo-controlled trial of 328 patients with mild Alzheimer's disease or MCI (1 mg/day; UMIN000014945), overall intention-to-treat primary and secondary endpoints showed no significant"
    },
    {
      "name": "Dunaliella bardawil 9-cis Beta-Carotene",
      "pmid": "23529989",
      "rationale": "Distinct from synthetic all-trans beta-carotene, Dunaliella bardawil provides natural 9-cis-rich beta-carotene, a retinoid precursor. In a 12-week randomized double-blind placebo-controlled pilot trial in 34 adults with mild plaque"
    },
    {
      "name": "Gamma-Tocopherol-Enriched Vitamin E",
      "pmid": "28736267",
      "rationale": "Unlike standard alpha-tocopherol, the gamma-tocopherol isoform exhibits distinct anti-inflammatory and antioxidant actions. In a double-blind placebo-controlled crossover study (15 completing adults with mild asthma), 1,200 mg/day for 14"
    },
    {
      "name": "Sucrosomial Iron",
      "pmid": "34710946",
      "rationale": "In a prospective randomized trial of 1,000 elective heart surgery patients (NCT03560687), one month of preoperative oral sucrosomial iron (60 mg/day) raised admission hemoglobin by 0.67 g/dL (p < 0.001) and lowered transfusion incidence"
    },
    {
      "name": "Chromium Histidinate",
      "pmid": "15564651",
      "rationale": "In a human absorption study in 6 adults consuming 200 mcg elemental chromium, 48-hour urinary chromium excretion increased from 256 +/- 48 ng/day to 3,670 +/- 338 ng/day with chromium histidinate versus 2,082 +/- 201 ng/day with chromium"
    },
    {
      "name": "Vanadyl Sulfate",
      "pmid": "11238540",
      "rationale": "In 11 type 2 diabetes patients given 150 mg/day vanadyl sulfate for 6 weeks, fasting plasma glucose fell from 194 to 155 mg/dL, HbA1c from 8.1% to 7.6%, and fructosamine from 348 to 293 micromol/L (all p < 0.01)."
    },
    {
      "name": "Shea Nut Triterpene Concentrate (SheaFlex70)",
      "pmid": "20013816",
      "rationale": "In a 15-week randomized double-blind placebo-controlled trial in 89 adults with knee and/or hip osteoarthritis, Vitellaria paradoxa triterpene concentrate lowered cartilage degradation marker CTX-II across all participants (-10.6% vs"
    },
    {
      "name": "Plant Stanol Esters",
      "pmid": "17225918",
      "rationale": "In a meta-analysis of four double-blind randomized placebo-controlled parallel studies (199 hypercholesterolemic adults, 5 weeks, 2 g/day plant stanols in low-fat dairy matrices), pooled total cholesterol dropped 3.8% (p < 0.001) and LDL"
    }
  ]
}
```