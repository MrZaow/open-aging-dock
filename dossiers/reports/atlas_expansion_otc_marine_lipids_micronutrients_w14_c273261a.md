<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w14 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 14 Discovery — Specialized Marine Lipids, Fat-Soluble Micronutrients, Trace Minerals & Dietary Sterols

Twelve novel OTC candidates were selected across all four pillars of the `marine_lipids_micronutrients` theme, avoiding overlap with the existing sample (e.g., herring roe phospholipids, `Nannochloropsis`/AlmegaPL polar-lipid EPA, AvailOm L-lysine omega-3, scallop plasmalogen, SeMSC, and *Dunaliella* 9-cis beta-carotene) and core staples. Every PMID below was live-verified via NCBI E-utilities `esummary.fcgi` and its abstract checked via `efetch.fcgi`; 11 of 12 carry the PubMed `Randomized Controlled Trial` publication type, and 1 (`22279138`) is a peer-reviewed dose-response review.

### 1. Specialized Marine & Omega-3 Fractions (4)
- **Cetoleic Acid-Rich Mackerel Oil (Omega-11)** (`PMID 42529937`, 2026 *Br J Nutr*, RCT): In 49 healthy adults over 4 weeks, cetoleic-rich mackerel oil raised plasma 20:4n-3 and EPA as well as erythrocyte 20:4n-3 compared with an n-3-matched control oil, with PBMC ELOVL5 downregulation. Lipids, glucose, and CRP did not differ in this healthy cohort.
- **Self-Emulsifying Omega-3 Ethyl Ester (AquaCelle)** (`PMID 31637467`, 2020 *Eur J Nutr*, RCT): Single-dose PK study under low-fat conditions (680 mg oil: 272 mg EPA EE, 204 mg DHA EE) showing 3.7-fold higher Cmax and 7.1-fold higher AUC0–24h for total EPA+DHA versus unformulated ethyl ester.
- **Docosahexaenoic Acid Monoacylglycerol (MAG-DHA)** (`PMID 29861448`, 2018 *Mar Drugs*, RCT): Small double-blind pilot (n=15 cystic fibrosis outpatients, 8 × 625 mg/day × 60 days) that increased erythrocyte DHA, reduced AA/DHA ratio, and lowered blood IL-6 expression and plasma human leukocyte elastase complexes. Requires larger aging/healthy-adult trials.
- **Stearidonic Acid (18:4n-3)** (`PMID 22279138`, 2012 *J Nutr*, Review): Summarizes a 12-week randomized controlled parallel dose-response trial showing SDA (1.3–5.2 g/day) significantly raises RBC membrane %EPA versus safflower control (all p < 0.02), with relative conversion efficiencies of 41.0%, 26.5%, and 16.7% at 0.61, 1.89, and 5.32 g/day SDA equivalents.

### 2. Fat-Soluble Vitamins & Rare Carotenoids (2)
- **Beta-Cryptoxanthin (Isolated Xanthophyll)** (`PMID 37242207`, 2023 *Nutrients*, RCT): 8-week trial in 90 healthy women (3 or 6 mg/day vs placebo) showing dose-dependent plasma elevation (6.0 ± 2.6 and 9.0 ± 4.1 vs 0.4 ± 0.1 µmol/L; p < 0.001 vs placebo) with no disruption of retinol or other carotenoids, though no secondary shifts in metabolic, sleep, or microbiome markers occurred.
- **Paprika Xanthophylls (Red Paprika Extract)** (`PMID 30111683`, 2018 *J Oleo Sci*, RCT): 12-week double-blind trial in 100 overweight adults (9.0 mg/day) reducing abdominal visceral fat area, subcutaneous/total fat area, and BMI versus placebo, alongside decreases in total and LDL cholesterol in the active arm without adverse effects.

### 3. Trace Minerals & Bioavailable Forms (4)
- **Sucrosomial Iron (Oral Matrix)** (`PMID 34710946`, 2021 *Surg Technol Int*, RCT, NCT03560687): Preoperative study in 1,000 elective heart surgery patients (60 mg/day × 1 month vs no treatment) yielding +0.67 g/dL higher admittance hemoglobin (p < 0.001), fewer patients transfused (35.4% vs 64.6%), fewer units/operation (0.95 vs 2.03), and 98% tolerability.
- **Chromium Dinicocysteinate (CDNC)** (`PMID 22674882`, 2012 *Mol Nutr Food Res*, RCT): 3-month head-to-head trial in T2D (74 completers: placebo, chromium picolinate, or CDNC). Only CDNC significantly lowered HOMA insulin resistance (p = 0.02), insulin (p = 0.01), protein oxidation (p = 0.02), and TNF-α (p = 0.01) versus baseline; HbA1c and glucose were unchanged.
- **Molecular Iodine (Elemental I2)** (`PMID 15239792`, 2004 *Breast J*, RCT): Multicenter 6-month trial in 111 euthyroid women (1.5, 3.0, or 6.0 mg/day vs placebo) demonstrating dose-associated reductions in cyclic mastalgia pain scores (p < 0.01). Supraphysiologic dosing requires careful thyroid safety evaluation during atlas curation.
- **Balanced Deep-Sea Water Mineral Extract** (`PMID 32085495`, 2020 *Nutrients*, RCT): 8-week double-blind crossover trial in prediabetic adults (440 mL/day, hardness 4000) significantly decreasing fasting insulin, HOMA-IR, total cholesterol, and LDL-C versus placebo with favorable safety parameters.

