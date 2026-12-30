<!-- task_key=supplement_evidence_audit:fucoxanthin | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit: Fucoxanthin (TIER_3)

## Executive Assessment
Fucoxanthin is an allenic marine xanthophyll carotenoid found in edible brown seaweeds (*Undaria pinnatifida*, *Saccharina japonica*, *Sargassum*) and *Phaeodactylum tricornutum*. Despite strong rodent mechanistic data (UCP1, Nrf2/HO-1, NF-κB), **human evidence remains preliminary, small-scale, confounded by co-ingredients, and null on recent primary endpoints**. With very low oral bioavailability and an unfavorable 2023 EFSA Novel Food opinion on a concentrated extract, fucoxanthin warrants **TIER_3**.

## Human Clinical Evidence (RCTs & Meta-Analyses)
- **MetS (PMID 37405785, López-Ramos 2023, *J Med Food*, NCT03613740):** Double-blind RCT, n=28 (12 mg/d FX vs placebo, 12 wk). Post-treatment reductions: weight (80.6→79.16 kg), BMI (31.1→30.3 kg/m²), WC (101.2→98.9 cm), SBP (126.1→120.8 mmHg), DBP (81.5→78.6 mmHg), TG (2.2→2.1 mmol/L), plus higher Stumvoll and total insulin secretion. Limited by small n and pre-vs-post arm reporting.
- **Xanthigen (PMID 19840063, Abidov 2010, *Diabetes Obes Metab*):** 16-wk RCT, n=151 obese premenopausal women (113 NAFLD, 38 NLF). Xanthigen (300 mg pomegranate seed oil + 300 mg seaweed extract = 2.4 mg/d FX) cut weight (−5.5 kg NAFLD, −4.9 kg NLF), liver fat, liver enzymes, TG, and CRP, and raised REE. Co-formulation prevents isolating FX.
- **Glycemic/UCP1 (PMID 28620480, Mikami 2017, *J Nutr Sci*):** Single-blind RCT, n=60 Japanese adults (0/1/2 mg/d FX in akamoku oil, 8 wk). Visceral fat and REE were **unchanged**; HbA1c fell at 2 mg/d vs 0 mg/d (p<0.05), linked to FXOH and UCP1 −3826 G/G genotype.
- **Null Weight-Loss RCT (PMID 38613023, Dickerson 2024, *Nutrients*, NCT04761406):** 12-wk RCT, n=37 overweight women (diet/exercise + *P. tricornutum*, 4.4 mg/d FX). **No extra weight or fat loss** vs placebo; exploratory secondary shifts noted for bone density, resting HR, steps, and lipids.
- **Cognition & hs-CRP (PMID 39275314, Yoo 2024; PMID 40370669, Goodbody 2025, *Front Aging*, NCT04832412):** Yoo 2024 (n=43, 8.8 mg/d FX, 12 wk) showed mainly within-group changes. Goodbody 2025 (n=66 AAMI older adults, 4.4 mg/d FX + PUFAs, 24 wk) had **no between-group difference on primary Corsi Block Span**, but **hs-CRP fell vs placebo (3.9→2.1 mg/L, p=0.002, d=0.8)**.
- **Meta-Analyses (PMID 38749056, Łagowska 2025, *Nutr Rev*; PMID 39327454, Shokri-Mashhadi 2025, *Eur J Clin Nutr*):** No meta-analysis isolates purified FX. Łagowska 2025 pooled 11 seaweed RCTs (BMI SMD −0.40, % fat mass −1.48, TC −7.72, LDL-C −7.33 mg/dL; no glycemic effect). Shokri-Mashhadi 2025 pooled astaxanthin + FX in T2D (FBG −4.36 mg/dL, n=10); certainty rated **very low**.

## Pharmacokinetics & First-Pass Metabolism
Intestinal enzymes deacetylate FX into **fucoxanthinol (FXOH)** during absorption (Caco-2, PMID 11983819); intact FX rarely appears after single doses. After 31 mg kombu FX in 18 volunteers (PMID 21920061, Hashimoto 2012), plasma FXOH reached Cmax **44.2 nmol/L** (Tmax 4 h, t1/2 7.0 h, AUC∞ 663.7 nmol/L·h); **amarouciaxanthin A (AxA)** was undetectable. Yet 2-wk repeated intake of 5.3 g/d whole *P. tricornutum* (n=22, PMID 34940699, Stiefvatter 2021) yielded detectable plasma FXOH **and** AxA, showing matrix/dosing dependence.

