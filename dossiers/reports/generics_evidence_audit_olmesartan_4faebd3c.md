<!-- task_key=generics_evidence_audit:olmesartan | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Olmésartan : audit des preuves (générique Rx)

Résumé à discuter avec le médecin seulement. Aucune dose personnelle ni automédication ; les schémas ci-dessous sont ceux observés dans les essais.

## Ce que les résumés PubMed disent
- **ROADMAP** (PMID 21388309) : 4447 patients diabétiques de type 2, olmésartan 40 mg/j ou placebo, médiane 3,2 ans. Microalbuminurie 8,2 % contre 9,8 %, HR 0,77 (0,63-0,94). Décès cardiovasculaires 15 (0,7 %) contre 3 (0,1 %), P=0,01 ; chez les coronariens 11/564 (2,0 %) contre 1/540 (0,2 %). Les auteurs jugent ce signal préoccupant.
- **ROADMAP, sous-groupe hypertendu** (PMID 22418908) : 4020 patients, HR 0,75 (0,61-0,92) ; événements cardiovasculaires comparables (4,6 % contre 4,4 %).
- **ORIENT** (PMID 21993710) : 577 patients (Japonais, Chinois) avec néphropathie avérée, olmésartan 10-40 mg/j, 3,2 ans ; critère composite HR 0,97 (0,75-1,24) ; décès cardiovasculaires 10 contre 3 ; hyperkaliémie 9,2 % contre 5,3 %.
- **Entéropathie** (PMID 22728033) : série de 22 patients (âge médian 69,5), diarrhée chronique, perte de poids, atrophie villositaire ; amélioration clinique et histologique à l'arrêt. Série de cas : pas d'incidence estimable.
- **Méta-analyse en réseau** (PMID 38861046) : 193 études, olmésartan classé premier sur la tension systolique et diastolique de consultation ; résumé non critique sur les biais.

## Surveillance (à discuter avec le médecin)
Créatinine/DFGe, potassium (hyperkaliémie dans ORIENT), tension artérielle ; symptômes digestifs persistants (diarrhée, perte de poids).

## Statut et limites
Générique sur ordonnance, indication hypertension ; tout usage de longévité est hors AMM. Aucune donnée de longévité retrouvée. Non lu : notice officielle, grossesse/contre-indications détaillées (mémoire, non vérifié), pharmacocinétique. Des études supplémentaires (ex. essais ORIENT post-hoc) n'ont pas été lues en détail.

**Verdict : TIER_3** (preuve indirecte, signal de sécurité cardiovasculaire dans les sous-groupes coronariens).

