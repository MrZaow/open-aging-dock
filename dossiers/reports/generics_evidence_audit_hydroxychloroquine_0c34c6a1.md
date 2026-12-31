<!-- task_key=generics_evidence_audit:hydroxychloroquine | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Hydroxychloroquine : audit des essais cliniques humains (générique Rx)

Résumé destiné à une discussion avec un médecin. Ce n'est ni un conseil de dose personnel ni une incitation à l'automédication.

## Sources lues (résumés PubMed)

- **HERO, PMID 29459986** (Ann Intern Med 2018) : essai randomisé en double aveugle contre placebo, 248 participants avec arthrose de la main, hydroxychloroquine 200 à 400 mg ou placebo pendant 12 mois. Douleur à 6 mois : 5,49 (placebo) contre 5,66 (HCQ), différence -0,16 point (IC 95 % -0,73 à 0,40 ; p=0,57). Pas de différence sur les critères secondaires. 15 événements indésirables graves (7 HCQ, 8 placebo). Limite indiquée par les auteurs : des restrictions de dose ont pu réduire l'efficacité.
- **OA-TREAT, PMID 34215704** (RMD Open 2021) : 75 patients HCQ contre 78 placebo, arthrose érosive de la main, 200 à 400 mg/jour pendant 52 semaines. AUSCAN douleur 26,7 contre 26,5 (p=0,92), fonction 48,1 contre 51,3 (p=0,36), scores radiographiques sans différence. 7 événements graves (HCQ) contre 15 (placebo).
- **OXI pilote, PMID 33961943** (Int J Cardiol 2021) : 125 patients après infarctus, HCQ 300 mg/jour (n=64) ou placebo (n=61) pendant 6 mois. IL-6 plus basse à 6 mois (p=0,042), hs-CRP sans différence. Arrêts pour effets indésirables non graves : 11 contre 4 (p=0,10). Aucun critère clinique ; les auteurs appellent à un essai plus grand.
- **Rétinopathie, PMID 25275721** (JAMA Ophthalmol 2014) : cas-témoins rétrospectif, 2361 patients sous HCQ continue depuis au moins 5 ans. Prévalence 7,5 %. OR 5,67 (IC 4,14-7,79) au-delà de 5,0 mg/kg/jour de poids réel ; OR 3,22 (2,20-4,70) au-delà de 10 ans ; maladie rénale OR 2,08 (1,44-3,01) ; tamoxifène OR 4,59 (2,05-10,27). À 4,0-5,0 mg/kg/jour, toxicité inférieure à 2 % avant 10 ans mais proche de 20 % après 20 ans. Les auteurs n’identifient aucune dose totalement sûre.
- **Diabète, PMID 17622600** (JAMA 2007) : cohorte observationnelle prospective, 4905 adultes avec polyarthrite rhumatoïde ; diabète incident 5,2 contre 8,9 pour 1000 personnes-années ; HR ajusté 0,62 (0,42-0,92) ; RR 0,23 (0,11-0,50) au-delà de 4 ans d'usage. Observationnel, donc sujet aux facteurs de confusion.

## Appréciation

