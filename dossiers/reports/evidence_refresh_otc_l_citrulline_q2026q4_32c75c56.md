<!-- task_key=evidence_refresh:otc:l_citrulline:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue de preuves — L-citrulline (OTC), trimestre 2026T4

**Verdict : UPDATED** (palier 2 maintenu, texte de preuve à corriger).

## Constat principal (critique)
- **PMID 30206378 (Mahboobi 2019, J Hum Hypertens) est un article RÉTRACTÉ** : la notice PubMed porte « RETRACTED ARTICLE » et renvoie à l'avis de rétractation (J Hum Hypertens 2021 Apr;35(4):381). La fiche actuelle le cite comme l'une de deux méta-analyses et ses refs pointent vers lui. Il faut le retirer des `pmids`, des `refs` et du texte.
- Au passage, le chiffre de la fiche (« ~3 à 4 mmHg » systolique pour les deux méta-analyses) ne correspond pas au résumé de Mahboobi (−7,54 mmHg), qui n'est de toute façon plus citable.

## Source conservée
- **PMID 30788274** (Barkhidarian, Avicenna J Phytomed 2019) : 8 essais randomisés (10 jeux de données), adultes, doses de 3 à 9 g/j. Systolique −4,10 mmHg (IC95 % −7,94 à −0,26 ; p=0,037) ; diastolique −2,08 (−4,32 à 0,16 ; p=0,069, non significatif). Diastolique significative seulement à ≥ 6 g/j (−2,75 mmHg ; p=0,04). Échantillons de 12 à 34 sujets. Conforme à la fiche, mais l'énoncé « ~3 à 4 mmHg à 3–6 g/j » est reformulé ci-dessus d'après le résumé.

## Nouvelles sources lues (résumés)
- **PMID 40789388** (Luo, Clin Nutr ESPEN 2025) : méta-analyse de 15 essais (24 jeux de données, 415 participants) de citrulline ou de pastèque chez les adultes d'âge moyen/âgés : SBP −4,02 mmHg (IC95 % −6,54 à −1,50), DBP −2,54 (−4,27 à −0,81). Sous-groupe citrulline + arginine : SBP −10,44. Mélange citrulline/pastèque, donc moins spécifique.
- **PMID 42142423** (Nogimura, Nutr Res 2026) : essai randomisé en double aveugle, 66 participants, 3 000 mg/j pendant 12 semaines. Amélioration de la FMD (4,66 vs 3,46 %, p=0,045) seulement chez les participants à tension normale haute. Promoteur : Kirin Holdings, dont trois auteurs sont employés (déclaré) ; la citrulline vient d'une filiale.
- **PMID 43097609** (Xiao, Blood Press 2026) : méta-analyse de 6 essais aigus sur l'hypotension post-exercice ; le malate de citrulline réduit la SBP post-exercice (−9,02 mmHg ; IC95 % −16,22 à −1,82), preuve surtout issue de patients hypertendus sous traitement, un seul essai pour la citrulline seule. Lue mais non ajoutée aux PMID de la fiche (population et contexte aigu étroits) ; utile pour la mise en garde sur l'effet tensionnel additif.

## Sécurité
Aucune alerte de sécurité nouvelle repérée dans ma recherche (recherche limitée aux titres/types : essais, méta-analyses, revues). La mise en garde antihypertenseurs/dérivés nitrés reste cohérente avec les données (effet hypotenseur additif possible), mais ce point n'est pas démontré directement par les résumés lus. Tout traitement antihypertenseur : en parler au médecin.

## Palier
Palier 2 défendable : effet tensionnel modeste mais reproduit (deux méta-analyses indépendantes, essais petits, hétérogènes). Le palier 1 ne l'est pas, vu la taille des essais et le mélange citrulline/pastèque.

## Entrée atlas proposée

