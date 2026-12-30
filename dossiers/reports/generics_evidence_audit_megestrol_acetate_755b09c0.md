<!-- task_key=generics_evidence_audit:megestrol_acetate | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Mégestrol (acétate) : audit des preuves humaines

Générique Rx hors brevet. Résumé destiné à une discussion avec le médecin, sans conseil posologique ni automédication.

## Constats (résumés PubMed lus)
- **PMID 29542279** (revue systématique 2018) : vs placebo +2,25 kg (IC95 % 1,19-3,3), qualité de vie sans gain, événements indésirables plus fréquents (RR 1,46), décès sans différence. Pas de dose optimale établie.
- **PMID 35807039** (méta-analyse 2022, cancer) : variation moyenne +0,75 kg (IC95 % -1,64 à 3,15), I2 96 %, biais modéré à élevé, risque thromboembolique net surtout aux doses élevées.
- **PMID 33246937** (réseau de méta-analyses, 80 RCT) : mégestrol ≥400 mg/j +2,66 kg vs placebo à 8 semaines ; pas de différence d'événements graves.
- **PMID 10811540** (RCT, résidents âgés, 800 mg/j 12 semaines) : poids non différent à 12 semaines, appétit et bien-être améliorés.
- **PMID 8478668** (phase III, 160-1 280 mg/j, 342 patients) : effet dose-réponse sur l'appétit.

## Limites
Aucun essai de longévité ni de vieillissement en bonne santé. Les données concernent la cachexie. Le pharmacocinétique/hépatique et les contre-indications détaillées n'ont pas été lus dans une notice (mémoire, non vérifié). Les articles complets n'ont pas été lus, seulement les résumés.

## Verdict : TIER_4

```json
{
 "id": "megestrol_acetate",
 "tier": 4,
 "category": "muscle",
 "rx": true,
 "name_fr": "Acétate de mégestrol",
 "name_en": "Megestrol acetate",
 "subtitle_fr": "Progestatif utilisé pour l'anorexie-cachexie, pas pour la longévité",
 "subtitle_en": "Progestin used for anorexia-cachexia, not for longevity",
 "verdict_fr": "Aucun essai de longévité. Gain de poids modeste dans la cachexie, bénéfice sur la qualité de vie non démontré, risque thromboembolique. Discussion avec le médecin uniquement.",
 "verdict_en": "No longevity trial. Modest weight gain in cachexia, no demonstrated quality-of-life benefit, thromboembolic risk. Doctor discussion only.",
 "profile_fr": "Progestatif de synthèse sur ordonnance. Études chez des patients cachectiques (cancer, personnes âgées en maison de soins) ; pas chez des adultes en bonne santé qui cherchent à vieillir en santé. Usage hors AMM selon les pays.",
 "profile_en": "Prescription synthetic progestin. Studied in cachectic patients (cancer, nursing-home older adults), not in healthy adults seeking healthy ageing. Off-label status varies by country.",
 "dose_form_fr": "Régimes observés dans les essais seulement : 160 à 1 280 mg/j par voie orale dans un essai de phase III (Loprinzi 1993) ; 800 mg/j en suspension orale pendant 12 semaines chez des résidents âgés (Yeh 2000). Aucune recommandation personnelle.",
 "dose_form_en": "Observed trial regimens only: 160 to 1,280 mg/day orally in a phase III trial (Loprinzi 1993); 800 mg/day oral suspension for 12 weeks in older nursing-home residents (Yeh 2000). No personal recommendation.",
 "safety_fr": "Méta-analyse 2022 : risque thromboembolique net, surtout aux doses élevées. Revue 2018 : plus d'événements indésirables que le placebo (RR 1,46 ; IC95 % 1,05-2,04), sans différence de décès vs placebo. À discuter avec le médecin : antécédents de thrombose, suppression surrénalienne à l'arrêt, hyperglycémie, rétention hydrique, grossesse (contre-indiquée) (mémoire, non vérifié). Suivi biologique à définir par le médecin (glycémie/HbA1c, tension, symptômes thromboemboliques).",
 "safety_en": "2022 meta-analysis: clear thromboembolic risk, especially at higher doses. 2018 review: more adverse events than placebo (RR 1.46, 95% CI 1.05-2.04), no difference in deaths vs placebo. To discuss with a doctor: history of thrombosis, adrenal suppression on stopping, hyperglycaemia, fluid retention, pregnancy (contraindicated) (from memory, not verified). Lab monitoring to be set by the physician (glucose/HbA1c, blood pressure, thromboembolic symptoms).",
 "human_evidence_fr": "Revue Cochrane mise à jour (2018, PMID 29542279) : vs placebo, +2,25 kg (IC95 % 1,19-3,3), pas de gain de qualité de vie. Méta-analyse 2022 (PMID 35807039), cancer, 8 études : variation moyenne +0,75 kg (IC95 % -1,64 à 3,15), I2 96 %, risque de biais modéré à élevé ; conclusion : pas d'efficacité claire. Réseau de méta-analyses 2021 (PMID 33246937) : dose élevée (≥400 mg/j) associée à +2,66 kg vs placebo à 8 semaines. Essai en maison de soins (PMID 10811540) : pas de différence de poids à 12 semaines, mais amélioration de l'appétit et du bien-être. Essai de doses (PMID 8478668, 342 patients) : effet dose-réponse sur l'appétit.",
 "human_evidence_en": "Updated Cochrane-based review (2018, PMID 29542279): vs placebo, +2.25 kg (95% CI 1.19-3.3), no quality-of-life gain. 2022 meta-analysis (PMID 35807039), cancer, 8 studies: mean change +0.75 kg (95% CI -1.64 to 3.15), I2 96%, moderate-to-high risk of bias; conclusion: no clear efficacy. 2021 network meta-analysis (PMID 33246937): high dose (>=400 mg/day) associated with +2.66 kg vs placebo at 8 weeks. Nursing-home RCT (PMID 10811540): no weight difference at 12 weeks, but better appetite and well-being. Dose trial (PMID 8478668, 342 patients): dose-response effect on appetite.",
 "pk_liver_fr": "Non vérifié dans les sources lues ; élimination hépatique et rénale à revoir dans la notice (mémoire, non vérifié).",
 "pk_liver_en": "Not verified in the sources read; hepatic and renal elimination to be checked in the label (from memory, not verified).",
 "pmids": [
  "35807039",
  "29542279",
  "33246937",
  "10811540",
  "8478668"
 ],
 "refs": [
  {
   "label": "Lim 2022, J Clin Med (meta-analysis)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35807039/"
  },
  {
   "label": "Ruiz-García 2018, JCSM (systematic review)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29542279/"
  },
  {
   "label": "Yeh 2000, JAGS (nursing-home RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/10811540/"
  },
  {
   "label": "Loprinzi 1993, JCO (four doses)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/8478668/"
  },
  {
   "label": "Saeteaw 2021, BMJ Support Palliat Care (NMA)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33246937/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.