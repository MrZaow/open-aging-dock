<!-- task_key=generics_evidence_audit:finasteride | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Finastéride : audit des preuves (générique Rx)

**Verdict : TIER_4.** Le finastéride est un médicament sur ordonnance dont les essais humains portent sur des maladies (chute de cheveux masculine, prostate), pas sur le vieillissement. Résumé pour discussion avec un médecin, sans conseil de dose ni d'automédication.

## Essais lus (résumés PubMed)
- **PCPT (PMID 12824459)** : 18 882 hommes de 55 ans ou plus, finastéride 5 mg/j ou placebo pendant 7 ans. Cancer de la prostate : 18,4 % vs 24,4 % (réduction de prévalence 24,8 % ; IC95 % 18,6-30,6). Tumeurs de Gleason 7-10 : 37,0 % des tumeurs vs 22,2 %. Effets sexuels plus fréquents sous finastéride, symptômes urinaires plus fréquents sous placebo.
- **PCPT, suivi jusqu'à 18 ans (PMID 23944298)** : cancer 10,5 % vs 14,9 % (RR 0,70 ; 0,65-0,76) ; haut grade 3,5 % vs 3,0 % (RR 1,17 ; 1,00-1,37 ; P = 0,05). Survie à 15 ans 78,0 % vs 78,2 % ; HR de décès non ajusté 1,02 (0,97-1,08). Aucune différence de survie globale ni après diagnostic.
- **PCPT et données Medicare (PMID 29534197)** : suivi médian 16 ans ; HR de cancer 0,79 (0,74-0,84) ; 0,71 les 7,5 premières années, puis 1,10 (0,96-1,26) au-delà, sans excès de risque après l'arrêt.
- **Alopécie androgénétique (PMID 9777765)** : deux essais d'un an, 1 553 hommes de 18 à 41 ans, 1 mg/j vs placebo, 1 215 poursuivis une 2e année. Gain de cheveux vs placebo : 107 à 1 an, 138 à 2 ans (baseline 876 cheveux sur 5,1 cm², P < 0,001). Effets indésirables décrits comme minimes ; auteurs affiliés à Merck.
- **« Syndrome post-finastéride » (PMID 42628582)** : analyse de données Medicare couplées au PCPT, 14 239 sujets, 267 983 personnes-années ; aucune des 22 conditions étudiées n'est associée au bras de traitement. Limites : codes de facturation, pas de questionnaire ; ne remplace pas une étude dédiée aux symptômes rapportés par les patients.

## Surveillance, contre-indications, statut hors AMM
Ce qui suit vient de la mémoire, non vérifié : indications autorisées = hypertrophie bénigne de la prostate (5 mg) et alopécie androgénétique masculine (1 mg) ; l'usage « longévité » est hors AMM et sans essai. Le PSA est réduit environ de moitié, ce qui exige une interprétation adaptée ; femmes enceintes ou susceptibles de l'être : ne pas manipuler les comprimés écrasés ; troubles de l'humeur et effets sexuels à signaler. Le bilan hépatique peut être discuté ; pas d'eGFR, HbA1c, lipides ou potassium spécifiquement requis à ma connaissance.

## Justification du palier
Preuves solides pour des indications précises, mais aucune donnée de santé du vieillissement : le bénéfice sur le cancer ne s'est pas traduit en survie, et le haut grade reste une question ouverte. Pertinence longévité très faible, palier 4.

## Non vérifié
Étiquetage officiel (indications, avertissements, interactions) non lu ; essais BPH (MTOPS, etc.) non lus ; aucun PMID rétracté repéré mais pas de contrôle systématique de rétractation.

