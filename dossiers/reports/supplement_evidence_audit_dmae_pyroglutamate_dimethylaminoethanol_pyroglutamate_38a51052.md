<!-- task_key=supplement_evidence_audit:dmae_pyroglutamate_dimethylaminoethanol_pyroglutamate | type=supplement_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# DMAE pyroglutamate : audit des preuves humaines (TIER_4)

## Résumé
Le pyroglutamate de DMAE est un complément OTC (rx: false) vendu pour la mémoire. Les preuves humaines sont très minces : un seul travail chez des volontaires jeunes sains avec déficit induit par la scopolamine (PMID 19756528), aucun essai chez l'adulte âgé. Pour le DMAE seul, l'essai dans la maladie d'Alzheimer est négatif et a provoqué des retraits pour effets indésirables (PMID 7020434).

## Ce qui a été lu (résumés PubMed)
- **PMID 19756528** : rat (microdialyse, labyrinthe de Morris, évitement passif) puis volontaires sains jeunes : effet positif sur le test de Buschke, différence légère sur le temps de réaction de choix. Taille d'échantillon et dose non lues dans le résumé.
- **PMID 7020434** : essai en double aveugle, 27 patients Alzheimer modérés à sévères ; 6 des 13 du groupe traité retirés dans les 5 premières semaines (somnolence, ralentissement, confusion, légère hausse de tension) ; pas de bénéfice significatif.
- **PMID 6942835** : 33 patients, dyskinésie tardive, placebo / 1 g / 2 g de déanol par jour, 30 jours ; baisse significative seulement à 2 g/j (11 sujets), 6 améliorations nettes ; auteurs : poursuivre à cette dose injustifié.
- **PMID 29553158** (Cochrane 2018) : 14 études, très petites ; incertitude sur l'effet des cholinergiques dans la dyskinésie tardive (RR 0,89 ; IC95 % 0,65-1,23 ; 27 personnes, 4 essais), qualité très faible. Le déanol n'est qu'un des médicaments cholinergiques inclus.
- **PMID 31100288** : pharmacocinétique rongeur (voir pk_liver) ; pas de conversion du DMAE en choline ; pas de N-nitrosodiméthylamine détectée.
- **PMID 37735938** : 6 volontaires, 130 mg de déanol oral ; excrétion urinaire de N-oxyde de déanol.
- **PMID 35959800** : 7 compléments à la centrophénoxine, 79 à 251 mg par portion, 1 sur 7 dans ±10 % de l'étiquette. Concerne la centrophénoxine (méclofénoxate, qui libère du déanol), pas le pyroglutamate de DMAE : cité pour la qualité des produits « cognitifs ».
- **PMID 1756771** : cas clinique de dyskinésie orofaciale et respiratoire sous déanol.

## Justification du tier
TIER_4 : aucune preuve d'efficacité chez l'humain sur le vieillissement ou la cognition de l'adulte âgé ; un essai négatif avec effets indésirables pour le DMAE seul ; modèle pharmacologique unique pour le sel ; données de sécurité et de pharmacocinétique humaines lacunaires.

## Non vérifié
- Limites supérieures EFSA/NIH, fiche LiverTox, interactions médicamenteuses : non consultées.
- Effets de la crème topique de DMAE (peau) : hors périmètre oral, résumés lus mais non retenus.
- Biodisponibilité orale du sel pyroglutamate chez l'humain : non trouvée.

