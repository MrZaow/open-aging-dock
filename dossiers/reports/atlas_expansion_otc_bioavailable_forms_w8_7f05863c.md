<!-- task_key=atlas_expansion:otc:bioavailable_forms:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 8 Expansion Summary: Bioavailable OTC Delivery Forms

Twelve genuinely novel OTC candidates were selected across all core delivery architectures referenced in `bioavailable_forms` while avoiding `existing_sample` entries (including Leucoselect grape seed phytosome, Ubiqsome CoQ10 phytosome, Levagen+ PEA, SupraBio tocotrienols, Sucrosomial Magnesium, Na-R-ALA, Nitrosigine, Selenized Yeast, Eriomin eriocitrin, Delphinol, and Morosil) and core longevity staples. Every cited PMID was retrieved and read directly via live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Coverage by Delivery Architecture
- **Phytosomes (3):** *Bergamot Phytosome* (`33188552`, RCT n=64, lipid/VAT improvements by day 30), *Lemon Balm Phytosome* (`39683592`, 2024 crossover RCT, ISI sleep improvement), and *Ginkgo Biloba Phosphatidylserine Phytosome* (`17457961`, crossover RCT n=28, secondary memory enhancement vs plain extract). Note that Boswellia phytosome (Casperome) was withheld because its classic Fitoterapia PK paper (`23092618`) is murine rather than human.
- **Hybrid-Hydrogel & Liposomal Systems (2):** *Hybrid-Hydrogel Fisetin* (`36304817`, double-blind crossover human PK study n=15, 26.9-fold higher 12-h AUC vs unformulated fisetin) and *Liposomal Glutathione* (`28853742`, 1-month NIH-funded pilot clinical study n=12).
- **Enzymatically Modified & Stereoisomer Forms (2):** *Enzymatically Modified Isoquercitrin (EMIQ)* (`31870463`, crossover RCT n=25, improved brachial FMD) and *Micronized 2S-Hesperidin* (`35745211`, crossover PK RCT n=15, 70% vs 43% relative urinary excretion).
- **Dihydro, Reduced & Active Metabolite Forms (3):** *Dihydrocapsiate* (`20826626`, 28-day RCT n=78, modest resting metabolic rate rise), *S-Equol* (`21992596`, multicenter RCT n=160 randomized / 126 completers, hot flush reduction in equol non-producers), and *Pantethine* (`24600231`, triple-blind RCT n=32, LDL-C and non-HDL-C lowering).
- **Chelate & Stabilized Mineral Complexes (2):** *Ferrous Bisglycinate Chelate* (`36728680`, 2023 meta-analysis of 17 RCTs) and *Choline-Stabilized Orthosilicic Acid* (`18547426`, 12-month RCT, 184 randomized / 136 completers, bone collagen turnover marker PINP).

### Evidence Quality & Safety Nuances
- **Liposomal Glutathione (`28853742`):** Small open-label pilot (n=12, no placebo arm reported in abstract); requires larger blinded RCTs to confirm immune and oxidative-stress outcomes.
- **Dihydrocapsiate (`20826626`):** Pooled thermogenic effect (~53 kcal/day) falls within day-to-day RMR variability; a separate crossover trial (`35875695`) found no energy expenditure or fat oxidation boost during aerobic exercise.
- **Ferrous Bisglycinate Chelate (`36728680`):** Pooled hemoglobin and GI-tolerability advantages were demonstrated in pregnant women; no pooled difference appeared in children, and oral iron should be reserved for documented deficiency rather than empiric longevity use.
- **Choline-Stabilized Orthosilicic Acid (`18547426`):** Raised type I collagen formation marker (PINP) at 6–12 mg/day Si, but lumbar spine BMD did not change significantly; a subsequent multicenter knee OA RCT (`28056936`, n=166 analyzed) was null overall with a male-subgroup signal.
- **Ginkgo-PS Phytosome (`17457961`):** Enhanced acute memory performance vs plain extract, though plasma terpenoids did not differ significantly between Ginkgo formulations.

