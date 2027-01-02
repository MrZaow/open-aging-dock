<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Scope & Deduplication Check

This wave targets `marine_lipids_micronutrients` (OTC) across four sub-pillars while avoiding sampled atlas items (`Self-Emulsifying Omega-3 (SEDDS)`, `Sodium Selenite`, `Vitamin D2`, `Beta-sitosterol`, `Sea Buckthorn Oil`, `Fucoidan`, `Salmon Nasal Cartilage Proteoglycan`) and core staples (generic fish oil, vitamin D3, magnesium, zinc, selenomethionine, phytosterol mixtures).

### Key Evidence Synthesis (Live-Verified via NCBI E-utilities)

**1. Specialized Marine & Omega-3 Lipid Fractions (5 candidates)**
- **Monoacylglycerol Omega-3 (MAG-EPA/DHA)** — Double-blind crossover PK RCT (PMID 33011737, n=20, single 3 g dose) showed 3× higher peak EPA and 2.5× higher peak DHA (3–5× higher absorption-phase plasma levels) versus ethyl ester, eliminating sex-based absorption gaps. Supported by comparative trial PMID 32272659 showing greater high-dose absorption than ethyl ester (2.9 vs 3.1 g/day).
- **Herring Roe Phospholipid Oil** — Crossover RCT (PMID 27151222, n=32) found higher 0–12 h plasma phosphatidylcholine EPA+DHA net iAUC for Romega 30 versus TAG fish oil (p<0.01), though 2-week fasting increases converged (~2.8–3.0×; p=0.422). A 26-week RCT in plaque psoriasis (PMID 32378724, n=64) showed significant mean PASI improvement versus placebo.
- **Cetoleic Acid-Rich Marine Oil** — A 4-week double-blind RCT (PMID 42529937, n=49) matching baseline n-3 PUFA content reported higher plasma 20:4n-3 and EPA (and lower PBMC ELOVL5 expression) versus control oil, with unchanged lipids, glucose, or CRP.
- **Scallop-Derived Plasmalogen** — Multicenter 24-week double-blind RCT (PMID 28259590, n=328 enrolled/276 completed) of purified scallop plasmalogen (1 mg/day) showed no significant primary/secondary ITT difference across combined mild AD and MCI, but mild-AD subgroup WMS-R gains in females (P=0.017) and age <77 years (P=0.029) alongside attenuated plasma PlsPE loss.
- **SPM-Enriched Marine Lipid Concentrate** — In adults with obesity (PMID 35349683, n=23, 2 g/day for 28–30 days), marine oil enriched with 18-HEPE, 14-HDHA, and 17-HDHA elevated 6 HEPEs/HDHAs, resolvin E1 (3.5-fold), and DPA-derived maresin 1 (4.7-fold), without increasing D-series resolvins. Secondary knee-OA RCT analysis (PMID 42314382) found no significant between-group biomarker separation overall.

**2. Fat-Soluble Vitamin Metabolites & Xanthophylls (2 candidates)**
- **Calcifediol (25-Hydroxyvitamin D3)** — Distinct from D2/D3, a 16-week RCT (PMID 28187226, n=35) showed 20 µg/day raised total (+25.5 vs +13.8 ng/mL, P=0.001) and free (+6.6 vs +3.5 pg/mL, P=0.03) 25(OH)D faster than 60 µg (2400 IU)/day cholecalciferol (87.5% vs 23.1% ≥30 ng/mL by week 4). However, a 2025 RCT (PMID 40205202, n=152) found no benefit over D3 or placebo for lower-extremity muscle function.
- **Beta-Cryptoxanthin** — A 12-week 4-arm RCT in NAFLD (PMID 31841744, n=92) reported greater reductions in MDA, hs-CRP, IL-6, and total CK18-M65 and higher TAC and adiponectin when added to an energy-restricted high-protein diet versus standard control (all P<0.001); crossover bioavailability is confirmed in PMID 30321275.

**3. Distinct Trace Mineral Forms & Carriers (4 candidates)**
- **Calcium Fructoborate** — A 30-day DB-PCT (PMID 25433580) showed 112 mg/day reduced CRP (-31.3%), LDL (-9.8%), TG (-9.1%), homocysteine (-5.5%), IL-1β (-29.2%), and MCP-1 (-31%) vs baseline, with both 56 and 112 mg/day lowering IL-6 within and between groups.
- **Choline-Stabilized Orthosilicic Acid** — A 12-month DB-PCT in osteopenic women (PMID 18547426, 136 completed) showed higher serum PINP at 6 and 12 mg Si/day as an adjunct to Ca/D3, without lumbar spine BMD change; a 12-week knee OA RCT (PMID 28056936) was null overall with a male-subgroup interaction.
- **Se-Methylselenocysteine** — Complements `Sodium Selenite`: an 8-week Phase I double-blind RCT (PMID 30187284, n=24, 400 µg Se/day) found sodium selenite, Se-methylselenocysteine, and seleno-L-methionine well tolerated and non-genotoxic, with markedly higher plasma Se AUC for seleno-L-methionine.
- **Sucrosomial Iron** — Phospholipid/sucrose-ester encapsulated ferric pyrophosphate evaluated in a multicenter RCT against IV sodium ferrigluconate in oral-sulfate-intolerant/refractory anemia (PMID 33263170).