```json
{
 "id": "olmesartan",
 "tier": 3,
 "category": "cardio",
 "rx": true,
 "name_fr": "Olmésartan",
 "name_en": "Olmesartan",
 "subtitle_fr": "Antagoniste des récepteurs de l'angiotensine II (sartan), générique",
 "subtitle_en": "Angiotensin II receptor blocker (sartan), generic",
 "verdict_fr": "Médicament antihypertenseur établi, mais aucune donnée de longévité ni de réduction de mortalité démontrée. L'essai ROADMAP a retardé l'apparition d'une microalbuminurie, avec un signal de décès cardiovasculaire plus fréquent chez les patients coronariens. À discuter avec le médecin uniquement.",
 "verdict_en": "Established antihypertensive drug, but no longevity data and no demonstrated mortality reduction. The ROADMAP trial delayed onset of microalbuminuria, with a signal of more cardiovascular deaths in patients with coronary heart disease. For discussion with a doctor only.",
 "profile_fr": "Sartan sur ordonnance, utilisé contre l'hypertension. Les essais cités portent sur des adultes diabétiques de type 2 (prévention de la microalbuminurie ; néphropathie avérée). Aucun essai de longévité chez des sujets sains n'a été retrouvé dans cette revue.",
 "profile_en": "Prescription sartan used for hypertension. The cited trials enrolled adults with type 2 diabetes (prevention of microalbuminuria; overt nephropathy). No longevity trial in healthy people was found in this review.",
 "dose_form_fr": "Comprimés oraux, prescription médicale. Régimes observés dans les essais : 40 mg une fois par jour (ROADMAP) ; 10 à 40 mg une fois par jour (ORIENT). Ce ne sont pas des recommandations de dose : toute décision revient au médecin.",
 "dose_form_en": "Oral tablets, prescription only. Regimens observed in trials: 40 mg once daily (ROADMAP); 10 to 40 mg once daily (ORIENT). These are not dose recommendations: any decision belongs to the prescribing doctor.",
 "safety_fr": "Signal ROADMAP : décès cardiovasculaires plus nombreux sous olmésartan (15 contre 3), dont 11/564 contre 1/540 chez les coronariens (PMID 21388309) ; ORIENT : décès cardiovasculaires 10 contre 3 et hyperkaliémie 9,2 % contre 5,3 % (PMID 21993710). Entéropathie sévère de type sprue décrite dans une série de 22 patients, avec guérison à l'arrêt (PMID 22728033). Suivi à discuter avec le médecin : créatinine/DFGe, potassium, tension. Les sartans sont en général déconseillés pendant la grossesse (mémoire, non vérifié). Off-label pour toute indication de longévité.",
 "safety_en": "ROADMAP signal: more cardiovascular deaths on olmesartan (15 vs 3), including 11/564 vs 1/540 in patients with coronary disease (PMID 21388309); ORIENT: cardiovascular deaths 10 vs 3 and hyperkalaemia 9.2% vs 5.3% (PMID 21993710). Severe sprue-like enteropathy described in a 22-patient series, with recovery after stopping (PMID 22728033). Monitoring to discuss with the doctor: creatinine/eGFR, potassium, blood pressure. Sartans are generally not advised in pregnancy (memory, not verified). Off-label for any longevity use.",
 "human_evidence_fr": "ROADMAP (4447 diabétiques de type 2, 40 mg/j contre placebo, médiane 3,2 ans) : microalbuminurie chez 8,2 % contre 9,8 %, HR 0,77 (IC95 0,63-0,94) (PMID 21388309) ; sous-groupe hypertendu, HR 0,75 (PMID 22418908). ORIENT (577 patients, néphropathie avérée) : critère rénal composite non amélioré, HR 0,97 (0,75-1,24) (PMID 21993710). Méta-analyse en réseau de 193 études : olmésartan en tête pour la baisse de tension de consultation (PMID 38861046). Aucun résultat sur la longévité.",
 "human_evidence_en": "ROADMAP (4447 type 2 diabetics, 40 mg/day vs placebo, median 3.2 years): microalbuminuria in 8.2% vs 9.8%, HR 0.77 (95% CI 0.63-0.94) (PMID 21388309); hypertensive subgroup HR 0.75 (PMID 22418908). ORIENT (577 patients, overt nephropathy): composite renal outcome not improved, HR 0.97 (0.75-1.24) (PMID 21993710). Network meta-analysis of 193 studies: olmesartan ranked highest for office blood pressure lowering (PMID 38861046). No longevity outcome.",
 "pk_liver_fr": "Non vérifié dans les résumés lus : pharmacocinétique et métabolisme hépatique à voir dans la notice officielle avec le médecin ou le pharmacien.",
 "pk_liver_en": "Not verified in the abstracts read: pharmacokinetics and hepatic handling to be checked in the official label with a doctor or pharmacist.",
 "pmids": [
  "21388309",
  "22418908",
  "21993710",
  "22728033",
  "38861046"
 ],
 "refs": [
  {
   "label": "PubMed 21388309",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21388309/"
  },
  {
   "label": "PubMed 22418908",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22418908/"
  },
  {
   "label": "PubMed 21993710",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21993710/"
  },
  {
   "label": "PubMed 22728033",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22728033/"
  },
  {
   "label": "PubMed 38861046",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38861046/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.