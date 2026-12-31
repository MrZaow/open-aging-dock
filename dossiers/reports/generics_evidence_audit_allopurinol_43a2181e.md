<!-- task_key=generics_evidence_audit:allopurinol | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Allopurinol : audit des preuves (générique Rx)

Résumé pour discussion avec un médecin uniquement. Aucun conseil de dose personnel ni d'automédication.

## Constat
- Usage établi : goutte / hyperuricémie. Usage de longévité : hors AMM.
- ALL-HEART (PMID 36216006) : aucun bénéfice CV, HR 1,04 (0,89-1,21), 5721 patients.
- CKD-FIX (PMID 32579811) : aucun ralentissement du déclin du DFGe vs placebo (369 randomisés, arrêt précoce pour recrutement lent).
- FAST (PMID 33181081) : comparaison fébuxostat vs allopurinol, sans placebo.
- Sécurité : réactions cutanées sévères rares, HLA-B*5801 (PMID 25965122, 32265121).

## Limites
Seuls des résumés PubMed ont été lus. Posologies de ce rapport = régimes observés dans les essais. Surveillance biologique et pharmacocinétique : non vérifiées dans les sources lues. Pas de recherche exhaustive.

## Verdict : TIER_4

```json
{
 "id": "allopurinol",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Allopurinol",
 "name_en": "Allopurinol",
 "subtitle_fr": "Hypo-uricémiant ancien ; pas de bénéfice démontré pour la longévité",
 "subtitle_en": "Long-established urate-lowering drug; no demonstrated longevity benefit",
 "verdict_fr": "Tier 4 : médicament établi pour la goutte, mais deux grands essais randomisés (ALL-HEART, CKD-FIX) n'ont montré aucun bénéfice cardiovasculaire ou rénal. Aucun usage de longévité étayé ; à discuter avec un médecin uniquement.",
 "verdict_en": "Tier 4: established for gout, but two large randomised trials (ALL-HEART, CKD-FIX) showed no cardiovascular or kidney benefit. No supported longevity use; discuss with a doctor only.",
 "profile_fr": "Inhibiteur de la xanthine oxydase qui réduit l'urate sérique. Usage reconnu : goutte et hyperuricémie. Usage de longévité : hors AMM, sans preuve d'essai positif.",
 "profile_en": "Xanthine oxidase inhibitor that lowers serum urate. Recognised use: gout and hyperuricaemia. Longevity use: off-label, with no positive trial evidence.",
 "dose_form_fr": "Médicament sur ordonnance, comprimés oraux. Régimes observés dans les essais : ALL-HEART, titration jusqu'à 600 mg/j (300 mg/j si insuffisance rénale modérée) ; CKD-FIX, 100 à 300 mg/j. Ce ne sont pas des recommandations de dose : décision médicale uniquement.",
 "dose_form_en": "Prescription oral tablets. Regimens observed in trials: ALL-HEART, up-titrated to 600 mg/day (300 mg/day with moderate renal impairment); CKD-FIX, 100 to 300 mg/day. These are not dosing recommendations: medical decision only.",
 "safety_fr": "Risque rare mais grave de réactions cutanées sévères et de syndrome d'hypersensibilité ; facteurs de risque décrits : ethnicité, allèle HLA-B*5801, insuffisance rénale, dose initiale, diurétiques associés (revue, PMID 32265121). L'allèle HLA-B*5801 est associé aux réactions cutanées sévères dans plusieurs populations (revue systématique, PMID 25965122). Suivi à discuter avec le médecin : fonction rénale, urate, bilan hépatique (mémoire, non vérifié). Arrêt et avis médical urgent en cas d'éruption.",
 "safety_en": "Rare but serious risk of severe cutaneous reactions and hypersensitivity syndrome; described risk factors: ethnicity, HLA-B*5801 allele, kidney impairment, starting dose, concomitant diuretics (review, PMID 32265121). HLA-B*5801 is associated with severe cutaneous reactions in several populations (systematic review, PMID 25965122). Monitoring to discuss with the doctor: kidney function, urate, liver tests (memory, not verified). Stop and seek urgent medical advice if a rash appears.",
 "human_evidence_fr": "ALL-HEART (PMID 36216006) : 5721 patients de 60 ans et plus avec cardiopathie ischémique, sans goutte ; suivi moyen 4,8 ans ; critère composite IDM non fatal, AVC non fatal ou décès CV : HR 1,04 (IC95 % 0,89-1,21), donc aucune différence ; mortalité toutes causes HR 1,02 (0,87-1,20). CKD-FIX (PMID 32579811) : 363 patients, MRC stade 3-4 ; variation du DFGe sur 104 semaines non différente du placebo (différence moyenne -0,10 ml/min/1,73 m2 par an, IC95 % -1,18 à 0,97). FAST (PMID 33181081) : chez des patients goutteux, le fébuxostat est non inférieur à l'allopurinol sur le critère CV (HR ajusté 0,85, 0,70-1,03) ; ce n'est pas un essai contre placebo.",
 "human_evidence_en": "ALL-HEART (PMID 36216006): 5721 patients aged 60+ with ischaemic heart disease and no gout; mean follow-up 4.8 years; composite of non-fatal MI, non-fatal stroke or CV death: HR 1.04 (95% CI 0.89-1.21), no difference; all-cause mortality HR 1.02 (0.87-1.20). CKD-FIX (PMID 32579811): 363 patients with stage 3-4 CKD; eGFR change over 104 weeks not different from placebo (mean difference -0.10 ml/min/1.73 m2 per year, 95% CI -1.18 to 0.97). FAST (PMID 33181081): in gout patients, febuxostat was non-inferior to allopurinol for the CV endpoint (adjusted HR 0.85, 0.70-1.03); not a placebo-controlled trial.",
 "pk_liver_fr": "Dose de départ et ajustement selon la fonction rénale : sujet central pour le médecin (la fonction rénale figure parmi les facteurs de risque d'hypersensibilité, PMID 32265121). Données pharmacocinétiques détaillées non lues : (mémoire, non vérifié).",
 "pk_liver_en": "Starting dose and adjustment according to kidney function are central topics for the doctor (kidney function is among hypersensitivity risk factors, PMID 32265121). Detailed pharmacokinetic data not read: (memory, not verified).",
 "pmids": [
  "36216006",
  "32579811",
  "33181081",
  "25965122",
  "32265121"
 ],
 "refs": [
  {
   "label": "ALL-HEART, Lancet 2022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36216006/"
  },
  {
   "label": "CKD-FIX, N Engl J Med 2020",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32579811/"
  },
  {
   "label": "FAST, Lancet 2020",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33181081/"
  },
  {
   "label": "HLA-B*5801 systematic review, Pharmacogenomics 2015",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25965122/"
  },
  {
   "label": "Allopurinol hypersensitivity, Best Pract Res Clin Rheumatol 2020",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32265121/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.