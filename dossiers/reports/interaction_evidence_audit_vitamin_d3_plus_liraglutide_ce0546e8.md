<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_liraglutide | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction OTC×Rx : vitamine D3 + liraglutide / Vitamin D3 + liraglutide

**Verdict : NEUTRAL (sévérité 1)** — identique à `interaction_type`.

## Français
Aucune interaction entre vitamine D3 et liraglutide n'apparaît dans les trois résumés PubMed lus. **L'absence de données n'est pas une preuve de neutralité** : aucun essai lu n'a testé directement la vitamine D3 en supplément avec le liraglutide, donc ce verdict traduit une absence d'interaction documentée, pas une innocuité démontrée. Cadre : à discuter avec le médecin ; aucun conseil de dose personnel.

- PMID 39530599 (essai randomisé, analyse secondaire, 195 adultes obèses, NCT04122716) : le régime hypocalorique a augmenté la 25(OH)D de 12 nmol/L (femmes) et 13 nmol/L (hommes) ; une perte de poids supplémentaire était associée à une hausse chez les femmes uniquement. Effet de la perte de poids, pas d'une supplémentation.
- PMID 42125318 (cohorte rétrospective, 5 384 patients T2D, sémaglutide, pas liraglutide) : une 25(OH)D de base plus élevée est associée à de meilleures baisses d'HbA1c et d'IMC ; association, pas causalité ; les auteurs appellent à des essais prospectifs.
- PMID 43210697 (revue narrative 2026) : pas de perturbation directe constante du calcium, du phosphate ou de la PTH établie ; cas d'hypercalcémie sous agonistes du GLP-1 en contexte d'insuffisance rénale, thiazidiques, calcium ou vitamine D active, déshydratation, sans causalité établie.

Non vérifié / non lu : recherche limitée (une requête PubMed complémentaire a échoué), le résumé des étiquettes de produit n'a pas été consulté.

## English
No interaction between vitamin D3 and liraglutide appears in the three PubMed abstracts read. **Absence of data is not proof of neutrality**: no trial read directly tested supplemental vitamin D3 with liraglutide, so this verdict means no documented interaction, not demonstrated safety. Framing: discuss with the doctor; no personal dosing advice.

- PMID 39530599 (randomized trial, secondary analysis, 195 adults with obesity): diet raised 25(OH)D by 12 nmol/L (women) and 13 nmol/L (men); further weight loss was associated with a rise in women only. Weight-loss effect, not supplementation.
- PMID 42125318 (retrospective cohort, 5,384 T2D patients, semaglutide, not liraglutide): higher baseline 25(OH)D associated with larger HbA1c and BMI reductions; association, not causation; authors call for prospective trials.
- PMID 43210697 (2026 narrative review): no consistent direct disturbance of calcium, phosphate or PTH established; hypercalcemia cases on GLP-1 agonists with renal impairment, thiazides, calcium or active vitamin D, or volume depletion, causality not established.

Not verified / not read: search was limited (one additional PubMed query failed); product labels were not consulted.

## Bloc json
```json
{
 "id": "vitamin_d3_plus_liraglutide",
 "pair_a": "Vitamin D3",
 "pair_b": "Liraglutide",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + liraglutide",
 "name_en": "Vitamin D3 + liraglutide",
 "subtitle_fr": "Aucune interaction documentée ; données directes très limitées",
 "subtitle_en": "No documented interaction; very limited direct data",
 "verdict_fr": "NEUTRE (sévérité 1) : aucune interaction publiée entre vitamine D3 et liraglutide dans les sources lues. L'absence de données n'est pas une preuve de neutralité : aucun essai n'a testé directement cette association.",
 "verdict_en": "NEUTRAL (severity 1): no published interaction between vitamin D3 and liraglutide in the sources read. Absence of data is not proof of neutrality: no trial has directly tested this combination.",
 "mechanism_fr": "Aucun mécanisme d'interaction pharmacocinétique n'est établi dans les sources lues. Le liraglutide agit sur le récepteur du GLP-1 ; la vitamine D3 intervient dans l'homéostasie du calcium. Une revue narrative indique que les données ne montrent pas de perturbation directe constante du calcium, du phosphate ou de la PTH sous agonistes du GLP-1.",
 "mechanism_en": "No pharmacokinetic interaction mechanism is established in the sources read. Liraglutide acts on the GLP-1 receptor; vitamin D3 acts on calcium homeostasis. A narrative review states current evidence does not show a consistent direct disturbance of calcium, phosphate or PTH with GLP-1 receptor agonists.",
 "clinical_evidence_fr": "Essai randomisé (analyse secondaire, 195 adultes obèses, liraglutide et/ou exercice vs placebo après 8 semaines de régime hypocalorique) : le régime a augmenté la 25(OH)D de 12 nmol/L chez les femmes et 13 nmol/L chez les hommes ; une perte de poids supplémentaire était associée à une hausse de 25(OH)D chez les femmes seulement. Il s'agit de l'effet de la perte de poids sur le statut en vitamine D, pas d'une supplémentation en D3 avec le liraglutide. Une cohorte rétrospective de 5 384 patients diabétiques de type 2 sous sémaglutide (autre agoniste du GLP-1, observationnelle) associe une 25(OH)D de base plus élevée à de meilleures réductions d'HbA1c et d'IMC ; elle ne prouve pas qu'une supplémentation améliore ces résultats. Une revue narrative (2026) décrit des cas d'hypercalcémie sous agonistes du GLP-1 en présence d'insuffisance rénale, de thiazidiques, de calcium ou de vitamine D active, ou de déshydratation, sans causalité établie.",
 "clinical_evidence_en": "Randomized trial (secondary analysis, 195 adults with obesity, liraglutide and/or exercise vs placebo after an 8-week low-calorie diet): the diet raised 25(OH)D by 12 nmol/L in women and 13 nmol/L in men; further weight loss was associated with higher 25(OH)D in women only. This concerns the effect of weight loss on vitamin D status, not D3 supplementation given with liraglutide. A retrospective cohort of 5,384 adults with type 2 diabetes on semaglutide (another GLP-1 agonist, observational) associates higher baseline 25(OH)D with larger HbA1c and BMI reductions; it does not show that supplementation improves outcomes. A 2026 narrative review describes hypercalcemia cases on GLP-1 agonists in the presence of renal impairment, thiazides, calcium or active vitamin D, or volume depletion, without established causality.",
 "guidance_fr": "À discuter avec le médecin ou le pharmacien : la prise de vitamine D3 en complément d'un traitement par liraglutide, notamment en cas de dosage de 25(OH)D, d'atteinte rénale, de thiazidiques ou de calcium associé. Ce document ne donne aucun conseil de dose personnel ; seul le médecin décide de la pertinence d'un complément. Aucune donnée directe ne permet de conclure à une absence d'interaction.",
 "guidance_en": "Discuss with your doctor or pharmacist: taking vitamin D3 alongside liraglutide, particularly if 25(OH)D is measured, or with kidney disease, thiazides or added calcium. This document gives no personal dose advice; only the doctor decides whether a supplement is appropriate. No direct data allow concluding there is no interaction.",
 "pmids": [
  "39530599",
  "42125318",
  "43210697"
 ],
 "refs": [
  {
   "label": "Holt et al., J Clin Endocrinol Metab 2025 (PMID 39530599)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39530599/"
  },
  {
   "label": "Israel et al., Front Nutr 2026 (PMID 42125318)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42125318/"
  },
  {
   "label": "Dimassi, Curr Med Res Opin 2026 (PMID 43210697)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43210697/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.