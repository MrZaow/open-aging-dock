<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ultra_low_dose_doxepin | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit: Vitamine D3 + doxépine ultra-faible dose

## FR
**Type : NEUTRAL (provisoire), sévérité 1.** Aucune étude humaine de l'association n'a été trouvée (recherches PubMed « doxepin AND vitamin D » : 3 résultats, tous sans rapport : revue d'eczéma, cas de toxicité sérotoninergique sous milnacipran, test cutané). **L'absence de données n'est pas une preuve de neutralité.** Aucun signal d'interaction n'a été lu, rien de plus.

- Doxépine 1-6 mg : revue de 9 essais placebo ; effet petit à moyen sur maintien et durée du sommeil, pas sur l'endormissement ; céphalées et somnolence les plus fréquentes (PMID 25047681). Revue de 5 essais à 3 et 6 mg : effets indésirables comparables au placebo (PMID 25364337).
- Vitamine D : méta-analyse (19 études) PSQI -2,33 (IC95 % -3,09 à -1,57), certitude modérée (PMID 35268051) ; méta-analyse (5 études) PSQI -1,32 (IC95 % -2,55 à -0,09) (PMID 35578558).
- Non vérifié : pharmacocinétique (CYP) de la doxépine vis-à-vis de la vitamine D ; résumés non lus donc non cités. Résumés seuls lus, pas les textes complets.
- Doxépine : sur ordonnance, discussion avec le médecin uniquement.

## EN
**Type: NEUTRAL (provisional), severity 1.** No human study of the combination was found (PubMed "doxepin AND vitamin D": 3 hits, all unrelated: eczema review, a milnacipran serotonin toxicity case, a skin patch test). **Absence of data is not proof of neutrality.** No interaction signal was read; nothing more is claimed.

- Doxepin 1-6 mg: review of 9 placebo trials; small-to-medium effect on sleep maintenance and duration, not onset; headache and somnolence most common (PMID 25047681). Review of 5 trials at 3 and 6 mg: adverse events comparable to placebo (PMID 25364337).
- Vitamin D: meta-analysis (19 studies) PSQI -2.33 (95% CI -3.09 to -1.57), moderate certainty (PMID 35268051); meta-analysis (5 studies) PSQI -1.32 (95% CI -2.55 to -0.09) (PMID 35578558).
- Not verified: doxepin CYP pharmacokinetics versus vitamin D (abstracts not read, so not cited). Abstracts only, not full texts.
- Doxepin is prescription-only; doctor discussion only.

## Bloc json
```json
{
 "id": "vitamin_d3_plus_ultra_low_dose_doxepin",
 "pair_a": "Vitamin D3",
 "pair_b": "Ultra-low-dose doxepin",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + doxépine à ultra-faible dose",
 "name_en": "Vitamin D3 + ultra-low-dose doxepin",
 "subtitle_fr": "Aucune étude de l'association ; absence de signal, pas preuve d'innocuité",
 "subtitle_en": "No study of the combination; no signal found, not proof of safety",
 "verdict_fr": "Aucune donnée clinique n'a étudié cette association. Aucun signal d'interaction n'apparaît dans les sources lues, mais l'absence de données n'est pas une preuve de neutralité. À évoquer avec le médecin ou le pharmacien.",
 "verdict_en": "No clinical study has examined this combination. No interaction signal appears in the sources read, but absence of data is not proof of neutrality. Worth discussing with a doctor or pharmacist.",
 "mechanism_fr": "Aucun mécanisme d'interaction n'a été établi dans les sources lues. Les deux agents n'ont pas été comparés ensemble ; un lien éventuel via le sommeil reste hypothétique.",
 "mechanism_en": "No interaction mechanism was established in the sources read. The two agents were not studied together; any link via sleep remains hypothetical.",
 "clinical_evidence_fr": "Doxépine 1-6 mg : revue systématique de 9 essais contrôlés contre placebo (6 à 1-6 mg), effet petit à moyen sur le maintien du sommeil et la durée, pas sur l'endormissement ; effets indésirables les plus fréquents : céphalées et somnolence (PMID 25047681). Revue de 5 essais à 3 et 6 mg : effets indésirables comparables au placebo (PMID 25364337). Vitamine D : méta-analyse de 19 études, baisse du score PSQI de -2,33 (IC95 % -3,09 à -1,57) vs placebo, certitude modérée ; effets sur la durée du sommeil et les troubles non concluants (PMID 35268051). Autre méta-analyse de 5 études : PSQI -1,32 (IC95 % -2,55 à -0,09), sans effet indésirable rapporté (PMID 35578558). Aucune de ces sources n'étudie l'association.",
 "clinical_evidence_en": "Doxepin 1-6 mg: systematic review of 9 placebo-controlled trials (6 at 1-6 mg), small-to-medium effect on sleep maintenance and duration, not on sleep onset; most common adverse events were headache and somnolence (PMID 25047681). Review of 5 trials at 3 and 6 mg: adverse events comparable to placebo (PMID 25364337). Vitamin D: meta-analysis of 19 studies, PSQI decrease of -2.33 (95% CI -3.09 to -1.57) vs placebo, moderate certainty; effects on sleep quantity and disorders inconclusive (PMID 35268051). Another meta-analysis of 5 studies: PSQI -1.32 (95% CI -2.55 to -0.09), no side effects reported (PMID 35578558). None of these sources studies the combination.",
 "guidance_fr": "Doxépine : médicament sur ordonnance, à discuter avec le médecin ; ne pas l'ajouter, l'arrêter ni modifier une dose sans lui. Si une vitamine D est envisagée en parallèle, en informer le médecin ou le pharmacien. Les essais cités n'apportent pas de schéma pour l'association.",
 "guidance_en": "Doxepin is a prescription drug, to be discussed with a doctor; do not add, stop or change a dose without them. If vitamin D is considered alongside, tell the doctor or pharmacist. The cited trials give no regimen for the combination.",
 "pmids": [
  "25047681",
  "25364337",
  "35268051",
  "35578558"
 ],
 "refs": [
  {
   "label": "25047681",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25047681/"
  },
  {
   "label": "25364337",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25364337/"
  },
  {
   "label": "35268051",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
  },
  {
   "label": "35578558",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35578558/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.