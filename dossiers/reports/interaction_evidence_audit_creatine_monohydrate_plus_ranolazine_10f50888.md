<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ranolazine | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : créatine monohydrate + ranolazine / Creatine monohydrate + ranolazine

## FR
**Constat : aucune donnée humaine directe.** La recherche PubMed « creatine AND ranolazine » renvoie 12 résultats ; aucun titre ne traite de cette association. L'absence de données n'est pas une preuve de neutralité : on ne peut pas conclure que l'association est sans risque.

**Éléments lus (résumés) :**
- PMID 31176593 : la ranolazine figure parmi 14 composés associés à des variations réversibles de la créatininémie et/ou de la clairance de la créatinine chez le sujet sain ; l'étude estime ces variations par inhibition des transporteurs rénaux. Aucune créatine dans ce travail.
- PMID 16153399 : ASC de la ranolazine à l'état d'équilibre 1,72 (IC90 1,07-2,76), 1,80 et 1,97 fois celle des sujets sains en insuffisance rénale légère, modérée, sévère (n=8 sains, 21 atteints).

**Raisonnement (théorique) :** les deux agents peuvent modifier la créatininémie sans changer le débit de filtration réel ; l'effet de la créatine est de mémoire, non vérifié. Le risque est surtout un biais d'interprétation du bilan rénal, et la ranolazine s'accumule en insuffisance rénale.

**Type : CAUTION, sévérité 1 (faible, théorique).** Discussion avec le médecin ou le pharmacien ; pas de conseil posologique personnel.

**Non vérifié / non lu :** effet de la créatine sur la créatininémie (aucun PMID lu), tout essai de l'association.

```json
{
 "id": "creatine_monohydrate_plus_ranolazine",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Ranolazine",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Créatine monohydrate + ranolazine",
 "name_en": "Creatine monohydrate + ranolazine",
 "subtitle_fr": "Aucune donnée directe ; interférence possible avec le suivi rénal",
 "subtitle_en": "No direct data; possible interference with renal monitoring",
 "verdict_fr": "Aucune étude humaine n'a évalué cette association. L'absence de données n'est pas une preuve d'innocuité. Prudence de faible niveau, surtout si la fonction rénale est réduite.",
 "verdict_en": "No human study has evaluated this combination. Absence of data is not evidence of safety. Low-level caution, especially if kidney function is reduced.",
 "mechanism_fr": "Pas d'interaction pharmacocinétique directe documentée. La ranolazine figure parmi les composés associés à des variations réversibles de la créatininémie par inhibition de transporteurs rénaux (OCT2, MATE), ce qui peut fausser l'estimation de la fonction rénale (PMID 31176593). La créatine alimentaire peut aussi modifier la créatininémie (mémoire, non vérifié). L'exposition à la ranolazine augmente en cas d'insuffisance rénale (PMID 16153399).",
 "mechanism_en": "No direct pharmacokinetic interaction is documented. Ranolazine is among compounds linked to reversible changes in serum creatinine through renal transporter inhibition (OCT2, MATE), which can distort kidney function estimates (PMID 31176593). Supplemental creatine may also alter serum creatinine (memory, not verified). Ranolazine exposure rises in renal impairment (PMID 16153399).",
 "clinical_evidence_fr": "Recherche PubMed « creatine AND ranolazine » : 12 résultats, aucun ne porte sur cette association (titres examinés). PMID 31176593 : modélisation chez le sujet sain, pas d'essai créatine. PMID 16153399 : ASC de la ranolazine à l'état d'équilibre 1,72 à 1,97 fois celle des sujets sains selon la sévérité de l'insuffisance rénale (n=8 sains, n=21 atteints).",
 "clinical_evidence_en": "PubMed search 'creatine AND ranolazine': 12 results, none about this combination (titles reviewed). PMID 31176593: modelling in healthy subjects, no creatine trial. PMID 16153399: steady-state ranolazine AUC was 1.72 to 1.97 times that of healthy subjects depending on renal impairment severity (n=8 healthy, n=21 impaired).",
 "guidance_fr": "Discuter avec le médecin ou le pharmacien avant d'associer un complément de créatine à la ranolazine, surtout en cas de maladie rénale, et le signaler lors d'un bilan rénal afin d'interpréter correctement la créatinine.",
 "guidance_en": "Discuss with a doctor or pharmacist before combining a creatine supplement with ranolazine, especially with kidney disease, and mention it at kidney tests so creatinine is interpreted correctly.",
 "pmids": [
  "31176593",
  "16153399"
 ],
 "refs": [
  {
   "label": "31176593",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31176593/"
  },
  {
   "label": "16153399",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16153399/"
  }
 ]
}
```

## EN
**Finding: no direct human data.** PubMed search 'creatine AND ranolazine' returns 12 results; no title addresses this combination. Absence of data is not evidence of neutrality: safety cannot be concluded.

**Read (abstracts):** PMID 31176593 lists ranolazine among 14 compounds linked to reversible changes in serum creatinine and/or creatinine clearance in healthy subjects, estimated via renal transporter inhibition; no creatine. PMID 16153399: steady-state ranolazine AUC 1.72 (90% CI 1.07-2.76), 1.80 and 1.97 times healthy values in mild, moderate and severe renal impairment (n=8 healthy, 21 impaired).

**Reasoning (theoretical):** both agents may shift serum creatinine without changing true filtration (creatine effect from memory, not verified). Main concern is misreading kidney tests; ranolazine accumulates in renal impairment.

**Type: CAUTION, severity 1 (low, theoretical).** Doctor/pharmacist discussion; no personal dosing advice.

**Not verified:** creatine's effect on serum creatinine (no PMID read), any trial of the combination.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
