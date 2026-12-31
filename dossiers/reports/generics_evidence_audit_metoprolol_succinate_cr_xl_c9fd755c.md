<!-- task_key=generics_evidence_audit:metoprolol_succinate_cr_xl | type=generics_evidence_audit | verdict=TIER_2 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Métoprolol succinate (CR/XL) : audit des preuves (générique Rx)

Résumé à discuter avec le médecin uniquement : ce document ne donne aucun conseil de dose ni d'automédication. Les schémas décrits sont ceux observés dans les essais.

## Verdict : TIER_2
Preuves solides de bénéfice sur la mortalité dans l'insuffisance cardiaque à fraction d'éjection réduite (MERIT-HF), mais ce sont des essais chez des patients cardiaques. Rien dans les sources lues ne porte sur le vieillissement ou sur des adultes sans indication cardiaque ; le bénéfice est nul ou non démontré après infarctus avec FEVG préservée (REDUCE-AMI). Le tier 2 reflète donc une preuve forte dans l'indication, hors AMM pour la longévité. (Le choix du palier reste un jugement de l'auditeur IA.)

## Essais lus (résumés PubMed)
- **MERIT-HF** (PMID 10376614) : 3991 patients, FEVG ≤ 0,40, NYHA II-IV, double aveugle, arrêt précoce, suivi moyen 1 an. Mortalité 7,2 % vs 11,0 % par patient-année, RR 0,66 (0,53-0,81) ; morts subites 79 vs 132 ; décès par aggravation de l'IC 30 vs 58. Schéma observé : 12,5 mg (NYHA III-IV) ou 25 mg (NYHA II), titration sur 8 semaines, dose cible 200 mg/jour.
- **Méta-analyse individuelle, 11 essais** (PMID 29040525) : 14 262 patients en rythme sinusal ; FEVG 40-49 % : mortalité toutes causes HR 0,59 (0,34-1,03), mortalité CV HR 0,48 (0,24-0,97) ; pas d'amélioration du pronostic en fibrillation atriale ; peu de patients avec FEVG ≥ 50 % (244), sans effet démontré.
- **REDUCE-AMI** (PMID 38587241) : 5020 patients, infarctus avec FEVG ≥ 50 %, ouvert ; décès ou infarctus HR 0,96 (0,79-1,16) ; événements de sécurité (bradycardie, bloc AV, hypotension, syncope, stimulateur) 3,4 % vs 3,2 %.
- **Méta-analyse individuelle après infarctus, FEVG légèrement réduite** (PMID 40897190) : 1885 patients, critère composite HR 0,75 (0,58-0,97).
- **Méta-analyse en réseau 2025, IC à FEVG réduite** (PMID 40892608) : 89 essais, 103 754 patients ; quadrithérapie (ARNi, bêtabloquant, ARM, iSGLT2) HR mortalité 0,39 (0,32-0,49) vs placebo. Seul le résumé a été lu ; l'effet du bêtabloquant isolé n'y est pas extrait ici.

## Suivi, contre-indications, statut
Les éléments suivants viennent de la mémoire et ne sont pas vérifiés : contre-indications (bradycardie sévère, bloc AV, choc cardiogénique, asthme sévère), arrêt progressif, suivi de la fréquence cardiaque, de la tension, de la kaliémie et de la fonction rénale selon le contexte, métabolisme par le CYP2D6. Usage « longévité » : hors AMM. À discuter avec le médecin ou le pharmacien.

## Non vérifié
Étiquette officielle, pharmacocinétique, données sur des adultes sans maladie cardiaque, effets sur le vieillissement. Aucun PMID cité n'est rétracté à ma connaissance (aucune mention de rétractation dans les notices lues).

