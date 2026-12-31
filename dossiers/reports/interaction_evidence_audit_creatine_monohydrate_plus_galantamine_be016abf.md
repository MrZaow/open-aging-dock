<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_galantamine | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Créatine monohydrate + galantamine — audit des preuves / evidence audit

**Type d'interaction : NEUTRAL (gravité 1) — par défaut faute de données. FR : l'absence de données n'est pas une preuve de neutralité. EN: absence of data is not proof of neutrality.**

## Méthode
Recherches PubMed (« creatine AND galantamine », créatine avec inhibiteurs de cholinestérase, créatine et Alzheimer/cognition). Résumés lus pour chaque PMID cité.

## Constats
- **Aucune étude humaine sur l'association** (PubMed : 2 résultats pour « creatine AND galantamine »). 19833161 (spectroscopie IRM, créatine utilisée comme marqueur métabolique sous galantamine, 10 patients) n'étudie pas une supplémentation : écarté.
- **41373466** (in vitro, 2025) : créatine inhibiteur compétitif de l'acétylcholinestérase (IC50 = 0,0056 mM), « nettement plus faible que les médicaments cliniques ». Hypothèse théorique d'additivité, non testée chez l'humain.
- **40395689** (pilote à un bras, 20 patients Alzheimer, 20 g/j, 8 semaines) : faisable, créatine cérébrale +11 %, amélioration de composites cognitifs ; pas de témoin, pas d'analyse d'interaction.
- **39070254** (méta-analyse, 16 essais, 492 participants) : effet sur la mémoire (SMD 0,31 ; certitude modérée), pas sur la cognition globale ni les fonctions exécutives.

## Ce qui n'a pas pu être établi
Sécurité de l'association, effets sur la fréquence cardiaque, la tolérance digestive, la fonction rénale chez le sujet âgé sous galantamine : non couverts par les sources lues. Les effets indésirables connus de la galantamine (digestifs, bradycardie) relèvent de la mémoire, non vérifié.

## Conduite
Discussion avec le médecin ou le pharmacien ; pas de conseil posologique personnel.

## English summary
No human study tests creatine with galantamine. Only an in vitro paper suggests weak cholinesterase inhibition by creatine, and the creatine-in-Alzheimer's data are a small uncontrolled pilot plus a meta-analysis of cognition in general. Classified NEUTRAL, severity 1, by default: this reflects missing data, not demonstrated safety. Discuss with the prescriber or pharmacist.

```json
{
 "id": "creatine_monohydrate_plus_galantamine",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Galantamine",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + galantamine",
 "name_en": "Creatine monohydrate + galantamine",
 "subtitle_fr": "Aucune donnée clinique sur l'association : absence de preuve, pas preuve d'absence d'interaction",
 "subtitle_en": "No clinical data on the combination: absence of evidence, not evidence of no interaction",
 "verdict_fr": "Aucune étude humaine n'a testé cette association. Aucune interaction cliniquement établie n'est documentée dans les sources lues, mais cela ne prouve pas qu'elle est neutre. À discuter avec le médecin ou le pharmacien.",
 "verdict_en": "No human study has tested this combination. No clinically established interaction appears in the sources read, but that does not prove it is neutral. Discuss with the prescriber or pharmacist.",
 "mechanism_fr": "Une étude in vitro (enzyme isolée et docking moléculaire) décrit la créatine comme inhibiteur compétitif de l'acétylcholinestérase, bien plus faible que les médicaments cliniques ; la galantamine est elle-même un inhibiteur de cholinestérase. Une addition d'effets est une hypothèse théorique, sans donnée chez l'humain.",
 "mechanism_en": "An in vitro study (isolated enzyme and molecular docking) describes creatine as a competitive acetylcholinesterase inhibitor, markedly weaker than clinical drugs; galantamine is itself a cholinesterase inhibitor. Additive effects are a theoretical hypothesis with no human data.",
 "clinical_evidence_fr": "Recherche PubMed : aucun essai ni cas rapporté sur créatine + galantamine. Un essai pilote à un seul bras (20 patients Alzheimer, 20 g/jour pendant 8 semaines) a jugé la créatine faisable et mesuré une hausse de la créatine cérébrale (+11 %) et de certains scores cognitifs, sans groupe témoin ; le résumé ne précise pas ici l'usage d'inhibiteurs de cholinestérase. Une méta-analyse de 16 essais randomisés (492 participants) retrouve un effet sur la mémoire (certitude modérée) mais pas sur la cognition globale. Aucune de ces sources n'étudie l'interaction.",
 "clinical_evidence_en": "PubMed search: no trial or case report of creatine + galantamine. A single-arm pilot (20 Alzheimer patients, 20 g/day for 8 weeks) found creatine feasible and reported a rise in brain creatine (+11%) and some cognitive scores, with no control group; the abstract does not state here whether cholinesterase inhibitors were used. A meta-analysis of 16 randomized trials (492 participants) found an effect on memory (moderate certainty) but not on overall cognition. None of these sources studies the interaction.",
 "guidance_fr": "Ne pas conclure à l'innocuité faute de données. Signaler la créatine au médecin ou au pharmacien qui suit le traitement par galantamine (médicament sur ordonnance) et ne pas modifier le traitement sans avis. Les doses observées dans les essais ne sont pas une recommandation.",
 "guidance_en": "Do not conclude safety from missing data. Tell the prescriber or pharmacist managing the galantamine (prescription drug) about the creatine, and do not change treatment without advice. Doses seen in trials are not a recommendation.",
 "pmids": [
  "41373466",
  "40395689",
  "39070254"
 ],
 "refs": [
  {
   "label": "41373466",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41373466/"
  },
  {
   "label": "40395689",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40395689/"
  },
  {
   "label": "39070254",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39070254/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.