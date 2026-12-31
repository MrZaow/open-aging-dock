<!-- task_key=generics_evidence_audit:aliskiren | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Aliskirène : audit des preuves humaines (générique Rx)

Résumé pour discussion avec un médecin uniquement. Aucun conseil posologique ni d'automédication ; les doses citées sont des régimes observés dans les essais.

**Verdict : TIER_4.** Un antihypertenseur établi, sans bénéfice démontré sur des critères cliniques et avec des signaux de tolérance défavorables ; aucun argument de longévité.

## Sources lues (résumés PubMed)
- PMID 23121378 (ALTITUDE, N Engl J Med 2012) : 8561 patients diabétiques de type 2, aliskirène 300 mg/j ou placebo en ajout à un IEC/ARA2 ; arrêt prématuré. Critère composite 18,3 % vs 17,1 % (HR 1,08 ; IC95 % 0,98-1,20 ; p = 0,12). Hyperkaliémie (K+ ≥ 6 mmol/L) 11,2 % vs 7,2 % ; hypotension 12,1 % vs 8,3 %. Les auteurs concluent que l'ajout n'est pas étayé et peut être nocif.
- PMID 27043774 (ATMOSPHERE, N Engl J Med 2016) : insuffisance cardiaque à fraction d'éjection réduite ; énalapril vs aliskirène 300 mg vs association. Association vs énalapril HR 0,93 (0,85-1,03) ; aliskirène vs énalapril HR 0,99 (0,90-1,10), non-infériorité non atteinte. Association : hypotension 13,8 % vs 11,0 %, créatinine élevée 4,1 % vs 2,7 %, potassium élevé 17,1 % vs 12,5 %.
- PMID 23478743 (ASTRONAUT, JAMA 2013) : 1639 patients hospitalisés pour insuffisance cardiaque (FE ≤ 40 %), aliskirène 150 mg puis 300 mg si toléré vs placebo. Décès CV ou réhospitalisation à 6 mois : 24,9 % vs 26,5 % (HR 0,92 ; 0,76-1,12) ; à 12 mois HR 0,93 (0,79-1,09). Hyperkaliémie, hypotension et atteinte rénale plus fréquentes sous aliskirène.
- PMID 18525041 (AVOID, N Engl J Med 2008) : 599 patients hypertendus diabétiques néphropathes sous losartan 100 mg ; aliskirène 150 puis 300 mg pendant 6 mois ; rapport albumine/créatinine urinaire réduit de 20 % (IC95 % 9-30) ; critère intermédiaire, événements indésirables comparables.
- PMID 28379619 (revue Cochrane 2017) : 12 essais, 7439 patients, hypertension légère à modérée, 8 semaines en moyenne ; baisse tensionnelle dose-dépendante (300 mg : -7,88/-4,49 mmHg vs placebo) ; pas d'excès de mortalité ni d'événements graves à court terme ; diarrhée augmentée à 600 mg.

## Surveillance biologique
Kaliémie et créatinine/eGFR sont les paramètres pertinents d'après les essais ci-dessus. Lipides et HbA1c : non abordés dans les résumés lus.

## Statut et contre-indications
Médicament Rx ; usage pour la longévité hors AMM et non étayé. Contre-indications de l'étiquette (grossesse, angio-œdème, association à un IEC/ARA2 chez le diabétique ou l'insuffisant rénal) : (mémoire, non vérifié). Pharmacocinétique : (mémoire, non vérifié).

## Limites
Essais financés par Novartis ; résumés seulement, textes complets non lus ; pas de recherche exhaustive (une trentaine de requêtes au plus).

