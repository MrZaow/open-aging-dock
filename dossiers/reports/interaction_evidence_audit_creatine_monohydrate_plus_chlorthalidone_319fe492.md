<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_chlorthalidone | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit : créatine monohydrate + chlorthalidone

**Verdict : CAUTION (sévérité 2)**

## FR
- **Absence de données** : aucune étude humaine sur l'association n'a été trouvée sur PubMed. L'absence de données n'est pas une preuve de neutralité ; le verdict CAUTION reflète l'incertitude, non un danger démontré.
- La revue de Lopez et al. (PMID 19295968, 10 essais contrôlés, sportifs) ne montre aucun effet négatif de la créatine sur l'hydratation ni la tolérance à la chaleur aux doses usuelles.
- La méta-analyse PMID 43050022 (12 essais, adultes sains 18-45 ans) : créatinine +12,10 µmol/L (IC95 % 8,42-15,79), urée inchangée ; certitude faible à très faible ; un seul essai avec filtration mesurée indépendamment de la créatinine ; 32 rapports sur 46 non récupérés ; les auteurs disent que cela n'établit pas l'innocuité rénale.
- La revue PMID 35409969 (bodybuilding) : peu de preuves de risque de la créatine modérée avec fonction rénale normale ; risques potentiels des pratiques de déshydratation, dont l'usage abusif de diurétiques ; effets des pratiques combinées difficiles à prédire.
- Limites : populations non comparables aux patients sous chlorthalidone ; le mécanisme (volémie, électrolytes) est une hypothèse (mémoire, non vérifié).
- Cadre : discussion avec le médecin pour le médicament ; ne pas arrêter ni modifier la chlorthalidone seul ; aucun conseil de dose personnel.

## EN
- **No data**: no human study of the combination was found on PubMed. Absence of data is not proof of neutrality; CAUTION reflects uncertainty, not demonstrated harm.
- Lopez et al. (PMID 19295968, 10 controlled trials, athletes): no adverse effect of creatine on hydration or heat tolerance at recommended doses.
- Meta-analysis PMID 43050022 (12 trials, healthy adults 18-45): creatinine +12.10 µmol/L (95% CI 8.42-15.79), urea unchanged; low to very low certainty; only one trial measured filtration independently of creatinine; 32 of 46 reports could not be retrieved; authors state this does not establish renal safety.
- Review PMID 35409969 (bodybuilding): little evidence of risk from moderate creatine with normal kidney function; potential risks from dehydrating practices including diuretic misuse; combined practices hard to predict.
- Limits: populations differ from patients on chlorthalidone; the mechanism (volume, electrolytes) is a hypothesis (memory, not verified).
- Framing: discuss with the prescriber; do not stop or change chlorthalidone alone; no personal dose advice.

## Verification
PMIDs 19295968, 43050022, 35409969 were read on PubMed (esummary + abstract) by me. Not read/verified: label of chlorthalidone, any case report. Other search hits (e.g. 42507286, 43092893) were not read and are not cited.

## Bloc json

