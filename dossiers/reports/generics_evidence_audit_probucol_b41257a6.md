<!-- task_key=generics_evidence_audit:probucol | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Probucol : audit des essais cliniques humains (résumé pour discussion avec le médecin)

Médicament sur ordonnance hors brevet. Ce document ne contient aucun conseil posologique personnel ni d'automédication.

## Données principales (résumés PubMed lus)
- **PROSPECTIVE** (PMID 32336695) : 876 patients japonais coronariens dyslipidémiques, probucol 500 mg/jour ajouté au traitement hypolipémiant (régime de l'essai), suivi >3 ans. Critère composite : tendance favorable non significative, malgré une baisse marquée du HDL-C, sans événement indésirable grave.
- **Analyse intégrée PROSPECTIVE + IMPACT** (PMID 33867420) : 1 025 patients, HR ajusté 0,67 (0,44-1,03) ; pas de différence d'épaisseur intima-média ; pas d'excès d'arythmies ventriculaires sévères.
- **IMPACT on IMT** (PMID 32336696) : 281 patients, 3 ans ; épaisseur carotidienne sans différence entre groupes ; événements 10,8 % (témoin), 4,4 % (probucol), 6,9 % (association cilostazol), p=0,35. Financé par Otsuka.
- **Resténose** (PMID 25898372) : méta-analyse de 15 études, 859 sujets, RR 0,52 (patients) ; qualité des études variable, comparateurs hétérogènes.
- **Néphropathie de contraste** (PMID 36930109) : 14 essais, 3 306 patients, OR 0,33 (0,25-0,44) ; les auteurs demandent des essais plus grands.
- **Albuminurie, diabète de type 2** (PMID 27493100) : 16 semaines, 250 ou 500 mg/jour vs placebo ; pas de réduction significative ; QT allongé chez 1 sujet témoin et 2 sous 250 mg/jour.
- **Sécurité QT** (PMID 24211675, chien) : allongement du QT, accru par l'administration répétée, additif avec la moxifloxacine. Donnée animale.

## Surveillance à discuter avec le médecin
ECG/QTc, lipides (LDL-C, HDL-C), kaliémie, bilan hépatique ; éviter l'association non supervisée avec d'autres médicaments allongeant le QT.

## Statut hors AMM
Aucun essai lu ne porte sur la longévité ou le vieillissement. Le statut d'autorisation varie selon les pays (mémoire, non vérifié).

## Verdict : TIER_4
Bénéfice clinique non démontré (critères principaux non significatifs), population surtout asiatique, risque QT et baisse du HDL-C, aucune donnée de longévité.

## Non vérifié
Pharmacocinétique, contre-indications exactes, statut réglementaire, texte complet des essais (seuls les résumés ont été lus).

```json
{
 "id": "probucol",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Probucol",
 "name_en": "Probucol",
 "subtitle_fr": "Antioxydant hypolipémiant ancien : bénéfice clinique non démontré, risque de QT long",
 "subtitle_en": "Older antioxidant lipid-lowering drug: clinical benefit not shown, QT-prolongation risk",
 "verdict_fr": "Données humaines surtout asiatiques ; l'essai PROSPECTIVE (876 patients) n'a pas montré de réduction significative des événements cardiovasculaires malgré une baisse marquée du HDL-C. Signal de néphroprotection contre l'atteinte rénale liée au produit de contraste (méta-analyse d'essais de qualité limitée). Aucune preuve de longévité chez l'humain. À discuter avec un médecin uniquement.",
 "verdict_en": "Human data come mostly from Asian populations; the PROSPECTIVE trial (876 patients) did not show a significant reduction in cardiovascular events despite a marked fall in HDL-C. A meta-analysis of small trials suggests less contrast-induced kidney injury. No human longevity evidence. Doctor discussion only.",
 "profile_fr": "Médicament hypolipémiant à action antioxydante, ancien, hors brevet, sur ordonnance. Il abaisse le LDL-C mais aussi le HDL-C. Usage en prévention secondaire coronarienne étudié surtout au Japon, en Corée et en Chine. Statut d'autorisation selon les pays : à vérifier (mémoire, non vérifié). Usage anti-âge : hors AMM, non étayé.",
 "profile_en": "Older off-patent prescription lipid-lowering drug with antioxidant action. It lowers LDL-C but also HDL-C. Studied for secondary coronary prevention mainly in Japan, Korea and China. Marketing status varies by country and should be checked (from memory, not verified). Anti-aging use is off-label and unsupported.",
 "dose_form_fr": "Comprimés oraux. Régimes observés dans les essais seulement : 500 mg/jour en plus d'un traitement hypolipémiant (PROSPECTIVE) ; 250 ou 500 mg/jour pendant 16 semaines (essai albuminurie diabète de type 2). Aucune recommandation posologique personnelle : décision médicale uniquement.",
 "dose_form_en": "Oral tablets. Regimens observed in trials only: 500 mg/day added to lipid-lowering therapy (PROSPECTIVE); 250 or 500 mg/day for 16 weeks (albuminuric type 2 diabetes trial). No personal dosing advice: a physician's decision only.",
 "safety_fr": "Allongement de l'intervalle QT et torsades de pointes rapportés (étude chez le chien : effet additif avec la moxifloxacine). Dans l'essai diabète, un allongement du QT est survenu chez 2 sujets sous probucol 250 mg/j et 1 sous placebo. Baisse marquée du HDL-C. Suivi à discuter avec le médecin : ECG/QTc, bilan lipidique, kaliémie. Prudence avec les autres médicaments allongeant le QT. Contre-indications précises : voir la notice locale (mémoire, non vérifié). Prescription et surveillance médicales indispensables.",
 "safety_en": "QT prolongation and torsades de pointes are reported (dog study: additive effect with moxifloxacin). In the diabetes trial, QT prolongation occurred in 2 subjects on probucol 250 mg/day and 1 on placebo. HDL-C falls markedly. Monitoring to discuss with the physician: ECG/QTc, lipids, potassium. Caution with other QT-prolonging drugs. Exact contraindications: see the local label (from memory, not verified). Medical prescription and monitoring are essential.",
 "human_evidence_fr": "PROSPECTIVE (n=876, ≥3 ans) : tendance à moins d'événements sous probucol, non significative, malgré une forte baisse du HDL-C (PMID 32336695). Analyse intégrée PROSPECTIVE + IMPACT (n=1025) : HR ajusté 0,67 (IC 95 % 0,44-1,03), sans excès d'arythmies ventriculaires sévères (33867420). IMPACT (n=281) : pas de différence d'épaisseur intima-média carotidienne à 3 ans (32336696). Méta-analyse de 15 études (859 sujets) : moins de resténose après angioplastie, RR 0,52 par patient (25898372). Méta-analyse de 14 essais (3306 patients) : moins d'atteinte rénale post-contraste, OR 0,33 (36930109). Albuminurie du diabète de type 2 : pas d'effet à 16 semaines (27493100).",
 "human_evidence_en": "PROSPECTIVE (n=876, >=3 years): non-significant trend to fewer events on probucol despite a marked HDL-C fall (PMID 32336695). Integrated PROSPECTIVE + IMPACT (n=1,025): adjusted HR 0.67 (95% CI 0.44-1.03), no excess of severe ventricular arrhythmias (33867420). IMPACT (n=281): no difference in carotid intima-media thickness at 3 years (32336696). Meta-analysis of 15 studies (859 subjects): less restenosis after PCI, RR 0.52 per patient (25898372). Meta-analysis of 14 trials (3,306 patients): less contrast-induced kidney injury, OR 0.33 (36930109). Albuminuria in type 2 diabetes: no effect at 16 weeks (27493100).",
 "pk_liver_fr": "Pharmacocinétique et métabolisme hépatique : non couverts par les résumés lus (mémoire, non vérifié : très lipophile, accumulation tissulaire, demi-vie longue). Chez le chien, l'effet QT augmente avec le traitement répété sans hausse de la concentration plasmatique (24211675). Bilan hépatique à discuter avec le médecin.",
 "pk_liver_en": "Pharmacokinetics and hepatic metabolism are not covered by the abstracts read (from memory, not verified: very lipophilic, tissue accumulation, long half-life). In dogs the QT effect grew with repeated dosing without a rise in plasma concentration (24211675). Liver tests to discuss with the physician.",
 "pmids": [
  "32336695",
  "33867420",
  "32336696",
  "25898372",
  "36930109",
  "27493100",
  "24211675"
 ],
 "refs": [
  {
   "label": "PROSPECTIVE (PMID 32336695)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32336695/"
  },
  {
   "label": "PROSPECTIVE + IMPACT integrated analysis (PMID 33867420)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33867420/"
  },
  {
   "label": "IMPACT on IMT (PMID 32336696)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32336696/"
  },
  {
   "label": "Restenosis meta-analysis (PMID 25898372)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25898372/"
  },
  {
   "label": "CI-AKI meta-analysis (PMID 36930109)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36930109/"
  },
  {
   "label": "Albuminuric T2DM trial (PMID 27493100)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27493100/"
  },
  {
   "label": "QT in dogs (PMID 24211675)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24211675/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.