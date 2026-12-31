<!-- task_key=generics_evidence_audit:cinacalcet | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Cinacalcet : audit des preuves humaines (générique Rx)

Résumé pour discussion avec un médecin uniquement ; aucun conseil posologique personnel ni automédication.

## Constat
Le cinacalcet est un calcimimétique indiqué dans l'hyperparathyroïdie. Les sources lues (résumés PubMed) ne montrent aucun bénéfice démontré sur la longévité ou le risque cardiovasculaire.

## Essais clés (résumés lus)
- **PMID 15071126** (Block, NEJM 2004) : deux essais identiques randomisés en double aveugle, hémodialyse, 371 cinacalcet vs 370 placebo, 26 semaines, doses de 30 à 180 mg/j ; 43 % vs 5 % atteignent une PTH ≤250 pg/mL ; PTH moyenne -43 % vs +9 %.
- **PMID 23121374** (EVOLVE, NEJM 2012) : 3883 patients dialysés ; critère composite 48,2 % vs 49,2 %, RR 0,93 (0,85-1,02), p=0,11 ; hypocalcémie et effets digestifs plus fréquents.
- **PMID 15522938** (Peacock, JCEM 2005) : hyperparathyroïdie primaire, n=78 ; normocalcémie 73 % vs 5 % ; densité osseuse inchangée.
- **PMID 19837909** (Peacock, JCEM 2009) : extension ouverte jusqu'à 5,5 ans (n=45) ; calcémie et PTH maintenues, pas d'effet significatif sur la densité osseuse, bien toléré.

## Surveillance et sécurité
Calcémie, PTH, phosphate (suivi à discuter avec le médecin). Hypocalcémie et troubles digestifs documentés (PMID 23121374). QT, interactions CYP, contre-indications détaillées : mémoire, non vérifié.

## Statut hors AMM
Aucun essai de longévité ; toute utilisation à visée de longévité serait hors AMM. Non lu : notice officielle, données de mortalité sous-groupes, analyses post hoc d'EVOLVE.

## Verdict : TIER_4
Mécanisme et efficacité biochimique établis dans leur indication, mais aucune preuve de longévité et critère cardiovasculaire principal négatif.

```json
{
 "id": "cinacalcet",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Cinacalcet",
 "name_en": "Cinacalcet",
 "subtitle_fr": "Calcimimétique de l'hyperparathyroïdie, sans preuve de longévité",
 "subtitle_en": "Calcimimetic for hyperparathyroidism, no longevity evidence",
 "verdict_fr": "Aucune preuve de bénéfice sur la longévité ou la santé cardiovasculaire chez l'humain. L'essai EVOLVE (3883 patients dialysés) n'a pas réduit significativement le critère composite décès/événements cardiovasculaires (risque relatif 0,93 ; IC 95 % 0,85-1,02 ; p=0,11). Médicament sur ordonnance pour une indication précise ; à discuter uniquement avec un médecin.",
 "verdict_en": "No evidence of benefit for longevity or cardiovascular health in humans. The EVOLVE trial (3883 dialysis patients) did not significantly reduce the composite of death or cardiovascular events (relative hazard 0.93; 95% CI 0.85-1.02; P=0.11). Prescription drug for a specific indication; to be discussed with a physician only.",
 "profile_fr": "Générique sur ordonnance (calcimimétique) agissant sur le récepteur sensible au calcium de la parathyroïde. Utilisé pour l'hyperparathyroïdie secondaire (dialyse) et primaire. Hors AMM pour toute indication de longévité (mémoire, non vérifié : statuts d'AMM précis à vérifier auprès de l'agence).",
 "profile_en": "Prescription generic (calcimimetic) acting on the parathyroid calcium-sensing receptor. Used for secondary (dialysis) and primary hyperparathyroidism. Off-label for any longevity use (from memory, not verified: exact labelled indications to be checked with the regulator).",
 "dose_form_fr": "Comprimés oraux. Régimes observés dans les essais uniquement : 30 à 180 mg une fois par jour en titration chez des patients dialysés (PMID 15071126) ; 30 à 50 mg deux fois par jour dans l'hyperparathyroïdie primaire (PMID 15522938). Aucune recommandation personnelle : décision du médecin.",
 "dose_form_en": "Oral tablets. Observed trial regimens only: 30 to 180 mg once daily titrated in dialysis patients (PMID 15071126); 30 to 50 mg twice daily in primary hyperparathyroidism (PMID 15522938). No personal recommendation: physician's decision.",
 "safety_fr": "Dans EVOLVE, l'hypocalcémie et les troubles digestifs étaient significativement plus fréquents sous cinacalcet (PMID 23121374). Suivi biologique à discuter avec le médecin : calcémie, PTH, phosphate. Autres points (QT, interactions CYP, contre-indication en cas d'hypocalcémie) : mémoire, non vérifié. Ne pas utiliser sans prescription ni suivi.",
 "safety_en": "In EVOLVE, hypocalcemia and gastrointestinal adverse events were significantly more frequent with cinacalcet (PMID 23121374). Laboratory monitoring to discuss with the physician: calcium, PTH, phosphate. Other points (QT, CYP interactions, contraindication in hypocalcemia): from memory, not verified. Do not use without prescription and follow-up.",
 "human_evidence_fr": "Deux essais randomisés en hémodialyse (n=741) : 43 % des patients sous cinacalcet atteignent une PTH ≤250 pg/mL contre 5 % sous placebo (PMID 15071126). EVOLVE : critère cardiovasculaire principal non significatif (48,2 % vs 49,2 %) (PMID 23121374). Hyperparathyroïdie primaire (n=78) : normocalcémie chez 73 % vs 5 % (PMID 15522938) ; extension de 4,5 ans sans effet significatif sur la densité osseuse (PMID 19837909). Aucun essai sur la longévité.",
 "human_evidence_en": "Two randomized hemodialysis trials (n=741): 43% of cinacalcet patients reached PTH ≤250 pg/mL versus 5% on placebo (PMID 15071126). EVOLVE: primary cardiovascular endpoint not significant (48.2% vs 49.2%) (PMID 23121374). Primary hyperparathyroidism (n=78): normocalcemia in 73% vs 5% (PMID 15522938); 4.5-year extension with no significant effect on bone mineral density (PMID 19837909). No longevity trials.",
 "pk_liver_fr": "Non établi à partir des sources lues. Métabolisme hépatique par CYP (mémoire, non vérifié) ; interactions et ajustements en insuffisance hépatique à vérifier dans la notice.",
 "pk_liver_en": "Not established from the sources read. Hepatic CYP metabolism (from memory, not verified); interactions and adjustments in hepatic impairment to be checked in the label.",
 "pmids": [
  "15071126",
  "23121374",
  "15522938",
  "19837909"
 ],
 "refs": [
  {
   "label": "Block 2004, NEJM (PMID 15071126)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15071126/"
  },
  {
   "label": "EVOLVE, Chertow 2012, NEJM (PMID 23121374)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23121374/"
  },
  {
   "label": "Peacock 2005, JCEM (PMID 15522938)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15522938/"
  },
  {
   "label": "Peacock 2009, JCEM (PMID 19837909)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19837909/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.