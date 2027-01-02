<!-- task_key=supplement_evidence_audit:se_methyl_l_selenocysteine_semsc | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Se-Methyl-L-Selenocysteine (SeMSC)

**Verdict: TIER_3 (Early human PK/speciation evidence; no Phase II/III clinical-outcome RCTs)**

### 1. Identity & Mechanistic Rationale
Se-methyl-L-selenocysteine (SeMSC, also MSC or MeSeCys) is a naturally occurring methylated seleno-amino acid concentrated (largely as free SeMSC and γ-glutamyl-SeMSC) in selenium-accumulating *Allium* (garlic, onion) and *Brassica* plants (PMID 18346307). Unlike L-selenomethionine (SeMet), which substitutes nonspecifically for methionine in albumin and tissue proteins, SeMSC avoids bulk protein incorporation and undergoes pyridoxal 5'-phosphate (PLP)-dependent β-elimination to methylselenol, preferentially feeding the regulated selenoprotein pool (SELENOP, GPx) and urinary excretion (PMID 12204580, 38286852).

### 2. Human Clinical Trial Evidence
Zero Phase II or III RCTs evaluate purified SeMSC for aging, longevity, cardiovascular, cognitive, or cancer-prevention outcomes. Existing human evidence consists of small Phase I/Ib PK, PD, and safety studies plus one food-matrix RCT:

- **Healthy men, single-dose PK (NCT00489372; PMID 21846796):** Single oral SeMSC doses (400, 800, 1,200 µg Se) elevated plasma Se over 48 h, with minimal incremental difference between 400 and 800 µg (per PMID 28412747).
- **Healthy Se-replete men, 12-week RCT (NCT01497431; PMID 28412747):** Double-blind trial (n=29, 84 days) comparing SeMSC, SeMet, and placebo. No SeMSC toxicity occurred; SeMet raised blood Se substantially more than SeMSC, yet neither form produced more than minimal changes in SELENOP or GPx in Se-replete adults.
- **Cancer patients, Phase I RCT (ACTRN12613000118707; PMID 30187284, 31838377):** Double-blind trial (n=24; 12 CLL, 12 solid malignancies) testing 400 µg elemental Se/day for 8 weeks (SeMSC vs SeMet vs sodium selenite). All forms were well tolerated with negligible genotoxicity; SeMet yielded markedly higher total plasma Se AUC. No sustained changes occurred in VEGF-α, ER-stress/UPR proteins, or PBMC glutathione, as plasma Se stayed below the preclinical ~5 µM threshold.
- **Plasma speciation (PMID 38286852):** At 400 µg/day × 28 days in cancer patients, SeMSC and selenite mainly entered the regulated SELENOP pool and raised selenosugar-1; ~45% of SeMet's apparent SELENOP increase reflected nonspecific incorporation alongside selenoalbumin.
- **High-dose Phase Ib RCT (PMID 42589275):** Metastatic cancer patients (n=9) took 1,600 µg/day × 4 weeks then 6,400 µg/day × 4 weeks (SeMSC, SeMet, or selenite). No dose-limiting toxicities occurred; all adverse events were grade 1-2 (mainly GI). Week-8 mean total plasma Se reached 27.2 µM (SeMet) vs 4.14 µM (SeMSC) vs 3.90 µM (selenite), without significant DNA damage or PBMC glutathione shifts.
- **Food-matrix RCT in low-Se adults (NCT00279812; PMID 20181815):** In 119 UK adults (50-64 y; baseline plasma Se 95.7 ng/mL), Se-enriched onions (~66% γ-glutamyl-SeMSC, 50 µg Se/day × 12 weeks) raised plasma SELENOP (4.99 to 5.72 µg/mL), slightly below Se-yeast 50 µg/day (6.17 µg/mL), without changing platelet GPx.

Two completed trials (NCT04952129 OSCAR colorectal adenoma, n=56; NCT01611038 shift-worker circadian rhythm, n=100) have no published PMIDs retrieved.

