<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_anastrozole | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit : vitamine D3 + anastrozole

**Verdict : NEUTRAL (sévérité 1)** — à discuter avec le médecin ; aucun conseil de dose personnel.

## Français
**Absence de données ≠ preuve de neutralité.** Le verdict NEUTRAL repose sur peu de données : un essai randomisé (PMID 26868123) n'a pas trouvé d'effet de 4000 UI/j de D3 (vs 600 UI/j, 6 mois, n=116 randomisées sous inhibiteur de l'aromatase) sur les symptômes, les hormones reproductives, les effets indésirables ni la pharmacocinétique à l'état d'équilibre de l'anastrozole et du létrozole. Ce n'est qu'un seul essai, de taille modeste, sans critère d'efficacité anticancéreuse.

- PMID 29128193 (MA.27, cas-témoins 72/144) : niveaux de vitamine D non significativement associés aux arthralgies sous IA (étude corrélative, pas un essai de supplémentation).
- PMID 35279360 (revue systématique, 9 essais) : douleur liée aux traitements du cancer, 6 essais positifs sur 9, hétérogènes ; non spécifique à l'anastrozole.
- PMID 33803480 (précliniques, cellules et souris, analogues actifs PRI-2191 et PRI-2205, pas la D3 orale) : potentialisation de l'anastrozole sur xénogreffes MCF-7. Non extrapolable à l'humain.

**Non lu / non vérifié :** effet de la vitamine D sur l'efficacité anticancéreuse de l'anastrozole chez l'humain ; données de densité osseuse (aucun résumé lu pour cet audit) ; autres essais.

**Cadre :** l'anastrozole est un médicament sur ordonnance ; toute supplémentation en vitamine D se discute avec le médecin ou le pharmacien.

## English
**Absence of data is not proof of neutrality.** NEUTRAL rests on sparse data: one randomized trial (PMID 26868123) found no effect of 4000 IU/day D3 (vs 600 IU/day, 6 months, 116 randomized women on aromatase inhibitors) on symptoms, reproductive hormones, adverse events, or steady-state pharmacokinetics of anastrozole and letrozole. It is a single, modest trial with no anticancer-efficacy endpoint.

- PMID 29128193 (MA.27, 72 cases/144 controls): vitamin D levels not significantly associated with AI arthralgia (correlative study, not a supplementation trial).
- PMID 35279360 (systematic review, 9 trials): cancer-treatment pain, 6 of 9 trials positive, heterogeneous; not specific to anastrozole.
- PMID 33803480 (preclinical, cells and mice, active analogs PRI-2191/PRI-2205, not oral D3): potentiation of anastrozole in MCF-7 xenografts. Not extrapolable to humans.

**Not read / not verified:** effect of vitamin D on anastrozole's anticancer efficacy in humans; bone density data (no abstract read for this audit); other trials.

**Framing:** anastrozole is a prescription drug; any vitamin D supplementation should be discussed with the doctor or pharmacist.

## Bloc json
```json
{
 "id": "vitamin_d3_plus_anastrozole",
 "pair_a": "Vitamin D3",
 "pair_b": "Anastrozole",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + anastrozole",
 "name_en": "Vitamin D3 + anastrozole",
 "subtitle_fr": "Pas d'interaction pharmacocinétique observée dans un essai randomisé ; données limitées",
 "subtitle_en": "No pharmacokinetic interaction seen in one randomized trial; limited data",
 "verdict_fr": "Neutre d'après les données disponibles, qui sont peu nombreuses : un seul essai randomisé a mesuré la pharmacocinétique de l'anastrozole sous vitamine D3. L'absence de données n'est pas une preuve de neutralité.",
 "verdict_en": "Neutral on the available data, which are sparse: a single randomized trial measured anastrozole pharmacokinetics alongside vitamin D3. Absence of data is not proof of neutrality.",
 "mechanism_fr": "Aucun mécanisme d'interaction pharmacocinétique n'est établi chez l'humain. Des données précliniques (cellules, souris) avec des analogues actifs de la vitamine D (pas la D3 orale) suggèrent une réduction de l'expression de l'aromatase et une potentialisation de l'effet de l'anastrozole ; ce n'est pas démontré chez l'humain.",
 "mechanism_en": "No pharmacokinetic interaction mechanism is established in humans. Preclinical data (cells, mice) with active vitamin D analogs (not oral D3) suggest reduced aromatase expression and potentiation of anastrozole's effect; this is not shown in humans.",
 "clinical_evidence_fr": "Essai randomisé en double aveugle (PMID 26868123, 116 femmes sous inhibiteur de l'aromatase avec douleurs musculo-squelettiques) : 4000 UI/j de D3 vs 600 UI/j pendant 6 mois, sans différence sur les symptômes, les hormones reproductives, les événements indésirables ni la pharmacocinétique à l'état d'équilibre de l'anastrozole et du létrozole. Étude cas-témoins de MA.27 (PMID 29128193) : les niveaux de vitamine D n'étaient pas significativement associés aux arthralgies sous inhibiteur de l'aromatase. Revue systématique (PMID 35279360) : résultats mitigés sur la douleur liée aux traitements du cancer (6 essais sur 9 positifs), hétérogènes et non spécifiques à l'anastrozole. Aucune donnée n'a été lue ici sur l'efficacité anticancéreuse de l'anastrozole selon le statut en vitamine D.",
 "clinical_evidence_en": "Randomized double-blind trial (PMID 26868123, 116 women on aromatase inhibitors with musculoskeletal symptoms): 4000 IU/day D3 vs 600 IU/day for 6 months, with no difference in symptoms, reproductive hormones, adverse events, or steady-state pharmacokinetics of anastrozole and letrozole. MA.27 nested case-control study (PMID 29128193): vitamin D levels were not significantly associated with aromatase-inhibitor arthralgia. Systematic review (PMID 35279360): mixed results on cancer-treatment-related pain (6 of 9 trials positive), heterogeneous and not specific to anastrozole. No data were read here on anastrozole's anticancer efficacy by vitamin D status.",
 "guidance_fr": "Anastrozole est un médicament sur ordonnance : toute association avec un complément de vitamine D est à discuter avec le médecin ou le pharmacien (statut en vitamine D, santé osseuse, calcémie). Ce rapport ne donne aucun conseil de dose personnel ; les doses citées sont celles observées dans les essais.",
 "guidance_en": "Anastrozole is a prescription drug: any vitamin D supplement alongside it should be discussed with the prescribing doctor or pharmacist (vitamin D status, bone health, calcium). This report gives no personal dosing advice; doses cited are those observed in trials.",
 "pmids": [
  "26868123",
  "29128193",
  "35279360",
  "33803480"
 ],
 "refs": [
  {
   "label": "PMID 26868123",
   "url": "https://pubmed.ncbi.nlm.nih.gov/26868123/"
  },
  {
   "label": "PMID 29128193",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29128193/"
  },
  {
   "label": "PMID 35279360",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35279360/"
  },
  {
   "label": "PMID 33803480",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33803480/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.