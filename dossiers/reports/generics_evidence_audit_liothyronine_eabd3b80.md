<!-- task_key=generics_evidence_audit:liothyronine | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Liothyronine : audit des preuves (générique Rx)

**Verdict : TIER_4.** Résumé de discussion avec un médecin ; ni conseil de dose personnel ni automédication.

## Preuves lues (résumés PubMed)
- **Hypothyroïdie, association T4+T3 vs T4 seule** : méta-analyse de 18 études, aucune différence sur état clinique, qualité de vie, dépression, fatigue (certitude faible à modérée) ; 43 % des patients préfèrent l'association, 23 % la monothérapie (PMID 34340589). Méta-analyse de RCT (16 études) : T3 totale plus haute, T4 libre plus basse, pas d'effet significatif sur fréquence cardiaque, lipides, BDI (PMID 38877429).
- **Sécurité** : 52 études (21 RCT) ; événements indésirables similaires association vs monothérapie (RR 1,22 ; 0,66-2,25) ; cohortes : fibrillation atriale RR 1,10 (0,74-1,63), insuffisance cardiaque RR 1,54 (0,95-2,47), mortalité RR 0,70 (0,62-0,78), observationnel (PMID 40795305).
- **Cardiologie** : ThyRepair, pilote randomisé de 52 patients après infarctus antérieur, T3 intraveineuse 48 h ; critère principal (FEVG IRM à 6 mois) non significatif (p = 0,15), tendance à plus de fibrillation atriale (19 % vs 5 %) (PMID 35297659). Insuffisance cardiaque stable avec T3 basse, 50 patients, 6 semaines : marche de 6 min +26 m vs placebo (p = 0,003) (PMID 28834641).
- **Longévité** : aucun essai humain lu.

## Surveillance biologique et limites
Suivi usuel : TSH, T4/T3 libres, fréquence cardiaque, rythme (mémoire, non vérifié). Contre-indications et mise en garde « pas pour maigrir » (mémoire, non vérifié). Non lu : étiquettes officielles, PK, interactions. Une cohorte TriNetX (PMID 40579157) suggère moins de démence avec T3 mais elle n'est pas citée dans le bloc (observationnelle, résumé seul).

## Pourquoi TIER_4
Indication réelle : hypothyroïdie, sans supériorité démontrée sur la T4 ; essais cardiaques petits et courts ; aucune preuve de longévité ; risque de mésusage (usage hors AMM).

