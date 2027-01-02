<!-- task_key=supplement_evidence_audit:structured_phospholipid_dha_acedopc | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Executive Verdict: TIER_3 (Insufficient Human Clinical Evidence)

**Structured Phospholipid DHA (AceDoPC®; 1-acetyl,2-docosahexaenoyl-glycerophosphocholine)** is a synthetic glycerophospholipid engineered to stabilize DHA at *sn*-2 and mimic the endogenous brain carrier 2-DHA-LysoPC. Despite strong mechanistic plausibility and positive rodent models, human data consist of a **single pilot pharmacokinetic (PK) tracer study (*n* = 3 analyzed)** with zero clinical, cognitive, imaging, or longevity endpoints. Grade: **TIER_3** (preliminary candidate; insufficient evidence for aging supplementation).

## 1. Human Clinical Evidence Audit

Across PubMed and ClinicalTrials.gov, only **one human study** has tested AceDoPC®:

- **NCT02168738 / Hachem et al., *Nutrients* 2020 (PMID `31963708`)**: Double-blind randomized crossover (Hospices Civils de Lyon) comparing single fasting oral doses of **50 mg ¹³C-DHA** as ¹³C-AceDoPC® vs. ¹³C-DHA-triacylglycerol (TAG-DHA) on bread, with a **120-day washout**.
  - **Sample & Bias**: **3 healthy men (60–70 y, BMI 20–30 kg/m²)** analyzed; no women or clinical cohorts; unexplained discrepancy vs. **4 actual participants** on ClinicalTrials.gov. Funded by ANR ("Neuroprotect"), Nestlé supplied TAG-DHA, and Polaris funded the first author's PhD salary (no COI declared).
  - **Outcomes**: Plasma phospholipid ¹³C-DHA peaked at 24 h, higher with AceDoPC® (**5,386 vs. 3,247 pmol/mL**; ~1.66×, described as "2-fold" by authors), remaining significant at 72 h but not 144 h. Erythrocyte PC peaked similarly at 72 h; PE plateaued with TAG-DHA by 144 h but kept rising with AceDoPC® (~2× at 144 h).
  - **Gaps**: Zero brain imaging, cognitive scores, disease endpoints, or multi-dose trials exist. For phospholipid omega-3s broadly, a 2026 review (PMID `43041723`) concludes superiority over TG-ω-3 is *"suggestive rather than established."*

## 2. Preclinical Mechanism & Neurobiology

Unmodified 2-DHA-LysoPC rapidly isomerizes (*sn*-2 to *sn*-1). Acetylating *sn*-1 yields AceDoPC®, mimicking LysoPC-DHA features linked to BBB symporter MFSD2A (PMID `36364810`, `24582148`). Note the kinetic nuance: LysoPC-DHA shows a higher brain/body partition coefficient, whereas unesterified DHA enters the brain faster (PMID `30773208`).

Preclinical IV studies report preferential rat brain DHA uptake with partial hydrolysis to LysoPC-DHA (PMID `26041661`), reduced rat MCAO infarct expansion on MRI (-34% ± 27% vs. +18% ± 20% saline, *p* = 0.001; PMID `21443458`), and reduced LPS-induced mouse hippocampal IL-6 and microglial STAT3 phosphorylation (PMID `28838312`).

## 3. Oral Bioavailability & First-Pass Metabolism

Human intestinal and hepatic first-pass fate of oral AceDoPC is **uncharacterized**. It may undergo intestinal phospholipase A2 cleavage, deacetylation to LysoPC-DHA, or partial intact absorption (PMID `31963708`, `26041661`). The 2026 PL-ω-3 review notes that intestinal MFSD2A transport vs. passive diffusion remains unquantified (PMID `43041723`). Sustained erythrocyte PE labeling is only a peripheral surrogate; direct human brain accretion requires imaging.

## 4. Safety, Upper Limits, LiverTox & Interactions