### 3. Oral Bioavailability & First-Pass Metabolism
In Caco-2 and oocyte models, SeMSC is absorbed predominantly via neutral amino acid transporter system B(0) with higher affinity than cysteine (PMID 18845132); apical-to-basolateral flux matches SeMet (~3× selenite) with lower enterocyte retention (PMID 21181292). Human hepatic cytosol catalyzes PLP-dependent β-elimination via kynureninase to methylselenol, pyruvate, and ammonia (PMID 12204580). In volunteers, SeMSC rapidly yields selenosugar-1 (~80% of identified urinary species within 24 h; PMID 25063689).

### 4. Upper Limits, Safety & Interactions
EFSA (2023; PMID 36698500) set an adult tolerable upper intake level (UL) of **255 µg/day** total elemental Se (including pregnancy/lactation), derived from a SELECT alopecia LOAEL of 330 µg/day (UF 1.3); the U.S. IOM/NIH UL remains 400 µg/day. Cohort meta-analysis links +1 SD Se status to lower all-cause mortality (RR 0.87; PMID 40690813), yet trials reveal a U-shaped curve where excess Se in replete adults raises alopecia, selenosis, and type 2 diabetes risk (PMID 22381456, 43141682). No dedicated LiverTox monograph exists for SeMSC (NCBI Bookshelf search); hepatic concerns reflect chronic selenosis or MASLD insulin-resistance risk at supranutritional intakes (PMID 40806069). Avoid unmonitored stacking with multivitamins or Brazil nuts, oncology regimens outside supervised trials, and note in vitro TPMT methylation of Sec to SeMSC (PMID 30308221).