**4. Dietary Sterols / Stanols (1 candidate)**
- **Plant Stanol Esters** — Saturated stanols distinct from unsaturated `Beta-sitosterol`. A 4-week crossover dose-response RCT (PMID 10736328, n=22) showed LDL reductions of 5.6% (1.6 g/d), 9.7% (2.3 g/d), and 10.4% (3.0 g/d), with ApoB down 8.7% at 0.8 g/d; a statin add-on meta-analysis (PMID 27539156, 15 RCTs, n=500) found an additional 0.30 mmol/L LDL reduction.

*(Backups verified during screening but deferred to avoid overlap or lower purity: Gamma-Oryzanol [PMID 37817285] and Nannochloropsis polar-lipid EPA [PMID 38379539].)*

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Monoacylglycerol Omega-3 (MAG-EPA/DHA)",
      "pmid": "33011737",
      "rationale": "Pre-digested sn-1(3)-monoacylglycerol omega-3 ester backbone distinct from EE, rTG, and SEDDS formulations. In a 24-hour double-blind crossover PK RCT (n=20, single 3 g dose), MAG yielded 3× higher peak EPA and 2.5× higher peak DHA than"
    },
    {
      "name": "Herring Roe Phospholipid Oil",
      "pmid": "27151222",
      "rationale": "DHA-rich marine phosphatidylcholine caviar extract distinct from krill oil and triglyceride fish oil. A crossover RCT (n=32) showed higher 0–12 h plasma PC EPA+DHA net iAUC versus TAG fish oil (p<0.01), with comparable ~2.8–3.0× fasting"
    },
    {
      "name": "Cetoleic Acid-Rich Marine Oil",
      "pmid": "42529937",
      "rationale": "Specialized marine oil rich in long-chain MUFA cetoleic acid (22:1 n-11) rather than standard EPA/DHA concentration. In a 4-week double-blind RCT (n=49 healthy adults) matched for n-3 PUFA, it increased plasma 20:4n-3 and EPA versus"
    },
    {
      "name": "Scallop-Derived Plasmalogen",
      "pmid": "28259590",
      "rationale": "Purified marine ether-phospholipid (ethanolamine plasmalogen) absent from standard omega-3 extracts. In a 24-week multicenter double-blind RCT (n=328 enrolled) in mild AD and MCI, primary ITT outcomes were null overall, while mild-AD"
    },
    {
      "name": "SPM-Enriched Marine Lipid Concentrate",
      "pmid": "35349683",
      "rationale": "Fractionated marine oil standardized for specialized pro-resolving mediator precursors (18-HEPE, 14-HDHA, 17-HDHA). In a 28–30 day human trial in adults with obesity (n=23, 2 g/day), it raised 6 HEPEs/HDHAs, resolvin E1 (3.5-fold), and"
    },
    {
      "name": "Calcifediol (25-Hydroxyvitamin D3)",
      "pmid": "28187226",
      "rationale": "Hydroxylated vitamin D3 metabolite distinct from cholecalciferol (D3) and ergocalciferol (D2). In a 16-week RCT (n=35, baseline 25(OH)D <20 ng/mL), 20 µg/day raised total (+25.5 vs +13.8 ng/mL, P=0.001) and free (+6.6 vs +3.5 pg/mL,"
    },
    {
      "name": "Beta-Cryptoxanthin",
      "pmid": "31841744",
      "rationale": "Fat-soluble provitamin A xanthophyll carotenoid distinct from beta-carotene, lutein, and lycopene. In a 12-week 4-arm RCT in NAFLD (n=92), supplementation paired with an energy-restricted high-protein diet lowered MDA, hs-CRP, IL-6, and"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "25433580",
      "rationale": "Dietary boron-carbohydrate complex distinct from inorganic boric acid or borate salts. In a 30-day double-blind placebo-controlled trial in healthy adults, 112 mg/day lowered CRP (-31.3%), LDL (-9.8%), TG (-9.1%), homocysteine (-5.5%),"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid",
      "pmid": "18547426",
      "rationale": "Bioavailable stabilized monomeric silicon complex targeting bone and connective-tissue collagen synthesis. In a 12-month double-blind RCT in osteopenic women (136 completed) taking Ca/vitamin D3, 6 and 12 mg Si/day significantly raised"
    },
    {
      "name": "Se-Methylselenocysteine",
      "pmid": "30187284",
      "rationale": "Methylated organic selenium compound structurally distinct from sodium selenite and selenomethionine. In an 8-week Phase I double-blind RCT (n=24 cancer patients, 400 µg elemental Se/day), it was well tolerated and non-genotoxic alongside"
    },
    {
      "name": "Sucrosomial Iron",
      "pmid": "33263170",
      "rationale": "Phospholipid and sucrose-ester encapsulated ferric pyrophosphate designed to bypass conventional intestinal iron uptake bottlenecks. It has been evaluated head-to-head against intravenous sodium ferrigluconate in a multicenter RCT of"
    },
    {
      "name": "Plant Stanol Esters",
      "pmid": "10736328",
      "rationale": "Saturated hydrogenated sitostanol/campestanol esters distinct from unsaturated beta-sitosterol. In a 4-week randomized crossover dose-response study (n=22 hypercholesterolemic adults), 1.6 to 3.0 g/day actual stanol lowered LDL cholesterol"
    }
  ]
}
```