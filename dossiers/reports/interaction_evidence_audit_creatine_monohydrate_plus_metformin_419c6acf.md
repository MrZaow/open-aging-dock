<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_metformin | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Créatine monohydrate + metformine

## Verdict : CAUTION (sévérité 2)
Aucune interaction nocive n'a été démontrée dans les sources lues, mais aucun essai trouvé n'a été conçu pour tester cette association. **L'absence de données n'est pas une preuve de neutralité / absence of data is not evidence of neutrality.** La prudence vient surtout de la surveillance rénale : c'est un raisonnement de précaution, pas un dommage observé.

## Preuves humaines
- **Essai croisé, diabète de type 2 récemment détecté** (PMID 20003839) : créatine 2 × 3 g/j et metformine 2 × 500 mg/j, cinq jours chacune, séparées par deux jours d'arrêt. Baisse de la glycémie comparable, insuline, peptide C et HbA1c inchangés, lactate jamais au-dessus de la limite de référence. Les deux produits n'étaient **pas pris ensemble** : cet essai ne renseigne pas sur l'interaction.
- **Essai randomisé en double aveugle contre placebo, 12 semaines, avec exercice** (PMID 20881878) : créatine 5 g/j, 25 patients analysés. HbA1c 7,4 à 6,4 % (créatine) contre 7,5 à 7,6 % (placebo), p = 0,004. Effets indésirables comparables.
- **Co-prise probable mais non quantifiée** : le registre NCT00992043, cité par la publication rénale du même groupe (PMID 20976468), réservait l'inclusion à des utilisateurs de metformine et/ou de sulfamide, sans insuline. Les résumés ne disent pas combien prenaient de la metformine et ne donnent pas d'analyse dans ce sous-groupe. Le registre annonce aussi une HbA1c d'entrée supérieure à 9 %, qui ne concorde pas avec les moyennes publiées (environ 7,4-7,5 %) ; cet écart n'est pas élucidé.
- **Fonction rénale dans le diabète de type 2** (PMID 20976468) : à 12 semaines, pas de différence significative de clairance au 51Cr-EDTA ; clairance de la créatinine, urée, protéinurie et albuminurie inchangées. Effectif faible, intervalle de confiance large.
- **Revue systématique** (PMID 34931982) : trois essais, 87 participants, certitude faible. Baisse de glycémie et d'HbA1c contre placebo, pas de différence contre metformine ou glibenclamide, pas d'effet indésirable majeur rapporté.

## Créatinine et fonction rénale
- Une méta-analyse d'essais randomisés (PMID 42035842) trouve une hausse de la créatininémie de 0,13 mg/dL (IC 95 % 0,07-0,18), sans différence significative d'urée ni de DFG estimé (-5,2 mL/min/1,73 m² ; IC -15,0 à 4,6). Ses auteurs demandent des essais de plus d'un an.
- Une autre (PMID 41199218) conclut aussi à une hausse modeste de la créatinine sans changement significatif du DFG.
- Ces méta-analyses ne portent pas spécifiquement sur des personnes sous metformine.
- L'étiquette américaine de la metformine contre-indique le médicament si le DFG estimé est inférieur à 30 mL/min/1,73 m² et cite l'atteinte rénale parmi les facteurs de risque d'acidose lactique. Dans les rubriques « contre-indications » et « interactions » lues, la créatine n'apparaît pas, ce qui ne prouve pas l'innocuité.
- Inférence (non testée) : une créatininémie relevée par la créatine pourrait faire sous-estimer le DFG et peser à tort sur une décision concernant la metformine, ou à l'inverse faire attribuer au complément une vraie baisse de la fonction rénale.
- Point annexe, étude de laboratoire (PMID 41019291) : la metformine peut interférer avec le dosage enzymatique de la créatinine **urinaire** (valeurs faussement basses possibles). Ce résumé porte sur l'urine, pas sur le sang, et n'étudie pas une supplémentation en créatine.

## Cadre de discussion avec le médecin
Signaler la créatine avant les bilans ; faire réévaluer en cas de maladie rénale connue, de grand âge, ou de maladie aiguë. Les doses citées sont celles des essais, pas un conseil personnel. La créatine ne remplace pas un antidiabétique.

