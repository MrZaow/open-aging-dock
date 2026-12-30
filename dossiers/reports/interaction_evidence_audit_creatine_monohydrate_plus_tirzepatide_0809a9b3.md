<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_tirzepatide | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit des preuves : créatine monohydrate + tirzépatide / Evidence audit: creatine monohydrate + tirzepatide

## Résumé (FR)
Aucune donnée clinique directe sur l'association n'a été trouvée dans les sources lues (recherche PubMed). **L'absence de données n'est pas une preuve de neutralité.** Type retenu : CAUTION, sévérité 1, essentiellement pour l'interprétation des bilans rénaux et la déshydratation, et parce que le bénéfice musculaire n'est pas démontré dans ce contexte.

## Summary (EN)
No direct clinical data on the combination were found in the sources read (PubMed search). **Absence of data is not evidence of neutrality.** Type chosen: CAUTION, severity 1, mainly for kidney-test interpretation and dehydration, and because muscle benefit is unproven in this setting.

## Sources lues (résumés PubMed) / Sources read (PubMed abstracts)
- PMID 42800365 (Clin Nutr, 2026) : article d'hypothèse ; aucun essai randomisé n'a évalué la créatine pendant la perte de poids sous GLP-1. / Hypothesis paper; no randomised trial has evaluated creatine during GLP-1 weight loss.
- PMID 42346344 (Metabolites, 2026, revue narrative) : sémaglutide et tirzépatide réduisent surtout la masse grasse, avec une baisse plus faible de la masse maigre ; la créatine reste une option d'appoint à données indirectes. / Narrative review: creatine an adjunct supported mainly by indirect evidence.
- PMID 41368199 (Obesity Pillars, revue narrative) : bénéfices de force de la créatine avec musculation. / Strength benefits of creatine with resistance training.
- PMID 42507286 (méta-analyse, 26 études, 1036 participants) : créatinine +0,14 mg/dL ; DFG estimé par créatinine -10,75 mL/min ; pas de différence par Cr-EDTA ni pour l'urée. / Serum creatinine +0.14 mg/dL; creatinine-based GFR lower; no difference by Cr-EDTA or urea.
- PMID 42035842 (méta-analyse d'essais randomisés) : créatinine +0,13 mg/dL ; pas de différence significative d'urée ni de DFGe ; essais longs (>1 an) nécessaires. / Same direction; longer trials needed.
- PMID 41756106 (cas clinique) : rhabdomyolyse probable sous tirzépatide chez un patient VIH+ ; aucune créatine mentionnée dans le résumé. / Case report; no creatine mentioned in abstract.

## Limites / Limits
- Aucune étude chez des patients sous tirzépatide avec créatine ; les données rénales viennent de populations sans tirzépatide. / Kidney data come from populations not on tirzepatide.
- Revues narratives et cas isolé : niveau de preuve faible. / Narrative reviews and a single case: low evidence.
- Notice de la tirzépatide (risque rénal en cas de déshydratation) : mémoire, non vérifiée, non lue ici. / Label statement from memory, not verified.
- Résumés seulement ; textes complets non lus. / Abstracts only.

## Fiche JSON
```json
{
 "id": "creatine_monohydrate_plus_tirzepatide",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Tirzepatide",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Créatine monohydrate + tirzépatide",
 "name_en": "Creatine monohydrate + tirzepatide",
 "subtitle_fr": "Soutien musculaire plausible, mais aucun essai direct ; créatinine sanguine à interpréter avec prudence",
 "subtitle_en": "Plausible muscle support, but no direct trial; interpret blood creatinine with care",
 "verdict_fr": "Aucune interaction pharmacologique directe n'est décrite dans les sources lues, mais l'absence de données n'est pas une preuve de neutralité : aucun essai randomisé n'a évalué la créatine pendant un traitement par tirzépatide. L'intérêt pour préserver la masse maigre reste une hypothèse. Précaution surtout pour la lecture des bilans rénaux.",
 "verdict_en": "No direct pharmacological interaction is described in the sources read, but absence of data is not evidence of neutrality: no randomised trial has evaluated creatine during tirzepatide treatment. Benefit for preserving lean mass remains a hypothesis. Caution mainly concerns how kidney tests are read.",
 "mechanism_fr": "Tirzépatide : agoniste double GIP/GLP-1 qui réduit le poids ; une partie de la perte concerne la masse maigre (PMID 42346344). La créatine pourrait soutenir la bioénergétique musculaire, hypothèse non testée dans ce contexte (PMID 42800365). La créatine élève la créatinine sérique sans modifier la filtration mesurée par Cr-EDTA (PMID 42507286), ce qui peut fausser les estimations de DFG fondées sur la créatinine.",
 "mechanism_en": "Tirzepatide is a dual GIP/GLP-1 receptor agonist that lowers weight; part of the loss is lean mass (PMID 42346344). Creatine might support muscle bioenergetics, a hypothesis not tested in this setting (PMID 42800365). Creatine raises serum creatinine without changing Cr-EDTA-measured filtration (PMID 42507286), which can distort creatinine-based GFR estimates.",
 "clinical_evidence_fr": "Aucun essai randomisé créatine + tirzépatide (PMID 42800365 : proposition hypothétique, aucun essai randomisé n'a évalué la créatine pendant la perte de poids sous GLP-1). Revues narratives : la créatine est citée comme option d'appoint, appuyée surtout par des données indirectes (PMID 42346344), avec des bénéfices de force associés à la musculation (PMID 41368199). Rein : méta-analyses d'essais randomisés, hausse de la créatinine (environ 0,13-0,14 mg/dL) sans changement du DFG mesuré par Cr-EDTA ni de l'urée (PMID 42507286, 42035842) ; suivi long terme limité. Un cas de rhabdomyolyse probable sous tirzépatide est rapporté chez un patient VIH+ (PMID 41756106), sans lien établi avec la créatine.",
 "clinical_evidence_en": "No randomised creatine + tirzepatide trial (PMID 42800365: hypothesis-generating; no randomised trial has evaluated creatine during GLP-1 weight loss). Narrative reviews: creatine is listed as an adjunctive option supported mainly by indirect data (PMID 42346344), with strength benefits alongside resistance training (PMID 41368199). Kidney: meta-analyses of randomised trials show a creatinine rise (about 0.13-0.14 mg/dL) without change in Cr-EDTA-measured GFR or urea (PMID 42507286, 42035842); long-term data are limited. One probable tirzepatide-associated rhabdomyolysis case is reported in an HIV-positive patient (PMID 41756106), with no link to creatine established.",
 "guidance_fr": "À discuter avec le médecin ou le pharmacien avant toute association. Informer l'équipe soignante de la prise de créatine avant un bilan rénal, car la créatinine peut paraître plus élevée sans atteinte rénale réelle. Les vomissements, diarrhées ou déshydratation sous tirzépatide, ou une maladie rénale connue, justifient un avis médical (mémoire, non vérifié : la notice de la tirzépatide mentionne un risque d'atteinte rénale aiguë en cas de déshydratation). Douleurs musculaires intenses ou urines foncées : consulter. Aucune dose personnelle n'est proposée ici.",
 "guidance_en": "Discuss with your doctor or pharmacist before combining. Tell the care team about creatine before kidney blood tests, as creatinine may look higher without real kidney damage. Vomiting, diarrhoea or dehydration on tirzepatide, or known kidney disease, call for medical advice (from memory, not verified: the tirzepatide label mentions acute kidney injury risk with dehydration). Severe muscle pain or dark urine: seek care. No personal dose is suggested here.",
 "pmids": [
  "42800365",
  "42346344",
  "41368199",
  "42507286",
  "42035842",
  "41756106"
 ],
 "refs": [
  {
   "label": "PMID 42800365",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42800365/"
  },
  {
   "label": "PMID 42346344",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42346344/"
  },
  {
   "label": "PMID 41368199",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41368199/"
  },
  {
   "label": "PMID 42507286",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
  },
  {
   "label": "PMID 42035842",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
  },
  {
   "label": "PMID 41756106",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41756106/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
