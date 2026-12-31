<!-- task_key=generics_evidence_audit:dexamethasone_short_course_glucocorticoid | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Dexamethasone (cure courte) : audit des preuves

Médicament sur ordonnance. Résumé pour discussion avec un médecin uniquement, jamais un conseil de dose ni d'automédication.

## Constats (sources lues, résumés PubMed)
- **PMID 32678530 (RECOVERY, essai randomisé ouvert)** : 2 104 patients sous dexaméthasone 6 mg/jour jusqu'à 10 jours contre 4 321 soins usuels ; mortalité à 28 jours 22,9 % contre 25,7 % (rapport de taux 0,83 ; 0,75-0,93). Bénéfice sous ventilation invasive (29,3 % contre 41,4 %) et sous oxygène (23,3 % contre 26,2 %), pas sans soutien respiratoire (17,8 % contre 14,0 % ; 1,19 ; 0,92-1,55).
- **PMID 32043986 (essai SDRA, 277 patients, arrêté tôt par manque de recrutement)** : 20 mg/jour J1-J5 puis 10 mg/jour J6-J10 ; +4,8 jours sans ventilation ; mortalité à 60 jours 21 % contre 36 % ; hyperglycémie 76 % contre 70 %.
- **PMID 32876694 (méta-analyse prospective OMS, 7 essais, 1 703 patients)** : OR 0,66 (0,53-0,82) effet fixe ; 0,70 (0,48-1,01) en effets aléatoires ; dexaméthasone seule OR 0,64 (0,50-0,82).
- **PMID 28404617 (cohorte observationnelle, adultes assurés américains)** : dans les 30 jours après début d'une cure orale < 30 jours, sepsis 5,30 (3,80-7,41), thromboembolie veineuse 3,33 (2,78-3,99), fracture 1,87 (1,69-2,07), y compris à < 20 mg d'équivalent prednisone/jour.

## Limites
- Les essais portent sur des patients hospitalisés (COVID-19, SDRA), pas sur la longévité ni des personnes en bonne santé ; aucun essai de longévité n'a été trouvé.
- L'essai SDRA est petit et arrêté tôt ; RECOVERY est ouvert.
- Statut hors AMM pour tout usage de longévité ; indications autorisées, contre-indications détaillées, pharmacocinétique : (mémoire, non vérifié), non lus ici.
- Je n'ai pas cherché d'essais dans le croup, la méningite, les nausées postopératoires ou la prématurité ; un PMID de méningite testé était erroné et a été écarté.

## Tier
TIER_3 : preuves randomisées solides en maladie aiguë, nulles pour la longévité, risques documentés.

