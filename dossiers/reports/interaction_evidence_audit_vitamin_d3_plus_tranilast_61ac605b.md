<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tranilast | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : Vitamine D3 + Tranilast / Vitamin D3 + Tranilast

**Verdict : TIER_4 (données insuffisantes) ; type d'interaction : CAUTION, sévérité 1.**
**Verdict: TIER_4 (insufficient data); interaction type: CAUTION, severity 1.**

## FR
Aucune étude humaine sur l'association n'a été trouvée dans PubMed (recherche tranilast + vitamine D/cholécalciférol/calcitriol : 1 résultat, une revue sans rapport direct, PMID 34915124). **L'absence de données n'est pas une preuve de neutralité** : le classement CAUTION signale un inconnu, pas un danger démontré. Le tranilast est un médicament sur ordonnance ; toute association est à discuter avec le médecin. Données de sécurité du tranilast seul lues : PMID 35578298 (bras unique, 18 patients, pas d'événement grave lié sauf diarrhée) et PMID 41424372 (randomisé, rosacée, 12 semaines, pas d'événement grave). Non lu / non vérifié : monographies, données japonaises du produit, interactions pharmacocinétiques (mémoire, non vérifié : aucune).

## EN
No human study of the combination was found in PubMed (tranilast + vitamin D/cholecalciferol/calcitriol: 1 hit, an unrelated review, PMID 34915124). **Absence of data is not evidence of neutrality**: CAUTION flags an unknown, not a demonstrated hazard. Tranilast is a prescription drug; any combination should be discussed with a physician. Tranilast-alone safety read: PMID 35578298 (single-arm, 18 patients, no serious related events except diarrhea) and PMID 41424372 (randomized, rosacea, 12 weeks, no serious events). Not read/verified: product labels, Japanese prescribing data, pharmacokinetic interaction studies.

## Bloc JSON
```json
{
 "id": "vitamin_d3_plus_tranilast",
 "pair_a": "Vitamin D3",
 "pair_b": "Tranilast",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Vitamine D3 + Tranilast",
 "name_en": "Vitamin D3 + Tranilast",
 "subtitle_fr": "Aucune donnée humaine sur l'association : inconnu, pas « sans risque »",
 "subtitle_en": "No human data on the combination: unknown, not 'safe'",
 "verdict_fr": "Aucun essai ni rapport PubMed trouvé sur l'association vitamine D3 + tranilast. L'absence de données n'est pas une preuve d'innocuité : le tranilast est un médicament sur ordonnance (au Japon, usage dans les maladies allergiques/cicatrisation ; essais récents en dystrophie musculaire et rosacée). À discuter avec le médecin ou le pharmacien avant de combiner.",
 "verdict_en": "No trial or report on vitamin D3 + tranilast together was found in PubMed. Absence of data is not evidence of safety: tranilast is a prescription drug (used in Japan for allergic conditions/scarring; recent trials in muscular dystrophy and rosacea). Discuss with a physician or pharmacist before combining.",
 "mechanism_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique démontrée chez l'humain dans les sources lues. Le tranilast est décrit comme inhibiteur du canal calcique TRPV2 et stabilisateur des mastocytes (résumés PMID 35578298, 41424372) ; la vitamine D agit sur l'homéostasie calcique. Ce rapprochement est une hypothèse de lecture, non testée.",
 "mechanism_en": "No pharmacokinetic or pharmacodynamic interaction was shown in humans in the sources read. Tranilast is described as a TRPV2 calcium-channel inhibitor and mast-cell stabilizer (abstracts PMID 35578298, 41424372); vitamin D acts on calcium homeostasis. This link is an untested reading, not a finding.",
 "clinical_evidence_fr": "Recherche PubMed « tranilast ET (vitamine D / cholécalciférol / calcitriol) » : 1 résultat, une revue sur la pyroptose dans l'insuffisance rénale aiguë (PMID 34915124), sans donnée sur l'association. Sécurité du tranilast seul : étude ouverte à bras unique, 100 mg 3 fois/jour, 6 mois, dystrophie musculaire avec insuffisance cardiaque (18 patients inclus ; pas d'événement grave lié, sauf diarrhée) (PMID 35578298) ; essai randomisé dans la rosacée, 12 semaines, 45 patients ayant terminé, pas d'événement grave rapporté (PMID 41424372). Ces essais ne testaient pas la vitamine D.",
 "clinical_evidence_en": "PubMed search 'tranilast AND (vitamin D / cholecalciferol / calcitriol)': 1 hit, a review on pyroptosis in acute kidney injury (PMID 34915124), with no data on the combination. Tranilast alone: single-arm open-label study, 100 mg three times daily, 6 months, muscular dystrophy with heart failure (18 patients enrolled; no serious related events except diarrhea) (PMID 35578298); randomized trial in rosacea, 12 weeks, 45 completers, no serious adverse events reported (PMID 41424372). Neither trial tested vitamin D.",
 "guidance_fr": "Pas de recommandation posologique. Si vous prenez ou envisagez du tranilast, signalez à votre médecin tous vos compléments, dont la vitamine D, et ne changez rien sans son avis. Les données ne permettent ni de déconseiller ni de valider l'association.",
 "guidance_en": "No dosing advice. If you take or are considering tranilast, tell your physician about all supplements, including vitamin D, and change nothing without their advice. The data neither support avoiding nor endorsing the combination.",
 "pmids": [
  "35578298",
  "41424372",
  "34915124"
 ],
 "refs": [
  {
   "label": "PMID 35578298",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35578298/"
  },
  {
   "label": "PMID 41424372",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41424372/"
  },
  {
   "label": "PMID 34915124",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34915124/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.