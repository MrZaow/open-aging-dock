<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_rapamycin_sirolimus_intermittent | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : créatine monohydrate + rapamycine (sirolimus, intermittent) — TIER_4

## Verdict
**TIER_4** : aucune preuve humaine directe. Classement proposé : CAUTION, sévérité 1 (prudence théorique). **L'absence de données n'est pas une preuve de neutralité / Absence of data is not evidence of neutrality.**

## Recherche
PubMed (requêtes créatine × rapamycine/sirolimus/mTOR/muscle, créatine × transplantation, rapamycine × muscle humain). Aucun essai ni série associant les deux n'a été trouvé. Résumés lus pour les PMID cités. Paire absente d'atlas.json (seule une mention théorique d'antagonisme mTOR figure dans la fiche HMB).

## Ce que disent les sources
- **41985884** (RAPA-EX-01, J Cachexia Sarcopenia Muscle 2026) : 40 adultes 65-85 ans, sirolimus 6 mg/semaine 13 semaines + exercice. ITT : -2,13 répétitions de chaise (IC95 % -4,61 à 0,34 ; p=0,089) ; complete-case -2,46 (p=0,045) ; per-protocol -3,44 (p=0,007) ; 99 vs 63 événements indésirables ; une pneumonie grave possiblement liée. Pas de créatine.
- **34419651** : rhabdomyolyse chez 22/127 greffés (17 %), 20 sous sirolimus, 14 sous TMP-SMX ; facteurs : sirolimus, TMP-SMX, sexe masculin, donneur à trait drépanocytaire. Contexte de greffe, non généralisable ; créatine non étudiée.
- **41952948** : cas clinique d'un homme de 23 ans, rhabdomyolyse d'effort (CK >120 000 U/L) sous plusieurs compléments dont créatine 5 g ; guérison sans insuffisance rénale aiguë. Causalité non établie.
- **43151679** : revue narrative ; le lien créatine–voies liées à mTOR est présenté comme hypothèse faute de données humaines directes.

## Limites / non vérifié
Pas de données PK ; pas de données sur la créatine chez les patients sous rapamycine ; extrapolation d'un schéma hebdomadaire à d'autres schémas non justifiée. Rien lu au-delà des résumés PubMed.

## Conseils
Rapamycine = discussion avec le médecin ; régimes cités = ceux des essais uniquement.

## Fiche proposée
```json
{
 "id": "creatine_monohydrate_plus_rapamycin_sirolimus_intermittent",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Rapamycin (Sirolimus · Intermittent)",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Créatine monohydrate + rapamycine (sirolimus, intermittent)",
 "name_en": "Creatine monohydrate + rapamycin (sirolimus, intermittent)",
 "subtitle_fr": "Aucune donnée humaine directe : l'absence de preuve n'est pas une preuve d'innocuité",
 "subtitle_en": "No direct human data: absence of evidence is not evidence of safety",
 "verdict_fr": "Aucun essai humain n'a testé cette association dans les sources lues. Il s'agit d'une prudence théorique (effets sur le muscle et la fonction musculaire), pas d'une interaction démontrée. L'absence de données n'est pas une preuve de neutralité.",
 "verdict_en": "No human trial of this combination was found in the sources read. This is a theoretical caution (effects on muscle and muscle function), not a demonstrated interaction. Absence of data is not evidence of neutrality.",
 "mechanism_fr": "La rapamycine inhibe mTORC1, voie impliquée dans la synthèse protéique musculaire ; la créatine agit surtout sur la resynthèse d'ATP et pourrait permettre des charges d'entraînement plus élevées (PMID 41952948, revue de cas). Une revue (PMID 43151679) évoque des voies liées à mTOR pour la créatine mais présente ce cadre comme une hypothèse, faute de preuves humaines directes. Aucune interaction pharmacocinétique n'est documentée dans les sources lues.",
 "mechanism_en": "Rapamycin inhibits mTORC1, a pathway involved in muscle protein synthesis; creatine acts mainly on ATP resynthesis and may allow greater training loads (PMID 41952948, case report). A review (PMID 43151679) discusses mTOR-related pathways for creatine but presents this as hypothesis-generating, given limited direct human evidence. No pharmacokinetic interaction is documented in the sources read.",
 "clinical_evidence_fr": "Pas d'essai créatine + rapamycine retrouvé. Dans un essai exploratoire (40 adultes de 65-85 ans, sirolimus 6 mg une fois par semaine pendant 13 semaines avec exercice à domicile), le sirolimus n'a pas amélioré, et dans des analyses de sensibilité a peut-être légèrement atténué, les gains fonctionnels ; plus d'événements indésirables mineurs et une pneumonie grave possiblement liée (PMID 41985884) ; sans créatine. Chez des greffés de cellules souches, une rhabdomyolyse est survenue chez 22/127 patients, dont 20 sous sirolimus, avec TMP-SMX, sexe masculin et trait drépanocytaire comme facteurs (PMID 34419651) ; la créatine n'y est pas étudiée. Un cas de rhabdomyolyse d'effort sous multiples compléments dont la créatine (PMID 41952948) est anecdotique et sans lien avec la rapamycine.",
 "clinical_evidence_en": "No creatine + rapamycin trial was found. In an exploratory trial (40 adults aged 65-85, sirolimus 6 mg once weekly for 13 weeks with home exercise), sirolimus did not enhance and, in sensitivity analyses, may have modestly attenuated functional gains; more minor adverse events and one possibly related serious pneumonia (PMID 41985884); no creatine involved. In stem-cell transplant recipients, rhabdomyolysis occurred in 22/127, 20 of them on sirolimus, with TMP-SMX, male sex and sickle-trait donors as factors (PMID 34419651); creatine was not studied. One case of exertional rhabdomyolysis on multiple supplements including creatine (PMID 41952948) is anecdotal and unrelated to rapamycin.",
 "guidance_fr": "Rapamycine : médicament sur ordonnance ; toute prise (y compris intermittente) se discute avec le médecin prescripteur, qui doit aussi connaître les compléments utilisés, créatine incluse. Signaler sans attendre douleurs musculaires intenses, faiblesse ou urines foncées. Les régimes cités ne sont que ceux observés dans les essais, pas une recommandation.",
 "guidance_en": "Rapamycin is a prescription drug; any use (including intermittent) should be discussed with the prescribing physician, who should also know about supplements taken, creatine included. Report severe muscle pain, weakness or dark urine promptly. Regimens cited are only those observed in trials, not a recommendation.",
 "pmids": [
  "41985884",
  "34419651",
  "41952948",
  "43151679"
 ],
 "refs": [
  {
   "label": "PMID 41985884",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41985884/"
  },
  {
   "label": "PMID 34419651",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34419651/"
  },
  {
   "label": "PMID 41952948",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41952948/"
  },
  {
   "label": "PMID 43151679",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43151679/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.