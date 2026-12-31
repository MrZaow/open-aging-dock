<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_pentoxifylline | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : créatine monohydrate + pentoxifylline / Creatine monohydrate + pentoxifylline

**Type d'interaction / Interaction type : CAUTION (sévérité 1)**

## FR
**Constat principal : il n'existe aucune donnée clinique sur cette association.** Les recherches PubMed (créatine et pentoxifylline dans titres/résumés, puis créatine et fonction rénale) n'ont renvoyé aucun essai, cas clinique ou étude de pharmacocinétique humaine combinant les deux. Les rares résultats ressortent de « créatine kinase » (modèles animaux, sperme) et ne concernent pas la créatine alimentaire. **L'absence de données n'est pas une preuve de neutralité** : l'association est simplement non étudiée, d'où un classement en prudence de niveau 1 et non « NEUTRAL ».

Données indirectes lues (résumés) :
- PMID 41199218 : méta-analyse de 12 études (177 participants créatine, 263 témoins) : hausse faible de la créatininémie (différence moyenne 0,07 µmol/L, IC95 % 0,01-0,12), non significative sur 1 à 12 semaines, sans changement significatif du DFG. Les auteurs l'interprètent comme une hausse modeste et transitoire, sans atteinte rénale.
- PMID 31375416 : méta-analyse (6 études quantitatives) concluant à l'absence d'atteinte rénale aux doses et durées étudiées ; le résumé affirme « pas de variation significative » de la créatinine alors qu'il donne une différence standardisée de 0,48 (p = 0,001) : incohérence signalée, donc source à utiliser avec réserve.

Point théorique (non démontré) : la hausse de la créatininémie liée à la créatine peut compliquer l'interprétation d'un bilan rénal. Que l'usage de la pentoxifylline dépende de la fonction rénale relève de la mémoire, non vérifié ici. Aucune donnée lue sur un risque hémorragique lié à la créatine.

Non lu / limites : étiquette (notice) de la pentoxifylline non consultée ; aucune base d'interactions consultée ; recherche limitée à PubMed.

Cadrage : pentoxifylline = médicament sur ordonnance ; toute question sur l'association se discute avec le médecin ou le pharmacien.

## EN
**Main finding: there is no clinical data on this combination.** PubMed searches (creatine and pentoxifylline in titles/abstracts, then creatine and kidney function) returned no trial, case report or human pharmacokinetic study combining the two. The few hits relate to "creatine kinase" (animal models, semen), not dietary creatine. **Absence of data is not proof of neutrality**: the combination is simply unstudied, hence a level-1 caution rather than "NEUTRAL".

Indirect data read (abstracts):
- PMID 41199218: meta-analysis of 12 studies (177 creatine, 263 controls): small rise in serum creatinine (mean difference 0.07 µmol/L, 95% CI 0.01-0.12), not significant at 1-12 weeks, no significant GFR change. Authors read it as a modest, transient rise without kidney impairment.
- PMID 31375416: meta-analysis (6 quantitative studies) concluding no renal damage at the doses and durations studied; its abstract says creatinine did "not significantly" change while reporting a standardized difference of 0.48 (p = 0.001): an inconsistency, so use with reserve.

Theoretical point (not demonstrated): the creatine-related rise in serum creatinine can complicate reading a kidney panel. That pentoxifylline use depends on kidney function is from memory, not verified here. No data read on a bleeding risk linked to creatine.

Not read / limits: the pentoxifylline label was not consulted; no interaction database consulted; search limited to PubMed.

Framing: pentoxifylline is a prescription drug; any question about the combination is for the doctor or pharmacist.

```json
{
 "id": "creatine_monohydrate_plus_pentoxifylline",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Pentoxifylline",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Créatine monohydrate + pentoxifylline",
 "name_en": "Creatine monohydrate + pentoxifylline",
 "subtitle_fr": "Aucune donnée clinique sur l'association : l'absence de données n'est pas une preuve d'innocuité",
 "subtitle_en": "No clinical data on the combination: absence of data is not proof of safety",
 "verdict_fr": "Aucun essai ni rapport clinique humain sur l'association n'a été trouvé dans PubMed. Il ne faut pas en conclure qu'elle est neutre : on ne sait simplement pas. Classée en prudence de niveau 1, pour discussion avec le médecin (pentoxifylline = médicament sur ordonnance).",
 "verdict_en": "No human trial or clinical report of the combination was found in PubMed. This must not be read as neutral: it is simply unknown. Classed as level-1 caution, to discuss with the prescriber (pentoxifylline is a prescription drug).",
 "mechanism_fr": "Aucun mécanisme d'interaction direct n'est établi dans les sources lues. Seul point théorique : la créatine augmente modestement la créatininémie, sans atteinte rénale démontrée, ce qui peut brouiller l'interprétation d'un bilan rénal chez une personne sous médicament à surveiller selon la fonction rénale (point de mémoire, non vérifié pour la pentoxifylline).",
 "mechanism_en": "No direct interaction mechanism is established in the sources read. The only theoretical point: creatine modestly raises serum creatinine without demonstrated kidney damage, which may blur the reading of a kidney panel in someone taking a drug whose use depends on kidney function (from memory for pentoxifylline, not verified).",
 "clinical_evidence_fr": "Recherches PubMed (créatine + pentoxifylline, titres/résumés) : les résultats portent sur la créatine kinase (modèles animaux, sperme), aucun sur la créatine alimentaire associée à la pentoxifylline chez l'humain. Méta-analyse de 12 études (440 participants) : la créatine augmente faiblement la créatininémie (différence moyenne 0,07 µmol/L) sans changement significatif du DFG (PMID 41199218). Une méta-analyse antérieure conclut à l'absence d'atteinte rénale aux doses et durées étudiées (PMID 31375416), mais son résumé présente une incohérence interne sur la créatinine.",
 "clinical_evidence_en": "PubMed searches (creatine + pentoxifylline, titles/abstracts): hits concern creatine kinase (animal models, semen), none concern dietary creatine combined with pentoxifylline in humans. A meta-analysis of 12 studies (440 participants) found a small rise in serum creatinine (mean difference 0.07 µmol/L) with no significant change in GFR (PMID 41199218). An earlier meta-analysis concluded no renal damage at the doses and durations studied (PMID 31375416), but its abstract is internally inconsistent on creatinine.",
 "guidance_fr": "Si vous prenez de la pentoxifylline sur ordonnance, parlez de la créatine à votre médecin ou pharmacien, surtout en cas de problème rénal ou de bilans sanguins réguliers, et signalez-la avant une prise de sang. Ne modifiez pas un traitement sans avis médical.",
 "guidance_en": "If you take pentoxifylline by prescription, tell your doctor or pharmacist about creatine, especially with kidney problems or regular blood tests, and mention it before a blood draw. Do not change a prescribed treatment without medical advice.",
 "pmids": [
  "41199218",
  "31375416"
 ],
 "refs": [
  {
   "label": "PubMed 41199218",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
  },
  {
   "label": "PubMed 31375416",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31375416/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.