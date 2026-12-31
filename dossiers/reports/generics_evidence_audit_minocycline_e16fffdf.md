<!-- task_key=generics_evidence_audit:minocycline | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Minocycline : audit de preuves (générique Rx, TIER 4)

**Cadre.** Résumé destiné à une discussion avec un médecin, sans conseil de dose ni d'automédication. Les régimes cités sont ceux observés dans les essais.

**Conclusion.** Aucun essai humain lu ne teste la minocycline sur le vieillissement ou des marqueurs de longévité. Les cinq sources lues portent sur des maladies. Tier 4 : preuve de longévité absente, bénéfices cliniques limités à des contextes spécifiques, effet délétère dans la SLA.

## Sources lues (résumés PubMed)
- PMID 28564557, Metz 2017, NEJM : 142 participants avec un premier événement démyélinisant, 100 mg deux fois par jour contre placebo. Conversion à la SEP à 6 mois 33,4 % contre 61,0 % (P=0,001), non significative à 24 mois (P=0,06). Éruption, vertiges et coloration dentaire plus fréquents sous minocycline.
- PMID 17980667, Gordon 2007, Lancet Neurol : SLA, 412 patients, jusqu'à 400 mg/j pendant 9 mois. Déclin ALSFRS-R -1,30 contre -1,04 unité/mois (p=0,005) : effet délétère.
- PMID 41628627, Lu 2026, Lancet (EMPHASIS) : AVC ischémique dans les 72 h, 1724 patients. mRS 0-1 à 90 jours 52,6 % contre 47,4 % (RR ajusté 1,11 ; IC 95 % 1,03-1,20). Hémorragie intracrânienne symptomatique à 6 jours 3/859 contre 0/861.
- PMID 36103181, essai allemand 2022, JAMA Netw Open : dépression résistante, 168 patients, 200 mg/j pendant 6 semaines. Pas de différence sur le MADRS (P=0,25).
- PMID 36982324, Panizzutti 2023, Int J Mol Sci : revue et méta-analyse de 32 études, données limitées, plus favorables dans la schizophrénie.

## Non vérifié / non lu
Pas de lecture des notices (RCP) : les effets de classe de la section sécurité sont marqués « mémoire, non vérifié ». Pas d'essai sur le vieillissement retrouvé dans les recherches faites. Les essais en schizophrénie n'ont pas été lus individuellement. Pharmacocinétique non lue. Statut hors AMM : aucune indication de longévité, constat de bon sens, non issu d'une source lue.

