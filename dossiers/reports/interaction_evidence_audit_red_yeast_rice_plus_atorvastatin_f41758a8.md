<!-- task_key=interaction_evidence_audit:red_yeast_rice_plus_atorvastatin | type=interaction_evidence_audit | verdict=CONTRAINDICATION | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**CONTRAINDICATION — Severity 4/4 (Major).** Combining over-the-counter red yeast rice (*Monascus purpureus*) with prescription **atorvastatin** constitutes **therapeutic duplication of statins**. Because **monacolin K** (lactone form) is chemically identical to **lovastatin** (PMID 32626016), co-administration exposes patients to two HMG-CoA reductase inhibitors without standardized dosing, trial validation, or proven added cardiovascular benefit.

### Pharmacodynamic & Pharmacokinetic Mechanisms
- **Additive HMG-CoA reductase inhibition (PD):** Monacolin K (lovastatin) and atorvastatin share the same target. Cumulative exposure increases dose-dependent statin-associated muscle symptoms (~10–15% observationally; PMID 21342078), myopathy, **rhabdomyolysis**, secondary acute kidney injury (AKI), and hepatotoxicity.
- **Shared metabolism & transport (PK):** Both are lipophilic statins metabolized by **CYP3A4** and transported via **OATP1B1** and **P-gp** (PMID 17178259; PMID 33459228). Co-administration creates competitive clearance pathways that can raise systemic exposure and peripheral muscle toxicity.
- **Formulation hazards & citrinin:** In 37 EU-marketed supplements screened (PMID 34950692), **citrinin** (a nephrotoxic mycotoxin) was present in **37/37 products** (100–25,100 μg/kg; 4 labeled "citrinin free"; only 1 met the EU 100 μg/kg limit). **Monacolin K** varied from **-83%** (9 products: -30% to -83%) to **+266%** (24 products: +10% to +266%) vs label (**0/37** met GMP 95–105%), and trace simvastatin (0.1–7.5 μg/day) appeared in 30/37 samples.

