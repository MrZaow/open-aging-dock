<!-- task_key=supplement_evidence_audit:lycopene_oral_supplement | type=supplement_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Lycopène (complément oral) : audit des preuves humaines

**Verdict : TIER_3** (complément OTC, `rx: false`). Preuve modeste, limitée à des marqueurs intermédiaires, sans critère clinique dur.

## Ce que disent les sources lues (résumés PubMed)
- **Pression artérielle** : méta-analyse de 21 études tomate/lycopène (PMID 28129549) : le lycopène réduit la pression systolique de 5,66 mmHg (p = 0,002) ; la tomate réduit LDL-C (-0,22 mmol/L), IL-6 et améliore la FMD. Méta-analyse de 6 études (PMID 24051501) : systolique -4,95 mmHg, hétérogénéité notable (I2 58,5 %), diastolique non significative ; effet plus net au-delà de 12 mg/jour, chez les sujets à tension initiale > 120 mmHg.
- **Inflammation** : méta-analyse de 26 essais sur les caroténoïdes (PMID 33998846) : seul le lycopène baisse significativement l'IL-6 (WMD -1,08 pg/mL, IC 95 % -2,03 à -0,12).
- **Stress oxydatif** : méta-analyse exploratoire (PMID 23631493) : baisse de la longueur de queue des comètes (MD -6,27), sans effet significatif sur le délai d'oxydation des LDL.
- **PSA** : aucun effet significatif dans deux méta-analyses de 6 essais (PMID 35031434 : WMD -0,12 ng/mL, IC -0,62 à 0,38 ; PMID 33355018 : WMD -0,60 µg/L, IC -2,01 à 0,81). Dans cette dernière, un sous-groupe à PSA initial ≥ 6,5 µg/L montre une baisse (-3,74 µg/L), à considérer comme exploratoire vu l'hétérogénéité.

## Biodisponibilité et sécurité
- Essai randomisé (PMID 14564460, 12 sujets par groupe, 15 mg/jour, 28 jours) : lycopène synthétique et issu de tomate équivalents (hausse sérique 0,58 vs 0,57 µmol/L), sans effet sur les autres caroténoïdes.
- Revue des études de sécurité du lycopène synthétique (PMID 12726756) : faible toxicité aiguë chez le rat, accumulation hépatique sans lésion histologique et réversible (~13 semaines), non génotoxique sous forme formulée ; le cristallin non formulé mal conservé peut se dégrader en produits mutagènes. Ce sont des données animales et de formulation, pas des essais de sécurité humains au long cours.

## Pourquoi TIER_3
Les effets reposent sur des marqueurs intermédiaires, avec hétérogénéité, peu d'études par méta-analyse et des critères cliniques (événements cardiovasculaires, mortalité, cancer) absents des résumés lus. Pas de signal de sécurité majeur dans les sources lues, d'où un tier 3 plutôt que 4.

