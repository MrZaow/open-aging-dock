<!-- task_key=atlas_expansion:otc:bioavailable_forms:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 11 Bioavailable OTC Forms — Discovery Summary

All 12 proposed candidates represent distinct bioavailable OTC delivery systems or standardized extracts not present in the provided 40-item sample (`existing_slugs_count`: 584) and deliberately exclude core staples. Each primary PMID and secondary reference below was verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts).

#### Coverage by Delivery Architecture
- **Sucrosomial / phospholipid matrix:** `Sucrosomial Magnesium` (`29630135`) demonstrates higher 24-hour blood and urine magnesium increases versus magnesium oxide and higher red blood cell increases versus magnesium bisglycinate in a double-blind repeated crossover pharmacokinetic study.
- **Liposomal encapsulation:** `Liposomal Lactoferrin` (`15630172`) increased IFN-alpha producibility over 4 weeks in healthy males whereas non-liposomal lactoferrin did not.
- **Lecithin / phytosome-style complex:** `Ginger-Acmella Lecithin Formulation` (`32368129`) uses a food-grade lecithin matrix for standardized *Zingiber officinale* and *Acmella oleracea* extracts, showing improved WOMAC, Lysholm, VAS pain, CRP, and ESR over 30 days.
- **Chelates & stabilized mineral complexes:** `Calcium Fructoborate` (`25433580`, ISRCTN90543844; corroborated on joint discomfort by 14-day RCT `24940052`), `Choline-Stabilized Orthosilicic Acid (ch-OSA)` (`16205932`), and `Chromium Dinicocysteinate (CDNC)` (`27687012`; niacin/L-cysteine ligand distinct from Chromium Histidinate).
- **Enzymatically modified glucoside:** `Enzymatically Modified Isoquercitrin (EMIQ)` (`31870463`, with supporting human absorption study `20638359`) exhibits 17-fold higher bioavailability than quercetin aglycone and acutely improves brachial artery FMD (+1.80%), complementing Alpha-Glucosyl Hesperidin with a distinct quercetin conjugate.
- **Dihydro / reduced form:** `Dihydrocapsiate` (`20826626`, NCT00999297) is a non-pungent dihydro capsaicinoid analog tested for resting metabolic rate in a 28-day double-blind RCT.
- **Chelated carnitine ester:** `Glycine Propionyl-L-Carnitine (GPLC)` (`20209464`) lowered malondialdehyde and elevated nitric oxide (at 3 g/day) over 8 weeks alongside aerobic exercise.
- **Standardized botanical extracts:** `Eriocitrin Lemon Extract (Eriomin)` (`31183921`; supported by crossover RCT `35796695` and gut-microbiota RCT `37970408`), `Mulberry Leaf Extract (Reducose)` (`38892603`), and `Terminalia chebula Extract (AyuFlex)` (`28969626`, NCT02589249; separate skin RCT `36836126` used Synastol TC).

