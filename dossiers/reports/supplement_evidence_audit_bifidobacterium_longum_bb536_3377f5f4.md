<!-- task_key=supplement_evidence_audit:bifidobacterium_longum_bb536 | type=supplement_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : Bifidobacterium longum BB536 (complément OTC, rx:false)

**Verdict : TIER_3.** Souche probiotique avec quelques essais randomisés chez l'humain, mais petits, courts, souvent liés au fabricant (Morinaga), et centrés sur le transit et des marqueurs biologiques plutôt que sur le vieillissement.

## Sources lues (résumés PubMed)
- **36216361** : RCT, 80 adultes âgés constipés, BB536 5×10^10 UFC/jour jusqu'à 4 semaines. Critère principal non significatif (P=0,074) ; fréquence des selles améliorée (P=0,008) ; peu d'événements indésirables liés au probiotique.
- **38542727** : RCT, 100 adultes (IMC 23-30), BB536 1×10^10 + B. breve MCC1274 5×10^9 UFC pendant 16 semaines : baisse de la surface de graisse viscérale et des triglycérides vs placebo. Effet de l'association, pas de BB536 seul. Financement Morinaga.
- **38201872** : RCT, 97 adultes sains, 1×10^10 UFC/jour 4 semaines : CD86 plus élevé sur les pDC. Critère biologique ; auteurs employés par Morinaga.
- **36792187** : RCT pilote, 12 patients (auto-greffe), synbiotique BB536 + gomme de guar : pas d'infection ni de bactériémie ; résultats exploratoires, effectif minuscule.
- **39218696** : étude observationnelle, 629 adultes ≥65 ans consommant des produits laitiers fonctionnels (BB536 avec lactoferrine et L. paracasei inactivé) : OR 0,48 (IC 0,25-0,93) pour l'incapacité fonctionnelle <75 ans ; OR 0,46 (0,22-0,95) pour le risque de démence ≥75 ans. Produits multi-composants, scores de risque, confusion possible.

## Limites et non vérifié
- Biodisponibilité/premier passage : sans objet pour un probiotique vivant (raisonnement, non sourcé).
- LiverTox, EFSA/NIH : non consultés ; aucune limite supérieure trouvée (non vérifié).
- Risques chez immunodéprimés, cathéter central, nourrissons : mémoire, non vérifié ; des essais néonatals ont été listés mais non lus, donc non cités.
- Les effets sur le vieillissement ne sont pas démontrés ; pas de conseil posologique personnel.

