<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w3 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Atlas expansion, Rx generics: neurology, cognition, mood, sleep (wave 3)

Perimetre: generiques hors brevet avec essais humains randomises. Cadre : sujet de discussion avec le medecin, aucune recommandation posologique personnelle ; les doses citees sont celles des essais.

## Limite de la verification d'unicite
Le fichier atlas.json disponible localement ne contient que les complements (OTC) et backlog.json que des complements ; la liste complete des 123 entrees Rx n'etait pas disponible. Seuls les 30 noms de l'echantillon de la tache ont ete exclus (Guanfacine, Levetiracetam, Doxepin faible dose, Memantine, Ramelteon, Rasagiline, Riluzole, Trazodone, etc.). Les candidats ci-dessous sont absents de cet echantillon et de atlas.json/backlog.json, mais **un doublon avec une entree Rx non listee reste possible** (galantamine, citalopram et methylphenidate sont les plus susceptibles) : a controler cote serveur.

## Candidats (PMID lus : titre, type d'etude, resume)
- **Galantamine** (PMID 16806095) : RCT in 16 people with schizophrenia/schizoaffective disorder stabilised on risperidone (8 vs 8, 8 weeks): RBANS total score improved more with galantamine than placebo (12.1 vs 0.5, p<0.04). Very small; a later 58-person RCT (PMID 28590362) found no cognitive benefit versus placebo. Cholinesterase inhibitor generic; main use in Alzheimer disease (memory, not verified here). Evidence for off-label cognition use is mixed.
- **Nimodipine** (PMID 15692125) : RCT, 242 patients with subcortical vascular dementia, nimodipine 90 mg/day vs placebo for 52 weeks: primary outcome (SCAG) not significant, but fewer MMSE deteriorations (28.1% vs 50.5%) and fewer cardiovascular/cerebrovascular events; worst-rank analysis favoured nimodipine. Mixed/secondary-outcome evidence.
- **Cilostazol** (PMID 38048134) : COMCID phase 2 RCT, 159 patients with mild cognitive impairment, 50 mg twice daily up to 96 weeks: no significant difference in MMSE change vs placebo; well tolerated, one subdural haematoma in the cilostazol arm. Null result on cognition, useful as a safety/negative-evidence entry.
- **Prazosin** (PMID 23846759) : 15-week RCT, 67 active-duty soldiers with combat PTSD and nightmares: prazosin (titrated to nightmare response) improved nightmares, sleep quality, global function and CAPS score vs placebo; blood pressure changes did not differ. An earlier crossover in 10 veterans (PMID 12562588) was also positive. Orthostatic hypotension is a known class concern (not tested here).
- **Modafinil** (PMID 28404841) : MIDAS phase 2 crossover RCT, 36 stroke survivors with persistent fatigue, 200 mg/day for 6 weeks: lower fatigue score and better quality of life vs placebo; cognition (MoCA) not significantly improved. A separate 41-patient RCT (PMID 26534969, 400 mg/day) missed its primary endpoint. Small, mixed.
- **Mirtazapine** (PMID 40135470) : MIRAGE RCT, 60 adults aged 65+ with chronic insomnia, 7.5 mg vs placebo for 28 days: ISI change -6.5 vs -2.9 (p=0.003); no severe adverse events, but 6 vs 1 discontinuations for adverse events in the mirtazapine group. Short, single-centre.
- **Methylphenidate (apathy in Alzheimer disease)** (PMID 34570180) : ADMET 2 RCT, 200 participants with Alzheimer disease and apathy, 10 mg twice daily vs placebo for 6 months: larger fall in NPI apathy score (mean difference -1.25, p=0.002); ADCS-CGIC not significant (p=0.07); cognition and quality of life not different; no serious adverse event related to the drug. Earlier 6-week RCT (PMID 24021498) gave mixed results. Controlled substance.
- **Amantadine (disorders of consciousness after brain injury)** (PMID 22375973) : RCT, 184 patients in vegetative or minimally conscious state after severe traumatic brain injury, 4 weeks vs placebo: faster functional recovery on the Disability Rating Scale during treatment (p=0.007), but the gain slowed after stopping and overall improvement at week 6 was similar; no significant difference in serious adverse events.
- **Citalopram (agitation in Alzheimer disease)** (PMID 24549548) : CitAD RCT, 186 patients, citalopram 10 titrated to 30 mg/day for 9 weeks plus psychosocial intervention: improved agitation (NBRS-A, mADCS-CGIC) and caregiver distress vs placebo, but cognition worsened (-1.05 MMSE points) and QTc rose (18.1 ms). The authors note these effects may limit practical use at 30 mg/day.
- **Minocycline (adjunct in treatment-resistant depression)** (PMID 36103181) : Multicentre RCT, 168 analysed patients, 200 mg/day add-on for 6 weeks: no difference in MADRS vs placebo, well tolerated. Null result; included as negative evidence on the anti-inflammatory repurposing hypothesis, a candidate for a low tier.

