<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 8 Discovery Scope (`marine_lipids_micronutrients`, OTC)

All 12 candidates were selected to expand underserved niches beyond core staples (standard fish oil/EPA-DHA, vitamin D3, zinc, magnesium, beta-sitosterol) and existing backlog entries (such as Selenium-Enriched Yeast, Self-Emulsifying Tocotrienols, Sucrosomial Magnesium, and CoQ10 Phytosome). Every PMID was verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` XML inspection for human clinical relevance and absence of retraction notices.

#### 1. Specialized Marine & Omega-3 Fractions (3)
- **Monoacylglycerol Omega-3 (MAG-EPA/DHA)** (`33011737`): Pre-digested monoglyceride esterification bypassing partial hydrolysis limits of ethyl esters, yielding 3× peak EPA and 2.5× peak DHA in crossover PK testing (n=20).
- **Nannochloropsis EPA Polar-Lipid Oil (AlmegaPL)** (`32585854`): Distinct algal glycolipid/phospholipid-rich, DHA-free EPA fraction shown to raise Omega-3 Index and reduce VLDL cholesterol by 25% without LDL elevation over 12 weeks (n=120).
- **Cetoleic Acid-Rich Marine Oil (Omega-11)** (`38788345`): Long-chain monounsaturated marine fatty acid (C22:1n-11) fraction linked to higher Omega-3 Index (CetoIndex, n=55) and lower skin erythema (Optihud, n=28). Corroborated by a 2026 mackerel-oil RCT (`42529937`, n=49, 4 weeks) showing higher plasma EPA and 20:4n-3 versus control oil, though no lipid, glucose, or CRP shifts were seen in healthy adults.

#### 2. Fat-Soluble Vitamins & Carotenoid Vitamers (3)
- **9-cis Beta-Carotene (Dunaliella bardawil)** (`16413556`): Specific RXR-activating stereoisomer ratio distinct from all-trans beta-carotene, tested at 60 mg/day for 6 weeks in fibrate-treated patients.
- **Beta-Cryptoxanthin** (`37242207`): Provitamin A xanthophyll with favorable 8-week PK/tolerability in healthy women (n=90). Supported by a 12-week NAFLD RCT (`31841744`, n=92) showing improved MDA, hs-CRP, IL-6, CK18-M65, TAC, and adiponectin when added to a high-protein hypocaloric diet.
- **Whey-Matrix Lycopene (LactoLycopene)** (`31591650`): Enhanced-bioavailability whey-complexed carotenoid (14 mg/day, 12 weeks). Note: primary endpoint (motile sperm concentration) was borderline (`p=0.058`), whereas secondary fast progressive motility and morphology improved significantly.

#### 3. Trace Minerals & Bioavailable Mineral Forms (3)
- **Lithothamnion Marine Multi-Mineral (Aquamin)** (`33799486`): Red-algae calcified matrix supplying calcium, magnesium, and 72+ marine trace minerals with broader colonic mucosal proteomic effects than calcium alone; marine mineral bioaccessibility was also studied in `38608850`.
- **Choline-Stabilized Orthosilicic Acid (ch-OSA)** (`17960402`): Bioavailable orthosilicic acid silicon complex supporting hair tensile properties and cross-sectional area over 9 months (chosen over `16205932`, which carried erratum notices).
- **Chromium Dinicocysteinate (CDNC)** (`22674882`): Distinct chromium-L-cysteine/niacin complex outperforming chromium picolinate on HOMA-IR, insulin, TNF-alpha, and protein oxidation in T2D patients, with no HbA1c or glucose change.

#### 4. Dietary Sterols & Unsaponifiable Triterpenes (3)
- **Aloe Sterols (Lophenol & Cycloartanol)** (`32515040`): Trace phytosterols distinct from bulk beta-sitosterol with 12-week DB-RCT improvements in transepidermal water loss and dermal collagen score (n=122).
- **Avocado-Soybean Unsaponifiables (ASU)** (`31328413`): Phytosterol-rich unsaponifiable fraction supported by meta-analysis showing benefit in symptomatic knee (not hip) OA with high heterogeneity (`I²=87–92%` for VAS).
- **Shea Nut Triterpene Concentrate (SheaFlex70)** (`20013816`): Standardized *Vitellaria paradoxa* triterpene fraction lowering CTX-II and high-baseline TNF-alpha over 15 weeks (n=89).

#### Screening Exclusions & Wave 9 Reserves
- **Excluded (retracted evidence)**: Purified palmitoleic acid (Provinal) — candidate RCT `25499944` returned a PubMed `Retracted Publication` (WITHDRAWN) flag and was excluded.
- **Wave 9 reserves (live-verified)**: Self-Emulsifying Omega-3 EE (`AquaCelle`, `31637467`, 3.7× Cmax and 7.1× AUC0-24h vs unformulated EE) and Emulsified Microsomal Ferric Pyrophosphate (`SunActive Fe`, `41224959`, 27 mg vs 100 mg ferrous ascorbate, comparable Hb/ferritin gains with zero reported GI events).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Monoacylglycerol Omega-3 (MAG-EPA/DHA)",
      "pmid": "33011737",
      "rationale": "In a randomized, double-blind, crossover PK trial (n=20, single 3 g dose), predigested MAG-esterified omega-3 achieved 3-fold higher peak plasma EPA and 2.5-fold higher peak DHA than ethyl esters, with 3–5-fold higher absorption-phase"
    },
    {
      "name": "Nannochloropsis EPA Polar-Lipid Oil (AlmegaPL)",
      "pmid": "32585854",
      "rationale": "This microalgae-derived polar-lipid (>15%) EPA-only (>25%, DHA-free) oil increased the Omega-3 Index (4.96% to 5.75%) and reduced VLDL cholesterol by 25% without raising LDL in a 12-week double-blind RCT of 120 healthy adults (1 g/day)."
    },
    {
      "name": "Cetoleic Acid-Rich Marine Oil (Omega-11)",
      "pmid": "38788345",
      "rationale": "North Atlantic fish oil enriched in cetoleic acid (C22:1n-11) raised the Omega-3 Index similarly to oils with higher EPA/DHA (CetoIndex RCT, n=55) and reduced skin erythema in healthy women (Optihud RCT, n=28)."
    },
    {
      "name": "9-cis Beta-Carotene (Dunaliella bardawil)",
      "pmid": "16413556",
      "rationale": "Algal 9-cis/all-trans beta-carotene (1:1 ratio, 60 mg/day for 6 weeks) as an RXR-ligand precursor significantly raised plasma HDL cholesterol by 24.5% (open-label, n=20) and 12.7% (double-blind RCT, n=22) in fibrate-treated patients."
    },
    {
      "name": "Beta-Cryptoxanthin",
      "pmid": "37242207",
      "rationale": "Oral supplementation with this provitamin A xanthophyll carotenoid (3 or 6 mg/day for 8 weeks, n=90 healthy women) was well tolerated, elevated plasma beta-cryptoxanthin dose-dependently (6.0 ± 2.6 and 9.0 ± 4.1 µmol/L vs 0.4 ± 0.1 µmol/L"
    },
    {
      "name": "Whey-Matrix Lycopene (LactoLycopene)",
      "pmid": "31591650",
      "rationale": "In a 12-week double-blind RCT in healthy men (14 mg/day, n=56 completers), LactoLycopene increased plasma lycopene; the primary endpoint (motile sperm concentration) missed significance (p=0.058), while fast progressive sperm (p=0.006) and"
    },
    {
      "name": "Lithothamnion Marine Multi-Mineral (Aquamin)",
      "pmid": "33799486",
      "rationale": "In a 90-day three-arm human trial (n=30), this calcified red-algae matrix containing calcium, magnesium, and over 72 trace minerals reduced colonic Ki67, slightly increased CK20, and upregulated more differentiation and cell-adhesion"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "17960402",
      "rationale": "Over 9 months in a randomized placebo-controlled trial, oral ch-OSA increased urinary silicon excretion, attenuated decreases in hair elastic gradient (-4.52% vs -11.9%) and break load (-2.20% vs -10.8%), and significantly increased hair"
    },
    {
      "name": "Chromium Dinicocysteinate (CDNC)",
      "pmid": "22674882",
      "rationale": "In a 3-month double-blind RCT in type 2 diabetes patients (n=74 completers), CDNC significantly reduced HOMA insulin resistance (p=0.02), insulin (p=0.01), TNF-alpha (p=0.01), and protein oxidation (p=0.02) versus baseline, whereas"
    },
    {
      "name": "Aloe Sterols (Lophenol & Cycloartanol)",
      "pmid": "32515040",
      "rationale": "In a 12-week double-blind RCT (n=122 healthy volunteers), low-dose Aloe-derived phytosterols significantly reduced transepidermal water loss and increased dermal collagen score compared with placebo."
    },
    {
      "name": "Avocado-Soybean Unsaponifiables (ASU)",
      "pmid": "31328413",
      "rationale": "A systematic review and meta-analysis of RCTs found ASU significantly reduced osteoarthritis pain (VAS WMD -9.64 mm, p=0.02; knee OA subgroup VAS -17.36 mm and Lequesne index -2.33, both p<0.0001) with adverse event rates similar to"
    },
    {
      "name": "Shea Nut Triterpene Concentrate (SheaFlex70)",
      "pmid": "20013816",
      "rationale": "In a 15-week double-blind RCT in 89 hip/knee osteoarthritis patients, this Vitellaria paradoxa triterpene extract lowered urinary CTX-II across the full cohort (-10.6% vs +11.6%, p=0.016) and lowered TNF-alpha (-23.9% vs -6%, p=0.041) in"
    }
  ]
}
```