## Fiche (bloc json)
```json
{
 "id": "dmae_pyroglutamate",
 "tier": 4,
 "category": "brain",
 "rx": false,
 "name_fr": "DMAE pyroglutamate (pyroglutamate de diméthylaminoéthanol)",
 "name_en": "DMAE pyroglutamate (dimethylaminoethanol pyroglutamate)",
 "subtitle_fr": "Précurseur supposé de l'acétylcholine, preuves humaines très minces",
 "subtitle_en": "Putative acetylcholine precursor, very thin human evidence",
 "verdict_fr": "Preuve insuffisante : un seul essai humain, sur un déficit induit par la scopolamine chez des volontaires jeunes sains, et aucun essai chez des personnes âgées ou sur le vieillissement. L'essai du DMAE seul dans la maladie d'Alzheimer n'a montré aucun bénéfice et a causé des effets indésirables.",
 "verdict_en": "Insufficient evidence: a single human study, in a scopolamine-induced deficit in healthy young volunteers, and no trial in older adults or on aging outcomes. The trial of DMAE alone in Alzheimer's disease showed no benefit and caused side effects.",
 "profile_fr": "Sel du diméthylaminoéthanol (DMAE, déanol) et de l'acide pyroglutamique, vendu comme complément « nootropique ». Le DMAE est présenté comme un précurseur indirect de l'acétylcholine, mais une étude chez le rat et la souris n'a pas confirmé qu'il soit converti en choline ni qu'il modifie la disponibilité de la choline (PMID 31100288).",
 "profile_en": "Salt of dimethylaminoethanol (DMAE, deanol) and pyroglutamic acid, sold as a 'nootropic' supplement. DMAE is presented as an indirect acetylcholine precursor, but a rat and mouse study did not confirm that it is converted into choline or alters choline disposition (PMID 31100288).",
 "dose_form_fr": "Vendu en gélules ou poudre, sans dose de référence établie pour ce sel. Aucun conseil de dose personnel ici. Régimes observés dans les études : 130 mg de déanol en prise unique chez 6 volontaires (PMID 37735938) ; 1 g ou 2 g de déanol par jour pendant 30 jours dans un essai sur la dyskinésie tardive (PMID 6942835). La dose du pyroglutamate de DMAE dans l'essai de Blin et al. n'a pas été lue dans le résumé.",
 "dose_form_en": "Sold as capsules or powder, with no established reference dose for this salt. No personal dosing advice is given here. Regimens observed in studies: a single 130 mg dose of deanol in 6 volunteers (PMID 37735938); 1 g or 2 g of deanol per day for 30 days in a tardive dyskinesia trial (PMID 6942835). The DMAE pyroglutamate dose in the Blin et al. study was not read in the abstract.",
 "safety_fr": "Dans l'essai sur la maladie d'Alzheimer, 6 des 13 patients du groupe traité (27 au total) se sont retirés dans les 5 premières semaines : somnolence, ralentissement, confusion accrue, légère hausse de la tension (PMID 7020434). Un cas de dyskinésie orofaciale et respiratoire sous déanol pendant 10 ans, partiellement réversible à l'arrêt (PMID 1756771). Des compléments « cognitifs » vendus aux États-Unis contenaient de la centrophénoxine non déclarée ou mal dosée (PMID 35959800), ce qui pose un problème de qualité des produits. Pas de limite supérieure officielle (EFSA/NIH) ni fiche LiverTox consultées : non vérifié. À discuter avec un médecin en cas de traitement (notamment neuroleptiques, anticholinergiques, troubles du mouvement) ou de grossesse.",
 "safety_en": "In the Alzheimer's trial, 6 of 13 patients in the treated group (27 in total) withdrew in the first 5 weeks: drowsiness, retardation, increased confusion, mild blood pressure rise (PMID 7020434). One case report of orofacial and respiratory dyskinesia after 10 years of deanol, partly reversible after stopping (PMID 1756771). Cognitive-enhancement supplements sold in the US contained undeclared or mislabelled centrophenoxine (PMID 35959800), a product quality concern. No official upper limit (EFSA/NIH) or LiverTox entry was consulted: not verified. Discuss with a physician if taking medication (notably antipsychotics, anticholinergics, movement disorders) or if pregnant.",
 "human_evidence_fr": "Pyroglutamate de DMAE : une publication combinant rat et volontaires sains jeunes (hommes) avec déficit induit par la scopolamine IV ; effet positif sur le test de Buschke et différence légère sur le temps de réaction de choix (PMID 19756528). Résultat sur un modèle pharmacologique, non transposable à la mémoire du vieillissement. DMAE seul : essai contrôlé dans la maladie d'Alzheimer, sans bénéfice significatif (PMID 7020434). Dyskinésie tardive : l'essai sur 33 patients a vu une baisse des mouvements à 2 g/jour seulement, et les auteurs jugent inutile de poursuivre à cette dose (PMID 6942835) ; la revue Cochrane 2018 conclut à une incertitude, preuves de très faible qualité, et peu de place en pratique (PMID 29553158). Aucune méta-analyse ni essai randomisé sur le vieillissement, la cognition de l'adulte âgé ou la sécurité à long terme du sel pyroglutamate.",
 "human_evidence_en": "DMAE pyroglutamate: one publication combining rat work and healthy young male volunteers with an IV scopolamine-induced deficit; a positive effect on the Buschke test and a slight difference in choice reaction time (PMID 19756528). A pharmacological model, not transferable to age-related memory decline. DMAE alone: a controlled trial in Alzheimer's disease with no significant benefit (PMID 7020434). Tardive dyskinesia: the 33-patient trial found reduced movements at 2 g/day only, and the authors judged further studies at this dose unwarranted (PMID 6942835); the 2018 Cochrane review is uncertain, very low quality evidence, little place in routine practice (PMID 29553158). No meta-analysis or randomized trial on aging, cognition in older adults, or long-term safety of the pyroglutamate salt.",
 "pk_liver_fr": "Chez le rat et la souris, après gavage, le DMAE est excrété dans l'urine (16-69 %) et en CO2 expiré (3-22 %), avec des concentrations cérébrales faibles et sans accumulation ; les métabolites urinaires sont le DMAE N-oxyde et la N,N-diméthylglycine (PMID 31100288). Chez 6 volontaires, 130 mg de déanol par voie orale ont donné un pic urinaire de N-oxyde de déanol de 100 à 250 µg/mL à 2-5 h (PMID 37735938). Biodisponibilité orale, premier passage hépatique et hépatotoxicité du sel pyroglutamate chez l'humain : non établis dans les sources lues ; LiverTox non consulté.",
 "pk_liver_en": "In rats and mice after gavage, DMAE is excreted in urine (16-69%) and as exhaled CO2 (3-22%), with low brain concentrations and no accumulation; urinary metabolites are DMAE N-oxide and N,N-dimethylglycine (PMID 31100288). In 6 volunteers, oral 130 mg of deanol gave peak urinary deanol-N-oxide of 100 to 250 µg/mL at 2-5 h (PMID 37735938). Oral bioavailability, hepatic first-pass and hepatotoxicity of the pyroglutamate salt in humans were not established in the sources read; LiverTox was not consulted.",
 "pmids": [
  "19756528",
  "7020434",
  "29553158",
  "6942835",
  "31100288",
  "35959800",
  "37735938",
  "1756771"
 ],
 "refs": [
  {
   "label": "PMID 19756528",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19756528/"
  },
  {
   "label": "PMID 7020434",
   "url": "https://pubmed.ncbi.nlm.nih.gov/7020434/"
  },
  {
   "label": "PMID 29553158",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29553158/"
  },
  {
   "label": "PMID 6942835",
   "url": "https://pubmed.ncbi.nlm.nih.gov/6942835/"
  },
  {
   "label": "PMID 31100288",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31100288/"
  },
  {
   "label": "PMID 35959800",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35959800/"
  },
  {
   "label": "PMID 37735938",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37735938/"
  },
  {
   "label": "PMID 1756771",
   "url": "https://pubmed.ncbi.nlm.nih.gov/1756771/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.