#### Key Evidence Limitations & Triage Notes
- **Pilot / small-sample designs:** `Liposomal Lactoferrin` (`15630172`, n=10) and `Ginger-Acmella Lecithin Formulation` (`32368129`, single-group pretest-posttest, n=50) lack large placebo-controlled replication.
- **Exploratory / subgroup analyses:** `Chromium Dinicocysteinate` (`27687012`) is an exploratory subgroup analysis of metformin-only users (n=43).
- **Modest or acute-only effect sizes:** `Dihydrocapsiate` (`20826626`) raised resting metabolic rate by approximately 50 kcal/day combined across doses (within day-to-day variability), with no fat-oxidation change. `EMIQ` (`31870463`) demonstrated acute postprandial FMD improvement without BP or arterial stiffness changes; long-term vascular outcome RCTs remain needed. `Sucrosomial Magnesium` (`29630135`) establishes acute PK superiority, not long-term clinical endpoints.
- **Atlas deduplication check:** Orchestrator should confirm no slug-level collisions against the full 584-entry backlog (particularly `Sucrosomial Magnesium` vs generic magnesium forms, `CDNC` vs Chromium Histidinate, and `EMIQ` vs generic quercetin forms).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "29630135",
      "rationale": "In a double-blind repeated crossover study in healthy adults given 350 mg magnesium, Sucrosomial magnesium produced significantly greater baseline-to-24 h increases in blood and urine versus magnesium oxide and in red blood cells versus"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "25433580",
      "rationale": "In a 30-day double-blind randomized placebo-controlled trial (ISRCTN90543844), 112 mg/day calcium fructoborate reduced CRP (-31.3%), IL-1beta (-29.2%), MCP-1 (-31%), LDL (-9.8%), triglycerides (-9.1%), homocysteine (-5.5%), and IL-6 in"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "16205932",
      "rationale": "Bioavailable silicon complex tested in a 20-week randomized double-blind placebo-controlled trial of 50 women with photodamaged skin (10 mg Si/day), increasing serum silicon, reducing skin roughness parameters (Rt -16%, Rm -19%), improving"
    },
    {
      "name": "Chromium Dinicocysteinate (CDNC)",
      "pmid": "27687012",
      "rationale": "Trivalent chromium-niacin-L-cysteine chelate (distinct ligand from chromium histidinate) assessed in an exploratory analysis of a 3-month randomized double-blind placebo-controlled trial of 43 metformin-treated type 2 diabetic subjects"
    },
    {
      "name": "Ginger-Acmella Lecithin Formulation",
      "pmid": "32368129",
      "rationale": "Food-grade lecithin delivery system combining standardized Zingiber officinale and Acmella oleracea extracts, evaluated in a 4-week one-group pretest-posttest pilot study of 50 adults with moderate knee osteoarthritis."
    },
    {
      "name": "Liposomal Lactoferrin",
      "pmid": "15630172",
      "rationale": "In a 4-week double-blinded comparative trial in 10 healthy males (319 mg/day), liposomal lactoferrin significantly increased IFN-alpha producibility during supplementation while non-liposomal lactoferrin produced no change."
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "Alpha-oligoglucosylated quercetin derivative with 17-fold higher bioavailability than quercetin aglycone. In a randomized controlled crossover study of 25 adults with at least one CVD risk factor (2 mg aglycone eq/kg), acute EMIQ elevated"
    },
    {
      "name": "Dihydrocapsiate",
      "pmid": "20826626",
      "rationale": "Non-pungent dihydro capsaicinoid analog tested in a 28-day double-blind parallel-arm RCT of 78 healthy adults (0, 3, or 9 mg/day; NCT00999297). Combined doses produced a small increase in resting metabolic rate (53 +/- 9 vs -1 +/- 12"
    },
    {
      "name": "Glycine Propionyl-L-Carnitine (GPLC)",
      "pmid": "20209464",
      "rationale": "Glycine-complexed propionyl-L-carnitine ester evaluated in an 8-week double-blind randomized trial of 30 untrained normolipidemic adults performing aerobic exercise. Both 1 g and 3 g daily reduced malondialdehyde (p<0.05), and 3 g/day"
    },
    {
      "name": "Eriocitrin Lemon Extract (Eriomin)",
      "pmid": "31183921",
      "rationale": "Standardized lemon flavonoid extract rich in eriocitrin tested in a 12-week double-blind RCT of 103 prediabetic adults (200, 400, or 800 mg/day). All doses similarly improved blood glucose (-5%), insulin resistance (-7%), HbA1c (-2%),"
    },
    {
      "name": "Mulberry Leaf Extract (Reducose)",
      "pmid": "38892603",
      "rationale": "Standardized mulberry leaf extract tested in a double-blind randomized placebo-controlled crossover trial of 37 healthy adults consuming a complex meal. Doses of 200, 225, and 250 mg lowered 120-min glucose iAUC by 30%, 33%, and 32%"
    },
    {
      "name": "Terminalia chebula Extract (AyuFlex)",
      "pmid": "28969626",
      "rationale": "Standardized aqueous extract of Terminalia chebula fruit evaluated in an 84-day double-blind placebo-controlled RCT of 105 overweight healthy adults aged 35-70 years (250 or 500 mg twice daily; NCT02589249)."
    }
  ]
}
```