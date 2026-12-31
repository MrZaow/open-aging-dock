<!-- task_key=generics_evidence_audit:tibolone | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Tibolone : audit de preuves (générique Rx)

**Verdict : TIER_4.** Résumé de discussion avec le médecin uniquement ; aucun conseil de dose personnel.

## Ce qui a été lu (résumés PubMed)
- **LIFT (PMID 18703472)** : 4538 femmes de 60 à 85 ans, ostéoporose, tibolone 1,25 mg/j contre placebo, 34 mois en médiane. Fractures vertébrales RR 0,55, non vertébrales RR 0,74, cancer du sein invasif RR 0,32, cancer du côlon RR 0,31 ; AVC RR 2,19 (IC95 % 1,14-4,23), essai arrêté en février 2006. Pas de différence significative pour la maladie coronarienne ni la thromboembolie veineuse.
- **LIBERATE (PMID 19167925)** : 3098 femmes (analyse ITT) avec cancer du sein et bouffées de chaleur, tibolone 2,5 mg/j contre placebo, suivi médian 3,1 ans. Récidive 237/1556 (15,2 %) contre 165/1542 (10,7 %), HR 1,40 (1,14-1,70). Bouffées de chaleur et densité osseuse améliorées.
- **Cochrane 2016 (PMID 27733017)** : 46 essais, 19 976 femmes. Bouffées de chaleur : SMD -0,99 (atténué à -0,61 sans les essais à risque de biais d'attrition). Saignements non programmés OR 2,79. Cancer du sein : OR 1,5 (1,21-1,85) avec antécédent ; sans antécédent pas de différence (très faible qualité). Événements cérébrovasculaires OR 1,74 (0,99-3,04), non concluant. Cancer de l'endomètre OR 2,04 (0,79-5,24), non concluant.
- **Méta-analyse lipides 2021 (PMID 33865986)** : 26 essais ; cholestérol total -18,55 mg/dL, HDL -9,42 mg/dL, triglycérides -21,43 mg/dL.

## Évaluation
Les preuves humaines portent sur les symptômes de la ménopause et l'os, pas sur le vieillissement. Le signal d'AVC chez les femmes âgées et la hausse de récidive du cancer du sein sont des risques majeurs. D'où TIER_4. Non lu ou non vérifié : pharmacocinétique et effet hépatique (non couverts par les résumés lus), statut réglementaire précis par pays (mémoire, non vérifié : commercialisé dans plusieurs pays hors États-Unis).

```json
{
 "id": "tibolone",
 "tier": 4,
 "category": "muscle",
 "rx": true,
 "name_fr": "Tibolone",
 "name_en": "Tibolone",
 "subtitle_fr": "Stéroïde de synthèse (œstrogénique, progestatif, androgénique) pour symptômes de la ménopause",
 "subtitle_en": "Synthetic steroid (estrogenic, progestogenic, androgenic) for menopausal symptoms",
 "verdict_fr": "Pas un médicament de longévité : l'os est protégé, mais un excès d'AVC chez les femmes âgées (LIFT) et plus de récidives de cancer du sein (LIBERATE) pèsent contre.",
 "verdict_en": "Not a longevity drug: bone is protected, but excess stroke in older women (LIFT) and more breast cancer recurrence (LIBERATE) weigh against it.",
 "profile_fr": "Médicament sur ordonnance, utilisé hors longévité pour les bouffées de chaleur et la prévention de la perte osseuse. À discuter uniquement avec un médecin.",
 "profile_en": "Prescription drug, used outside longevity for hot flushes and prevention of bone loss. Discuss only with a doctor.",
 "dose_form_fr": "Comprimé oral quotidien. Régimes observés dans les essais : 1,25 mg/j (LIFT, femmes de 60 à 85 ans ostéoporotiques) et 2,5 mg/j (LIBERATE, femmes ayant eu un cancer du sein). Ce ne sont pas des recommandations de dose.",
 "dose_form_en": "Daily oral tablet. Regimens observed in trials: 1.25 mg/day (LIFT, osteoporotic women aged 60-85) and 2.5 mg/day (LIBERATE, women with prior breast cancer). These are not dosing recommendations.",
 "safety_fr": "LIFT : risque d'AVC augmenté (risque relatif 2,19 ; IC95 % 1,14-4,23), essai arrêté pour cette raison. LIBERATE : récidive de cancer du sein 15,2 % contre 10,7 % sous placebo (HR 1,40). Cochrane : saignements non programmés plus fréquents (OR 2,79). Contre-indications à discuter avec le médecin : antécédent de cancer du sein, d'AVC ou d'autres accidents cérébro-vasculaires. Suivi biologique évoqué : lipides (baisse du cholestérol total, du HDL et des triglycérides selon une méta-analyse). Hors indication pour la longévité.",
 "safety_en": "LIFT: increased stroke risk (relative hazard 2.19; 95% CI 1.14-4.23), trial stopped for this reason. LIBERATE: breast cancer recurrence 15.2% vs 10.7% on placebo (HR 1.40). Cochrane: more unscheduled bleeding (OR 2.79). Contraindications to discuss with a doctor: history of breast cancer, stroke or other cerebrovascular events. Laboratory monitoring mentioned: lipids (lower total cholesterol, HDL and triglycerides in a meta-analysis). Off-label for longevity.",
 "human_evidence_fr": "LIFT (4538 femmes, 34 mois en médiane) : fractures vertébrales 70 contre 126 pour 1000 personnes-années (RR 0,55), cancer du sein invasif RR 0,32, mais AVC en excès. Cochrane 2016 (46 essais, 19 976 femmes) : bouffées de chaleur réduites par rapport au placebo ; cancer du sein OR 1,5 chez les femmes ayant déjà eu un cancer. Aucun essai sur la durée de vie ou le vieillissement.",
 "human_evidence_en": "LIFT (4538 women, median 34 months): vertebral fractures 70 vs 126 per 1000 person-years (RH 0.55), invasive breast cancer RH 0.32, but excess stroke. Cochrane 2016 (46 trials, 19,976 women): hot flushes reduced vs placebo; breast cancer OR 1.5 in women with prior breast cancer. No trial on lifespan or aging.",
 "pk_liver_fr": "Non vérifié dans les résumés lus ; à discuter avec le médecin ou le pharmacien.",
 "pk_liver_en": "Not verified in the abstracts read; to discuss with a doctor or pharmacist.",
 "pmids": [
  "18703472",
  "19167925",
  "27733017",
  "33865986"
 ],
 "refs": [
  {
   "label": "LIFT, NEJM 2008 (PMID 18703472)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/18703472/"
  },
  {
   "label": "LIBERATE, Lancet Oncol 2009 (PMID 19167925)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19167925/"
  },
  {
   "label": "Cochrane review 2016 (PMID 27733017)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27733017/"
  },
  {
   "label": "Lipid meta-analysis 2021 (PMID 33865986)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33865986/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.