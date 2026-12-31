<!-- task_key=generics_evidence_audit:sitagliptin | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Sitagliptine : audit des preuves (générique Rx, résumé pour discussion avec un médecin)

**Verdict : TIER_4.** La sitagliptine est un antidiabétique de type 2 sur ordonnance. Les essais lus montrent une sécurité cardiovasculaire (non-infériorité vs placebo) mais aucun bénéfice cardiovasculaire ni de longévité. Aucun conseil de dose personnel : toute décision relève d'un médecin.

## Essais et méta-analyses lus (résumés PubMed)
- **TECOS** (PMID 26052984, N Engl J Med 2015) : essai randomisé en double aveugle, 14 671 patients diabétiques de type 2 avec maladie cardiovasculaire, sitagliptine ou placebo ajouté au traitement habituel, suivi médian 3,0 ans. Critère principal (mort CV, IDM ou AVC non fatal, angor instable hospitalisé) : 839 patients (11,4 %) vs 851 (11,6 %), HR 0,98 (IC 95 % 0,88-1,09), non-infériorité (P<0,001). Hospitalisation pour insuffisance cardiaque : HR 1,00 (0,83-1,20). Pancréatite aiguë P=0,07, cancer du pancréas P=0,32. HbA1c : -0,29 point (-0,32 à -0,27). Financé par Merck Sharp & Dohme. Le schéma posologique exact n'est pas dans le résumé lu.
- **TECOS selon l'eGFR** (PMID 27742728, Diabetes Care 2017) : événements CV plus fréquents quand l'eGFR de départ est plus bas ; la sitagliptine n'est pas associée aux événements CV ou rénaux, quel que soit le stade (interaction P > 0,44). Le déclin de l'eGFR est le même dans les deux groupes, avec un écart constant de -1,3 mL/min/1,73 m² sous sitagliptine.
- **Ré-adjudication de TECOS et méta-analyse** (PMID 35715946, 2022) : HHF confirmés 224 (sitagliptine) vs 239 (placebo), HR 0,94 (0,78-1,13) ; concordance avec l'adjudication initiale 82,7 %. Méta-analyse de 4 essais DPP-4 vs placebo (43 522 patients) : HR 1,07 (0,83-1,39), hétérogénéité modérée (I² = 62 %). Étude liée au promoteur de TECOS (re-adjudication demandée suite à l'avis de la FDA).

## Suivi biologique
HbA1c et fonction rénale (eGFR) : le suivi de l'eGFR est justifié par TECOS-eGFR. Autres éléments de suivi, contre-indications (hypersensibilité), précautions (pancréatite, pemphigoïde bulleuse, hypoglycémie avec sulfamides/insuline) et élimination rénale : (mémoire, non vérifié).

## Statut hors AMM
L'indication autorisée est le diabète de type 2. Un usage « longévité » est hors AMM et non soutenu par les sources lues ; aucun résultat sur mortalité toutes causes, fragilité ou marqueurs du vieillissement n'a été lu.

## Pourquoi TIER_4
Sécurité CV rassurante, mais les études portent sur des diabétiques, avec un critère de sécurité ; absence de preuve de bénéfice de longévité chez des personnes sans diabète.

## Limites
Trois PMID lus (résumés seulement) ; texte intégral non lu ; recherche limitée à quelques requêtes PubMed ; données de sous-groupes d'âge non lues.