## Bloc de fiche
```json
{
 "id": "finasteride",
 "tier": 4,
 "category": "cells",
 "rx": true,
 "name_fr": "Finastéride",
 "name_en": "Finasteride",
 "subtitle_fr": "Inhibiteur de la 5-alpha-réductase · Médicament sur ordonnance",
 "subtitle_en": "5-alpha-reductase inhibitor · Prescription drug",
 "verdict_fr": "Efficace sur la chute de cheveux masculine et la prostate, mais aucun essai sur le vieillissement et aucun gain de survie observé : à discuter avec un médecin, pas un produit de longévité.",
 "verdict_en": "Effective for male pattern hair loss and the prostate, but no aging trials and no survival gain observed: a doctor-discussion drug, not a longevity product.",
 "profile_fr": "Hommes concernés par une alopécie androgénétique ou une hypertrophie bénigne de la prostate, suivis par un médecin. Contre-indiqué chez la femme enceinte ou susceptible de l'être (mémoire, non vérifié).",
 "profile_en": "Men with androgenetic alopecia or benign prostatic hyperplasia under medical follow-up. Contraindicated in women who are or may be pregnant (memory, not verified).",
 "dose_form_fr": "Médicament sur ordonnance (comprimé oral). Régimes observés dans les essais uniquement : 1 mg/jour contre la chute de cheveux (2 ans) ; 5 mg/jour dans l'essai de prévention du cancer de la prostate (7 ans). Aucune recommandation de dose personnelle.",
 "dose_form_en": "Prescription drug (oral tablet). Regimens observed in trials only: 1 mg/day for hair loss (2 years); 5 mg/day in the prostate cancer prevention trial (7 years). No personal dosing advice.",
 "safety_fr": "Effets sexuels plus fréquents sous finastéride que sous placebo dans l'essai PCPT ; plus de tumeurs de haut grade (Gleason 7-10) observées dans le groupe finastéride (RR 1,17 ; IC95 % 1,00-1,37 à long terme). Le PSA est abaissé par le médicament (mémoire, non vérifié) : à signaler au médecin avant tout dépistage. Un « syndrome post-finastéride » n'a pas été retrouvé dans une analyse de données Medicare de l'essai PCPT, mais elle repose sur des codes de facturation, pas sur des questionnaires. Humeur dépressive signalée à l'étiquetage (mémoire, non vérifié).",
 "safety_en": "Sexual side effects were more common with finasteride than placebo in PCPT; more high-grade tumors (Gleason 7-10) were seen in the finasteride group (long-term RR 1.17; 95% CI 1.00-1.37). The drug lowers PSA (memory, not verified): tell the doctor before any screening. A Medicare-claims analysis of PCPT found no \"post-finasteride syndrome\" signal, but it relies on billing codes, not questionnaires. Depressed mood is mentioned in labeling (memory, not verified).",
 "human_evidence_fr": "PCPT (18 882 hommes, 5 mg/j, 7 ans) : cancer de la prostate 18,4 % vs 24,4 % sous placebo. Suivi 18 ans : RR 0,70 pour le cancer, mais survie globale identique (HR de décès 1,02 ; survie à 15 ans 78,0 % vs 78,2 %). Chute de cheveux : deux essais d'un an (1 553 hommes, 1 mg/j), +107 cheveux vs placebo à 1 an et +138 à 2 ans sur une zone de 5,1 cm². Aucun essai sur le vieillissement.",
 "human_evidence_en": "PCPT (18,882 men, 5 mg/day, 7 years): prostate cancer 18.4% vs 24.4% on placebo. 18-year follow-up: cancer RR 0.70 but identical overall survival (death HR 1.02; 15-year survival 78.0% vs 78.2%). Hair loss: two 1-year trials (1,553 men, 1 mg/day), +107 hairs vs placebo at 1 year and +138 at 2 years in a 5.1 cm² area. No aging trial.",
 "pk_liver_fr": "Suivi de laboratoire à discuter avec le médecin : PSA (interprétation modifiée par le traitement), bilan hépatique (mémoire, non vérifié ; métabolisme hépatique, CYP3A4). Pas de surveillance de l'eGFR ou du potassium nécessaire à ma connaissance (mémoire, non vérifié).",
 "pk_liver_en": "Lab monitoring to discuss with the doctor: PSA (interpretation altered by treatment), liver tests (memory, not verified; hepatic metabolism, CYP3A4). No eGFR or potassium monitoring needed to my knowledge (memory, not verified).",
 "pmids": [
  "12824459",
  "23944298",
  "29534197",
  "9777765",
  "42628582"
 ],
 "refs": [
  {
   "label": "PCPT, Thompson 2003, N Engl J Med",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12824459/"
  },
  {
   "label": "PCPT long-term survival, Thompson 2013, N Engl J Med",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23944298/"
  },
  {
   "label": "PCPT Medicare claims, Unger 2018, JNCI",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29534197/"
  },
  {
   "label": "Male pattern hair loss trials, Kaufman 1998, JAAD",
   "url": "https://pubmed.ncbi.nlm.nih.gov/9777765/"
  },
  {
   "label": "Post-finasteride syndrome in PCPT, Till 2026, Urology",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42628582/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.