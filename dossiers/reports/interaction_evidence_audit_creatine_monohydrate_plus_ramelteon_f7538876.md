<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ramelteon | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : créatine monohydrate + ramelteon / Creatine monohydrate + ramelteon

## FR
**Type : NEUTRAL (sévérité 1) — par défaut, sans preuve de neutralité.** Recherche PubMed « creatine AND ramelteon » : 0 résultat. L'absence de données n'est pas une preuve d'innocuité.

- Ramelteon : métabolisme hépatique par CYP1A2, CYP2C19, CYP3A4 ; l'inhibiteur fluvoxamine augmente l'exposition de plus de 100 fois (PMID 20478852, 26099559).
- Créatine : essais lors de privation de sommeil, sans ramelteon (PMID 16416332, 17046034, 38418482).
- Non vérifié : effet de la créatine sur les CYP, la mélatonine ou les récepteurs MT1/MT2 (aucune source lue).
- Médicament sur ordonnance : à discuter avec le médecin ou le pharmacien.

## EN
**Type: NEUTRAL (severity 1) — a default label, not proof of neutrality.** PubMed search "creatine AND ramelteon": 0 results. Lack of data is not evidence of safety.

- Ramelteon: hepatic metabolism by CYP1A2, CYP2C19, CYP3A4; the inhibitor fluvoxamine raises exposure more than 100-fold (PMIDs 20478852, 26099559).
- Creatine: trials in sleep deprivation, without ramelteon (PMIDs 16416332, 17046034, 38418482).
- Not verified: creatine effects on CYP enzymes, melatonin or MT1/MT2 receptors (no source read).
- Prescription drug: discuss with a doctor or pharmacist.

## Bloc JSON
```json
{
 "id": "creatine_monohydrate_plus_ramelteon",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Ramelteon",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + ramelteon",
 "name_en": "Creatine monohydrate + ramelteon",
 "subtitle_fr": "Aucune donnée directe : absence de preuve, pas preuve d'absence",
 "subtitle_en": "No direct data: absence of evidence, not evidence of absence",
 "verdict_fr": "Aucun essai ni signalement d'interaction entre ces deux produits n'a été trouvé dans PubMed (0 résultat pour « creatine AND ramelteon »). Classement NEUTRAL par défaut, sans preuve de neutralité : l'absence de données ne démontre pas l'innocuité.",
 "verdict_en": "No trial or interaction report for these two products was found in PubMed (0 results for 'creatine AND ramelteon'). NEUTRAL is a default classification, not proof of neutrality: lack of data does not demonstrate safety.",
 "mechanism_fr": "Le ramelteon est métabolisé par hydroxylation via CYP1A2 (≈49 %), CYP2C19 (≈42 %) et CYP3A4 (≈8,6 %) dans le foie (microsomes, PMID 20478852) ; la fluvoxamine multiplie son exposition par plus de 100 (PMID 20478852, 26099559). Aucune des sources lues ne rapporte que la créatine agit sur ces enzymes (rôle de la créatine sur les CYP : mémoire, non vérifié). Aucune donnée n'a été lue sur la créatine et la mélatonine/les récepteurs MT1-MT2.",
 "mechanism_en": "Ramelteon is hydroxylated in the liver mainly by CYP1A2 (~49%), CYP2C19 (~42%) and CYP3A4 (~8.6%) (microsomes, PMID 20478852); fluvoxamine raises its exposure more than 100-fold (PMIDs 20478852, 26099559). None of the sources read reports that creatine acts on these enzymes (creatine and CYP effects: from memory, not verified). No data were read on creatine and melatonin/MT1-MT2 receptors.",
 "clinical_evidence_fr": "Pas d'étude sur l'association. Études indirectes chez l'humain sur la créatine pendant une privation de sommeil : 5 g de créatine monohydrate 4 fois par jour pendant 7 jours a amélioré certaines tâches cognitives/l'humeur par rapport au placebo (PMID 16416332, n=19 ; PMID 17046034, effet limité à une tâche exécutive complexe à 36 h, sans différence de mélatonine salivaire rapportée comme significative entre groupes) ; une dose unique de 0,35 g/kg a amélioré la performance cognitive pendant 21 h de privation (PMID 38418482). Ces essais ne portaient pas sur l'insomnie traitée par ramelteon et ne comportaient pas de ramelteon.",
 "clinical_evidence_en": "No study of the combination. Indirect human data on creatine during sleep deprivation: 5 g creatine monohydrate four times daily for 7 days improved some cognitive tasks/mood versus placebo (PMID 16416332, n=19; PMID 17046034, effect limited to a complex executive task at 36 h, no significant group difference reported for salivary melatonin among other variables); a single 0.35 g/kg dose improved cognitive performance during 21 h of sleep deprivation (PMID 38418482). These trials did not involve insomnia treated with ramelteon and included no ramelteon.",
 "guidance_fr": "Aucune interaction connue n'a pu être établie, mais les données sont inexistantes. Une personne sous ramelteon (médicament sur ordonnance) qui envisage la créatine devrait en discuter avec son médecin ou son pharmacien, surtout en cas de maladie rénale ou hépatique, ou de prise d'inhibiteurs du CYP1A2 comme la fluvoxamine (interaction majeure documentée avec le ramelteon, PMID 20478852). Ceci n'est pas un conseil posologique ; les schémas cités sont ceux observés dans les essais.",
 "guidance_en": "No interaction could be established, but data are nonexistent. Someone taking ramelteon (a prescription drug) who is considering creatine should discuss it with their doctor or pharmacist, especially with kidney or liver disease, or when taking CYP1A2 inhibitors such as fluvoxamine (a major documented interaction with ramelteon, PMID 20478852). This is not dosing advice; the regimens cited are those observed in trials.",
 "pmids": [
  "17046034",
  "16416332",
  "38418482",
  "20478852",
  "26099559"
 ],
 "refs": [
  {
   "label": "McMorris 2007, creatine, sleep deprivation, cortisol, melatonin (PMID 17046034)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/17046034/"
  },
  {
   "label": "McMorris 2006, creatine and sleep deprivation (PMID 16416332)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16416332/"
  },
  {
   "label": "Gordji-Nejad 2024, single-dose creatine during sleep deprivation (PMID 38418482)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38418482/"
  },
  {
   "label": "Obach 2010, ramelteon metabolism and fluvoxamine (PMID 20478852)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20478852/"
  },
  {
   "label": "Iga 2015, fluvoxamine-ramelteon DDI simulation (PMID 26099559)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/26099559/"
  }
 ]
}
```

## Sources lues (résumés PubMed)
- McMorris 2007, creatine, sleep deprivation, cortisol, melatonin (PMID 17046034)
- McMorris 2006, creatine and sleep deprivation (PMID 16416332)
- Gordji-Nejad 2024, single-dose creatine during sleep deprivation (PMID 38418482)
- Obach 2010, ramelteon metabolism and fluvoxamine (PMID 20478852)
- Iga 2015, fluvoxamine-ramelteon DDI simulation (PMID 26099559)

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.