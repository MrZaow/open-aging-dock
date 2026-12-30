<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w3 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion atlas OTC — acides aminés dérivés, peptides, cofacteurs mitochondriaux (vague 3)

## Méthode
Vérification de l'absence de chaque candidat dans atlas.json (147 fiches) et backlog.json (35 entrées) par recherche textuelle sur les identifiants et noms. Limite : la tâche annonce 256 slugs existants, mais seuls ces deux fichiers étaient disponibles ; un doublon présent dans les ~100 autres slugs n'a pas pu être exclu. Pour chaque PMID, le résumé PubMed (efetch) a été lu : sujet, effectif et résultats ci-dessous sont tirés des résumés. Aucun PMID rétracté repéré (types de publication consultés).

## Écartés car déjà présents (atlas/backlog)
Créatine, taurine, GlyNAC, TMG/bétaïne, HMB, ALCAR/PLC, PQQ, CoQ10, urolithine A, acide alpha-lipoïque, citrulline, glutamine, D-ribose, citicoline, spermidine, collagène hydrolysé, glutathion liposomal, Ca-AKG, NMN/NR, BHB exogène, ergothionéine, L-théanine, tyrosine.

## Candidats (EXPANSION_READY)

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Bonito Elastin Peptide (VGPG Elastin)",
   "pmid": "38481080",
   "rationale": "RCT, 100 adultes coréens, 100 mg de peptide d'élastine de bonite vs placebo : à 12 semaines, rides fines, hydratation et indice de mélanine améliorés vs placebo, sans événement indésirable lié (résumé PubMed)."
  },
  {
   "name": "Anserine/Carnosine (Imidazole Dipeptides)",
   "pmid": "31319510",
   "rationale": "RCT double aveugle 12 semaines, 54 sujets MCI (750 mg anserine + 250 mg carnosine/j) : amélioration du score gloCDR vs placebo (p=0,023), pas d'effet sur MMSE/ADAS globalement ; bénéfice MMSE chez APOE4+ (p=0,025). Petit essai, exploratoire."
  },
  {
   "name": "Bovine Lactoferrin (200 mg/day)",
   "pmid": "37764743",
   "rationale": "RCT en double aveugle, 157 adultes sains, 200 mg/j 12 semaines : scores de symptômes respiratoires et systémiques plus bas que placebo, CD86/HLA-DR des pDC plus élevés ; événements indésirables comparables."
  },
  {
   "name": "Oral Trehalose (disaccharide, autophagy)",
   "pmid": "27208415",
   "rationale": "RCT 12 semaines, 32 adultes de 50-77 ans, 100 g/j de tréhalose vs maltose : fonction endothéliale de résistance améliorée (~30 %) seulement chez ceux dont la variation de poids <2,3 kg ; pas d'effet sur artères de conduit ni marqueurs inflammatoires. Dose très élevée."
  },
  {
   "name": "Inosine (urate precursor)",
   "pmid": "24366103",
   "rationale": "SURE-PD, RCT dose-finding, 75 adultes avec Parkinson précoce : inosine titrée pour élever l'urate sérique (6,1-8,0 mg/dL). Sécurité/tolérance évaluées ; l'essai de phase 3 SURE-PD3 (PMID 34519802) n'a pas montré de bénéfice. Usage OTC discutable : à classer sous réserve (risque urate/goutte)."
  },
  {
   "name": "Sodium/Calcium Pyruvate",
   "pmid": "35249338",
   "rationale": "RCT croisé en double aveugle, 14 joueurs de football, pyruvate de sodium 1 semaine : puissance en sprints répétés et pH sanguin plus élevés vs placebo. Petit effectif, population sportive jeune ; données vieillissement absentes."
  },
  {
   "name": "S-Adenosylmethionine (SAMe)",
   "pmid": "19821403",
   "rationale": "Revue Cochrane/méta-analyse de 4 essais (656 patients, arthrose genou/hanche) : effet faible sur la douleur (SMD -0,17, IC95 -0,34 à 0,01), qualité méthodologique médiocre. Donnée humaine de faible niveau."
  },
  {
   "name": "Porcine Placenta Peptides (Placenderm)",
   "pmid": "41138781",
   "rationale": "RCT double aveugle 12 semaines, 90 participants 35-60 ans : rides périorbitaires, hydratation, élasticité améliorées vs placebo, sans événement indésirable rapporté."
  },
  {
   "name": "N,N-Dimethylglycine (oral DMG)",
   "pmid": "34024278",
   "rationale": "Essai pilote randomisé en double aveugle (lettre), 30 patients avec SEP progressive, 1 an : aucun effet sur invalidité, fatigue, cognition, marche. Preuve humaine négative ; à classer faible."
  }
 ]
}
```

| Candidat | PMID | Ce que dit le résumé |
|---|---|---|
| Bonito Elastin Peptide (VGPG Elastin) | 38481080 | RCT, 100 adultes coréens, 100 mg de peptide d'élastine de bonite vs placebo : à 12 semaines, rides fines, hydratation et indice de mélanine améliorés vs placebo, sans événement indésirable lié (résumé PubMed). |
| Anserine/Carnosine (Imidazole Dipeptides) | 31319510 | RCT double aveugle 12 semaines, 54 sujets MCI (750 mg anserine + 250 mg carnosine/j) : amélioration du score gloCDR vs placebo (p=0,023), pas d'effet sur MMSE/ADAS globalement ; bénéfice MMSE chez APOE4+ (p=0,025). Petit essai, exploratoire. |
| Bovine Lactoferrin (200 mg/day) | 37764743 | RCT en double aveugle, 157 adultes sains, 200 mg/j 12 semaines : scores de symptômes respiratoires et systémiques plus bas que placebo, CD86/HLA-DR des pDC plus élevés ; événements indésirables comparables. |
| Oral Trehalose (disaccharide, autophagy) | 27208415 | RCT 12 semaines, 32 adultes de 50-77 ans, 100 g/j de tréhalose vs maltose : fonction endothéliale de résistance améliorée (~30 %) seulement chez ceux dont la variation de poids <2,3 kg ; pas d'effet sur artères de conduit ni marqueurs inflammatoires. Dose très élevée. |
| Inosine (urate precursor) | 24366103 | SURE-PD, RCT dose-finding, 75 adultes avec Parkinson précoce : inosine titrée pour élever l'urate sérique (6,1-8,0 mg/dL). Sécurité/tolérance évaluées ; l'essai de phase 3 SURE-PD3 (PMID 34519802) n'a pas montré de bénéfice. Usage OTC discutable : à classer sous réserve (risque urate/goutte). |
| Sodium/Calcium Pyruvate | 35249338 | RCT croisé en double aveugle, 14 joueurs de football, pyruvate de sodium 1 semaine : puissance en sprints répétés et pH sanguin plus élevés vs placebo. Petit effectif, population sportive jeune ; données vieillissement absentes. |
| S-Adenosylmethionine (SAMe) | 19821403 | Revue Cochrane/méta-analyse de 4 essais (656 patients, arthrose genou/hanche) : effet faible sur la douleur (SMD -0,17, IC95 -0,34 à 0,01), qualité méthodologique médiocre. Donnée humaine de faible niveau. |
| Porcine Placenta Peptides (Placenderm) | 41138781 | RCT double aveugle 12 semaines, 90 participants 35-60 ans : rides périorbitaires, hydratation, élasticité améliorées vs placebo, sans événement indésirable rapporté. |
| N,N-Dimethylglycine (oral DMG) | 34024278 | Essai pilote randomisé en double aveugle (lettre), 30 patients avec SEP progressive, 1 an : aucun effet sur invalidité, fatigue, cognition, marche. Preuve humaine négative ; à classer faible. |

## Réserves
- Niveaux de preuve très hétérogènes : lactoferrine, peptides d'élastine et de placenta, imidazole dipeptides ont des RCT positifs de petite taille (souvent financés par l'industrie, non vérifié dans les résumés) ; SAMe, DMG et inosine (SURE-PD3, PMID 34519802) sont faibles ou négatifs et devraient être classés bas dans le tier.
- Inosine : élévation volontaire de l'urate, risque lithiase/goutte non détaillé dans les résumés lus (mémoire, non vérifié) ; discussion avec le médecin.
- SAMe, inosine : interactions possibles avec des médicaments (mémoire, non vérifié) ; régimes cités = ceux des essais seulement.
- Non lu : textes complets ; sources de financement.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.