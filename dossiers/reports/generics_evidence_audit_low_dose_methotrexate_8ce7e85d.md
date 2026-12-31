<!-- task_key=generics_evidence_audit:low_dose_methotrexate | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Méthotrexate à faible dose : audit des preuves (générique Rx)

Résumé destiné à une discussion avec un médecin. Aucun conseil posologique personnel ; les régimes cités sont ceux observés dans les essais.

## Preuves lues (résumés PubMed)
- **CIRT (PMID 30415610)** : essai randomisé en double aveugle, 4786 patients (infarctus antérieur ou atteinte coronaire multivasculaire, avec diabète de type 2 ou syndrome métabolique), méthotrexate cible 15-20 mg/semaine + folate 1 mg/jour. Arrêt après 2,3 ans de suivi médian. Critère principal final : 201 vs 207 patients, HR 0,96 (IC95 % 0,79-1,16). Pas de baisse d'IL-1β, IL-6, CRP. Hausse des enzymes hépatiques, baisse des leucocytes et de l'hématocrite, plus de cancers cutanés non basocellulaires.
- **Micha 2011 (PMID 21855836)** : 10 études observationnelles, risque CV total -21 % (IC95 % 0,73-0,87), infarctus -18 % ; biais de publication possible ; association, non causalité.
- **Zhu 2025 (PMID 40455462)** : arthrose du genou inflammatoire, 215 participants, jusqu'à 15 mg/semaine vs placebo, 52 semaines : douleur (différence 0,3 mm, IC95 % -6,7 à 7,3) et synovite sans différence. Événements indésirables 29,6 % vs 24,3 %.
- **Queiroz 2025 (PMID 39614960)** : méta-analyse de 5 essais (465 patients), réduction de la raideur ; auteurs : données peut-être sous-dimensionnées.
- **Wong 2025 (PMID 40203990)** : méta-analyse de 6 essais (602 participants), douleur SMD -0,44 ; je n'ai pas vérifié si elle inclut l'essai rétracté d'Abou-Raya (PMID 24675098, rétracté, volontairement non cité comme preuve).

## Verdict : TIER_4
L'essai cardiovasculaire de référence est négatif, et l'essai récent sur le genou aussi ; les signaux positifs viennent d'études observationnelles ou de petites méta-analyses. Toxicité hépatique, hématologique et cutanée documentée. Hors AMM pour la longévité.

## Non vérifié
Étiquette officielle, contre-indications détaillées, pharmacocinétique : mémoire, non vérifié. Texte complet des essais non lu.

