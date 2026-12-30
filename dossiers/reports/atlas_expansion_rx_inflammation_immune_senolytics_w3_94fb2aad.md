<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w3 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx : anti-inflammatoires, immunomodulateurs, antifibrosants (vague 3)

## Méthode
Dix génériques hors brevet proposés, chacun avec un essai randomisé humain dont le résumé PubMed a été lu (efetch) ; aucun des PMID n'est signalé comme rétracté dans les métadonnées PubMed. Vérification de doublon : seuls 30 des 123 noms du catalogue Rx sont visibles dans le fichier de tâche (échantillon) ; aucun candidat n'y figure, ni dans les files d'audit/red team déjà traitées (HCQ, méthotrexate, léflunomide, dapsone, auranofine, célécoxib, sulindac, minocycline écartés). L'absence dans les 93 autres entrées n'a donc pas pu être contrôlée : à vérifier côté serveur.

## Candidats (régimes observés dans les essais seulement, à discuter avec le médecin)
- **Colchicine (PMID 32862667)** : 795 patients, SCA, 0,5 mg x2/j puis 0,5 mg/j, 12 mois ; 24 vs 38 événements (P=0,09), plus de décès avec colchicine (8 vs 1). Essai négatif avec signal de sécurité ; fiche à rédiger avec prudence.
- **Pentoxifylline (39182114)** : pilote ouvert, 102 patients diabète de type 2 + insuffisance rénale, 18 mois ; meilleure évolution de l'épaisseur intima-média, Klotho et inflammation réduite.
- **Naltrexone à faible dose (34014028)** : 67 patients, neuropathie diabétique douloureuse, 2 mg (jusqu'à 4 mg) vs amitriptyline ; efficacité similaire, 8 vs 52 événements indésirables. Critère douleur, pas inflammation.
- **Pirfenidone (26496265)** : 76 patients FPI, 1800 mg/j + NAC, 48 sem ; effet FVC à 24 sem non maintenu à 48 sem ; survie sans progression allongée (HR 1,88) ; éruption 39,5 % vs 13,2 %.
- **Doxycycline (26616678)** : 41 patients BPCO, 3 sem ; aucun effet sur MPO, MMP-8/9, IL-6, IL-8, CRP. Essai négatif.
- **Montelukast (10489822)** : 40 asthmatiques, 10 mg, 4 sem ; éosinophiles de l'expectoration -11,3 % vs placebo (P=0,026).
- **Mycophénolate mofétil (39283640)** : 130 patients lupus récent, 500 mg x2/j ajouté prednisone + HCQ, 96 sem ; poussées sévères 10,8 % vs 27,7 % (RR 0,39). Infections fréquentes ; immunosuppresseur.
- **Azathioprine (28358815)** : 345 patients, réactions lépreuses type 1 ; pas d'amélioration ajoutée aux corticoïdes ; anémie avec dapsone. Essai négatif.
- **Thalidomide (22986377)** : 23 patients FPI, crossover 24 sem ; toux et qualité de vie améliorées (CQLQ -11,4) ; événements indésirables 74 % vs 22 %. Tératogène (mémoire, non vérifié : absent du résumé).
- **Sulfasalazine (12056293)** : 70 patients spondylarthrite, 3 g/j, 26 sem ; pas de bénéfice significatif ; 38 % vs 11 % d'arrêts pour effets indésirables.

## Limites
Thème « sénomorphique » : aucun de ces essais ne mesure de marqueurs de vieillissement ; ce sont des preuves anti-inflammatoires/antifibrosantes chez des malades. Plusieurs essais sont négatifs ou à petit effectif, d'où un tier prudent. Seuls les résumés ont été lus, pas les textes complets. Une seule publication par candidat.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Colchicine",
   "pmid": "32862667",
   "rationale": "COPS: 795 patients with acute coronary syndrome, colchicine 0.5 mg twice daily for 1 month then 0.5 mg daily for 11 months vs placebo, 12 months. 24 vs 38 composite events (P=0.09, not significant); more total deaths with colchicine (8 vs 1) incl. non-cardiovascular (5 vs 0). Negative/safety-signal trial, to be discussed with a physician."
  },
  {
   "name": "Pentoxifylline",
   "pmid": "39182114",
   "rationale": "Open-label randomized pilot, 102 patients with type 2 diabetes and CKD, 18 months: pentoxifylline (vs aspirin or control) gave better carotid intima-media thickness evolution, higher Klotho mRNA and reduced inflammatory state. Small single-centre pilot."
  },
  {
   "name": "Low-Dose Naltrexone",
   "pmid": "34014028",
   "rationale": "Crossover trial, 67 patients with painful diabetic neuropathy: naltrexone 2 mg (up to 4 mg) vs amitriptyline 10 mg (up to 25/50 mg) over 6 weeks; similar pain reduction (difference 1.5 VAS, CI -1.11 to 4.13) with fewer adverse events (8 vs 52). Pain endpoint, not an inflammation biomarker trial."
  },
  {
   "name": "Pirfenidone",
   "pmid": "26496265",
   "rationale": "Phase II double-blind trial, 76 Chinese IPF patients: pirfenidone 1800 mg/day + NAC vs placebo + NAC, 48 weeks. FVC benefit at week 24 (-0.08 vs -0.22 L, P=0.02) not sustained at week 48 (P=0.11); progression-free survival longer (HR 1.88, P=0.02); more adverse events (52.6% vs 26.3%), rash 39.5% vs 13.2%."
  },
  {
   "name": "Doxycycline (sub-antimicrobial/anti-inflammatory use)",
   "pmid": "26616678",
   "rationale": "Double-blind RCT, 41 stable COPD patients, 3-week doxycycline: no effect on sputum MPO, MMP-8/9, IL-6, IL-8, lung function or CRP. Negative trial; useful to document the lack of effect on inflammatory markers."
  },
  {
   "name": "Montelukast",
   "pmid": "10489822",
   "rationale": "Double-blind RCT, 40 adults with asthma, 10 mg for 4 weeks vs placebo: sputum eosinophils difference -11.3% (95% CI -21.1 to -1.4, P=0.026), lower blood eosinophils (P=0.009), fewer symptoms. Short asthma-specific study."
  },
  {
   "name": "Mycophenolate Mofetil",
   "pmid": "39283640",
   "rationale": "Observer-blinded RCT, 130 patients with new-onset SLE: MMF 500 mg twice daily added to prednisone + hydroxychloroquine for 96 weeks; severe flares 10.8% vs 27.7% (RR 0.39, 95% CI 0.17-0.87); infections were the most common serious drug-related events (33.8% vs 30.8%)."
  },
  {
   "name": "Azathioprine",
   "pmid": "28358815",
   "rationale": "AZALEP RCT, 345 leprosy type 1 reaction patients: azathioprine 50 mg added to 20 weeks of prednisolone did not improve the clinical severity score; anaemia when combined with dapsone. Negative trial; included for completeness and safety learning."
  },
  {
   "name": "Thalidomide",
   "pmid": "22986377",
   "rationale": "24-week double-blind crossover trial, 23 IPF patients: CQLQ improved by -11.4 vs placebo (95% CI -15.7 to -7.0), cough VAS -31.2; adverse events 74% vs 22% (constipation, dizziness, malaise). Single centre, small, Celgene-funded. Teratogenicity is well known (mémoire, non vérifié: not in abstract)."
  },
  {
   "name": "Sulfasalazine",
   "pmid": "12056293",
   "rationale": "Double-blind RCT, 70 patients with ankylosing spondylitis, 3 g/day for 26 weeks vs placebo: no significant improvement in pain, fingers-to-floor or CRP; 38% vs 11% stopped for side effects. Possible benefit in peripheral joint involvement per the pooled analysis. Negative trial."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.