<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_pirfenidone | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Creatine monohydrate + pirfenidone — audit / Audit des preuves

## FR
**Type : NEUTRAL (provisoire), gravité 1.** Aucune étude humaine sur l'association (PubMed « creatine AND pirfenidone » : 1 résultat, sans rapport, PMID 31452347). **L'absence de données n'est pas une preuve de neutralité** : le classement NEUTRAL signifie « aucune interaction documentée dans les sources lues », pas « absence démontrée ».

- Créatine en BPCO (PMID 20497386) : 4 essais, n=151, pas d'effet sur exercice, force, qualité de vie ; bien tolérée. Aucune donnée en fibrose pulmonaire.
- Fonction rénale (PMID 43050022) : la créatine élève la créatinine de 12,1 µmol/L (IC 95 % 8,4-15,8) ; preuves de certitude faible à très faible ; innocuité rénale non établie. Peut brouiller le DFG estimé par la créatinine.
- Pirfenidone et rein (PMID 39694267) : dose unique 400 mg, n=20, MRC G2/G3a, pharmacocinétique non modifiée par la fonction rénale.
- Non vérifié : interactions métaboliques (ex. CYP1A2) de la pirfenidone avec la créatine, non trouvées dans PubMed ; informations d'étiquetage non lues.

Pirfenidone = médicament : discussion avec le médecin uniquement, aucun régime recommandé.

## EN
**Type: NEUTRAL (provisional), severity 1.** No human study of the combination (PubMed “creatine AND pirfenidone”: 1 unrelated hit, PMID 31452347). **Absence of data is not evidence of neutrality**: NEUTRAL here means “no documented interaction in the sources read”, not “shown absent”.

- Creatine in COPD (PMID 20497386): 4 trials, n=151, no effect on exercise, strength or quality of life; well tolerated. No data in pulmonary fibrosis.
- Kidney function (PMID 43050022): creatine raises creatinine by 12.1 µmol/L (95% CI 8.4-15.8); low to very low certainty; renal safety not established. May confound creatinine-based eGFR.
- Pirfenidone and kidney (PMID 39694267): single 400 mg dose, n=20, CKD G2/G3a, PK not affected by renal function.
- Not verified: metabolic interactions (e.g. CYP1A2) between pirfenidone and creatine were not found in PubMed; labeling not read.

Pirfenidone is a prescription drug: discuss with the physician; no regimen recommended.

```json
{
 "id": "creatine_monohydrate_plus_pirfenidone",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Pirfenidone",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + Pirfenidone",
 "name_en": "Creatine Monohydrate + Pirfenidone",
 "subtitle_fr": "Aucune donnée directe ; pas d'interaction connue dans les sources lues",
 "subtitle_en": "No direct data; no known interaction in the sources read",
 "verdict_fr": "Aucune étude humaine n'a évalué cette association. Classée NEUTRE par défaut, ce qui ne prouve pas l'absence d'interaction : l'absence de données n'est pas une preuve de neutralité. À discuter avec le médecin qui prescrit la pirfenidone.",
 "verdict_en": "No human study has evaluated this combination. Classified NEUTRAL by default, which does not prove there is no interaction: absence of data is not evidence of neutrality. To be discussed with the physician prescribing pirfenidone.",
 "mechanism_fr": "Aucun mécanisme d'interaction n'a été trouvé dans les sources lues. Point à garder en tête : la créatine élève la créatinine sérique (+12,1 µmol/L, IC 95 % 8,4-15,8, essais chez adultes sains), ce qui peut fausser l'estimation du DFG fondée sur la créatinine ; la pharmacocinétique d'une dose unique de pirfenidone n'a pas différé selon la fonction rénale (MRC G2/G3a, n=20).",
 "mechanism_en": "No interaction mechanism was found in the sources read. One point to keep in mind: creatine raises serum creatinine (+12.1 µmol/L, 95% CI 8.4-15.8, trials in healthy adults), which can distort creatinine-based GFR estimates; single-dose pirfenidone pharmacokinetics did not differ by renal function (CKD G2/G3a, n=20).",
 "clinical_evidence_fr": "La recherche PubMed « creatine AND pirfenidone » ne renvoie qu'un cas clinique sans rapport (la créatine kinase y est un marqueur de dermatomyosite, PMID 31452347). Chez des patients BPCO en réhabilitation (4 essais, n=151), la créatine n'a amélioré ni capacité d'exercice, ni force, ni qualité de vie, et paraissait bien tolérée (PMID 20497386) ; aucune donnée sur la fibrose pulmonaire. La méta-analyse sur la fonction rénale (adultes sains) conclut à des preuves compatibles avec l'absence d'effet mais de certitude faible, sans établir l'innocuité rénale (PMID 43050022). Résumés lus uniquement, pas les textes complets.",
 "clinical_evidence_en": "A PubMed search for “creatine AND pirfenidone” returns only an unrelated case report (creatine kinase is a dermatomyositis marker there, PMID 31452347). In COPD patients in pulmonary rehabilitation (4 trials, n=151), creatine improved neither exercise capacity, strength nor quality of life, and appeared well tolerated (PMID 20497386); no data in pulmonary fibrosis. The kidney-function meta-analysis (healthy adults) found evidence compatible with no effect but of low certainty, without establishing renal safety (PMID 43050022). Abstracts only were read, not full texts.",
 "guidance_fr": "Pirfenidone : médicament sur ordonnance. Toute prise de créatine par un patient sous pirfenidone est à discuter avec le médecin, notamment pour l'interprétation de la créatinine et du DFG et pour la surveillance habituelle du traitement. Aucun régime n'est recommandé ici.",
 "guidance_en": "Pirfenidone is a prescription drug. Any creatine use by a patient taking pirfenidone should be discussed with the physician, notably for interpreting creatinine and GFR and for routine treatment monitoring. No regimen is recommended here.",
 "pmids": [
  "31452347",
  "20497386",
  "43050022",
  "39694267"
 ],
 "refs": [
  {
   "label": "31452347",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31452347/"
  },
  {
   "label": "20497386",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20497386/"
  },
  {
   "label": "43050022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43050022/"
  },
  {
   "label": "39694267",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39694267/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