- **AceDoPC Safety**: **Not established.** No repeat-dose human tolerability, chronic toxicology, dedicated LiverTox entry, or specific EFSA/FDA upper limit exists; standardized OTC supply is absent.
- **Omega-3 Class**: Neither IOM/NIH nor EFSA sets a formal UL. EFSA (2012, *EFSA J.* 10(7):2815) found up to **~5 g/day EPA+DHA** or **~1 g/day DHA alone** safe in adults; FDA recognizes up to **5 g/day** EPA+DHA in supplements.
- **Hepatotoxicity**: NCBI **LiverTox (NBK548000)** scores omega-3 fatty acids **E** (unlikely cause of liver injury).
- **Interactions**: Moderate omega-3s (3–6 g/day) generally do not cause clinically significant bleeding on warfarin, though INR monitoring is advised. AceDoPC inhibits PAF-induced human platelet aggregation *in vitro* (PMID `24582148`) and bears an acetyl motif, warranting caution with anticoagulants/antiplatelets.

## 5. Practical Positioning

Avoid grey-market "AceDoPC" claims. Standard **marine or algal TG/rTG DHA/EPA** (250–500 mg/day maintenance, or higher clinically guided) remains far better evidenced and regulated until powered multi-dose human RCTs assess oral AceDoPC with brain imaging and clinical outcomes.