### Clinical & Pharmacovigilance Evidence Synthesis
- **Direct pair trials:** No randomized controlled trial evaluates red yeast rice added to atorvastatin for efficacy or safety.
- **EFSA safety opinions (2018 & 2025):** Both the ANS Panel (PMID 32626016) and NDA Panel (PMID 40027377) concluded that exposure to monacolin K from red yeast rice could cause severe musculoskeletal adverse effects (including rhabdomyolysis) and hepatic effects reported at intakes **as low as 3 mg/day**, and could not identify a safe daily intake for the general population or vulnerable subgroups.
- **Severe case evidence:** A 76-year-old man developed **rhabdomyolysis-induced AKI requiring hemodialysis and hemoperfusion** three months after adding red yeast rice to abiraterone (PMID 37637685), resolving after discontinuation and 23 days of treatment.
- **Balanced pharmacovigilance context:** A 2024 review (PMID 38337728) reported low relative shares in FAERS (0.008% of 363,879 musculoskeletal reports; 0.01% of 27,032 hepatobiliary reports) and CAERS (34 suspect muscle, 10 suspect liver events), alongside neutral safety in monotherapy RCT meta-analyses. However, under-reporting, misattribution, and lack of dual-statin trials mean these figures cannot justify co-use with atorvastatin. *(Note: unlike PMID 38337728's phrasing of an EU "approval" <3 mg/day, Regulation (EU) 2022/860 placed <3 mg/day under Union scrutiny, and EFSA 2025 reaffirmed unresolved safety concerns.)*

### Regulatory Landscape (2026)
- **European Union:** Following Regulation (EU) 2022/860 and EFSA's 2025 opinion (PMID 40027377), **Commission Regulation (EU) 2026/2677** (adopted Dec 8, 2026; published Dec 9, 2026; in force Dec 29, 2026) places monacolins from red yeast rice in **Annex III Part A (prohibited)** of Regulation (EC) No 1925/2006, with a sell-off period until Dec 29, 2027.
- **United States:** The NIH/NCCIH and FDA emphasize that monacolin K equals lovastatin, classify enhanced RYR products as unapproved drugs, and warn about unpredictable potency and citrinin contamination.

### Clinical Guidance (Physician / Pharmacist Discussion Only)
Patients taking atorvastatin should **avoid red yeast rice** and discuss all supplements or unmet lipid goals exclusively with their prescribing **physician or pharmacist**—never starting, stopping, or modifying prescribed atorvastatin independently. Urgent clinical evaluation is warranted for unexplained muscle pain, weakness, dark urine, severe nausea, or jaundice after accidental co-use.

```json
{
  "id": "red_yeast_rice_plus_atorvastatin",
  "pair_a": "Red Yeast Rice",
  "pair_b": "Atorvastatin",
  "interaction_type": "CONTRAINDICATION",
  "severity": 4,
  "name_fr": "Levure de riz rouge + Atorvastatine",
  "name_en": "Red Yeast Rice + Atorvastatin",
  "subtitle_fr": "Duplication thérapeutique statine (monacoline K = lovastatine) — risque majeur de myopathie, rhabdomyolyse et hépatotoxicité.",
  "subtitle_en": "Therapeutic statin duplication (monacolin K = lovastatin) — major risk of myopathy, rhabdomyolysis, and hepatotoxicity.",
  "verdict_fr": "Contre-indiqué (risque majeur, sévérité 4/4). La levure de riz rouge contient de la monacoline K, chimiquement identique à la lovastatine. L'associer à l'atorvastatine constitue une duplication thérapeutique de statines sans bénéfice clinique prouvé, tout en majorant fortement le risque de myopathie, de rhabdomyolyse, d'insuffisance rénale aiguë et d'atteinte hépatique, aggravé par le manque de standardisation et la contamination fréquente en citrinine.",
  "verdict_en": "Contraindicated (major risk, severity 4/4). Red yeast rice contains monacolin K, chemically identical to lovastatin. Combining it with atorvastatin creates duplicate statin therapy with no proven incremental clinical benefit, while substantially raising the risk of myopathy, rhabdomyolysis, acute kidney injury, and liver injury—compounded by unstandardized potency and frequent citrinin mycotoxin contamination.",
  "mechanism_fr": "Sur le plan pharmacodynamique, la monacoline K (lovastatine) et l'atorvastatine inhibent toutes deux la HMG-CoA réductase, produisant une exposition cumulative aux statines et une toxicité musculaire et hépatique additive. Sur le plan pharmacocinétique, ces deux statines lipophiles sont des substrats partagés du CYP3A4 et de transporteurs hépatiques/d'efflux (OATP1B1, P-gp), créant un risque de compétition métabolique et d'élévation de l'exposition plasmatique. De plus, la citrinine — mycotoxine néphrotoxique fréquemment retrouvée dans les compléments de levure de riz rouge — peut aggraver la vulnérabilité rénale en cas de rhabdomyolyse.",
  "mechanism_en": "Pharmacodynamically, monacolin K (lovastatin) and atorvastatin both inhibit HMG-CoA reductase, yielding cumulative statin exposure and additive skeletal muscle and hepatic toxicity. Pharmacokinetically, both are lipophilic statins and shared substrates of CYP3A4 and hepatic/efflux transporters (OATP1B1, P-gp), creating competitive clearance pathways that can elevate systemic exposure. In addition, citrinin—a nephrotoxic mycotoxin frequently detected in commercial red yeast rice supplements—can compound renal injury risk if rhabdomyolysis develops.",
  "clinical_evidence_fr": "Aucun essai randomisé ne valide l'ajout de levure de riz rouge à l'atorvastatine. L'EFSA (2018, PMID 32626016 ; 2025, PMID 40027377) confirme que la monacoline K équivaut à la lovastatine, sans dose sûre identifiable, avec des atteintes musculaires graves (rhabdomyolyse) et hépatiques signalées dès 3 mg/jour. L'analyse de 37 compléments européens (PMID 34950692) a détecté de la citrinine dans 100 % des produits (100–25 100 μg/kg) et des écarts de monacoline K de -83 % à +266 %. Un cas de rhabdomyolyse avec insuffisance rénale aiguë dialysée est décrit en co-administration médicamenteuse (PMID 37637685). Malgré de faibles taux spontanés en monothérapie (FAERS 0,008 % musculosquelettique ; 0,01 % hépatobiliaire, PMID 38337728), la sous-déclaration et l'absence d'essais combinés imposent la contre-indication.",
  "clinical_evidence_en": "No randomized controlled trial supports adding red yeast rice to atorvastatin. EFSA scientific opinions (2018, PMID 32626016; 2025, PMID 40027377) establish that monacolin K equals lovastatin, cannot identify a safe daily intake, and note severe musculoskeletal (including rhabdomyolysis) and hepatic events reported from 3 mg/day. An audit of 37 EU supplements (PMID 34950692) found citrinin in all 37 products (100–25,100 μg/kg; 4 labeled 'citrinin free') and monacolin K varying from -83% to +266% vs label (0/37 GMP-compliant). Case evidence illustrates rhabdomyolysis-induced acute kidney injury requiring dialysis when RYR is added to an interacting drug (PMID 37637685). While spontaneous reporting for RYR alone appears low (FAERS 0.008% musculoskeletal; 0.01% hepatobiliary, PMID 38337728), under-reporting and lack of dual-statin trial safety data do not offset duplicate-therapy risk.",
  "guidance_fr": "Ne pas associer de levure de riz rouge à l'atorvastatine sans avis médical explicite — la recommandation standard est d'éviter cette duplication. Discutez impérativement de tout complément alimentaire ou d'un objectif lipidique non atteint avec votre médecin prescripteur ou votre pharmacien ; ne modifiez ni n'interrompez jamais votre atorvastatine de votre propre initiative. Consultez en urgence en cas de douleurs musculaires inexpliquées, faiblesse, urines foncées, nausées marquées ou ictère. Au niveau réglementaire, l'UE a restreint puis interdit les monacolines de levure de riz rouge dans les compléments (Règlement UE 2026/2677).",
  "guidance_en": "Do not combine red yeast rice with atorvastatin without explicit physician guidance—standard clinical advice is to avoid this duplication. Discuss any supplement use or unmet cholesterol targets solely with your prescribing physician or pharmacist; never start, stop, or adjust prescribed atorvastatin on your own. Seek urgent medical care if unexplained muscle pain, weakness, dark urine, severe nausea, or jaundice occurs. Regulatorily, the EU moved from strict limits to prohibiting monacolins from red yeast rice in food supplements (Commission Regulation (EU) 2026/2677).",
  "pmids": [
    "40027377",
    "32626016",
    "34950692",
    "38337728",
    "33459228",
    "17178259",
    "37637685",
    "21342078"
  ],
  "refs": [
    {
      "label": "EFSA NDA Panel (2025) - Safety of Monacolins from Red Yeast Rice (PMID 40027377)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40027377/"
    },
    {
      "label": "EFSA ANS Panel (2018) - Monacolins in Red Yeast Rice (PMID 32626016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32626016/"
    },
    {
      "label": "Front Nutr (2021) - RYR Supplement Citrinin & Monacolin Audit (PMID 34950692)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34950692/"
    },
    {
      "label": "Nutrients (2024) - RYR Adverse Event Reporting Systems Review (PMID 38337728)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38337728/"
    },
    {
      "label": "Clin Pharmacol Ther (2006) - Statin Drug Interactions & CYP3A4 (PMID 17178259)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17178259/"
    },
    {
      "label": "NCCIH / NIH - Red Yeast Rice Safety & Statin Equivalence",
      "url": "https://www.nccih.nih.gov/health/red-yeast-rice"
    }
  ]
}
```