```json
{
 "id": "sitagliptin",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Sitagliptine",
 "name_en": "Sitagliptin",
 "subtitle_fr": "Inhibiteur de la DPP-4 (antidiabétique) : sécurité cardiovasculaire démontrée, pas de bénéfice de longévité démontré",
 "subtitle_en": "DPP-4 inhibitor (antidiabetic): cardiovascular safety shown, no longevity benefit shown",
 "verdict_fr": "Tier 4 : un essai majeur (TECOS, 14 671 patients diabétiques de type 2 avec maladie cardiovasculaire) montre la non-infériorité vs placebo sur les événements cardiovasculaires, sans bénéfice cardiovasculaire ; aucune preuve de longévité ou de vieillissement en bonne santé lue.",
 "verdict_en": "Tier 4: one major trial (TECOS, 14,671 patients with type 2 diabetes and cardiovascular disease) shows non-inferiority vs placebo on cardiovascular events, with no cardiovascular benefit; no longevity or healthy-aging evidence was found in the sources read.",
 "profile_fr": "Médicament sur ordonnance, générique, utilisé contre le diabète de type 2. Usage « longévité » hors AMM : à discuter uniquement avec un médecin.",
 "profile_en": "Prescription generic used for type 2 diabetes. Any longevity use is off-label: discuss only with a doctor.",
 "dose_form_fr": "Comprimé oral. Posologie : décidée par le médecin ; l'essai TECOS a ajouté la sitagliptine ou un placebo au traitement habituel (schéma précis non lu dans le résumé). Aucun conseil de dose personnel.",
 "dose_form_en": "Oral tablet. Dosing is set by the prescriber; TECOS added sitagliptin or placebo to usual care (exact regimen not read in the abstract). No personal dosing advice.",
 "safety_fr": "TECOS : pas de différence significative sur l'insuffisance cardiaque (HR 1,00 ; IC 95 % 0,83-1,20), la pancréatite aiguë (P=0,07) ni le cancer du pancréas (P=0,32). Suivi : HbA1c, fonction rénale (eGFR). Contre-indication connue : hypersensibilité à la molécule ; autres précautions (pancréatite, adaptation rénale, pemphigoïde bulleuse) (mémoire, non vérifié). Hypoglycémie possible avec sulfamides ou insuline (mémoire, non vérifié).",
 "safety_en": "TECOS: no significant difference in heart failure hospitalization (HR 1.00; 95% CI 0.83-1.20), acute pancreatitis (P=0.07) or pancreatic cancer (P=0.32). Monitoring: HbA1c, kidney function (eGFR). Known contraindication: hypersensitivity to the drug; other precautions (pancreatitis, renal adjustment, bullous pemphigoid) (memory, not verified). Hypoglycemia possible with sulfonylureas or insulin (memory, not verified).",
 "human_evidence_fr": "TECOS (PMID 26052984) : 14 671 patients, suivi médian 3,0 ans ; critère principal 11,4 % (sitagliptine) vs 11,6 % (placebo), HR 0,98 (IC 95 % 0,88-1,09), non-infériorité ; HbA1c -0,29 point. Sous-analyse eGFR (PMID 27742728) : pas d'effet clinique significatif sur les événements cardiovasculaires ou rénaux quel que soit l'eGFR de départ ; eGFR inférieur de 1,3 mL/min/1,73 m² en moyenne sous sitagliptine, écart constant. Ré-adjudication (PMID 35715946) : HHF HR 0,94 (0,78-1,13) ; méta-analyse de 4 essais DPP-4 (43 522 patients) HR 1,07 (0,83-1,39), hétérogénéité modérée. Aucun résultat lu sur la mortalité toutes causes, la fragilité ou des marqueurs du vieillissement.",
 "human_evidence_en": "TECOS (PMID 26052984): 14,671 patients, median follow-up 3.0 years; primary outcome 11.4% (sitagliptin) vs 11.6% (placebo), HR 0.98 (95% CI 0.88-1.09), non-inferior; HbA1c -0.29 points. eGFR sub-analysis (PMID 27742728): no clinically significant effect on cardiovascular or kidney outcomes at any baseline eGFR; eGFR lower by 1.3 mL/min/1.73 m² on average with sitagliptin, constant gap. Re-adjudication (PMID 35715946): HHF HR 0.94 (0.78-1.13); meta-analysis of 4 DPP-4 trials (43,522 patients) HR 1.07 (0.83-1.39), moderate heterogeneity. No results read on all-cause mortality, frailty or aging biomarkers.",
 "pk_liver_fr": "Élimination surtout rénale (mémoire, non vérifié) ; d'où le suivi de l'eGFR. Pas de donnée hépatique lue dans les sources consultées.",
 "pk_liver_en": "Eliminated mainly by the kidney (memory, not verified), hence eGFR monitoring. No liver data read in the sources consulted.",
 "pmids": [
  "26052984",
  "27742728",
  "35715946"
 ],
 "refs": [
  {
   "label": "TECOS, N Engl J Med 2015 (PMID 26052984)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/26052984/"
  },
  {
   "label": "TECOS eGFR, Diabetes Care 2017 (PMID 27742728)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27742728/"
  },
  {
   "label": "TECOS re-adjudication + DPP-4 HF meta-analysis, 2022 (PMID 35715946)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35715946/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.