## Points de prudence
- Plusieurs essais sont negatifs ou mixtes (cilostazol, minocycline, galantamine dans la schizophrenie, nimodipine sur le critere principal) : a classer en tier bas ou a presenter comme preuves d'absence d'effet.
- Aucun PMID retracte detecte (types de publication lus : essais randomises).
- Securite, a verifier a la relecture medicale : QTc et cognition (citalopram, source PMID 24549548) ; hypotension (prazosine, non testee dans les resumes lus, mémoire, non vérifié) ; produits controles (methylphenidate, modafinil : mémoire, non vérifié).
- Non verifie : statut generique/hors brevet de chaque molecule selon les pays, autorisations de mise sur le marche (mémoire, non vérifié).

## Bloc de soumission
```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Galantamine",
   "pmid": "16806095",
   "rationale": "RCT in 16 people with schizophrenia/schizoaffective disorder stabilised on risperidone (8 vs 8, 8 weeks): RBANS total score improved more with galantamine than placebo (12.1 vs 0.5, p<0.04). Very small; a later 58-person RCT (PMID 28590362) found no cognitive benefit versus placebo. Cholinesterase inhibitor generic; main use in Alzheimer disease (memory, not verified here). Evidence for off-label cognition use is mixed."
  },
  {
   "name": "Nimodipine",
   "pmid": "15692125",
   "rationale": "RCT, 242 patients with subcortical vascular dementia, nimodipine 90 mg/day vs placebo for 52 weeks: primary outcome (SCAG) not significant, but fewer MMSE deteriorations (28.1% vs 50.5%) and fewer cardiovascular/cerebrovascular events; worst-rank analysis favoured nimodipine. Mixed/secondary-outcome evidence."
  },
  {
   "name": "Cilostazol",
   "pmid": "38048134",
   "rationale": "COMCID phase 2 RCT, 159 patients with mild cognitive impairment, 50 mg twice daily up to 96 weeks: no significant difference in MMSE change vs placebo; well tolerated, one subdural haematoma in the cilostazol arm. Null result on cognition, useful as a safety/negative-evidence entry."
  },
  {
   "name": "Prazosin",
   "pmid": "23846759",
   "rationale": "15-week RCT, 67 active-duty soldiers with combat PTSD and nightmares: prazosin (titrated to nightmare response) improved nightmares, sleep quality, global function and CAPS score vs placebo; blood pressure changes did not differ. An earlier crossover in 10 veterans (PMID 12562588) was also positive. Orthostatic hypotension is a known class concern (not tested here)."
  },
  {
   "name": "Modafinil",
   "pmid": "28404841",
   "rationale": "MIDAS phase 2 crossover RCT, 36 stroke survivors with persistent fatigue, 200 mg/day for 6 weeks: lower fatigue score and better quality of life vs placebo; cognition (MoCA) not significantly improved. A separate 41-patient RCT (PMID 26534969, 400 mg/day) missed its primary endpoint. Small, mixed."
  },
  {
   "name": "Mirtazapine",
   "pmid": "40135470",
   "rationale": "MIRAGE RCT, 60 adults aged 65+ with chronic insomnia, 7.5 mg vs placebo for 28 days: ISI change -6.5 vs -2.9 (p=0.003); no severe adverse events, but 6 vs 1 discontinuations for adverse events in the mirtazapine group. Short, single-centre."
  },
  {
   "name": "Methylphenidate (apathy in Alzheimer disease)",
   "pmid": "34570180",
   "rationale": "ADMET 2 RCT, 200 participants with Alzheimer disease and apathy, 10 mg twice daily vs placebo for 6 months: larger fall in NPI apathy score (mean difference -1.25, p=0.002); ADCS-CGIC not significant (p=0.07); cognition and quality of life not different; no serious adverse event related to the drug. Earlier 6-week RCT (PMID 24021498) gave mixed results. Controlled substance."
  },
  {
   "name": "Amantadine (disorders of consciousness after brain injury)",
   "pmid": "22375973",
   "rationale": "RCT, 184 patients in vegetative or minimally conscious state after severe traumatic brain injury, 4 weeks vs placebo: faster functional recovery on the Disability Rating Scale during treatment (p=0.007), but the gain slowed after stopping and overall improvement at week 6 was similar; no significant difference in serious adverse events."
  },
  {
   "name": "Citalopram (agitation in Alzheimer disease)",
   "pmid": "24549548",
   "rationale": "CitAD RCT, 186 patients, citalopram 10 titrated to 30 mg/day for 9 weeks plus psychosocial intervention: improved agitation (NBRS-A, mADCS-CGIC) and caregiver distress vs placebo, but cognition worsened (-1.05 MMSE points) and QTc rose (18.1 ms). The authors note these effects may limit practical use at 30 mg/day."
  },
  {
   "name": "Minocycline (adjunct in treatment-resistant depression)",
   "pmid": "36103181",
   "rationale": "Multicentre RCT, 168 analysed patients, 200 mg/day add-on for 6 weeks: no difference in MADRS vs placebo, well tolerated. Null result; included as negative evidence on the anti-inflammatory repurposing hypothesis, a candidate for a low tier."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