## Safety, EFSA Opinion, LiverTox & Interactions
- **Upper Limits:** No EFSA or NIH ODS UL exists for isolated FX.
- **EFSA 2023 (PMID 37448447):** For an ethanolic *P. tricornutum* extract in MCT oil (437 mg/d proposed), EFSA ruled **safety is not established**: non-QPS source, incomplete composition/process, 90-day rodent adverse effects at the lowest dose (**LOAEL 750 mg/kg bw/d**, no NOAEL), and unaddressed phototoxicity/low MoE of **pheophorbide A and pyropheophorbide A**.
- **LiverTox & Rodent Tox:** No dedicated LiverTox DILI monograph exists; short human RCTs (≤24 wk) reported normal panels. In mice (PMID 19797858, Beppu 2009), 30-day dosing (500–1,000 mg/kg) showed no histopathology but raised **plasma total cholesterol** and caused **artifactual bilirubin elevation** (FXOH assay interference).
- **Interactions:** Crude seaweeds may deliver excess **iodine** (thyroid drugs/dysfunction) and arsenic. Theoretical additive effects with antidiabetics and anticoagulants (co-extracted fucoidans) apply; no human CYP450/DDI trials exist.

## Verdict
Inconsistent isolated human efficacy, nanomolar oral exposure, absent long-term safety data, and the 2023 EFSA negative opinion place fucoxanthin at **TIER_3**.