```json
{
 "id": "bifidobacterium_longum_bb536",
 "tier": 3,
 "category": "inflammation",
 "name_fr": "Bifidobacterium longum BB536",
 "name_en": "Bifidobacterium longum BB536",
 "subtitle_fr": "Probiotique intestinal : transit, immunité, données encore modestes",
 "subtitle_en": "Gut probiotic: bowel function, immunity, still modest data",
 "verdict_fr": "Preuves humaines limitées : essais courts, de petite taille, souvent financés ou co-signés par le fabricant. Un essai chez des personnes âgées constipées n'atteint pas son critère principal (P=0,074). Les effets sur le vieillissement lui-même ne sont pas démontrés.",
 "verdict_en": "Limited human evidence: short, small trials, often funded or co-authored by the manufacturer. One trial in constipated older adults missed its primary endpoint (P=0.074). Effects on aging itself are not demonstrated.",
 "profile_fr": "Souche probiotique vivante, étudiée surtout au Japon (transit, immunité, composition corporelle). Cohorte observationnelle de seniors consommant des produits laitiers fonctionnels contenant BB536 : associations avec moins de risque de dépendance ou de démence (OR 0,48 et 0,46), mais produit multi-composants et design non randomisé.",
 "profile_en": "Live probiotic strain studied mostly in Japan (bowel function, immunity, body composition). Observational cohort of older adults consuming BB536-containing functional dairy products: associations with lower risk scores for disability or dementia (OR 0.48 and 0.46), but multi-ingredient products and a non-randomized design.",
 "dose_form_fr": "Doses observées dans les essais : 1×10^10 UFC/jour pendant 4 semaines (immunité), 5×10^10 UFC une fois par jour jusqu'à 4 semaines (constipation du sujet âgé), 1×10^10 UFC de BB536 avec 5×10^9 UFC de B. breve MCC1274 pendant 16 semaines (composition corporelle). Formes : capsules ou produits laitiers fermentés. Pas de recommandation personnelle.",
 "dose_form_en": "Doses seen in trials: 1×10^10 CFU/day for 4 weeks (immunity), 5×10^10 CFU once daily for up to 4 weeks (constipation in older adults), 1×10^10 CFU BB536 plus 5×10^9 CFU B. breve MCC1274 for 16 weeks (body composition). Forms: capsules or fermented dairy products. No personal dosing advice.",
 "safety_fr": "Peu d'événements indésirables liés au probiotique dans l'essai chez le sujet âgé ; aucune infection ni bactériémie dans un petit essai de 12 patients en greffe de cellules souches. Ces effectifs sont trop petits pour exclure des risques rares. Prudence théorique avec un probiotique vivant en cas d'immunodépression sévère, de cathéter central ou de maladie grave (mémoire, non vérifié) : en parler au médecin. Aucune limite supérieure EFSA/NIH pour cette souche trouvée dans cet audit (non vérifié).",
 "safety_en": "Few probiotic-related adverse events in the older-adult trial; no infections or bacteremia in a small 12-patient stem-cell-transplant trial. These sample sizes are too small to rule out rare risks. Theoretical caution with a live probiotic in severe immunosuppression, central venous catheters or critical illness (from memory, not verified): discuss with a doctor. No EFSA/NIH upper limit for this strain was found in this audit (not verified).",
 "human_evidence_fr": "Constipation du sujet âgé (RCT, n=80, âge moyen 77,9 ans) : critère principal non significatif (P=0,074), amélioration de la fréquence des selles (P=0,008). Composition corporelle (RCT, n=100, 16 semaines, association BB536 + MCC1274) : baisse de la graisse viscérale et des triglycérides vs placebo. Immunité (RCT, n=97, 4 semaines) : hausse de CD86 sur les cellules dendritiques plasmacytoïdes, marqueur biologique seulement. Greffe autologue (RCT pilote, n=12) : critère principal (durée de nutrition parentérale) non différencié en médiane ; résultats exploratoires. Aucun critère clinique dur chez l'humain démontré.",
 "human_evidence_en": "Constipation in older adults (RCT, n=80, mean age 77.9 y): primary endpoint not significant (P=0.074), stool frequency subscale improved (P=0.008). Body composition (RCT, n=100, 16 weeks, BB536 plus MCC1274 combination): lower visceral fat and triglycerides vs placebo. Immunity (RCT, n=97, 4 weeks): higher CD86 on plasmacytoid dendritic cells, a biomarker only. Autologous stem-cell transplant (pilot RCT, n=12): primary endpoint (parenteral nutrition duration) similar in medians; exploratory results. No hard clinical outcome demonstrated in humans.",
 "pk_liver_fr": "Probiotique vivant : pas de pharmacocinétique classique, l'effet vient de la survie et de l'action dans le tube digestif, pas d'une absorption systémique. Aucun signal d'hépatotoxicité ni d'interaction médicamenteuse lu dans les sources de cet audit ; LiverTox non consulté (mémoire, non vérifié). Les antibiotiques peuvent réduire la survie de la souche (mémoire, non vérifié).",
 "pk_liver_en": "Live probiotic: no conventional pharmacokinetics; the effect relies on survival and action in the gut rather than systemic absorption. No hepatotoxicity or drug-interaction signal was seen in the sources read for this audit; LiverTox was not consulted (from memory, not verified). Antibiotics may reduce strain survival (from memory, not verified).",
 "pmids": [
  "36216361",
  "38542727",
  "38201872",
  "36792187",
  "39218696"
 ],
 "refs": [
  {
   "label": "PMID 36216361",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36216361/"
  },
  {
   "label": "PMID 38542727",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38542727/"
  },
  {
   "label": "PMID 38201872",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38201872/"
  },
  {
   "label": "PMID 36792187",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36792187/"
  },
  {
   "label": "PMID 39218696",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39218696/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