```json
{
 "id": "liothyronine",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Liothyronine",
 "name_en": "Liothyronine",
 "subtitle_fr": "Hormone thyroïdienne T3, médicament Rx pour l'hypothyroïdie",
 "subtitle_en": "Thyroid hormone T3, Rx drug for hypothyroidism",
 "verdict_fr": "Aucune preuve de longévité chez l'humain. Les essais portent sur l'hypothyroïdie (association T4+T3 sans bénéfice clair par rapport à la T4 seule) et sur de petits essais cardiaques. Sujet à discuter avec un médecin, jamais en automédication.",
 "verdict_en": "No human longevity evidence. Trials concern hypothyroidism (T4+T3 combination with no clear benefit over T4 alone) and small cardiac trials. A topic to discuss with a physician, never self-medication.",
 "profile_fr": "La liothyronine est la forme synthétique de la triiodothyronine (T3), prescrite dans l'hypothyroïdie. Les méta-analyses d'essais randomisés ne montrent pas de différence cliniquement établie entre T4+T3 et T4 seule sur la qualité de vie, la dépression ou la fatigue (certitude faible à modérée) ; une partie des patients préfère l'association (43 % contre 23 %) (PMID 34340589).",
 "profile_en": "Liothyronine is synthetic triiodothyronine (T3), prescribed for hypothyroidism. Meta-analyses of randomized trials show no established clinical difference between T4+T3 and T4 alone on quality of life, depression or fatigue (low-to-moderate certainty); some patients prefer the combination (43% vs 23%) (PMID 34340589).",
 "dose_form_fr": "Comprimés oraux (mémoire, non vérifié). Les schémas ci-dessus sont ceux observés dans les essais : T3 orale 6 semaines en insuffisance cardiaque (PMID 28834641) ; bolus intraveineux puis perfusion 48 h après infarctus (PMID 35297659). Aucune dose personnelle : décision et suivi par le médecin.",
 "dose_form_en": "Oral tablets (memory, not verified). Regimens are those observed in trials: oral T3 for 6 weeks in heart failure (PMID 28834641); intravenous bolus then 48-hour infusion after myocardial infarction (PMID 35297659). No personal dose: decision and follow-up belong to the physician.",
 "safety_fr": "Dans l'essai ThyRepair (52 randomisés), pas d'événement grave lié à la T3 mais tendance à plus de fibrillation atriale dans les 48 h (19 % contre 5 %, p = 0,13) (PMID 35297659). Méta-analyse : risque d'événements indésirables similaire, association vs monothérapie (RR 1,22 ; IC 95 % 0,66-2,25) ; les événements liés à la T3 sont rapportés surtout avec un usage non réglementé ou des erreurs de préparation (PMID 40795305). Suivi habituel : TSH, T4 et T3 libres, fréquence cardiaque, rythme (mémoire, non vérifié). Mise en garde d'étiquette : non indiquée pour maigrir ; contre-indications dont thyrotoxicose et insuffisance surrénale non traitée (mémoire, non vérifié). Usage hors AMM pour la longévité : aucune indication.",
 "safety_en": "In the ThyRepair trial (52 randomized), no serious T3-related event but a trend toward more atrial fibrillation within 48 h (19% vs 5%, p=0.13) (PMID 35297659). Meta-analysis: similar adverse-event risk, combination vs monotherapy (RR 1.22; 95% CI 0.66-2.25); T3-related events were mostly reported with unregulated use or compounding errors (PMID 40795305). Usual monitoring: TSH, free T4 and T3, heart rate, rhythm (memory, not verified). Label warning: not for weight loss; contraindications include thyrotoxicosis and untreated adrenal insufficiency (memory, not verified). Off-label use for longevity: no indication.",
 "human_evidence_fr": "Hypothyroïdie : méta-analyse de 18 études, pas de différence entre T4/T3 et T4 seule sur l'état clinique, la qualité de vie, les symptômes dépressifs et la fatigue (PMID 34340589) ; autre méta-analyse de 16 études : T3 totale plus haute, T4 libre plus basse, sans effet significatif sur fréquence cardiaque, lipides ou BDI (PMID 38877429). Insuffisance cardiaque stable avec syndrome de T3 basse (50 patients, 6 semaines) : distance de marche de 6 min +26 m versus placebo (p = 0,003), NT-proBNP et FEVG améliorés (PMID 28834641). Infarctus antérieur : pilote de 52 patients, FEVG à 6 mois 53,6 % contre 48,6 % (p = 0,15), non significatif (PMID 35297659). Cohortes : mortalité plus faible avec la T3 (RR 0,70 ; 0,62-0,78) (PMID 40795305), observationnel donc non causal. Aucun essai de longévité.",
 "human_evidence_en": "Hypothyroidism: meta-analysis of 18 studies, no difference between T4/T3 and T4 alone on clinical status, quality of life, depressive symptoms and fatigue (PMID 34340589); another meta-analysis of 16 studies: higher total T3, lower free T4, no significant effect on heart rate, lipids or BDI (PMID 38877429). Stable heart failure with low-T3 syndrome (50 patients, 6 weeks): 6-minute walk +26 m vs placebo (p=0.003), NT-proBNP and LVEF improved (PMID 28834641). Anterior MI: pilot of 52 patients, 6-month LVEF 53.6% vs 48.6% (p=0.15), not significant (PMID 35297659). Cohorts: lower mortality with T3 (RR 0.70; 0.62-0.78) (PMID 40795305), observational so not causal. No longevity trial.",
 "pk_liver_fr": "Aucune donnée PK ou hépatique lue dans les résumés consultés (mémoire, non vérifié : T3 à demi-vie courte, effet rapide ; interactions possibles avec anticoagulants, antidiabétiques et digitaliques à voir avec le médecin).",
 "pk_liver_en": "No PK or hepatic data read in the abstracts consulted (memory, not verified: T3 has a short half-life and fast onset; possible interactions with anticoagulants, antidiabetics and digitalis to review with the physician).",
 "pmids": [
  "34340589",
  "40795305",
  "38877429",
  "35297659",
  "28834641"
 ],
 "refs": [
  {
   "label": "PubMed 34340589 - LT4/LT3 vs LT4, systematic review and meta-analysis (Thyroid 2021)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34340589/"
  },
  {
   "label": "PubMed 40795305 - Safety of liothyronine, systematic review and meta-analysis (JCEM 2025)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40795305/"
  },
  {
   "label": "PubMed 38877429 - Combined T4+T3 or desiccated thyroid vs T4, meta-analysis (BMC Endocr Disord 2024)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38877429/"
  },
  {
   "label": "PubMed 35297659 - ThyRepair pilot RCT, acute LT3 in anterior MI (Thyroid 2022)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35297659/"
  },
  {
   "label": "PubMed 28834641 - Oral liothyronine in stable heart failure with low-T3 syndrome, RCT (ESC Heart Fail 2015)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28834641/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.