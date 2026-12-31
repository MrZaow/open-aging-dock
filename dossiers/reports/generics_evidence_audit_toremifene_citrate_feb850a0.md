<!-- task_key=generics_evidence_audit:toremifene_citrate | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Torémifène (citrate) — audit des preuves humaines (générique Rx)

Synthèse destinée à une discussion avec un médecin, sans conseil posologique personnel ni automédication. Le torémifène est un SERM utilisé en cancérologie ; la recherche PubMed n'a trouvé aucun essai humain sur des critères de vieillissement. Les chiffres ci-dessous proviennent des résumés PubMed lus.

## Essais publiés
- **PMID 23234631** (J Urol 2013, phase III, double aveugle) : 646 hommes sous torémifène 80 mg/j vs 638 sous placebo, sous privation androgénique, suivi de 2 ans. Fractures vertébrales 4,9 % vs 2,5 % (réduction relative 50 %, IC 95 % -1,5 à 75,0, p = 0,05). DMO, marqueurs osseux et lipides améliorés. Thromboembolie veineuse 2,6 % vs 1,1 %.
- **PMID 23295793** (JCO 2013) : 1590 hommes avec HGPIN, torémifène 20 mg vs placebo pendant 3 ans ; cancer détecté chez 34,7 % (placebo) et 32,3 % (traitement), p = 0,39 : résultat négatif.
- **PMID 23679192** (BMC Cancer 2013) : 91 femmes, cancer du sein métastatique, torémifène 120 mg vs exémestane 25 mg ; bénéfice clinique 41,3 % vs 26,7 % (p = 0,14), PFS HR 0,61 (p = 0,045) ; petit essai.
- **PMID 22786516** (Cochrane 2012) : 7 essais, 2061 patientes, torémifène vs tamoxifène : ORR 25,8 % vs 26,9 %, TTP HR 1,08, OS HR 1,02 ; efficacité similaire.
- **PMID 24390230** (Mol Biol Rep 2014) : 9 essais, 4768 patientes ; efficacité similaire, moins de thromboembolie (4,7 % vs 7,0 %, p = 0,04) rapportée comparativement au tamoxifène.

## Lecture
Bénéfice osseux plausible mais limite statistiquement dans une population très spécifique (hommes sous privation androgénique) ; rien chez des adultes en bonne santé. Aucune donnée sur la mortalité ou les maladies liées à l'âge. Niveau 4 retenu.

## Sécurité et surveillance (à discuter avec un médecin)
Thromboembolie veineuse en excès dans l'essai de fracture. Allongement du QT, correction de K+/Mg, interactions CYP3A4 : (mémoire, non vérifié, non lu dans les résumés). Surveillance à discuter : ECG, K+, Mg, lipides, bilan hépatique. Statut hors AMM pour la longévité.

## Non vérifié
Étiquette officielle (boîte noire QT, contre-indications, pharmacocinétique) non consultée ; essais de lipides/os chez les femmes (PMID 29196963, 21638048) non lus.

