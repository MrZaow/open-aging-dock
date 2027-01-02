<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w16 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 16 Discovery Scope (`marine_lipids_micronutrients`, OTC)

This expansion identifies **12 novel, non-overlapping OTC candidates** across specialized marine/omega-3 lipid fractions (6), rare fat-soluble vitamers/carotenoids (2), distinct organic or chelated trace mineral forms (3), and hybrid dietary sterol-omega-3 esters (1). All candidates were checked against the provided 40-item `existing_sample` and core atlas staples (e.g., standard fish/krill oil, vitamin D3, vitamin E, magnesium, selenium, chromium, silicon, phytosterols), and every cited PMID was verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts).

### Candidate Matrix & Key Nuances

1. **Marine & Microalgal Lipid Fractions (6)**
   - **Nannochloropsis Polar Lipid EPA Oil (AlmegaPL)** (`38379539`): Distinct EPA-only (>25% w/w), DHA-free polar-lipid oil (>15% w/w) from *Nannochloropsis*. Open-label post-market cohort (`NCT05267301`), not an RCT; 6-month TG dropped 14.2% and remnant cholesterol 14.9% in normolipidemic users.
   - **Herring Roe Phospholipid Omega-3 Oil** (`24886291`): DHA:EPA (~3:1) choline-rich phospholipid matrix (`MOPL™30`). Short 14-day pilot clinical trial (n=21 healthy young adults) improving fasting TG, NEFA, HDL-C, and OGTT glucose excursions; larger controlled RCTs remain needed.
   - **Scallop-Derived Plasmalogens** (`28259590`): Marine ether-phospholipids targeting cognitive aging. Multicenter RCT (`UMIN000014945`, n=328 enrolled, 276 completed) found no significant ITT primary endpoint (MMSE-J) benefit, but mild-AD subgroups (females p=0.017; age <77 y p=0.029) improved on WMS-R with attenuated plasma PlsPE decline.
   - **n-3 Docosapentaenoic Acid (n-3 DPA, 22:5n-3)** (`22729967`): Distinct intermediate long-chain omega-3 fatty acid (not EPA/DHA/SDA). Short 7-day crossover RCT (n=10 females, 8 g/day) showed distinct lipid-pool incorporation and endogenous EPA/DHA enrichment versus pure EPA.
   - **Phaeodactylum tricornutum Extract** (`36421994`): Diatom extract supplying EPA, fucoxanthin, and β-1,3-glucan supernatant. Two-week pilot RCT (n=19 elderly) reported reduced IL-6 (combined fraction), improved 5-s sit-to-stand (whole biomass), and lower faecal zonulin (supernatant). Bioavailability RCT confirmed in `34940699`.
   - **Shark Liver Oil Alkylglycerols (AKG)** (`34146594`): Purified marine *1-O*-alkylglycerol ether lipids (`Alkyrol®`, 4 g/day). Three-week crossover RCT (n=10 overweight/obese males) enriched plasma/WBC plasmalogens and lowered free cholesterol, TG, and CRP. Note conservation/sustainability concerns with deep-sea shark sourcing.

2. **Fat-Soluble Vitamers & Carotenoids (2)**
   - **Annatto Delta-Tocotrienol (DeltaGold)** (`29954374`): Tocopherol-free annatto seed fraction (90% δ-, 10% γ-tocotrienol). Twelve-week RCT (`NCT02058420`, n=89 postmenopausal osteopenic women) established hepatic/renal safety up to 600 mg/day and sustained serum δ-tocotrienol elevation, with no 12-week QoL or body-composition shifts.
   - **9-cis Beta-Carotene (Dunaliella bardawil)** (`23529989`): Halophilic microalgal *9-cis*-rich stereoisomer fraction distinct from synthetic all-*trans* β-carotene. Double-blind pilot RCT (n=34 plaque psoriasis) showed 61.3% vs 34% PASI reduction at 6 weeks (p=0.002) with stable liver/lipid panels; DLQI was non-significant.

3. **Specialized Trace Mineral Forms (3)**
   - **Se-Methylselenocysteine (SeMC)** (`30187284`): Methylated organoselenium form metabolized differently from selenomethionine. Phase I randomized PK/safety trial (`ACTRN12613000118707`, n=24 cancer patients, 400 μg Se/day × 8 wk) showed good tolerability, non-genotoxicity, and much lower total plasma Se AUC than selenomethionine.
   - **Chromium Dinicocysteinate (CDNC)** (`22674882`): Chromium–niacin–L-cysteine complex distinct from picolinate. Three-month double-blind RCT in T2D (n=74 completed) lowered HOMA-IR, insulin, TNF-α, and protein oxidation versus baseline (chromium picolinate did not); HbA1c and fasting glucose were unchanged.
   - **Monomethylsilanetriol (MMST)** (`23622499`): Organic silicon form distinct from ch-OSA/silica. Four-week crossover trial (n=22 pre-menopausal women, 10.5 mg Si/day) raised fasting serum/urine silicon without acute AEs. However, critical commentary (`24499245`) cautions that long-term human toxicology data and direct proof of conversion to orthosilicic acid remain lacking.