```json
{
  "id": "fucoxanthin",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Fucoxanthine",
  "name_en": "Fucoxanthin",
  "subtitle_fr": "Caroténoïde marin (algues brunes, microalgue Phaeodactylum) — preuves métaboliques préliminaires, faible biodisponibilité et sécurité EFSA non établie pour l'extrait concentré.",
  "subtitle_en": "Marine carotenoid (brown seaweeds, Phaeodactylum microalga) — preliminary metabolic signals, low bioavailability, and unestablished EFSA safety for concentrated extracts.",
  "verdict_fr": "Niveau 3 (preuves préliminaires et hétérogènes). De petits essais suggèrent des signaux cardiométaboliques ou anti-inflammatoires modestes (triglycérides, pression artérielle, HbA1c, hs-CRP), mais plusieurs critères primaires récents sont négatifs, les méta-analyses confondent algues entières ou caroténoïdes, et l'EFSA (2023) n'a pas établi la sécurité d'un extrait de Phaeodactylum tricornutum.",
  "verdict_en": "Tier 3 (preliminary, heterogeneous evidence). Small RCTs suggest modest cardiometabolic or inflammatory shifts (triglycerides, blood pressure, HbA1c, hs-CRP), yet recent primary endpoints were null, pooled meta-analyses conflate whole seaweeds or mixed carotenoids, and EFSA (2023) concluded the safety of a concentrated Phaeodactylum tricornutum extract was not established.",
  "profile_fr": "Xanthophylle allénique marine (C42H58O6) représentant environ 10 % des caroténoïdes naturels, présente dans les algues brunes comestibles (Undaria pinnatifida/wakame, Saccharina japonica/kombu, Sargassum) et la diatomée Phaeodactylum tricornutum. En préclinique, ses métabolites modulent l'expression d'UCP1 dans le tissu adipeux blanc, Nrf2/HO-1, NF-κB et la voie PPARα/AMPK, d'où son intérêt dans le syndrome métabolique, la stéatose hépatique, l'inflammation chronique de bas grade et le vieillissement cognitif. Aucune donnée humaine sur des critères durs de longévité, mortalité ou événements cardiovasculaires n'est disponible.",
  "profile_en": "Marine allenic xanthophyll (C42H58O6) comprising ~10% of natural carotenoids, occurring in edible brown seaweeds (Undaria pinnatifida/wakame, Saccharina japonica/kombu, Sargassum) and the diatom Phaeodactylum tricornutum. Preclinically, its metabolites modulate UCP1 in white adipose tissue, Nrf2/HO-1, NF-κB, and lipid/glucose pathways, driving interest for metabolic syndrome, steatosis, low-grade inflammation, and cognitive aging. No human trials evaluate hard aging, mortality, or cardiovascular endpoints.",
  "dose_form_fr": "Aucune dose clinique consensuelle ni valeur nutritionnelle de référence. Les essais humains ont utilisé 1 à 12 mg/j de fucoxanthine (huiles d'akamoku ou extraits lipidiques de P. tricornutum standardisés, ou 2,4 mg/j co-formulés avec huile de pépins de grenade dans Xanthigen). Caroténoïde lipophile instable à la chaleur, à la lumière et à l'oxygène : privilégier la prise au cours d'un repas lipidique et exiger une standardisation claire avec contrôle d'iode, de métaux lourds (arsenic inorganique) et de phéophorbides.",
  "dose_form_en": "No consensus clinical dose or dietary reference value exists. Human trials tested 1 to 12 mg/day fucoxanthin (akamoku oil, standardized P. tricornutum extracts, or 2.4 mg/day combined with pomegranate seed oil in Xanthigen). Because this lipophilic carotenoid degrades with heat, light, and oxygen, it requires lipid co-ingestion and strict quality control specifying standardized fucoxanthin content plus testing for residual iodine, inorganic arsenic/heavy metals, and chlorophyll-derived pheophorbides.",
  "safety_fr": "Aucune limite supérieure (UL) établie par l'EFSA ni le NIH ODS. Point réglementaire majeur : l'EFSA (2023, PMID 37448447) n'a pas établi la sécurité d'un extrait éthanolique de P. tricornutum (437 mg/j visés) — absence de statut QPS, composition incomplète, effets indésirables dès la plus faible dose testée chez le rongeur (LOAEL 750 mg/kg/j sur 90 jours, sans NOAEL) et phototoxicité non résolue des phéophorbide A et pyropheophorbide A. Aucune monographie LiverTox dédiée ; essais humains courts (<=24 sem.) bien tolérés biologiquement, mais hypercholestérolémie et interférence de dosage de bilirubine observées chez la souris. Interactions potentielles : iode résiduel (lévothyroxine, antithyroïdiens), antidiabétiques et anticoagulants si co-extrait avec des fucoïdanes.",
  "safety_en": "No Tolerable Upper Intake Level (UL) is established by EFSA or NIH ODS. Crucially, EFSA (2023, PMID 37448447) concluded safety was NOT established for an ethanolic P. tricornutum extract (437 mg/day proposed): no QPS status, incomplete composition, adverse effects at the lowest 90-day rodent dose (LOAEL 750 mg/kg bw/day, no NOAEL), and unaddressed phototoxicity of pheophorbide A and pyropheophorbide A. No dedicated LiverTox DILI monograph exists; short human RCTs (<=24 wk) reported normal clinical panels, whereas mouse studies noted hypercholesterolemia and artifactual bilirubin elevation (FXOH assay interference). Potential interactions involve residual iodine (thyroid drugs), antidiabetics, and anticoagulants if fucoidans coexist.",
  "human_evidence_fr": "Preuves limitées et mitigées. López-Ramos 2023 (n=28, syndrome métabolique, 12 mg/j, 12 sem.) rapporte des baisses intra-bras de poids (-1,4 kg), IMC, tour de taille, PA, triglycérides et une hausse de la sécrétion d'insuline (Stumvoll). Abidov 2010 (n=151, 16 sem., Xanthigen 2,4 mg + huile de grenade) décrit -4,9 à -5,5 kg et moins de graisse hépatique, mais l'effet est confondu par la co-formulation. Mikami 2017 (n=60, 8 sem., 1–2 mg/j) n'observe aucun changement de graisse viscérale mais une baisse d'HbA1c à 2 mg/j (liée à UCP1 G/G). Deux RCT récents sont négatifs sur leur critère primaire : Dickerson 2024 (n=37, 4,4 mg/j, pas de perte de poids additionnelle) et Goodbody 2025 (n=66, 24 sem., Corsi Block Span nul, mais baisse de hs-CRP 3,9 -> 2,1 mg/L, p=0,002). La méta-analyse Nutr Rev 2025 agrège 11 RCT d'algues entières/extraits variés.",
  "human_evidence_en": "Limited and mixed evidence. López-Ramos 2023 (n=28, MetS, 12 mg/d, 12 wk) reported post-treatment reductions in weight (80.6 to 79.2 kg), BMI, waist circumference, BP, and triglycerides plus higher first-phase/total insulin secretion. Abidov 2010 (n=151, 16 wk, Xanthigen 2.4 mg FX + pomegranate seed oil) showed -4.9 to -5.5 kg weight loss and lower liver fat, but co-formulation prevents isolation of FX. Mikami 2017 (n=60, 8 wk, 1–2 mg/d) saw no visceral fat change, only lower HbA1c at 2 mg/d (notably UCP1 G/G carriers). Two recent independent RCTs missed primary endpoints: Dickerson 2024 (n=37, 4.4 mg/d, no extra weight/fat loss) and Goodbody 2025 (n=66, 24 wk, null Corsi Block Span, though hs-CRP fell 3.9 to 2.1 mg/L vs placebo, p=0.002). The 2025 Nutr Rev meta-analysis pools 11 mixed seaweed RCTs, not isolated FX.",
  "pk_liver_fr": "Biodisponibilité orale très faible et forte dépendance matricielle. Après ingestion, la fucoxanthine est rapidement désacétylée au niveau intestinal (lipases, modèle Caco-2) en fucoxanthinol (FXOH), la forme circulante principale ; la molécule mère est rarement détectée. Chez 18 volontaires après une dose unique de 31 mg (kombu, Hashimoto 2012), le FXOH atteint un Cmax de seulement 44,2 nmol/L (Tmax 4 h, t1/2 7,0 h, AUC∞ 663,7 nmol/L·h) et l'amarouciaxanthine A (AxA) reste indétectable. Toutefois, une prise répétée de 5,3 g/j de biomasse de P. tricornutum pendant 2 semaines (n=22, Stiefvatter 2021) permet de détecter FXOH et AxA dans le plasma humain. Aucune étude formelle de métabolisme CYP450 ou d'interaction médicamenteuse hépatique n'est publiée ; le profil hépatique humain à court terme (<=24 sem.) est rassurant mais insuffisant au long cours.",
  "pk_liver_en": "Oral bioavailability is very low and strongly matrix-dependent. During intestinal absorption, dietary fucoxanthin undergoes rapid enzymatic deacetylation (demonstrated in Caco-2 cells) to fucoxanthinol (FXOH), the predominant circulating metabolite; intact fucoxanthin rarely reaches plasma after single doses. In 18 volunteers given 31 mg FX from kombu extract (Hashimoto 2012), FXOH achieved a Cmax of just 44.2 nmol/L (Tmax 4 h, t1/2 7.0 h, AUCinf 663.7 nmol/L·h), with amarouciaxanthin A (AxA) undetectable. However, 2-week repeated dosing with 5.3 g/day whole P. tricornutum biomass (n=22, Stiefvatter 2021) yielded detectable plasma FXOH and AxA in humans. No formal human CYP450 or hepatic DDI studies exist; short-term liver panels (<=24 wk) appear stable, but long-term human hepatic safety remains unverified.",
  "pmids": [
    "37405785",
    "19840063",
    "28620480",
    "38613023",
    "40370669",
    "38749056",
    "21920061",
    "37448447"
  ],
  "refs": [
    {
      "label": "López-Ramos et al. (2023) J Med Food — MetS RCT (n=28)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37405785/"
    },
    {
      "label": "Dickerson et al. (2024) Nutrients — Weight Management RCT (n=37)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38613023/"
    },
    {
      "label": "Goodbody et al. (2025) Front Aging — 24-wk AAMI & hs-CRP RCT (n=66)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40370669/"
    },
    {
      "label": "Łagowska et al. (2025) Nutr Rev — Seaweed RCT Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38749056/"
    },
    {
      "label": "Hashimoto et al. (2012) Br J Nutr — Human FXOH PK (n=18)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21920061/"
    },
    {
      "label": "EFSA NDA Panel (2023) EFSA J — P. tricornutum Safety Opinion",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37448447/"
    }
  ]
}
```