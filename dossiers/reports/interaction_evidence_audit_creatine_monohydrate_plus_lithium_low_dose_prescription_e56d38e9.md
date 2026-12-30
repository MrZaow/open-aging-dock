<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_lithium_low_dose_prescription | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Créatine monohydrate + lithium (faible dose, prescription) / Creatine monohydrate + lithium (low-dose prescription)

**Type : CAUTION, sévérité 2.** Aucune donnée humaine sur l'association ; l'absence de données n'est pas une preuve de neutralité. / **No human data on the combination; absence of data is not evidence of neutrality.**

## Méthode / Method
Recherches PubMed (créatine + lithium ; créatine et rein ; lithium et rein), résumés lus pour les 6 PMID cités. Aucun rétracté repéré. Texte intégral non lu.

## Constats / Findings
- Combinaison : aucun essai ni cas humain trouvé. / Combination: no human trial or case found.
- Créatine : élève la créatininémie de 12,1 µmol/L (IC95 % 8,4-15,8) chez l'adulte sain ; preuve indirecte, certitude faible à très faible ; un seul petit essai a mesuré la filtration sans créatinine (PMID 43050022). Autre méta-analyse : DFG non modifié significativement (PMID 41199218).
- Lithium : néphrotoxicité chez une minorité (PMID 42589388) ; insuffisance rénale terminale <1 % sans atteinte préexistante (PMID 43062730).
- Créatine en psychiatrie : effet adjuvant, incertain dans le bipolaire (PMID 42257668).
- Rat, séparément : PMID 38550985 (pas de test de l'association, pas de pertinence directe chez l'humain).