```json
{
 "id": "l_citrulline",
 "tier": 2,
 "category": "cardio",
 "name_fr": "L-Citrulline",
 "name_en": "L-Citrulline",
 "subtitle_fr": "Tension artérielle, oxyde nitrique & flux sanguin · Précurseur d'arginine",
 "subtitle_en": "Blood pressure, nitric oxide & blood flow · Arginine precursor",
 "verdict_fr": "Bien plus efficace que la L-arginine orale pour soutenir la fonction vasculaire et baisser légèrement la tension.",
 "verdict_en": "Far more effective than oral L-arginine for nitric oxide support and modest BP reduction.",
 "profile_fr": "Adultes avec tension légèrement élevée (pré-hypertension) ou sportifs recherchant une meilleure perfusion.",
 "profile_en": "Adults with mildly elevated blood pressure or athletes seeking improved vascular perfusion.",
 "dose_form_fr": "3 à 6 g/jour de L-citrulline pure (ou 6 à 8 g de malate de citrulline), avant l'effort ou fractionné.",
 "dose_form_en": "3–6 g/day pure L-citrulline (or 6–8 g citrulline malate), pre-exercise or split daily.",
 "safety_fr": "Très bonne tolérance digestive. Prudence en cas de traitement antihypertenseur ou dérivés nitrés (risque de baisse tensionnelle additive).",
 "safety_en": "Well tolerated GI-wise. Caution alongside antihypertensive drugs or nitrates due to additive blood-pressure lowering.",
 "human_evidence_fr": "Une méta-analyse d'essais randomisés (Barkhidarian, Avicenna J Phytomed 2019 ; 8 essais) rapporte une baisse modeste de la tension systolique (−4,1 mmHg, IC95 % −7,9 à −0,3), la baisse diastolique n'étant significative qu'à ≥ 6 g/j. Une méta-analyse de 2025 chez les adultes d'âge moyen et âgés (15 essais, citrulline ou pastèque) trouve −4,0 mmHg en systolique et −2,5 en diastolique. Un essai randomisé de 2026 (66 adultes, 3 g/j, 12 semaines) montre une amélioration de la dilatation médiée par le flux seulement chez les participants à tension normale haute. NB : la méta-analyse de Mahboobi 2019 (J Hum Hypertens) a été rétractée en 2021 et ne doit plus être citée.",
 "human_evidence_en": "One meta-analysis of randomized trials (Barkhidarian, Avicenna J Phytomed 2019; 8 trials) finds a modest systolic BP drop (−4.1 mmHg, 95% CI −7.9 to −0.3), with a significant diastolic drop only at ≥6 g/day. A 2025 meta-analysis in middle-aged and older adults (15 trials, citrulline or watermelon) reports −4.0 mmHg systolic and −2.5 diastolic. A 2026 randomized trial (66 adults, 3 g/day, 12 weeks) found improved flow-mediated dilation only in participants with high-normal BP. Note: the Mahboobi 2019 meta-analysis (J Hum Hypertens) was retracted in 2021 and should no longer be cited.",
 "pk_liver_fr": "Contourne brillamment le premier passage hépatique de l'arginase (qui détruit la L-arginine orale) et est reconvertie efficacement en arginine par les reins.",
 "pk_liver_en": "Cleverly bypasses hepatic arginase first-pass destruction (which ruins oral L-arginine) and converts smoothly into plasma L-arginine in the kidneys.",
 "pmids": [
  "30788274",
  "40789388",
  "42142423"
 ],
 "refs": [
  {
   "label": "PubMed — Barkhidarian 2019 L-citrulline BP meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30788274/"
  },
  {
   "label": "PubMed — Luo 2025 citrulline/watermelon BP meta-analysis, middle-aged and older adults",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40789388/"
  },
  {
   "label": "PubMed — Nogimura 2026 low-dose L-citrulline RCT, vascular function",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42142423/"
  }
 ]
}
```

## Non vérifié / limites
- Les affirmations pharmacocinétiques (contournement de l'arginase hépatique, reconversion rénale) et les doses du malate (6–8 g) n'ont pas été relues dans cette revue (mémoire, non vérifié) ; elles sont reprises telles quelles de la fiche.
- Recherche PubMed unique (essais/méta-analyses/revues avec « citrulline » dans le titre, 2019–2026) ; les autres essais de performance sportive listés n'ont pas été lus.
- Les chiffres de l'entrée proposée viennent des résumés seulement.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.