## Bloc de données
```json
{
 "id": "metoprolol_succinate_cr_xl",
 "tier": 2,
 "category": "cardio",
 "rx": true,
 "name_fr": "Métoprolol succinate (CR/XL)",
 "name_en": "Metoprolol succinate (CR/XL)",
 "subtitle_fr": "Bêtabloquant à libération prolongée, preuves solides dans l'insuffisance cardiaque",
 "subtitle_en": "Extended-release beta-blocker with strong evidence in heart failure",
 "verdict_fr": "Médicament sur ordonnance dont le bénéfice sur la mortalité est démontré dans l'insuffisance cardiaque à fraction d'éjection réduite. Aucune donnée citée ici ne soutient un usage « longévité » chez une personne sans indication cardiaque : sujet à discuter avec le médecin uniquement.",
 "verdict_en": "Prescription drug with a demonstrated mortality benefit in heart failure with reduced ejection fraction. Nothing cited here supports a 'longevity' use in someone without a cardiac indication: a topic for discussion with a doctor only.",
 "profile_fr": "Bêtabloquant bêta-1 sélectif. Les essais cités portent sur des patients cardiaques (insuffisance cardiaque, infarctus), pas sur des adultes en bonne santé.",
 "profile_en": "Beta-1 selective beta-blocker. The trials cited enrolled cardiac patients (heart failure, myocardial infarction), not healthy adults.",
 "dose_form_fr": "Forme à libération prolongée, une prise par jour dans MERIT-HF. Schéma observé dans cet essai : départ à 12,5 mg (NYHA III-IV) ou 25 mg (NYHA II), titration sur 8 semaines vers une dose cible de 200 mg par jour. Il s'agit d'un schéma d'essai chez des patients cardiaques, pas d'une recommandation : toute décision de dose revient au médecin.",
 "dose_form_en": "Extended-release form, once daily in MERIT-HF. Regimen observed in that trial: start at 12.5 mg (NYHA III-IV) or 25 mg (NYHA II), up-titrated over 8 weeks toward a target of 200 mg daily. This is a trial regimen in cardiac patients, not a recommendation: any dosing decision belongs to the doctor.",
 "safety_fr": "Dans REDUCE-AMI, les hospitalisations pour bradycardie, bloc auriculo-ventriculaire de degré 2 ou 3, hypotension, syncope ou pose de stimulateur ont concerné 3,4 % (bêtabloquant) contre 3,2 % (sans). Contre-indications, interactions et arrêt progressif : à voir avec le médecin ou le pharmacien (mémoire, non vérifié : bradycardie sévère, bloc AV, choc cardiogénique, asthme sévère ; ne pas arrêter brutalement). Suivi habituel à discuter avec le médecin : fréquence cardiaque, tension, kaliémie et fonction rénale selon le contexte (mémoire, non vérifié). Usage « longévité » : hors AMM.",
 "safety_en": "In REDUCE-AMI, hospitalisation for bradycardia, second- or third-degree AV block, hypotension, syncope or pacemaker implantation occurred in 3.4% (beta-blocker) vs 3.2% (no beta-blocker). Contraindications, interactions and tapering: to review with the doctor or pharmacist (from memory, not verified: severe bradycardia, AV block, cardiogenic shock, severe asthma; not to be stopped abruptly). Usual monitoring to discuss with the doctor: heart rate, blood pressure, potassium and kidney function depending on context (from memory, not verified). Use for 'longevity' is off-label.",
 "human_evidence_fr": "MERIT-HF (3991 patients, FEVG ≤ 0,40, NYHA II-IV, suivi moyen 1 an, arrêt précoce) : mortalité toutes causes 7,2 % vs 11,0 % par patient-année, RR 0,66 (IC 95 % 0,53-0,81) ; morts subites 79 vs 132. Méta-analyse individuelle de 11 essais en rythme sinusal (14 262 patients) : réduction de la mortalité, FEVG 40-49 % : HR 0,59 (0,34-1,03) pour la mortalité toutes causes, 0,48 (0,24-0,97) pour la mortalité cardiovasculaire. REDUCE-AMI (5020 patients, infarctus avec FEVG ≥ 50 %, ouvert, métoprolol ou bisoprolol) : critère décès ou infarctus HR 0,96 (0,79-1,16), pas de bénéfice démontré. Méta-analyse individuelle après infarctus avec FEVG légèrement réduite (1885 patients) : critère composite HR 0,75 (0,58-0,97). Méta-analyse en réseau 2025 (89 essais) : le bêtabloquant fait partie de la quadrithérapie de l'IC à FEVG réduite (HR mortalité 0,39 pour l'association complète versus placebo). Aucun essai cité ne teste un effet sur le vieillissement.",
 "human_evidence_en": "MERIT-HF (3991 patients, LVEF ≤ 0.40, NYHA II-IV, mean follow-up 1 year, stopped early): all-cause mortality 7.2% vs 11.0% per patient-year, RR 0.66 (95% CI 0.53-0.81); sudden deaths 79 vs 132. Individual-patient meta-analysis of 11 trials in sinus rhythm (14,262 patients): mortality reduced; for LVEF 40-49%, all-cause mortality HR 0.59 (0.34-1.03), cardiovascular death HR 0.48 (0.24-0.97). REDUCE-AMI (5020 patients, MI with LVEF ≥ 50%, open-label, metoprolol or bisoprolol): death or MI HR 0.96 (0.79-1.16), no benefit shown. Individual-patient meta-analysis after MI with mildly reduced LVEF (1885 patients): composite endpoint HR 0.75 (0.58-0.97). 2025 network meta-analysis (89 trials): beta-blocker is part of the quadruple therapy for HFrEF (mortality HR 0.39 for the full combination vs placebo). No cited trial tests an effect on aging.",
 "pk_liver_fr": "Aucune donnée pharmacocinétique n'a été lue dans les résumés consultés. De mémoire (non vérifié) : métabolisme hépatique surtout par le CYP2D6, donc interactions possibles avec des inhibiteurs de cette enzyme ; à vérifier avec le pharmacien.",
 "pk_liver_en": "No pharmacokinetic data were read in the abstracts consulted. From memory (not verified): mainly hepatic metabolism via CYP2D6, so interactions with inhibitors of that enzyme are possible; to check with a pharmacist.",
 "pmids": [
  "10376614",
  "29040525",
  "38587241",
  "40897190",
  "40892608"
 ],
 "refs": [
  {
   "label": "MERIT-HF, Lancet 1999",
   "url": "https://pubmed.ncbi.nlm.nih.gov/10376614/"
  },
  {
   "label": "Beta-blockers by LVEF, individual patient data, Eur Heart J 2018",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29040525/"
  },
  {
   "label": "REDUCE-AMI, N Engl J Med 2024",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38587241/"
  },
  {
   "label": "Beta-blockers after MI with mildly reduced LVEF, IPD meta-analysis, Lancet 2025",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40897190/"
  },
  {
   "label": "HFrEF network meta-analysis, J Am Coll Cardiol 2025",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40892608/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.