## Non vérifié / limites
- Limites supérieures EFSA/NIH, fiche LiverTox et interactions médicamenteuses : non consultées (je n'avance aucun chiffre).
- Métabolisme de premier passage hépatique détaillé : non lu.
- Seuls des résumés PubMed ont été lus, pas les textes complets ; la qualité méthodologique des essais inclus n'a pas été évaluée.
- Aucun conseil posologique personnel ; les doses citées sont celles des essais.
- Une fiche voisine (extrait de tomate riche en lycopène) existe dans un autre travail ; cette fiche-ci couvre le lycopène oral en général.

## Fiche

```json
{
 "id": "lycopene_oral_supplement",
 "tier": 3,
 "category": "cardio",
 "name_fr": "Lycopène (complément oral)",
 "name_en": "Lycopene (oral supplement)",
 "subtitle_fr": "Caroténoïde de la tomate : signaux sur la pression systolique et l'IL-6, aucun critère clinique dur",
 "subtitle_en": "Tomato carotenoid: signals on systolic blood pressure and IL-6, no hard clinical endpoints",
 "verdict_fr": "Preuve humaine modeste et hétérogène, limitée à des marqueurs intermédiaires ; pas d'effet démontré sur le PSA. Bon profil de sécurité dans les données lues, mais pas de bénéfice clinique établi.",
 "verdict_en": "Modest, heterogeneous human evidence limited to surrogate markers; no demonstrated effect on PSA. Reassuring safety in the data read, but no established clinical benefit.",
 "profile_fr": "Adultes curieux d'un apport en caroténoïde pour le versant cardiovasculaire ; à discuter avec un médecin en cas de traitement (antihypertenseur, anticoagulant) ou de pathologie hépatique.",
 "profile_en": "Adults interested in a carotenoid for the cardiovascular side; discuss with a doctor if on treatment (antihypertensive, anticoagulant) or with liver disease.",
 "dose_form_fr": "Dans les essais lus : environ 15 mg/jour pendant 28 jours (lycopène synthétique ou issu de tomate, pris avec le repas principal) ; une méta-analyse suggère un effet sur la pression systolique surtout au-delà de 12 mg/jour. Ce sont des régimes observés dans des essais, pas une recommandation personnelle.",
 "dose_form_en": "In the trials read: about 15 mg/day for 28 days (synthetic or tomato-derived lycopene, taken with the main meal); one meta-analysis suggests a systolic blood pressure effect mainly above 12 mg/day. These are regimens observed in trials, not a personal recommendation.",
 "safety_fr": "Données animales rassurantes pour le lycopène synthétique formulé (pas de toxicité significative, accumulation hépatique réversible sans lésion histologique) ; lycopène cristallin non formulé et mal conservé pouvant se dégrader en produits mutagènes. Données de sécurité humaine à long terme et interactions médicamenteuses non vérifiées ici (LiverTox, EFSA et NIH non consultés) ; en cas de traitement, en parler au médecin.",
 "safety_en": "Reassuring animal data for formulated synthetic lycopene (no significant toxicity, reversible liver accumulation without histopathological change); improperly stored unformulated crystalline lycopene can degrade to mutagenic products. Long-term human safety and drug interactions were not verified here (LiverTox, EFSA and NIH not consulted); if on treatment, discuss with a doctor.",
 "human_evidence_fr": "Pression artérielle : méta-analyses d'essais, systolique -5,66 mmHg pour le lycopène (21 études tomate/lycopène au total) et -4,95 mmHg (6 études), avec hétérogénéité ; pas d'effet significatif sur la diastolique. Inflammation : parmi les caroténoïdes, seul le lycopène baisse significativement l'IL-6 (-1,08 pg/mL). Stress oxydatif : baisse des cassures d'ADN (test des comètes) mais pas de rallongement du délai d'oxydation des LDL. PSA : aucun effet significatif dans deux méta-analyses (6 essais chacune) ; un sous-groupe à PSA initial élevé montre une baisse, résultat exploratoire. Aucun essai sur la mortalité ou les événements cardiovasculaires dans les résumés lus.",
 "human_evidence_en": "Blood pressure: trial meta-analyses report systolic -5.66 mmHg for lycopene (21 tomato/lycopene studies overall) and -4.95 mmHg (6 studies), with heterogeneity; no significant diastolic effect. Inflammation: among carotenoids, only lycopene significantly lowered IL-6 (-1.08 pg/mL). Oxidative stress: reduced DNA damage (comet assay) but no longer LDL oxidation lag time. PSA: no significant effect in two meta-analyses (6 trials each); a high-baseline-PSA subgroup showed a decrease, an exploratory result. No mortality or cardiovascular-event trials in the abstracts read.",
 "pk_liver_fr": "Lycopène synthétique et issu de la tomate ont une biodisponibilité équivalente chez l'humain (essai randomisé, 15 mg/jour 28 jours, hausse sérique ~0,57-0,58 µmol/L, sans effet sur les autres caroténoïdes sanguins). Il s'accumule dans les hépatocytes (données animales), de façon réversible. Métabolisme de premier passage détaillé non vérifié ici.",
 "pk_liver_en": "Synthetic and tomato-derived lycopene have equivalent human bioavailability (randomized trial, 15 mg/day for 28 days, serum rise ~0.57-0.58 µmol/L, no effect on other circulating carotenoids). It accumulates in hepatocytes (animal data), reversibly. Detailed first-pass metabolism was not verified here.",
 "pmids": [
  "28129549",
  "24051501",
  "33998846",
  "23631493",
  "35031434",
  "33355018",
  "14564460",
  "12726756"
 ],
 "refs": [
  {
   "label": "Cheng 2017, Atherosclerosis (PMID 28129549)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28129549/"
  },
  {
   "label": "Li & Xu 2013, Nutrients (PMID 24051501)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24051501/"
  },
  {
   "label": "Hajizadeh-Sharafabad 2022, Crit Rev Food Sci Nutr (PMID 33998846)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33998846/"
  },
  {
   "label": "Chen 2013, J Med Food (PMID 23631493)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23631493/"
  },
  {
   "label": "Sharifi-Zahabi 2022, Complement Ther Med (PMID 35031434)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35031434/"
  },
  {
   "label": "Sadeghian 2021, Nutr Cancer (PMID 33355018)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33355018/"
  },
  {
   "label": "Hoppe 2003, Eur J Nutr (PMID 14564460)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/14564460/"
  },
  {
   "label": "McClain & Bausch 2003, Regul Toxicol Pharmacol (PMID 12726756)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12726756/"
  }
 ],
 "rx": false
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.