### Verified Runner-Ups (Held for Future Waves)
- *Calcium Fructoborate* (`24940052`, double-blind RCT n=60, knee discomfort scores at 7–14 days).
- *Standardized Phyllanthus emblica Extract* (`23935377`, positive T2D endothelial function RCT n=80; note null essential hypertension add-on RCT `33570228`, n=150).
- *Kaempferia parviflora Extract* (`30214264`, 12-week RCT n=76, visceral fat; see corrigendum `32494177`).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Bergamot Phytosome",
      "pmid": "33188552",
      "rationale": "Phospholipid-complexed Citrus bergamia polyphenol extract designed to improve oral polyphenol delivery. In a 12-week randomized placebo-controlled trial (n=64) receiving 500 mg bergamot phytosome (two daily tablets), significant"
    },
    {
      "name": "Lemon Balm Phytosome",
      "pmid": "39683592",
      "rationale": "Standardized Melissa officinalis hydroxycinnamic acid extract formulated as a Phytosome to overcome low polyphenol bioavailability. In a prospective double-blind placebo-controlled crossover RCT (2024), it reduced Insomnia Severity Index"
    },
    {
      "name": "Ginkgo Biloba Phosphatidylserine Phytosome",
      "pmid": "17457961",
      "rationale": "Standardized Ginkgo biloba extract complexed with soy phosphatidylserine (Virtiva) rather than administered alone. In a double-blind balanced-crossover RCT (n=28), 120 mg improved secondary memory and memory task speed across post-dose"
    },
    {
      "name": "Hybrid-Hydrogel Fisetin",
      "pmid": "36304817",
      "rationale": "Food-grade fisetin micelles encapsulated inside a fenugreek galactomannan hydrogel scaffold (FF-20, Hybrid-FENUMAT). In a double-blind comparative crossover human PK study (n=15), FF-20 (delivering 192 mg fisetin) produced a 26.9-fold"
    },
    {
      "name": "Liposomal Glutathione",
      "pmid": "28853742",
      "rationale": "Phospholipid-encapsulated oral glutathione designed to improve intact systemic delivery compared with unformulated GSH. In a 1-month NIH-supported pilot clinical study in healthy adults (n=12"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "Water-soluble enzymatically glycosylated quercetin derivative with reported 17-fold higher bioavailability than quercetin aglycone. In a randomized controlled crossover trial in 25 adults with CVD risk factors, acute EMIQ (2 mg aglycone"
    },
    {
      "name": "Micronized 2S-Hesperidin",
      "pmid": "35745211",
      "rationale": "Particle-size-reduced citrus flavanone enriched in the 2S-diastereoisomer (distinct from eriocitrin). In a double-blind crossover human PK trial (n=15, 500 mg doses), relative urinary hesperidin excretion reached 70±14% for micronized"
    },
    {
      "name": "Dihydrocapsiate",
      "pmid": "20826626",
      "rationale": "Non-pungent dihydro capsinoid analog found in chili peppers, studied for metabolic thermogenesis. In a 28-day double-blind parallel-arm RCT (n=78; 3 or 9 mg/day), pooled dihydrocapsiate arms produced a modest ~53±9 kcal/day increase in"
    },
    {
      "name": "S-Equol",
      "pmid": "21992596",
      "rationale": "Natural S-(-)-equol, the reduced gut-derived metabolite of daidzein lacking in equol non-producers. In a 12-week multicenter double-blind placebo-controlled RCT (160 randomized, 126 completers), 10 mg/day cut daily hot flush frequency by"
    },
    {
      "name": "Pantethine",
      "pmid": "24600231",
      "rationale": "Active vitamin B5 derivative and stable coenzyme A precursor tested for dyslipidemia support. In a 16-week multicenter randomized triple-blind placebo- and diet-controlled trial (n=32"
    },
    {
      "name": "Ferrous Bisglycinate Chelate",
      "pmid": "36728680",
      "rationale": "Amino acid-chelated oral iron form designed to increase bioavailability and minimize gastrointestinal irritation relative to conventional iron salts. In a 2023 systematic review and meta-analysis of 17 RCTs, 4-20 weeks of supplementation"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid",
      "pmid": "18547426",
      "rationale": "Bioavailable monomeric orthosilicic acid stabilized with choline (ch-OSA) to prevent polymerization. In a 12-month double-blind placebo-controlled RCT in osteopenic women (184 randomized, 136 completers) taking calcium/vitamin D3, 6 and 12"
    }
  ]
}
```