```json
{
  "id": "se_methyl_l_selenocysteine_semsc",
  "tier": 3,
  "category": "cells",
  "name_fr": "Se-méthyl-L-sélénocystéine (SeMSC)",
  "name_en": "Se-Methyl-L-Selenocysteine (SeMSC)",
  "subtitle_fr": "Acide séléno-aminé méthylé à spéciation régulée, sans essai clinique de phase II/III sur le vieillissement.",
  "subtitle_en": "Methylated seleno-amino acid with regulated selenium speciation, lacking Phase II/III aging outcome RCTs.",
  "verdict_fr": "Palier 3 — Preuve clinique précoce uniquement. Des essais randomisés de phase I/Ib (n=9 à 29) confirment une bonne tolérance à court terme et une accumulation plasmatique nettement plus faible que la L-sélénométhionine, car la SeMSC alimente surtout le pool régulé de sélénoprotéines (SELENOP) et l'excrétion en sélénosucre-1. Aucun essai de phase II/III ne démontre toutefois de bénéfice sur la longévité, la cognition, la santé cardiovasculaire ou la prévention du cancer. Un intérêt nutritionnel reste plausible uniquement en cas de statut en sélénium insuffisant, sans dépasser la limite supérieure de sécurité totale en sélénium.",
  "verdict_en": "Tier 3 — Early human evidence only. Small randomized Phase I/Ib trials (n=9-29) confirm short-term tolerability and markedly lower plasma selenium accumulation than L-selenomethionine, because SeMSC primarily feeds the regulated selenoprotein pool (SELENOP) and selenosugar-1 excretion. However, zero Phase II/III RCTs demonstrate benefits on longevity, cognition, cardiovascular outcomes, or cancer prevention. Practical nutritional value remains plausible only when baseline selenium status is inadequate, while staying strictly below the total selenium tolerable upper intake level.",
  "profile_fr": "La Se-méthyl-L-sélénocystéine (SeMSC) est un dérivé organique naturel du sélénium présent (surtout sous forme γ-glutamylée) dans les plantes accumulatrices comme l'ail, l'oignon et le brocoli. Contrairement à la L-sélénométhionine, qui remplace de façon non spécifique la méthionine dans l'albumine et les protéines tissulaires, la SeMSC est orientée vers la bêta-élimination en méthylsélénol. Ce profil métabolique nourrit préférentiellement la synthèse régulée des sélénoprotéines (SELENOP, GPx) et limite l'accumulation tissulaire incontrôlée. Chez l'adulte déjà suffisant en sélénium, elle n'offre néanmoins aucun avantage clinique démontré en matière de vieillissement en bonne santé.",
  "profile_en": "Se-methyl-L-selenocysteine (SeMSC) is a naturally occurring organoselenium compound found (largely as its γ-glutamyl conjugate) in selenium-accumulating plants such as garlic, onions, and broccoli. Unlike L-selenomethionine, which nonspecifically substitutes for methionine in albumin and tissue proteins, SeMSC bypasses bulk protein incorporation and undergoes β-elimination to methylselenol. This metabolic routing favors regulated selenoprotein synthesis (SELENOP, GPx) while avoiding unchecked tissue bioaccumulation. In selenium-replete adults, however, no clinically proven healthy-aging advantage over baseline adequacy has been established.",
  "dose_form_fr": "Les compléments OTC fournissent typiquement du sélénium élémentaire issu de SeMSC ou d'extraits végétaux enrichis, mais son statut réglementaire varie selon les pays et la forme n'est pas standardisée comme la sélénométhionine. Les essais cliniques de phase I/Ib ont testé 400 µg/j (8 à 12 semaines) puis 1 600 à 6 400 µg/j en oncologie sous contrôle médical strict — des doses très supérieures aux seuils nutritionnels. Dans un essai alimentaire chez des adultes faiblement pourvus, l'équivalent de 50 µg/j (oignons enrichis en γ-glutamyl-SeMSC) a suffi à augmenter la SELENOP. Hors carence documentée, éviter tout cumul dépassant l'apport maximal tolérable en sélénium total (255 µg/j selon l'EFSA).",
  "dose_form_en": "OTC supplements typically label elemental selenium from purified SeMSC or selenium-enriched plant extracts, though regulatory status varies by jurisdiction and potency lacks the standardization of selenomethionine. Phase I/Ib trials tested 400 µg/day (8-12 weeks) and 1,600-6,400 µg/day under oncology supervision — pharmacologic doses far above nutritional limits. In a food-matrix RCT of low-selenium adults, 50 µg/day equivalent (γ-glutamyl-SeMSC-rich onions) significantly raised plasma SELENOP. Outside documented deficiency or supervised trials, avoid stacking sources beyond total selenium ULs (EFSA: 255 µg/day elemental Se).",
  "safety_fr": "En 2023, l'EFSA a abaissé la limite supérieure de sécurité (UL) du sélénium total à 255 µg/j chez l'adulte (y compris grossesse/allaitement), sur la base d'une LOAEL d'alopécie de 330 µg/j issue de l'essai SELECT (facteur 1,3), alors que l'UL américaine (IOM/NIH) reste à 400 µg/j. Bien que la SeMSC ait été bien tolérée jusqu'à 400 µg/j (et sans DLT à 1 600-6 400 µg/j, effets GI de grade 1-2), le sélénium suit une courbe en U : un excès chez les sujets suffisants expose à la sélénose, à l'alopécie et à un risque accru de diabète de type 2. Aucune monographie LiverTox dédiée à la SeMSC n'est recensée. Prudence en cas de multivitamines, noix du Brésil ou chimiothérapie hors essai.",
  "safety_en": "In 2023, EFSA lowered the adult tolerable upper intake level (UL) for total selenium to 255 µg/day (including pregnancy and lactation), based on a 330 µg/day alopecia LOAEL in SELECT (uncertainty factor 1.3), whereas the U.S. IOM/NIH UL remains 400 µg/day. Although purified SeMSC was well tolerated at 400 µg/day (and showed no DLTs up to 1,600-6,400 µg/day, mainly grade 1-2 GI events), selenium displays a U-shaped risk curve: excess intake in replete adults increases alopecia, selenosis, and type 2 diabetes risk. No dedicated LiverTox monograph exists for SeMSC. Avoid unmonitored stacking with multivitamins, Brazil nuts, or concurrent oncology regimens.",
  "human_evidence_fr": "Aucune étude randomisée de phase II ou III n'a évalué la SeMSC pure sur la mortalité, la longévité, le déclin cognitif ou la prévention du cancer. Les données humaines reposent sur des essais de phase I/Ib : dose unique (400-1 200 µg) chez l'homme sain ; essai randomisé de 12 semaines (n=29 hommes suffisants en Se) montrant peu d'effet sur la SELENOP et la GPx ; essais en oncologie à 400 µg/j (n=24, 8 semaines) sans toxicité ni génotoxicité mais sans variation pharmacodynamique (VEGF-α, glutathion), et à 1 600-6 400 µg/j (n=9) avec une sélénémie bien moindre qu'avec la SeMet (4,14 vs 27,2 µM). En matrice alimentaire (n=119 adultes UK peu pourvus), 50 µg/j d'oignons enrichis ont élevé la SELENOP (4,99 à 5,72 µg/mL).",
  "human_evidence_en": "Zero Phase II or III RCTs test purified SeMSC for mortality, longevity, cognitive decline, or cancer prevention. Human data come from Phase I/Ib trials: single-dose PK (400-1,200 µg) in healthy men; a 12-week double-blind RCT (n=29 Se-replete men) showing minimal SELENOP or GPx changes; oncology trials at 400 µg/day (n=24, 8 weeks) reporting good tolerability and negligible DNA damage without VEGF-α or glutathione shifts; and high-dose Phase Ib (n=9, 1,600-6,400 µg/day) yielding far lower plasma Se than SeMet (4.14 vs 27.2 µM). In low-Se UK adults (n=119, 12 weeks), γ-glutamyl-SeMSC-rich onions (50 µg Se/day) significantly raised plasma SELENOP (4.99 to 5.72 µg/mL).",
  "pk_liver_fr": "In vitro (modèle Caco-2 et ovocytes), la SeMSC est absorbée activement via le transporteur d'acides aminés neutres système B(0) avec une affinité supérieure à celle de la cystéine ; son transport transépithélial équivaut à la SeMet (~3× le sélénite) avec une rétention entérocytaire moindre. Le premier passage hépatique humain implique la bêta-élimination cytosolique par la kynuréninase (dépendante de la vitamine B6/PLP), libérant du méthylsélénol, du pyruvate et de l'ammoniac. Contrairement à la SeMet (dont ~45 % du signal SELENOP apparent reflète une incorporation non spécifique), la SeMSC rejoint le pool régulé et est majoritairement excrétée dans l'urine sous forme de sélénosucre-1 (~80 % des espèces identifiées sur 24 h).",
  "pk_liver_en": "In intestinal Caco-2 and oocyte models, SeMSC undergoes carrier-mediated uptake primarily via the neutral amino acid transporter system B(0) with higher affinity than cysteine; apical-to-basolateral flux matches SeMet (~3× selenite) with lower enterocyte retention. Human hepatic cytosol catalyzes PLP-dependent β-elimination via kynureninase to methylselenol, pyruvate, and ammonia. Unlike SeMet (~45% of apparent SELENOP elevation reflecting nonspecific incorporation), SeMSC channels into the regulated pool and clears rapidly into urine primarily as selenosugar-1 (~80% of identified excreted species within 24 hours), minimizing sustained systemic accumulation.",
  "pmids": [
    "28412747",
    "21846796",
    "30187284",
    "42589275",
    "38286852",
    "20181815",
    "25063689",
    "36698500"
  ],
  "refs": [
    {
      "label": "EFSA (2023) — Tolerable Upper Intake Level for Selenium (255 µg/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36698500/"
    },
    {
      "label": "Marshall et al. (2017) — Multiple-Dose PK RCT (SeMSC vs SeMet, n=29)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28412747/"
    },
    {
      "label": "Evans et al. (2019) — Phase I Safety & PK RCT (400 µg/day, n=24)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30187284/"
    },
    {
      "label": "Turnbull et al. (2026) — High-Dose Phase Ib RCT (1,600-6,400 µg/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42589275/"
    },
    {
      "label": "Hurst et al. (2010) — Se-Enriched Onions RCT (n=119, AJCN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20181815/"
    },
    {
      "label": "ClinicalTrials.gov — NCT01497431 (Phase I SeMSC vs SeMet)",
      "url": "https://clinicaltrials.gov/study/NCT01497431"
    }
  ]
}
```