## Limites
Essais petits et courts, surtout un même groupe de recherche pour les résultats contre placebo. Aucune étude pharmacocinétique de l'association n'a été repérée dans les recherches PubMed effectuées (non exhaustives). Les textes intégraux des essais n'ont pas été lus. ClinicalTrials.gov : la recherche « creatine AND metformin » par intervention n'a retourné aucune étude.

```json
{
 "id": "creatine_monohydrate_plus_metformin",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Metformin",
 "interaction_type": "CAUTION",
 "severity": 2,
 "name_fr": "Créatine monohydrate + metformine",
 "name_en": "Creatine monohydrate + metformin",
 "subtitle_fr": "Pas d'interaction nocive démontrée, mais créatininémie à interpréter avec prudence",
 "subtitle_en": "No demonstrated harmful interaction, but interpret serum creatinine with care",
 "verdict_fr": "Prudence : aucun essai n'a été conçu pour tester cette association. L'absence de données n'est pas une preuve de neutralité. La créatine peut élever la créatininémie, mesure qui sert à surveiller la fonction rénale sous metformine.",
 "verdict_en": "Caution: no trial was designed to test this combination. Absence of data is not evidence of neutrality. Creatine can raise serum creatinine, the measurement used to monitor kidney function during metformin therapy.",
 "mechanism_fr": "Glycémie : dans le diabète de type 2, la créatine associée à l'exercice a été liée à une hausse de la translocation de GLUT-4 ; un effet additif avec la metformine n'a pas été démontré. Rein : la créatine est liée à une hausse de la créatininémie sans différence significative du DFG estimé dans une méta-analyse, ce qui peut fausser l'interprétation d'un bilan.",
 "mechanism_en": "Glucose: in type 2 diabetes, creatine plus exercise was linked to increased GLUT-4 translocation; an additive effect with metformin has not been shown. Kidney: creatine is linked to higher serum creatinine without a significant difference in estimated GFR in a meta-analysis, which can confuse the reading of a blood test.",
 "clinical_evidence_fr": "Essai randomisé contre placebo de 12 semaines (25 patients analysés, tous avec exercice) : HbA1c 7,4 à 6,4 % sous créatine contre 7,5 à 7,6 % sous placebo. Un registre d'essai du même groupe, rattaché à la publication rénale, limitait l'inclusion aux utilisateurs de metformine et/ou de sulfamide ; la part sous metformine n'est pas donnée dans le résumé. Un essai croisé court a comparé créatine et metformine prises séparément, pas ensemble. L'absence de données n'est pas une preuve de neutralité.",
 "clinical_evidence_en": "A 12-week randomized placebo-controlled trial (25 patients analysed, all exercising): HbA1c went from 7.4 to 6.4% on creatine versus 7.5 to 7.6% on placebo. A trial registry entry from the same group, linked to the kidney publication, limited enrolment to metformin and/or sulfonylurea users; the share on metformin is not given in the abstract. A short crossover trial compared creatine and metformin taken separately, not together. Absence of data is not evidence of neutrality.",
 "guidance_fr": "À discuter avec le médecin avant de prendre de la créatine sous metformine : signaler la prise lors des bilans, faire interpréter la créatininémie et le DFG estimé en conséquence, surtout en cas de maladie rénale. Ne pas modifier le traitement sans avis médical ; la créatine ne remplace pas la metformine.",
 "guidance_en": "Discuss with a doctor before taking creatine while on metformin: mention it at every blood test so serum creatinine and estimated GFR are read accordingly, especially with kidney disease. Do not change treatment without medical advice; creatine does not replace metformin.",
 "pmids": [
  "20003839",
  "20881878",
  "20976468",
  "34931982",
  "42035842",
  "41199218",
  "41019291"
 ],
 "refs": [
  {
   "label": "20003839",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20003839/"
  },
  {
   "label": "20881878",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20881878/"
  },
  {
   "label": "20976468",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20976468/"
  },
  {
   "label": "34931982",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34931982/"
  },
  {
   "label": "42035842",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
  },
  {
   "label": "41199218",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
  },
  {
   "label": "41019291",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41019291/"
  },
  {
   "label": "NCT00992043",
   "url": "https://clinicaltrials.gov/study/NCT00992043"
  },
  {
   "label": "drugInfo.cfm?setid=011de1a5-1ac0-4831-9e8d-26ec79ba2205",
   "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=011de1a5-1ac0-4831-9e8d-26ec79ba2205"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.