## Bloc de données
```json
{
 "id": "minocycline",
 "tier": 4,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Minocycline",
 "name_en": "Minocycline",
 "subtitle_fr": "Antibiotique de la famille des tétracyclines · usage neuro-inflammatoire hors AMM",
 "subtitle_en": "Tetracycline-class antibiotic · off-label neuro-inflammation use",
 "verdict_fr": "Aucun essai humain n'a testé la minocycline contre le vieillissement. Les essais existent dans des maladies précises (résultats mitigés, un effet délétère dans la SLA). À ne pas considérer comme un générique de longévité.",
 "verdict_en": "No human trial has tested minocycline against ageing itself. Trials exist in specific diseases (mixed results, harm in ALS). It should not be viewed as a longevity generic.",
 "profile_fr": "Antibiotique sur ordonnance, hors brevet. Il inhibe en laboratoire l'activation microgliale, d'où l'intérêt pour des maladies neurologiques et psychiatriques. Les essais cités portent sur des malades, pas sur le vieillissement : syndrome clinique isolé de SEP (réduction de la conversion à 6 mois, pas à 24 mois), accident ischémique cérébral aigu (essai EMPHASIS, 1724 patients, meilleur résultat fonctionnel à 90 jours), dépression résistante (pas mieux que le placebo), SLA (déclin plus rapide qu'avec le placebo). Une méta-analyse de 32 études conclut à des données limitées, plus favorables dans la schizophrénie.",
 "profile_en": "Off-patent prescription antibiotic. In the lab it inhibits microglial activation, hence interest in neurological and psychiatric disease. The cited trials enrolled patients, not people studying ageing: clinically isolated syndrome of MS (lower conversion at 6 months, not at 24 months), acute ischaemic stroke (EMPHASIS, 1724 patients, better functional outcome at 90 days), treatment-resistant depression (no better than placebo), ALS (faster decline than placebo). A meta-analysis of 32 studies concludes data are limited, more favourable in schizophrenia.",
 "dose_form_fr": "Médicament sur ordonnance uniquement. Régimes observés dans les essais, sans valeur de recommandation : 100 mg deux fois par jour jusqu'à 24 mois (SEP, Metz 2017) ; dose de charge 200 mg puis 100 mg toutes les 12 h pendant 4 jours (AVC, EMPHASIS) ; 200 mg/j pendant 6 semaines en appoint (dépression) ; jusqu'à 400 mg/j pendant 9 mois (SLA, effet délétère). Toute décision relève d'une discussion avec le médecin.",
 "dose_form_en": "Prescription only. Regimens observed in trials, not a recommendation: 100 mg twice daily for up to 24 months (MS, Metz 2017); 200 mg loading dose then 100 mg every 12 h for 4 days (stroke, EMPHASIS); 200 mg/day for 6 weeks add-on (depression); up to 400 mg/day for 9 months (ALS, harmful). Any decision belongs in a discussion with a doctor.",
 "safety_fr": "Dans l'essai SEP, éruption cutanée, vertiges et coloration dentaire étaient plus fréquents qu'avec le placebo. Dans la SLA, la minocycline a aggravé le déclin fonctionnel (-1,30 vs -1,04 point/mois) avec une tendance non significative à plus de mortalité. Classiques de la classe, d'après la notice et non relus ici (mémoire, non vérifié) : photosensibilité, atteinte hépatique, lupus induit par le médicament, hypertension intracrânienne, troubles de la flore, déconseillée pendant la grossesse et chez l'enfant en croissance. Suivi biologique (bilan hépatique) à discuter avec le médecin. Hors AMM pour toute indication de longévité ou de neuroprotection.",
 "safety_en": "In the MS trial, rash, dizziness and dental discoloration were more frequent than with placebo. In ALS, minocycline worsened functional decline (-1.30 vs -1.04 points/month) with a non-significant trend to higher mortality. Class effects from the label, not re-read here (memory, unverified): photosensitivity, liver injury, drug-induced lupus, intracranial hypertension, gut flora disruption, not advised in pregnancy or growing children. Liver monitoring to be discussed with a doctor. Off-label for any longevity or neuroprotection use.",
 "human_evidence_fr": "Pas d'essai sur le vieillissement. SEP/CIS, 142 participants : conversion à 6 mois 33,4 % contre 61,0 % (placebo), différence non significative à 24 mois (PMID 28564557). AVC ischémique aigu, 1724 patients : mRS 0-1 à 90 jours chez 52,6 % contre 47,4 % (RR ajusté 1,11 ; IC 95 % 1,03-1,20) (PMID 41628627). Dépression résistante, 168 patients : pas de différence sur le MADRS à 6 semaines (PMID 36103181). SLA, 412 patients : résultat plus mauvais que le placebo (PMID 17980667). Méta-analyse de 32 études : données limitées (PMID 36982324).",
 "human_evidence_en": "No ageing trial. MS/CIS, 142 participants: conversion at 6 months 33.4% vs 61.0% placebo, not significant at 24 months (PMID 28564557). Acute ischaemic stroke, 1724 patients: mRS 0-1 at 90 days 52.6% vs 47.4% (adjusted RR 1.11; 95% CI 1.03-1.20) (PMID 41628627). Treatment-resistant depression, 168 patients: no MADRS difference at 6 weeks (PMID 36103181). ALS, 412 patients: worse than placebo (PMID 17980667). Meta-analysis of 32 studies: limited data (PMID 36982324).",
 "pk_liver_fr": "Non vérifié dans les sources lues (mémoire, non vérifié) : la minocycline est surtout métabolisée par le foie et franchit la barrière hémato-encéphalique. Les abstracts lus ne donnent pas de données pharmacocinétiques. À aborder avec le médecin en cas de maladie du foie.",
 "pk_liver_en": "Not verified in the sources read (memory, unverified): minocycline is largely hepatically metabolised and crosses the blood-brain barrier. The abstracts read give no pharmacokinetic data. Discuss with a doctor in case of liver disease.",
 "pmids": [
  "28564557",
  "17980667",
  "41628627",
  "36103181",
  "36982324"
 ],
 "refs": [
  {
   "label": "Metz 2017, NEJM (CIS, SEP)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28564557/"
  },
  {
   "label": "Gordon 2007, Lancet Neurol (SLA)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/17980667/"
  },
  {
   "label": "Lu 2026, Lancet (EMPHASIS, AVC ischémique)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41628627/"
  },
  {
   "label": "Essai allemand 2022, JAMA Netw Open (dépression résistante)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36103181/"
  },
  {
   "label": "Panizzutti 2023, Int J Mol Sci (revue/méta-analyse)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36982324/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.