4. **Hybrid Dietary Sterol Esters (1)**
   - **Phytosterol Esters of Omega-3 Fatty Acids** (`20617456`): Dual-action plant sterol esters conjugated to marine EPA/DHA rather than vegetable-oil omega-6 fatty acids. Twelve-week RCT (n=91 mixed hyperlipidemia; 67 analyzed) lowered TG (−19%), diastolic BP (−7%), and hsCRP (−7.8%) without raising LDL-C. Corroborated by crossover RCT `17961204`.

### Deduplication & Readiness
No candidate duplicates any listed atlas sample (distinct from `Calanus` wax esters, `MAG-DHA`, `AquaCelle`, `SDA`, `Aloe Sterols`, `D-002`, `LactoLycopene`, `Paprika Xanthophylls`, `Aquamin`, or `BDSW`). All 12 are ready for backlog ingestion.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Nannochloropsis Polar Lipid EPA Oil (AlmegaPL)",
      "pmid": "38379539",
      "rationale": "EPA-only (>25% w/w), DHA-free polar-lipid (>15% w/w) microalgae oil distinct from ethyl-ester or fish/krill oils. In a 6-month open-label post-market cohort (NCT05267301"
    },
    {
      "name": "Herring Roe Phospholipid Omega-3 Oil",
      "pmid": "24886291",
      "rationale": "Choline-rich marine roe phospholipid fraction with a ~3:1 DHA:EPA ratio (MOPL30). In a 14-day pilot clinical trial in 21 healthy young adults (2.4 g/day EPA+DHA), supplementation decreased fasting triacylglycerol and NEFA, increased HDL-C"
    },
    {
      "name": "Scallop-Derived Plasmalogens",
      "pmid": "28259590",
      "rationale": "Purified marine ether-phospholipids (1 mg/day) studied in a 24-week multicenter RCT (UMIN000014945; n=328 enrolled, 276 completed) in mild AD and MCI. The ITT primary endpoint (MMSE-J) showed no significant between-group difference, while"
    },
    {
      "name": "n-3 Docosapentaenoic Acid (n-3 DPA, 22:5n-3)",
      "pmid": "22729967",
      "rationale": "Purified intermediate long-chain omega-3 fatty acid distinct from EPA, DHA, and plant SDA. In a 7-day double-blind crossover RCT (n=10 females; 8 g/day), DPA raised plasma phospholipid (2-fold) and TAG (2.3-fold) DPA while increasing EPA"
    },
    {
      "name": "Phaeodactylum tricornutum Extract",
      "pmid": "36421994",
      "rationale": "Marine diatom extract rich in EPA, fucoxanthin, and beta-1,3-glucan supernatant. In a 2-week pilot RCT in 19 healthy elderly adults, the combined whole-biomass plus supernatant arm lowered plasma IL-6 vs comparator (p=0.04), whole biomass"
    },
    {
      "name": "Shark Liver Oil Alkylglycerols (AKG)",
      "pmid": "34146594",
      "rationale": "Purified marine 1-O-alkylglycerol ether lipids (Alkyrol, 4 g/day). In a 3-week double-blind placebo-controlled crossover RCT (n=10 overweight/obese males), supplementation enriched plasma and white blood cell plasmalogens and significantly"
    },
    {
      "name": "Annatto Delta-Tocotrienol (DeltaGold)",
      "pmid": "29954374",
      "rationale": "Tocopherol-free annatto seed fraction standardized to 90% delta- and 10% gamma-tocotrienol. In a 12-week RCT in 89 postmenopausal osteopenic women (NCT02058420; 300 or 600 mg/day), it significantly elevated serum delta-tocotrienol with no"
    },
    {
      "name": "9-cis Beta-Carotene (Dunaliella bardawil)",
      "pmid": "23529989",
      "rationale": "Natural halophilic microalgal source rich in the 9-cis beta-carotene stereoisomer rather than synthetic all-trans beta-carotene. In a double-blind placebo-controlled pilot RCT (n=34 adults with mild chronic plaque psoriasis), 6-week PASI"
    },
    {
      "name": "Se-Methylselenocysteine (SeMC)",
      "pmid": "30187284",
      "rationale": "Methylated organoselenium compound distinct from selenomethionine and sodium selenite. In an 8-week randomized Phase I PK/safety trial (ACTRN12613000118707; n=24 cancer patients"
    },
    {
      "name": "Chromium Dinicocysteinate (CDNC)",
      "pmid": "22674882",
      "rationale": "Chromium-niacin-L-cysteine complex distinct from chromium picolinate. In a 3-month double-blind RCT in type 2 diabetic adults (n=74 completed), CDNC significantly lowered HOMA-IR (p=0.02), insulin (p=0.01), TNF-alpha (p=0.01), and protein"
    },
    {
      "name": "Monomethylsilanetriol (MMST)",
      "pmid": "23622499",
      "rationale": "Organic bioavailable silicon form distinct from orthosilicic acid complexes. In a 4-week double-blind crossover trial (n=22 pre-menopausal women; 10.5 mg Si/day), MMST significantly increased fasting serum and urine silicon (p <= 0.003)"
    },
    {
      "name": "Phytosterol Esters of Omega-3 Fatty Acids",
      "pmid": "20617456",
      "rationale": "Hybrid esters conjugating plant sterols to marine omega-3 fatty acids instead of vegetable-oil omega-6s. In a 12-week double-blind RCT in mixed hyperlipidemia (n=91 randomized"
    }
  ]
}
```