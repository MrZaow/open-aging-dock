<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_amantadine | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Créatine monohydrate + amantadine : audit des preuves / evidence audit

## Résumé (FR)
Aucune étude humaine sur l'association n'a été trouvée dans PubMed (recherche « creatine AND amantadine » : 40 résultats, aucun sur l'association ; les titres des 20 premiers ont été vérifiés, aucun ne la testait). **L'absence de données n'est pas une preuve de neutralité.** Classement : CAUTION, sévérité 1, fondé sur un point théorique seulement.

## Summary (EN)
No human study of the combination was found in PubMed (search "creatine AND amantadine": 40 hits, none on the combination; titles of the first 20 were checked, none tested it). **Absence of data is not evidence of neutrality.** Classification: CAUTION, severity 1, based on a theoretical point only.

## Ce que disent les sources / What the sources say
- **PMID 25668262** (essai randomisé, 1741 patients parkinsoniens précoces et traités, créatine 10 g/j, ≥5 ans) : arrêt pour futilité, pas d'amélioration clinique (P = 0,45), pas de différence détectable des événements indésirables. L'amantadine n'est pas analysée séparément (résumé).
- **PMID 22815556** (recommandation AAN 2012, chorée de Huntington) : amantadine 300-400 mg/j parmi les options (niveau B) ; créatine : on peut choisir de ne pas la prescrire (niveau C). Aucune évaluation de l'association.
- **PMID 43050022** (méta-analyse, 12 essais, adultes sains) : créatine +12,10 µmol/L de créatinine sérique (IC 95 % 8,42-15,79) ; certitude faible à très faible ; un seul essai avec filtration indépendante de la créatinine, sans changement ; les auteurs disent que cela ne démontre pas l'innocuité rénale.
- **PMID 32670557** (essai randomisé, 36 hommes sains, 3 ou 5 g/j, 35 jours) : créatinine en hausse et eGFR en baisse dans les groupes créatine mais dans les normes ; pas de différence entre groupes, y compris KIM-1 et MCP-1.
- **PMID 17575316** (180 résidents âgés) : la formule de DFG (MDRD vs Cockcroft-Gault) change l'éligibilité à une réduction de dose d'amantadine (20 % de moins avec MDRD). L'étude ne concerne pas la créatine.

## Raisonnement / Reasoning
Le lien est une inférence de notre part, non démontrée : créatine -> créatinine plus haute -> DFG estimé plus bas (ou plus de variabilité) -> choix de dose d'amantadine. Le sens du biais n'a pas été testé chez des patients sous amantadine. Aucun signal de sécurité, aucun mécanisme pharmacodynamique direct n'a été lu.

This link is our own inference, not demonstrated: creatine -> higher creatinine -> lower estimated GFR (or more variability) -> amantadine dose choice. It was not tested in patients on amantadine. No safety signal and no direct pharmacodynamic mechanism was found in what was read.

## Non vérifié / Not verified
- Texte intégral des articles non lu (résumés PubMed seulement). Full texts not read.
- Autres bases (Embase, notices de médicament) non consultées. Other databases and drug labels not consulted.
- Pas d'étude chez les patients sous amantadine et créatine, ni de données sur d'autres effets (neurologiques, hydratation). No data on other effects.

## Conduite à tenir / Guidance
Amantadine est un médicament sur ordonnance : en parler au médecin ou au pharmacien avant d'ajouter de la créatine, surtout si fonction rénale réduite ou âge avancé, et signaler la créatine avant un bilan rénal. Pas de conseil posologique personnel.
Amantadine is prescription-only: discuss with the physician or pharmacist before adding creatine, especially with reduced kidney function or older age, and mention creatine before kidney tests. No personal dosing advice.

## Bloc JSON
```json
{
 "id": "creatine_monohydrate_plus_amantadine",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Amantadine",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Créatine monohydrate + amantadine",
 "name_en": "Creatine monohydrate + amantadine",
 "subtitle_fr": "Aucune étude directe ; seul point théorique : la créatinine sérique",
 "subtitle_en": "No direct study; only a theoretical point: serum creatinine",
 "verdict_fr": "Aucune étude humaine n'a testé cette association : l'absence de données n'est pas une preuve d'innocuité. Seul un point indirect est plausible : la créatine élève la créatinine sérique sans preuve de lésion rénale, et l'amantadine est éliminée par le rein et dosée selon la fonction rénale. Sévérité 1 (théorique).",
 "verdict_en": "No human study has tested this combination: absence of data is not proof of safety. Only an indirect point is plausible: creatine raises serum creatinine without proven kidney harm, and amantadine is cleared by the kidney and dosed by renal function. Severity 1 (theoretical).",
 "mechanism_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée dans les sources lues. Hypothèse (non testée) : la créatine augmente la créatinine sérique (environ +12 µmol/L dans une méta-analyse d'adultes sains), ce qui peut faire sous-estimer le débit de filtration estimé ; or la posologie de l'amantadine est ajustée sur des estimations de DFG, qui diffèrent selon la formule utilisée chez le sujet âgé.",
 "mechanism_en": "No direct pharmacokinetic or pharmacodynamic interaction is documented in the sources read. Untested hypothesis: creatine raises serum creatinine (about +12 µmol/L in a meta-analysis of healthy adults), which can lead to underestimating the estimated filtration rate; amantadine dosing is adjusted on GFR estimates, which differ by formula in older people.",
 "clinical_evidence_fr": "Recherche PubMed (créatine + amantadine) : aucun essai ni série de cas sur l'association. Indirect : essai NET-PD LS-1 (1741 patients parkinsoniens traités, créatine 10 g/j, arrêté pour futilité, pas de différence d'événements indésirables) ; la plupart des participants prenaient des traitements dopaminergiques, l'amantadine n'est pas analysée à part. Recommandation AAN 2012 sur la chorée de Huntington : amantadine possible, créatine non recommandée (niveau C). Méta-analyse 2026 : créatinine +12,10 µmol/L, certitude faible à très faible, un seul essai avec filtration mesurée indépendamment de la créatinine (sans changement). Étude de 180 résidents âgés : le choix de la formule de DFG modifie l'éligibilité à une réduction de dose d'amantadine.",
 "clinical_evidence_en": "PubMed search (creatine + amantadine): no trial or case series on the combination. Indirect: NET-PD LS-1 (1741 treated Parkinson patients, creatine 10 g/day, stopped for futility, no difference in adverse events); amantadine use was not analysed separately. 2012 AAN guideline on Huntington chorea: amantadine may be prescribed, creatine not recommended (Level C). 2026 meta-analysis: creatinine +12.10 µmol/L, low to very low certainty, only one trial measured filtration independently of creatinine (no change). Study of 180 elderly residents: the GFR formula chosen changes eligibility for amantadine dose reduction.",
 "guidance_fr": "Amantadine : médicament sur ordonnance, à discuter avec le médecin ou le pharmacien avant toute créatine, surtout en cas d'insuffisance rénale ou chez la personne âgée. Signaler la prise de créatine avant un bilan rénal, car elle peut élever la créatinine sans signifier une atteinte rénale. Pas de conseil posologique personnel.",
 "guidance_en": "Amantadine is a prescription drug: discuss with the physician or pharmacist before taking creatine, especially with kidney impairment or in older people. Mention creatine use before kidney tests, as it can raise creatinine without meaning kidney damage. No personal dosing advice.",
 "pmids": [
  "25668262",
  "22815556",
  "43050022",
  "32670557",
  "17575316"
 ],
 "refs": [
  {
   "label": "NET-PD LS-1 creatine in Parkinson disease (JAMA 2015)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25668262/"
  },
  {
   "label": "AAN guideline: pharmacologic treatment of chorea in Huntington disease (2012)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22815556/"
  },
  {
   "label": "Creatine and kidney function in healthy adults, meta-analysis (2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43050022/"
  },
  {
   "label": "Creatine 3 and 5 g/day, renal biomarkers RCT (2020)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32670557/"
  },
  {
   "label": "GFR equations and drug dosing (amantadine) in the elderly (2007)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/17575316/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.