Aucun essai de longévité, de mortalité ou de vieillissement n'a été lu. Les deux essais randomisés en arthrose de la main sont négatifs ; le signal inflammatoire cardiaque (IL-6) vient d'un pilote sans critère clinique ; le signal sur le diabète est observationnel. Le risque rétinien est cumulatif et dépend de la dose rapportée au poids et de la durée. Palier retenu : TIER_3 (preuve limitée ou non concluante pour l'usage « longévité », médicament par ailleurs bien caractérisé).

## Surveillance et sécurité à discuter avec le médecin

- Fonction rénale (eGFR) : la maladie rénale augmente le risque de rétinopathie (PMID 25275721).
- Suivi ophtalmologique (dépistage rétinien) : recommandé pour un traitement prolongé (mémoire, non vérifié ; non lu dans les résumés).
- Médicaments associés : tamoxifène (OR 4,59, PMID 25275721). Autres interactions, QT, hypoglycémie, déficit en G6PD, contre-indications : voir la notice (mémoire, non vérifié).
- Statut hors AMM : hydroxychloroquine est indiquée en rhumatologie et contre le paludisme ; son usage pour la longévité ou l'arthrose de la main est hors indication (mémoire, non vérifié).

## Non lu / non vérifié

Aucune méta-analyse ni essai de longévité ; pas d'essai COVID-19 lu ; aucune donnée pharmacocinétique lue.

```json
{
 "id": "hydroxychloroquine",
 "tier": 3,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Hydroxychloroquine (Rx)",
 "name_en": "Hydroxychloroquine (Rx)",
 "subtitle_fr": "Médicament de rhumatologie ancien et bien connu, sans preuve de longévité chez l'humain, avec un risque rétinien cumulatif",
 "subtitle_en": "Long-established rheumatology drug with no human longevity evidence and a cumulative retinal risk",
 "verdict_fr": "Pas un produit anti-âge : les essais randomisés en arthrose de la main sont négatifs et les données métaboliques sont observationnelles. À discuter avec un médecin seulement pour une indication établie.",
 "verdict_en": "Not an anti-aging product: randomized trials in hand osteoarthritis were negative and the metabolic signals are observational. A topic for a doctor only for an established indication.",
 "profile_fr": "Médicament sur ordonnance (générique). Sa place relève de la rhumatologie ou de la médecine interne, avec un suivi ophtalmologique. Aucune indication de longévité n'est établie.",
 "profile_en": "Prescription generic. Its role belongs to rheumatology or internal medicine with eye monitoring. No longevity indication is established.",
 "dose_form_fr": "Régimes observés dans les essais cités, non une recommandation : 200 à 400 mg/jour pendant 12 mois (arthrose de la main) ; 300 mg/jour pendant 6 mois (post-infarctus, essai pilote). Toute décision de dose relève du médecin prescripteur.",
 "dose_form_en": "Regimens observed in the cited trials, not a recommendation: 200 to 400 mg/day for 12 months (hand osteoarthritis); 300 mg/day for 6 months (post-myocardial infarction pilot). Any dosing decision belongs to the prescriber.",
 "safety_fr": "Rétinopathie toxique : dans une étude cas-témoins de 2361 patients sous traitement continu d'au moins 5 ans, prévalence globale de 7,5 %, avec un risque accru au-delà de 5,0 mg/kg/jour (OR 5,67) et après plus de 10 ans (OR 3,22). Autres facteurs : maladie rénale (OR 2,08) et tamoxifène (OR 4,59). Surveillance de la fonction rénale (eGFR) et suivi ophtalmologique à discuter avec le médecin. Contre-indications, QT, glycémie, G6PD : voir la notice (mémoire, non vérifié).",
 "safety_en": "Toxic retinopathy: in a case-control study of 2361 patients on continuous therapy for at least 5 years, overall prevalence was 7.5%, with higher risk above 5.0 mg/kg/day (OR 5.67) and beyond 10 years (OR 3.22). Other factors: kidney disease (OR 2.08) and tamoxifen (OR 4.59). Kidney function (eGFR) monitoring and eye screening are topics for the doctor. Contraindications, QT, glucose, G6PD: see the label (memory, not verified).",
 "human_evidence_fr": "Deux essais randomisés contre placebo en arthrose de la main sont négatifs : HERO (248 participants, douleur à 6 mois, différence -0,16 point, IC 95 % -0,73 à 0,40, p=0,57) et OA-TREAT (153 patients, arthrose érosive, AUSCAN douleur 26,7 contre 26,5 à 52 semaines, p=0,92). Dans l'essai pilote OXI (125 patients après infarctus), l'IL-6 était plus basse à 6 mois (p=0,042) sans différence de CRP ultrasensible, sans critère clinique. Dans une cohorte observationnelle de polyarthrite rhumatoïde (4905 adultes), le diabète incident était associé à un HR de 0,62 (IC 95 % 0,42-0,92) : association, pas preuve causale. Aucun essai de longévité ni de mortalité n'a été lu.",
 "human_evidence_en": "Two placebo-controlled randomized trials in hand osteoarthritis were negative: HERO (248 participants, pain at 6 months, difference -0.16 points, 95% CI -0.73 to 0.40, P=0.57) and OA-TREAT (153 patients, erosive disease, AUSCAN pain 26.7 vs 26.5 at 52 weeks, P=0.92). In the OXI pilot (125 post-infarction patients), IL-6 was lower at 6 months (P=0.042) with no difference in high-sensitivity CRP and no clinical endpoint. In an observational rheumatoid arthritis cohort (4905 adults), incident diabetes was associated with an HR of 0.62 (95% CI 0.42-0.92): an association, not causal proof. No longevity or mortality trial was read.",
 "pk_liver_fr": "Aucune donnée pharmacocinétique ou hépatique n'a été lue dans les sources citées. Le risque de rétinopathie augmente avec la maladie rénale (OR 2,08) ; avis médical pour l'adaptation en cas d'insuffisance rénale ou hépatique.",
 "pk_liver_en": "No pharmacokinetic or liver data were read in the cited sources. Retinopathy risk rises with kidney disease (OR 2.08); medical advice is needed for kidney or liver impairment.",
 "pmids": [
  "29459986",
  "34215704",
  "33961943",
  "25275721",
  "17622600"
 ],
 "refs": [
  {
   "label": "PMID 29459986",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29459986/"
  },
  {
   "label": "PMID 34215704",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34215704/"
  },
  {
   "label": "PMID 33961943",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33961943/"
  },
  {
   "label": "PMID 25275721",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25275721/"
  },
  {
   "label": "PMID 17622600",
   "url": "https://pubmed.ncbi.nlm.nih.gov/17622600/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