```json
{
 "id": "dexamethasone_short_course_glucocorticoid",
 "tier": 3,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Dexaméthasone (corticoïde en cure courte)",
 "name_en": "Dexamethasone (short-course glucocorticoid)",
 "subtitle_fr": "Corticoïde générique, preuves en maladie aiguë, aucune preuve de longévité",
 "subtitle_en": "Generic glucocorticoid, acute-illness evidence, no longevity evidence",
 "verdict_fr": "Des essais randomisés montrent un bénéfice en COVID-19 hospitalisé sous oxygène ou ventilation et dans un SDRA modéré à sévère. Aucun essai ne montre un bénéfice de longévité chez la personne en bonne santé, et les cures courtes de corticoïdes oraux s'associent à plus de sepsis, de thromboses et de fractures. À discuter uniquement avec un médecin.",
 "verdict_en": "Randomized trials show benefit in hospitalized COVID-19 patients on oxygen or ventilation and in moderate-to-severe ARDS. No trial shows a longevity benefit in healthy people, and short courses of oral corticosteroids are associated with more sepsis, thrombosis and fractures. Discuss only with a physician.",
 "profile_fr": "Glucocorticoïde de synthèse tombé dans le domaine public, prescrit pour des affections inflammatoires ou aiguës précises. Ce n'est pas un produit de longévité : les données ci-dessous portent sur des malades, pas sur le vieillissement en bonne santé.",
 "profile_en": "Off-patent synthetic glucocorticoid prescribed for specific inflammatory or acute conditions. It is not a longevity product: the data below concern patients, not healthy aging.",
 "dose_form_fr": "Médicament sur ordonnance (comprimé ou injectable). Régimes observés dans les essais seulement : 6 mg une fois par jour jusqu'à 10 jours (RECOVERY, COVID-19 hospitalisé) ; 20 mg par jour de J1 à J5 puis 10 mg par jour de J6 à J10 par voie intraveineuse (essai SDRA). Ce ne sont pas des recommandations de dose : la décision revient au médecin.",
 "dose_form_en": "Prescription drug (tablet or injectable). Regimens observed in trials only: 6 mg once daily for up to 10 days (RECOVERY, hospitalized COVID-19); intravenous 20 mg daily on days 1-5 then 10 mg daily on days 6-10 (ARDS trial). These are not dosing recommendations: the decision belongs to the physician.",
 "safety_fr": "Dans l'essai SDRA, l'hyperglycémie était fréquente dans les deux groupes (76 % sous dexaméthasone, 70 % témoins). Dans une cohorte américaine de 1,5 million d'adultes, les cures orales de moins de 30 jours s'associaient à plus de sepsis (rapport de taux 5,30), de thromboembolie veineuse (3,33) et de fractures (1,87) dans les 30 jours, y compris sous 20 mg d'équivalent prednisone par jour. Étude observationnelle : association, pas preuve de causalité. Dans RECOVERY, aucun bénéfice (tendance défavorable, 17,8 % contre 14,0 %) chez les patients sans soutien respiratoire. Suivi habituel à discuter avec le médecin : glycémie, tension, potassium. Autres contre-indications et interactions : (mémoire, non vérifié).",
 "safety_en": "In the ARDS trial, hyperglycaemia was common in both arms (76% dexamethasone, 70% control). In a US cohort of 1.5 million adults, oral courses under 30 days were associated with more sepsis (rate ratio 5.30), venous thromboembolism (3.33) and fracture (1.87) within 30 days, including at under 20 mg prednisone-equivalent per day. Observational study: association, not proof of causation. In RECOVERY, no benefit (unfavourable trend, 17.8% vs 14.0%) in patients with no respiratory support. Usual monitoring to discuss with the physician: glucose, blood pressure, potassium. Other contraindications and interactions: (from memory, not verified).",
 "human_evidence_fr": "RECOVERY (6 425 patients) : mortalité à 28 jours 22,9 % contre 25,7 % (rapport de taux ajusté 0,83 ; IC 95 % 0,75-0,93) ; 29,3 % contre 41,4 % sous ventilation invasive. Méta-analyse OMS (7 essais, 1 703 patients critiques) : OR 0,66 (0,53-0,82) pour les corticoïdes, 0,64 (0,50-0,82) pour la dexaméthasone. Essai SDRA (277 patients) : 4,8 jours sans ventilation en plus ; mortalité à 60 jours 21 % contre 36 %, essai arrêté tôt. Hors maladie aiguë, aucun essai de longévité n'a été retrouvé ici.",
 "human_evidence_en": "RECOVERY (6,425 patients): 28-day mortality 22.9% vs 25.7% (age-adjusted rate ratio 0.83; 95% CI 0.75-0.93); 29.3% vs 41.4% on invasive ventilation. WHO meta-analysis (7 trials, 1,703 critically ill patients): OR 0.66 (0.53-0.82) for corticosteroids, 0.64 (0.50-0.82) for dexamethasone. ARDS trial (277 patients): 4.8 more ventilator-free days; 60-day mortality 21% vs 36%, stopped early. Outside acute illness, no longevity trial was found in this review.",
 "pk_liver_fr": "(mémoire, non vérifié) Métabolisme hépatique, notamment par CYP3A4, et inducteur de ce système ; adaptation possible en insuffisance hépatique et avec des médicaments qui modifient CYP3A4. Non lu dans les sources de cette fiche.",
 "pk_liver_en": "(from memory, not verified) Hepatically metabolized, notably via CYP3A4, and an inducer of that system; adjustment may be needed in liver impairment and with drugs that alter CYP3A4. Not read in this card's sources.",
 "pmids": [
  "32678530",
  "32043986",
  "32876694",
  "28404617"
 ],
 "refs": [
  {
   "label": "RECOVERY, NEJM 2021 (PMID 32678530)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32678530/"
  },
  {
   "label": "Villar et al., dexamethasone in ARDS, Lancet Respir Med 2020 (PMID 32043986)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32043986/"
  },
  {
   "label": "WHO REACT meta-analysis, JAMA 2020 (PMID 32876694)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32876694/"
  },
  {
   "label": "Waljee et al., short-term oral corticosteroids harms, BMJ 2017 (PMID 28404617)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28404617/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.