## Bloc json
```json
{
 "id": "aliskiren",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Aliskirène",
 "name_en": "Aliskiren",
 "subtitle_fr": "Inhibiteur direct de la rénine (Rx) · antihypertenseur, pas de bénéfice démontré sur la mortalité ou les événements",
 "subtitle_en": "Direct renin inhibitor (Rx) · antihypertensive, no demonstrated benefit on mortality or hard outcomes",
 "verdict_fr": "Pas de piste longévité : trois grands essais randomisés (ALTITUDE, ATMOSPHERE, ASTRONAUT) n'ont montré aucun bénéfice sur les événements cardiovasculaires, rénaux ou la mortalité, avec plus d'hyperkaliémie et d'hypotension en association à un IEC ou un ARA2. Médicament à visée antihypertensive, à discuter uniquement avec un médecin.",
 "verdict_en": "No longevity case: three large randomized trials (ALTITUDE, ATMOSPHERE, ASTRONAUT) showed no benefit on cardiovascular, renal or mortality outcomes, with more hyperkalemia and hypotension when combined with an ACE inhibitor or ARB. A blood-pressure drug, to be discussed with a physician only.",
 "profile_fr": "Médicament sur ordonnance, indiqué contre l'hypertension. Il abaisse la tension de façon dose-dépendante (revue Cochrane), mais les essais sur critères cliniques dans le diabète de type 2 et l'insuffisance cardiaque sont neutres, avec des signaux de tolérance défavorables.",
 "profile_en": "Prescription drug indicated for hypertension. It lowers blood pressure in a dose-related way (Cochrane review), but outcome trials in type 2 diabetes and heart failure were neutral, with unfavourable tolerability signals.",
 "dose_form_fr": "Régimes observés dans les essais uniquement, pas une recommandation : 300 mg par jour (ALTITUDE, ATMOSPHERE), 150 mg portés à 300 mg si toléré (ASTRONAUT, AVOID, ajouté à losartan 100 mg). Comprimés oraux. Toute décision relève du médecin.",
 "dose_form_en": "Regimens observed in trials only, not a recommendation: 300 mg daily (ALTITUDE, ATMOSPHERE), 150 mg increased to 300 mg if tolerated (ASTRONAUT, AVOID, added to losartan 100 mg). Oral tablets. Any decision belongs to the physician.",
 "safety_fr": "Hyperkaliémie (K+ ≥ 6 mmol/L : 11,2 % vs 7,2 %) et hypotension (12,1 % vs 8,3 %) plus fréquentes que sous placebo dans ALTITUDE ; potassium et créatinine élevés plus fréquents avec l'association à l'énalapril dans ATMOSPHERE ; hyperkaliémie, hypotension et atteinte rénale plus fréquentes dans ASTRONAUT. Suivi de la kaliémie et de la fonction rénale (eGFR) en cas d'usage. Grossesse, angio-œdème et association à un IEC/ARA2 chez le diabétique ou l'insuffisant rénal : contre-indications ou mises en garde de l'étiquette (mémoire, non vérifié). Usage hors AMM pour la longévité : non étayé.",
 "safety_en": "Hyperkalemia (K+ ≥ 6 mmol/L: 11.2% vs 7.2%) and hypotension (12.1% vs 8.3%) were more frequent than with placebo in ALTITUDE; elevated potassium and creatinine were more frequent with the enalapril combination in ATMOSPHERE; hyperkalemia, hypotension and renal impairment were more frequent in ASTRONAUT. Potassium and kidney function (eGFR) monitoring apply if used. Pregnancy, angioedema and combination with an ACE inhibitor/ARB in people with diabetes or renal impairment are label contraindications or warnings (memory, not verified). Off-label use for longevity: not supported.",
 "human_evidence_fr": "ALTITUDE (8561 patients diabétiques de type 2, ajout à IEC/ARA2, suivi médian 32,9 mois) : critère composite 18,3 % vs 17,1 % (HR 1,08 ; IC95 % 0,98-1,20), arrêt prématuré, effet possiblement délétère. ATMOSPHERE (insuffisance cardiaque à FE réduite) : aliskirène vs énalapril HR 0,99 (0,90-1,10), non-infériorité non démontrée ; association vs énalapril HR 0,93 (0,85-1,03). ASTRONAUT (1639 patients hospitalisés) : décès CV ou réhospitalisation à 6 mois HR 0,92 (0,76-1,12). AVOID (599 patients) : rapport albumine/créatinine urinaire -20 % sous aliskirène 300 mg ajouté à losartan (critère intermédiaire). Cochrane : baisse tensionnelle dose-dépendante (300 mg : -7,9/-4,5 mmHg vs placebo), sans surmortalité à court terme.",
 "human_evidence_en": "ALTITUDE (8561 patients with type 2 diabetes, added to ACE inhibitor/ARB, median follow-up 32.9 months): composite outcome 18.3% vs 17.1% (HR 1.08; 95% CI 0.98-1.20), stopped early, possibly harmful. ATMOSPHERE (heart failure with reduced EF): aliskiren vs enalapril HR 0.99 (0.90-1.10), noninferiority not met; combination vs enalapril HR 0.93 (0.85-1.03). ASTRONAUT (1639 hospitalized patients): CV death or HF rehospitalization at 6 months HR 0.92 (0.76-1.12). AVOID (599 patients): urinary albumin-to-creatinine ratio -20% with aliskiren 300 mg added to losartan (surrogate endpoint). Cochrane: dose-related blood pressure reduction (300 mg: -7.9/-4.5 mmHg vs placebo), no excess short-term mortality.",
 "pk_liver_fr": "Pharmacocinétique et métabolisme hépatique : non lus dans les sources consultées (mémoire, non vérifié : faible biodisponibilité orale, élimination surtout inchangée). Contrôle de l'eGFR et de la kaliémie pertinent dans les essais.",
 "pk_liver_en": "Pharmacokinetics and hepatic metabolism: not read in the sources consulted (memory, not verified: low oral bioavailability, mostly eliminated unchanged). eGFR and potassium monitoring were relevant in the trials.",
 "pmids": [
  "23121378",
  "27043774",
  "23478743",
  "18525041",
  "28379619"
 ],
 "refs": [
  {
   "label": "ALTITUDE, N Engl J Med 2012",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23121378/"
  },
  {
   "label": "ATMOSPHERE, N Engl J Med 2016",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27043774/"
  },
  {
   "label": "ASTRONAUT, JAMA 2013",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23478743/"
  },
  {
   "label": "AVOID, N Engl J Med 2008",
   "url": "https://pubmed.ncbi.nlm.nih.gov/18525041/"
  },
  {
   "label": "Cochrane, tension artérielle, 2017",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28379619/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.