```json
{
 "id": "creatine_monohydrate_plus_chlorthalidone",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Chlorthalidone",
 "interaction_type": "CAUTION",
 "severity": 2,
 "name_fr": "Créatine monohydrate + chlorthalidone",
 "name_en": "Creatine monohydrate + chlorthalidone",
 "subtitle_fr": "Aucun essai sur l'association ; points de vigilance rénale et hydrique à discuter avec le médecin",
 "subtitle_en": "No trial of the combination; kidney and fluid points to discuss with the prescriber",
 "verdict_fr": "Prudence (CAUTION, sévérité 2). Aucune donnée clinique directe sur l'association : l'absence de données n'est pas une preuve de neutralité. La créatine seule n'a pas montré d'effet délétère sur l'hydratation ni la thermorégulation chez des sportifs en bonne santé, mais elle élève la créatininémie, ce qui peut brouiller le suivi rénal d'une personne sous diurétique.",
 "verdict_en": "Caution (CAUTION, severity 2). There is no direct clinical data on the combination: absence of data is not proof of neutrality. Creatine alone showed no harm to hydration or thermoregulation in healthy athletes, but it raises serum creatinine, which can confound kidney monitoring in someone taking a diuretic.",
 "mechanism_fr": "Hypothèse, non démontrée pour cette association : la chlorthalidone est un diurétique de type thiazidique pouvant modifier volémie et électrolytes (mémoire, non vérifié) ; la créatine augmente la créatinine sérique d'environ 12 µmol/L en moyenne chez l'adulte sain (PMID 43050022), sans que l'on sache s'il s'agit d'un artefact de mesure ou d'un effet rénal, aucune filtration mesurée indépendamment de la créatinine n'étant disponible en quantité suffisante.",
 "mechanism_en": "Hypothesis, not demonstrated for this pair: chlorthalidone is a thiazide-type diuretic that can alter volume status and electrolytes (memory, not verified); creatine raises serum creatinine by about 12 µmol/L on average in healthy adults (PMID 43050022), and it is not settled whether this is a measurement artefact or a renal effect because filtration measured independently of creatinine is scarce.",
 "clinical_evidence_fr": "Aucune étude humaine trouvée sur créatine + chlorthalidone. Une revue systématique avec méta-analyses de 10 essais contrôlés chez des sportifs n'a trouvé aucun effet négatif de la créatine sur l'équilibre hydrique ou la tolérance à la chaleur aux doses usuelles (PMID 19295968). Une méta-analyse de 12 essais chez adultes sains conclut à une élévation de la créatinine sans signal de baisse de fonction rénale, mais avec un niveau de certitude faible à très faible, et précise que cela n'établit pas l'innocuité rénale (PMID 43050022). Une revue narrative sur le bodybuilding relève peu de preuves de risque de la créatine modérée en fonction rénale normale, mais un risque potentiel des pratiques de déshydratation, dont l'usage abusif de diurétiques, et la difficulté de prédire les effets de pratiques combinées (PMID 35409969). Ces études ne portent pas sur des patients traités par chlorthalidone (hypertendus, âgés, insuffisants rénaux).",
 "clinical_evidence_en": "No human study of creatine + chlorthalidone was found. A systematic review with meta-analyses of 10 controlled trials in athletes found no adverse effect of creatine on fluid balance or heat tolerance at recommended doses (PMID 19295968). A meta-analysis of 12 trials in healthy adults reports a creatinine rise with no signal of reduced kidney function, but with low to very low certainty, and states that this does not establish renal safety (PMID 43050022). A narrative review on bodybuilding found little evidence of risk from moderate creatine with normal kidney function, but potential risk from dehydrating practices including diuretic misuse, and notes that combined practices are hard to predict (PMID 35409969). None of these studies enrolled patients treated with chlorthalidone (often older, hypertensive or with kidney disease).",
 "guidance_fr": "À discuter avec le médecin ou le pharmacien avant de combiner, surtout en cas de maladie rénale, de déshydratation, d'effort intense ou de forte chaleur. Ne pas modifier ni arrêter la chlorthalidone sans avis médical. Signaler la prise de créatine avant tout bilan sanguin, car elle peut augmenter la créatinine. Aucune dose personnelle n'est recommandée ici ; les essais cités utilisaient les régimes usuels de recherche.",
 "guidance_en": "Discuss with a doctor or pharmacist before combining, especially with kidney disease, dehydration, intense exercise or heat. Do not change or stop chlorthalidone without medical advice. Tell the clinician about creatine use before blood tests, as it can raise creatinine. No personal dose is advised here; the cited trials used standard research regimens.",
 "pmids": [
  "19295968",
  "43050022",
  "35409969"
 ],
 "refs": [
  {
   "label": "PMID 19295968",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19295968/"
  },
  {
   "label": "PMID 43050022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43050022/"
  },
  {
   "label": "PMID 35409969",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35409969/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.