### 4. Dietary Sterols & Waxy Alcohols (2)
- **Aloe Sterols (Standardized Plant Sterols)** (`PMID 32515040`, 2020 *J Dermatol*, RCT): 12-week double-blind trial in 122 healthy volunteers using approximately half the 40 µg/day dose tested previously; significantly lowered transepidermal water loss and increased dermal collagen score versus placebo.
- **Beeswax Alcohols (D-002)** (`PMID 24648802`, 2014 *Korean J Intern Med*, RCT): 6-week double-blind trial in 60 osteoarthritis patients (50–100 mg/day) reducing total WOMAC (65.4%), joint stiffness (76.8%), pain (54.9%), physical function (66.9%), and VAS (46.8%) versus placebo, with fewer rescue medications needed (6/30 vs 17/30).

### Curation Notes
Key limitations to weigh in full evidence grading include small pilot sample size (`MAG-DHA`), PK-only scope (`AquaCelle`, `Beta-Cryptoxanthin`), supraphysiologic iodine exposure (`Molecular Iodine`), and single-center/older designs for `D-002` and `CDNC`. All 12 candidates represent distinct chemical fractions or delivery matrices suitable for downstream OpenAgingLab backlog ingestion.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Cetoleic Acid-Rich Mackerel Oil (Omega-11)",
      "pmid": "42529937",
      "rationale": "In a 4-week double-blind RCT in 49 healthy adults (37 women, 12 men), cetoleic acid-rich mackerel oil increased plasma 20:4n-3 and EPA as well as erythrocyte 20:4n-3 compared with an n-3-matched control oil, alongside reduced PBMC ELOVL5"
    },
    {
      "name": "Self-Emulsifying Omega-3 Ethyl Ester (AquaCelle)",
      "pmid": "31637467",
      "rationale": "A single-dose, randomized, double-blind PK trial in healthy adults under low-fat conditions (680 mg oil: 272 mg EPA EE, 204 mg DHA EE) showed that this SEDDS formulation increased total omega-3 (EPA+DHA) Cmax 3.7-fold and AUC0-24h 7.1-fold"
    },
    {
      "name": "Docosahexaenoic Acid Monoacylglycerol (MAG-DHA)",
      "pmid": "29861448",
      "rationale": "In a 60-day randomized, double-blind pilot trial in 15 cystic fibrosis outpatients (8 x 625 mg/day vs placebo), monoacylglycerol-bound DHA elevated erythrocyte DHA, lowered the AA/DHA ratio, and reduced blood IL-6 expression and plasma"
    },
    {
      "name": "Stearidonic Acid (18:4n-3)",
      "pmid": "22279138",
      "rationale": "A peer-reviewed Journal of Nutrition review summarizing a 12-week randomized, controlled dose-response trial reports that non-marine SDA (1.3, 2.6, or 5.2 g/day) significantly enriches RBC membrane %EPA versus safflower control (all p <"
    },
    {
      "name": "Beta-Cryptoxanthin (Isolated Xanthophyll)",
      "pmid": "37242207",
      "rationale": "In an 8-week double-blind, placebo-controlled RCT in 90 healthy women, oral beta-cryptoxanthin (3 and 6 mg/day) was well tolerated and raised plasma concentrations to 6.0 +/- 2.6 and 9.0 +/- 4.1 umol/L versus 0.4 +/- 0.1 umol/L on placebo"
    },
    {
      "name": "Paprika Xanthophylls (Red Paprika Extract)",
      "pmid": "30111683",
      "rationale": "A 12-week double-blind RCT in 100 healthy overweight volunteers (BMI 25 to <30 kg/m2) found that 9.0 mg/day oral paprika xanthophylls led to smaller abdominal visceral fat area and significantly greater reductions in subcutaneous fat area,"
    },
    {
      "name": "Sucrosomial Iron (Oral Matrix)",
      "pmid": "34710946",
      "rationale": "In a prospective RCT of 1,000 consecutive elective heart surgery patients (NCT03560687), 1 month of preoperative oral sucrosomial iron (60 mg/day) increased admittance hemoglobin by 0.67 g/dL (p < 0.001), lowered transfusion incidence"
    },
    {
      "name": "Chromium Dinicocysteinate (CDNC)",
      "pmid": "22674882",
      "rationale": "A 3-month double-blind RCT comparing CDNC, chromium picolinate (CP), and placebo in type 2 diabetes (74 completers) showed significant baseline reductions in HOMA insulin resistance (p = 0.02), insulin (p = 0.01), protein oxidation (p ="
    },
    {
      "name": "Molecular Iodine (Elemental I2)",
      "pmid": "15239792",
      "rationale": "In a 6-month multicenter, double-blind RCT of 111 euthyroid women with moderate-to-severe cyclic mastalgia and breast fibrosis, supraphysiologic molecular iodine (1.5, 3.0, or 6.0 mg/day) produced a statistically significant"
    },
    {
      "name": "Balanced Deep-Sea Water Mineral Extract",
      "pmid": "32085495",
      "rationale": "An 8-week randomized, double-blind crossover trial in prediabetic adults consuming 440 mL/day balanced deep-sea water (hardness 4000) significantly lowered fasting insulin, HOMA-IR, total cholesterol, and LDL-C compared with placebo, with"
    },
    {
      "name": "Aloe Sterols (Standardized Plant Sterols)",
      "pmid": "32515040",
      "rationale": "In a 12-week double-blind RCT of 122 healthy volunteers, low-dose oral Aloe sterol supplementation (approximately half the 40 ug/day dose tested previously) significantly reduced transepidermal water loss and increased dermal collagen"
    },
    {
      "name": "Beeswax Alcohols (D-002)",
      "pmid": "24648802",
      "rationale": "A 6-week double-blind RCT in 60 patients with osteoarthritis symptoms showed that D-002 (50 to 100 mg/day) reduced total WOMAC (65.4%), pain (54.9%), stiffness (76.8%), physical function (66.9%), and VAS (46.8%) scores versus placebo, with"
    }
  ]
}
```