## Fiche JSON
```json
{
 "id": "creatine_monohydrate_plus_lithium_low_dose_prescription",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Lithium (Low-Dose Prescription)",
 "interaction_type": "CAUTION",
 "severity": 2,
 "name_fr": "Créatine monohydrate + lithium (prescription, faible dose)",
 "name_en": "Creatine monohydrate + lithium (low-dose prescription)",
 "subtitle_fr": "Aucune donnée humaine sur l'association ; la créatine fausse la créatininémie, le lithium sollicite le rein",
 "subtitle_en": "No human data on the combination; creatine raises serum creatinine while lithium stresses the kidney",
 "verdict_fr": "Prudence (CAUTION, sévérité 2) : aucune étude humaine n'a testé l'association. L'absence de données n'est pas une preuve d'innocuité. Le point concret est le suivi rénal : la créatine élève la créatininémie sans forcément altérer le rein, ce qui peut brouiller l'interprétation du suivi sous lithium. À discuter avec le médecin qui prescrit le lithium.",
 "verdict_en": "Caution (CAUTION, severity 2): no human study has tested the combination. Absence of data is not evidence of safety. The practical issue is kidney monitoring: creatine raises serum creatinine without necessarily harming the kidney, which can blur the interpretation of lithium follow-up. To be discussed with the prescriber of lithium.",
 "mechanism_fr": "Aucune interaction pharmacocinétique directe n'est démontrée dans les sources lues. Voie plausible (hypothèse) : la créatine augmente la créatininémie (méta-analyse : +12,1 µmol/L, IC95 % 8,4-15,8, essais chez adultes sains), sans changement détecté de l'urée ; le lithium est associé à une atteinte rénale chez une minorité d'utilisateurs au long cours (diabète insipide néphrogénique, néphropathie tubulo-interstitielle). Le suivi du lithium repose sur la fonction rénale estimée à partir de la créatinine, d'où un risque de mauvaise lecture. Chez le rat, créatine et lithium faible dose ont chacun augmenté la dépense énergétique, par des marqueurs thermogéniques différents, sans test de l'association.",
 "mechanism_en": "No direct pharmacokinetic interaction is shown in the sources read. Plausible pathway (hypothesis): creatine raises serum creatinine (meta-analysis: +12.1 µmol/L, 95% CI 8.4-15.8, trials in healthy adults) with no detected change in urea; lithium is linked to kidney injury in a minority of long-term users (nephrogenic diabetes insipidus, tubulointerstitial nephropathy). Lithium follow-up relies on creatinine-based estimated kidney function, hence a risk of misreading. In rats, creatine and low-dose lithium each raised energy expenditure through different thermogenic markers; the combination was not tested.",
 "clinical_evidence_fr": "Recherche PubMed (créatine + lithium) : aucun essai ni série de cas humains sur l'association trouvé. Créatine seule : méta-analyses chez adultes sains, hausse de la créatininémie, preuve indirecte et de certitude faible à très faible sur le rein, un seul petit essai à forte attrition ayant mesuré la filtration indépendamment de la créatinine (PMID 43050022) ; autre méta-analyse : hausse modeste de la créatinine, DFG sans changement significatif (PMID 41199218). Lithium seul : insuffisance rénale terminale rare (<1 % sans maladie rénale préexistante), après des décennies (PMID 43062730) ; risque majoré par déshydratation, intoxication, médicaments réduisant la clairance du lithium (PMID 42589388). Revue sur la créatine en psychiatrie : effet adjuvant dans les troubles affectifs, mais incertain dans le trouble bipolaire (PMID 42257668). Étude chez le rat, séparée pour chaque produit (PMID 38550985). Aucune donnée chez les personnes déjà sous lithium ou avec une atteinte rénale.",
 "clinical_evidence_en": "PubMed search (creatine + lithium): no human trial or case series on the combination found. Creatine alone: meta-analyses in healthy adults show a rise in serum creatinine, with indirect, low-to-very-low certainty evidence on the kidney, only one small high-attrition trial having measured filtration independently of creatinine (PMID 43050022); another meta-analysis: modest creatinine rise, no significant GFR change (PMID 41199218). Lithium alone: end-stage renal disease is rare (<1% without pre-existing kidney disease), after decades (PMID 43062730); risk increased by dehydration, intoxication and drugs lowering lithium clearance (PMID 42589388). Review of creatine in psychiatry: adjunct effect in affective disorders, but uncertain in bipolar disorder (PMID 42257668). Rat study, each agent separately (PMID 38550985). No data in people already on lithium or with kidney impairment.",
 "guidance_fr": "Ne pas commencer ni arrêter un traitement sans avis médical. Si vous prenez du lithium et envisagez la créatine, en parler d'abord au médecin prescripteur : prévenir le laboratoire et le médecin de la prise de créatine avant les bilans rénaux, et demander si un marqueur indépendant de la créatinine est utile. Les doses dans les essais cités ne constituent pas une recommandation. Signaler au médecin soif ou urines très abondantes, déshydratation, tremblements, nausées, diarrhée.",
 "guidance_en": "Do not start or stop a treatment without medical advice. If you take lithium and are considering creatine, discuss it first with the prescribing doctor: tell the doctor and the lab about creatine use before kidney tests, and ask whether a creatinine-independent marker is useful. Doses in the cited trials are not a recommendation. Report to the doctor excessive thirst or urination, dehydration, tremor, nausea, diarrhea.",
 "pmids": [
  "43050022",
  "41199218",
  "38550985",
  "43062730",
  "42589388",
  "42257668"
 ],
 "refs": [
  {
   "label": "43050022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43050022/"
  },
  {
   "label": "41199218",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
  },
  {
   "label": "38550985",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38550985/"
  },
  {
   "label": "43062730",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43062730/"
  },
  {
   "label": "42589388",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42589388/"
  },
  {
   "label": "42257668",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42257668/"
  }
 ]
}
```

## Non vérifié / Not verified
Mécanisme de mésinterprétation du suivi : hypothèse, non démontrée dans une étude sur l'association. Pas de données sur dose, durée ou populations rénales. Pas de conseil posologique ; discussion avec le médecin.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.