```json
{
 "id": "low_dose_methotrexate",
 "tier": 4,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Méthotrexate à faible dose",
 "name_en": "Low-Dose Methotrexate",
 "subtitle_fr": "Anti-inflammatoire Rx : essai cardiovasculaire négatif",
 "subtitle_en": "Rx anti-inflammatory: negative cardiovascular trial",
 "verdict_fr": "Pas de bénéfice démontré en prévention cardiovasculaire (CIRT) ni dans l'arthrose du genou inflammatoire ; toxicité réelle. Hors AMM pour la longévité. Sujet de discussion avec un médecin, pas d'automédication.",
 "verdict_en": "No demonstrated benefit for cardiovascular prevention (CIRT) or inflammatory knee osteoarthritis; real toxicity. Off-label for longevity. A topic for discussion with a physician, not self-medication.",
 "profile_fr": "Médicament sur ordonnance (antimétabolite, antagoniste du folate) approuvé pour des maladies inflammatoires et certains cancers ; son usage comme générique de longévité est hors AMM (mémoire, non vérifié).",
 "profile_en": "Prescription drug (antimetabolite, folate antagonist) approved for inflammatory diseases and some cancers; use as a longevity generic is off-label (memory, not verified).",
 "dose_form_fr": "Régime observé dans CIRT : dose cible de 15 à 20 mg par semaine, avec 1 mg de folate par jour, chez des patients coronariens avec diabète de type 2 ou syndrome métabolique. Régime observé dans l'essai sur le genou : jusqu'à 15 mg par semaine. Ce ne sont pas des recommandations ; la posologie relève d'un médecin.",
 "dose_form_en": "Regimen observed in CIRT: target 15 to 20 mg weekly with 1 mg folate daily, in patients with coronary disease and type 2 diabetes or metabolic syndrome. Regimen observed in the knee trial: up to 15 mg weekly. These are not recommendations; dosing is for a physician.",
 "safety_fr": "CIRT : hausse des enzymes hépatiques, baisse des leucocytes et de l'hématocrite, plus de cancers cutanés non basocellulaires que sous placebo. Surveillance en essai : bilan hépatique, numération sanguine (le suivi rénal, dont l'eGFR, relève de la pratique courante, mémoire, non vérifié). Contre-indications usuelles (mémoire, non vérifié) : grossesse et allaitement, insuffisance hépatique ou rénale sévère, infection active, cytopénies. Erreur de prise quotidienne au lieu d'hebdomadaire : risque grave (mémoire, non vérifié). Hors AMM pour la longévité.",
 "safety_en": "CIRT: higher liver enzymes, lower leukocyte counts and hematocrit, and more non-basal-cell skin cancers than placebo. Monitoring in trials: liver tests, blood counts (renal follow-up including eGFR is standard practice, memory, not verified). Usual contraindications (memory, not verified): pregnancy and breastfeeding, severe liver or kidney impairment, active infection, cytopenias. Daily instead of weekly intake error is dangerous (memory, not verified). Off-label for longevity.",
 "human_evidence_fr": "CIRT (4786 patients, suivi médian 2,3 ans) : critère principal 201 vs 207 événements, HR 0,96 (IC95 % 0,79-1,16) ; pas de baisse de l'IL-1β, de l'IL-6 ni de la CRP. Méta-analyse d'études observationnelles (10 études, polyarthrite, psoriasis) : risque CV total 21 % plus bas, biais de publication possible. Arthrose du genou inflammatoire (215 participants, 52 semaines) : pas de différence sur la douleur ni la synovite. Deux méta-analyses d'arthrose suggèrent un effet sur la douleur ou la raideur, avec des effectifs faibles.",
 "human_evidence_en": "CIRT (4786 patients, median follow-up 2.3 years): primary end point 201 vs 207 events, HR 0.96 (95% CI 0.79-1.16); no reduction in IL-1β, IL-6 or CRP. Meta-analysis of observational studies (10 studies, rheumatoid arthritis, psoriasis): 21% lower total CV risk, possible publication bias. Inflammatory knee osteoarthritis (215 participants, 52 weeks): no difference in pain or synovitis. Two osteoarthritis meta-analyses suggest an effect on pain or stiffness, with small samples.",
 "pk_liver_fr": "Pharmacocinétique et métabolisme hépatique non étudiés dans les sources lues ; l'atteinte hépatique (hausse des enzymes dans CIRT) et la fonction rénale se discutent avec le médecin.",
 "pk_liver_en": "Pharmacokinetics and hepatic metabolism were not covered by the sources read; liver effects (enzyme elevations in CIRT) and kidney function are for discussion with the physician.",
 "pmids": [
  "30415610",
  "21855836",
  "40455462",
  "39614960",
  "40203990"
 ],
 "refs": [
  {
   "label": "CIRT, Ridker et al., N Engl J Med 2019 (PMID 30415610)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30415610/"
  },
  {
   "label": "Micha et al., Am J Cardiol 2011 (PMID 21855836)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21855836/"
  },
  {
   "label": "Zhu et al., JAMA Intern Med 2025 (PMID 40455462)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40455462/"
  },
  {
   "label": "Queiroz et al., Inflammopharmacology 2025 (PMID 39614960)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39614960/"
  },
  {
   "label": "Wong et al., Osteoarthritis Cartilage 2025 (PMID 40203990)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40203990/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.