```json
{
  "id": "structured_phospholipid_dha_acedopc",
  "tier": 3,
  "category": "brain",
  "name_fr": "DHA en phospholipide structuré (AceDoPC)",
  "name_en": "Structured Phospholipid DHA (AceDoPC)",
  "subtitle_fr": "Analogue stabilisé de la 2-DHA-LysoPC ciblant le transport cérébral du DHA ; preuve humaine limitée à un seul essai PK (n = 3).",
  "subtitle_en": "Stabilized 2-DHA-LysoPC analog engineered for brain DHA delivery; human evidence limited to a single PK crossover trial (n = 3).",
  "verdict_fr": "Rang 3 — Preuve clinique insuffisante. L'AceDoPC repose sur une rationalité mécanistique solide (stabilisation du DHA en sn-2 mimant la LysoPC-DHA, transporteur cérébral majeur) et des données précliniques prometteuses. Chez l'humain, un seul essai croisé de pharmacocinétique (n = 3 hommes, dose unique de 50 mg) montre un pic plasmatique et une incorporation érythrocytaire en PE supérieurs au TAG-DHA, mais sans mesure cérébrale directe ni critère cognitif, clinique ou de longévité. Non recommandé à ce stade en remplacement des oméga-3 standards éprouvés.",
  "verdict_en": "Tier 3 — Insufficient clinical evidence. AceDoPC has strong mechanistic plausibility (sn-2 DHA stabilization mimicking the brain-targeting LysoPC-DHA carrier) and promising preclinical neuroprotection data. However, human evidence consists of a single pilot pharmacokinetic crossover trial (n = 3 men, single 50 mg dose) showing higher plasma phospholipid peaks and erythrocyte PE incorporation than TAG-DHA, with zero direct brain imaging, cognitive, clinical, or longevity endpoints. It cannot currently replace established DHA/EPA regimens.",
  "profile_fr": "L'AceDoPC® (1-acétyl,2-docosahexaénoyl-glycérophosphocholine) est un glycérophospholipide synthétique structuré conçu pour empêcher la migration spontanée du DHA de la position sn-2 vers sn-1 observée dans la 2-DHA-LysoPC physiologique. Le groupement acétyle court en sn-1 préserve la reconnaissance structurale associée au symporteur MFSD2A de la barrière hémato-encéphalique. En préclinique (rat, souris), l'AceDoPC IV améliore la captation cérébrale du DHA (PMID 26041661), réduit l'expansion des lésions d'AVC ischémique à l'IRM (-34 % vs +18 % sérum physiologique, p = 0,001 ; PMID 21443458) et freine la voie IL-6/STAT3 microgliale après LPS (PMID 28838312). Statut : candidat de recherche/nutraceutique breveté, quasi absent en vente libre standardisée.",
  "profile_en": "AceDoPC® (1-acetyl,2-docosahexaenoyl-glycerophosphocholine) is a synthetic structured glycerophospholipid engineered to block the rapid sn-2 to sn-1 acyl migration seen in physiological 2-DHA-LysoPC. Placing a short acetyl group at sn-1 preserves the surface conformation mimicking LysoPC-DHA, the primary plasma carrier linked to the blood-brain barrier symporter MFSD2A. Preclinically, IV AceDoPC increases brain DHA uptake (PMID 26041661), reduces infarct expansion on MRI in rat MCAO stroke (-34% vs +18% saline, p = 0.001; PMID 21443458), and dampens hippocampal IL-6 and microglial STAT3 signaling after LPS (PMID 28838312). Status: investigational/patented lipid candidate, not widely available as a standardized OTC supplement.",
  "dose_form_fr": "Aucune posologie clinique d'entretien ni forme OTC standardisée n'est validée à ce jour. Le seul essai humain (NCT02168738, PMID 31963708) a administré une dose orale unique de 50 mg de ¹³C-DHA sous forme d'AceDoPC® (solution alcoolique déposée sur du pain, à jeun depuis 12 h), comparée à 50 mg de ¹³C-DHA en triglycéride (TAG-DHA), avec un washout de 120 jours. Aucun essai humain à doses répétées ni étude d'équivalence commerciale n'a été publié. Repères de la classe oméga-3 (non spécifiques à l'AceDoPC) : 250–500 mg/j d'EPA+DHA pour les apports usuels (EFSA) ; aucun dosage efficace d'AceDoPC oral ne peut être recommandé hors protocole de recherche.",
  "dose_form_en": "No clinical maintenance dose or standardized OTC formulation is validated. The sole human study (NCT02168738, PMID 31963708) administered a single fasting oral dose delivering 50 mg of ¹³C-DHA as AceDoPC® (alcoholic solution on bread) versus 50 mg ¹³C-DHA as triacylglycerol (TAG-DHA), separated by a 120-day washout. No repeat-dose human trials, dose-response curves, or commercial OTC equivalence studies exist. Reference omega-3 class benchmarks (not AceDoPC-specific) cite 250–500 mg/day combined EPA+DHA for routine intake (EFSA); no effective oral AceDoPC dose can be recommended outside clinical research.",
  "safety_fr": "Aucune donnée humaine de sécurité chronique ou de toxicologie dédiée à l'AceDoPC n'existe (pas d'essai multi-doses, pas de fiche LiverTox propre, pas de seuil UL dédié EFSA/NIH). Par analogie avec la classe oméga-3 (DHA/EPA) : aucune UL formelle n'est fixée, mais l'EFSA (2012) conclut que des apports supplémentaires allant jusqu'à ~5 g/j d'EPA+DHA combinés ou ~1 g/j de DHA seul ne posent pas de problème de sécurité chez l'adulte (FDA : 5 g/j). LiverTox classe les oméga-3 au score E (atteinte hépatique cliniquement apparente improbable). Précaution spécifique : l'AceDoPC inhibe l'agrégation plaquettaire induite par le PAF in vitro (PMID 24582148) ; un suivi clinique s'impose en cas d'anticoagulants (ex. warfarine, suivi INR) ou d'antiplaquettaires, par prudence.",
  "safety_en": "AceDoPC lacks dedicated human chronic safety, repeat-dose tolerability, LiverTox classification, and specific EFSA/NIH upper intake limits. Based on the parent omega-3 fatty acid class: neither IOM/NIH nor EFSA sets a formal UL, yet EFSA (2012) found supplemental intakes up to ~5 g/day combined EPA+DHA or ~1 g/day DHA alone raise no adult safety concerns (FDA: up to 5 g/day). LiverTox assigns omega-3 fatty acids Likelihood Score E (unlikely cause of clinically apparent liver injury). Specific caution: AceDoPC inhibits PAF-induced human platelet aggregation in vitro (PMID 24582148) and carries a theoretical aspirin-like acetyl motif; cautious monitoring (e.g., INR on warfarin) applies with anticoagulants or antiplatelets.",
  "human_evidence_fr": "Preuve humaine très faible : 1 seul essai randomisé croisé en double aveugle (NCT02168738, PMID 31963708, Nutrients 2020) mené chez n = 3 hommes sains âgés de 60 à 70 ans (4 inclus sur ClinicalTrials.gov, sans détail sur l'écart). Une dose unique de 50 mg de ¹³C-DHA (AceDoPC® vs TAG-DHA) a montré un pic plasmatique en phospholipides plus élevé à 24 h (5 386 vs 3 247 pmol/mL, ~1,66× ; décrit comme presque doublé par les auteurs), significatif à 24 h et 72 h mais plus à 144 h. Dans les érythrocytes, l'incorporation en PC était similaire (pic 72 h), tandis que celle en PE continuait de grimper à 144 h (~2× vs plateau TAG-DHA). Aucun essai clinique sur cognition, AVC, biomarqueurs inflammatoires ou vieillissement n'existe.",
  "human_evidence_en": "Very low human evidence: only 1 double-blind randomized crossover trial exists (NCT02168738, PMID 31963708, Nutrients 2020), reporting n = 3 healthy men aged 60–70 years (4 enrolled on ClinicalTrials.gov; discrepancy unexplained). After a single 50 mg ¹³C-DHA oral dose, plasma phospholipid ¹³C-DHA peaked higher with AceDoPC® vs TAG-DHA at 24 h (5,386 vs 3,247 pmol/mL, ~1.66×; described as 2-fold by authors), remaining significant at 72 h but not 144 h. Erythrocyte PC enrichment was similar (peak 72 h), whereas PE enrichment kept rising through 144 h (~2× vs TAG-DHA plateau). Zero RCTs evaluate human brain uptake directly, cognition, stroke recovery, cardiometabolic risk, or aging endpoints.",
  "pk_liver_fr": "Biodisponibilité orale supérieure au TAG-DHA sur les marqueurs tracés au ¹³C (PMID 31963708), mais le mécanisme exact de traversée intestinale et de premier passage hépatique reste non élucidé chez l'humain. Comme les phospholipides classiques, l'AceDoPC peut subir une hydrolyse par la phospholipase A2 intestinale, ou mimer la LysoPC-DHA pour être absorbé partiellement intact ou après désacétylation. En préclinique, il s'hydrolyse partiellement en LysoPC-DHA (PMID 26041661) ; une revue 2026 (PMID 43041723) souligne que la part de la voie MFSD2A intestinale reste mal quantifiée. Le transfert vers les PE érythrocytaires (surrogate d'accrétion cérébrale) suggère une meilleure rétention systémique, sans preuve d'imagerie cérébrale humaine. Hépatotoxicité attendue faible (classe oméga-3 LiverTox E).",
  "pk_liver_en": "Oral tracer bioavailability exceeds TAG-DHA in plasma phospholipids and erythrocyte PE (PMID 31963708), yet exact intestinal hydrolysis and hepatic first-pass fate remain uncharacterized in humans. Oral AceDoPC may either be cleaved by intestinal phospholipase A2 or mimic LysoPC-DHA for partial intact absorption or deacetylation to LysoPC-DHA; animal data confirm partial hydrolysis into LysoPC-DHA (PMID 26041661). A 2026 review notes that the quantitative contribution of intestinal MFSD2A transport versus passive diffusion remains undefined (PMID 43041723). Sustained PE labeling is only a surrogate of brain accretion; direct human brain uptake is unmeasured. Hepatic injury risk appears low by class analogy (omega-3 LiverTox score E).",
  "pmids": [
    "31963708",
    "43041723",
    "36364810",
    "30773208",
    "28838312",
    "26041661",
    "24582148",
    "21443458"
  ],
  "refs": [
    {
      "label": "PubMed 31963708 — Hachem et al., Nutrients 2020 (AceDoPC human PK crossover)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31963708/"
    },
    {
      "label": "ClinicalTrials.gov NCT02168738 — Hospices Civils de Lyon",
      "url": "https://clinicaltrials.gov/study/NCT02168738"
    },
    {
      "label": "PubMed 43041723 — Dewei et al., Front Nutr 2026 (PL-omega-3 review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43041723/"
    },
    {
      "label": "EFSA Journal 2012;10(7):2815 — EPA/DHA/DPA safe intake levels",
      "url": "https://doi.org/10.2903/j.efsa.2012.2815"
    },
    {
      "label": "NCBI LiverTox NBK548000 — Omega-3 Fatty Acids (Likelihood Score E)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548000/"
    },
    {
      "label": "NIH ODS — Omega-3 Fatty Acids Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Omega3FattyAcids-HealthProfessional/"
    }
  ]
}
```