## Bloc json
```json
{
 "id": "toremifene_citrate",
 "tier": 4,
 "category": "cells",
 "rx": true,
 "name_fr": "Torémifène (citrate)",
 "name_en": "Toremifene citrate",
 "subtitle_fr": "SERM indiqué en oncologie du sein ; aucune donnée de longévité",
 "subtitle_en": "SERM used in breast oncology; no longevity data",
 "verdict_fr": "Niveau 4 : médicament de cancérologie, sans essai humain sur le vieillissement. Les essais publiés concernent le cancer du sein métastatique, la fracture vertébrale sous privation androgénique (bénéfice limite) et la prévention du cancer de la prostate (négative). Risques notables (thromboembolie). À discuter uniquement avec un médecin.",
 "verdict_en": "Tier 4: an oncology drug with no human aging trial. Published trials cover metastatic breast cancer, vertebral fractures under androgen deprivation (borderline benefit) and prostate cancer prevention (negative). Notable risks (thromboembolism). Discuss only with a physician.",
 "profile_fr": "Modulateur sélectif des récepteurs aux œstrogènes (SERM), générique sur ordonnance. Comparé au tamoxifène dans le cancer du sein avancé : efficacité similaire (méta-analyse Cochrane, 7 essais, 2061 patientes ; ORR 25,8 % vs 26,9 %, PMID 22786516 ; méta-analyse de 9 essais, PMID 24390230). Aucun essai randomisé sur des critères de vieillissement n'a été retrouvé dans cette recherche.",
 "profile_en": "Selective estrogen receptor modulator (SERM), Rx generic. Compared with tamoxifen in advanced breast cancer: similar efficacy (Cochrane meta-analysis, 7 trials, 2061 patients; ORR 25.8% vs 26.9%, PMID 22786516; 9-trial meta-analysis, PMID 24390230). No randomized trial on aging endpoints was found in this search.",
 "dose_form_fr": "Régimes observés dans les essais uniquement : 80 mg par voie orale par jour pendant 2 ans chez des hommes sous privation androgénique (PMID 23234631) ; 20 mg par jour pendant 3 ans dans la néoplasie intraépithéliale prostatique de haut grade (PMID 23295793) ; 120 mg par jour dans le cancer du sein métastatique (PMID 23679192). Aucune recommandation posologique personnelle ; décision et dose relèvent du médecin.",
 "dose_form_en": "Trial regimens only: 80 mg orally daily for 2 years in men on androgen deprivation (PMID 23234631); 20 mg daily for 3 years in high-grade prostatic intraepithelial neoplasia (PMID 23295793); 120 mg daily in metastatic breast cancer (PMID 23679192). No personal dosing advice; the decision and dose rest with a physician.",
 "safety_fr": "Événements thromboemboliques veineux : 2,6 % (17/646) sous torémifène 80 mg vs 1,1 % (7/638) sous placebo (PMID 23234631). Allongement de l'intervalle QT avec mise en garde de l'étiquette, hypokaliémie/hypomagnésémie à corriger, interactions CYP3A4 (mémoire, non vérifié). Contre-indications habituelles : antécédents thromboemboliques, QT long (mémoire, non vérifié). Utilisation hors AMM pour la longévité : aucune indication reconnue. Suivi discuté avec le médecin : ECG/QT, K+ et Mg, lipides, bilan hépatique.",
 "safety_en": "Venous thromboembolic events: 2.6% (17/646) on toremifene 80 mg vs 1.1% (7/638) on placebo (PMID 23234631). QT prolongation with a labeled warning, hypokalemia/hypomagnesemia to be corrected, CYP3A4 interactions (memory, not verified). Usual contraindications: prior thromboembolism, long QT (memory, not verified). Off-label for longevity: no recognized indication. Monitoring to discuss with a physician: ECG/QT, K+ and Mg, lipids, liver tests.",
 "human_evidence_fr": "Fracture : essai de phase III en double aveugle, 1284 hommes sous privation androgénique, fractures vertébrales à 2 ans 4,9 % (placebo) vs 2,5 % (torémifène), réduction relative 50 % (IC 95 % -1,5 à 75,0, p = 0,05) ; densité osseuse et lipides améliorés (PMID 23234631). Prévention de la prostate : 1590 hommes avec HGPIN, cancer détecté chez 34,7 % (placebo) et 32,3 % (torémifène 20 mg), sans différence (p = 0,39) (PMID 23295793). Cancer du sein métastatique, 91 femmes : torémifène 120 mg vs exémestane, bénéfice clinique 41,3 % vs 26,7 % (p = 0,14) ; PFS HR 0,61 (p = 0,045) (PMID 23679192). Aucun critère de longévité.",
 "human_evidence_en": "Fracture: double-blind phase III trial, 1284 men on androgen deprivation; 2-year vertebral fractures 4.9% (placebo) vs 2.5% (toremifene), 50% relative reduction (95% CI -1.5 to 75.0, p = 0.05); bone density and lipids improved (PMID 23234631). Prostate prevention: 1590 men with HGPIN, cancer detected in 34.7% (placebo) and 32.3% (toremifene 20 mg), no difference (p = 0.39) (PMID 23295793). Metastatic breast cancer, 91 women: toremifene 120 mg vs exemestane, clinical benefit 41.3% vs 26.7% (p = 0.14); PFS HR 0.61 (p = 0.045) (PMID 23679192). No longevity endpoint.",
 "pk_liver_fr": "Métabolisme hépatique par CYP3A4, demi-vie longue (mémoire, non vérifié ; non lu dans les résumés PubMed consultés). Prudence en insuffisance hépatique à discuter avec le médecin.",
 "pk_liver_en": "Hepatic metabolism via CYP3A4, long half-life (memory, not verified; not read in the PubMed abstracts consulted). Caution in hepatic impairment to be discussed with a physician.",
 "pmids": [
  "23234631",
  "23295793",
  "23679192",
  "22786516",
  "24390230"
 ],
 "refs": [
  {
   "label": "Smith 2013, J Urol — fracture risk under ADT",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23234631/"
  },
  {
   "label": "Taneja 2013, J Clin Oncol — HGPIN prostate cancer prevention",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23295793/"
  },
  {
   "label": "Yamamoto 2013, BMC Cancer — toremifene 120 mg vs exemestane",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23679192/"
  },
  {
   "label": "Mao 2012, Cochrane — toremifene vs tamoxifen, advanced breast cancer",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22786516/"
  },
  {
   "label": "Ye 2014, Mol Biol Rep — toremifene vs tamoxifen meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24390230/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.