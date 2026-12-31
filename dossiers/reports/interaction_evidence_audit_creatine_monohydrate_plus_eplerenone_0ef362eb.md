<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_eplerenone | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Creatine monohydrate + eplerenone: audit of human evidence

**Verdict: CAUTION (severity 2/4), indirect evidence only.** / **Verdict : CAUTION (gravité 2/4), preuves indirectes seulement.**

## FR
Aucune étude humaine, essai, série ou cas publié sur l'association n'a été retrouvé dans PubMed (requêtes creatine + eplerenone et variantes avec potassium, rein). Les 7 résultats de la requête brute concernaient la créatinine ou d'autres sujets. **L'absence de données n'est pas une preuve de neutralité** : le niveau est « non étudié », pas « sans risque ».

Pourquoi CAUTION : (1) la créatine augmente la créatinine sérique sans baisse réelle du DFG (PMID 20060630 ; 32670557 ; 41199218 ; 36986197) ; (2) l'éplérénone augmente l'hyperkaliémie grave (5,5 % vs 3,9 %, PMID 12668699), et son suivi repose sur la fonction rénale et le potassium (mémoire, non vérifié). Un repère biaisé peut mener à une mauvaise interprétation. Aucun signal d'hyperkaliémie lié à la créatine n'a été vu : dans PMID 18188581 le potassium sérique et urinaire n'a pas différé (18 hommes sains, ~10 g/j, 3 mois).

Limites : essais sur sujets jeunes sains, petits (18 et 36 personnes), un cas unique (rein unique), sans éplérénone ni insuffisance cardiaque ; la revue (PMID 36986197) précise que les patients rénaux restent à étudier. Non vérifié : fiche produit de l'éplérénone (inhibiteurs CYP3A4, seuils de clairance), non consultée ; interactions aliments/compléments non évaluées.

Conduite : discussion avec le médecin ; signaler la créatine avant les bilans. Pas de dose conseillée ; les essais ont utilisé 3 à 10 g/j chez des sujets sains.

## EN
No human study, trial, series or case report of the combination was found in PubMed (creatine + eplerenone searches and variants with potassium and kidney terms). The 7 hits of the raw query concerned creatinine or unrelated topics. **Absence of data is not proof of neutrality**: the status is "unstudied", not "safe".

Why CAUTION: (1) creatine raises serum creatinine without a true GFR fall (PMID 20060630; 32670557; 41199218; 36986197); (2) eplerenone increases serious hyperkalemia (5.5% vs 3.9%, PMID 12668699), and its monitoring rests on kidney function and potassium (memory, not verified). A biased marker can be misread. No creatine-related hyperkalemia signal was seen: in PMID 18188581 serum and urinary potassium did not differ (18 healthy men, ~10 g/day, 3 months).

Limits: small trials in young healthy people (18 and 36), one single case (one kidney), none with eplerenone or heart failure; the review (PMID 36986197) states kidney patients remain to be studied. Not verified: the eplerenone label (CYP3A4 inhibitors, clearance cut-offs) was not consulted; food/supplement interactions not assessed.

Guidance: discuss with the doctor; mention creatine before blood tests. No dose advised; trials used 3 to 10 g/day in healthy subjects.

## Sources read (abstracts)
- 12668699 EPHESUS, NEJM 2003: eplerenone, 6632 patients, RR death 0.85, serious hyperkalemia 5.5% vs 3.9%.
- 41199218 Meta-analysis BMC Nephrol 2025: creatinine small rise, GFR not significant.
- 36986197 Narrative review, Nutrients 2023 (author COI with a creatine maker).
- 20060630 Case, Am J Kidney Dis 2010.
- 18188581 RCT n=18, Eur J Appl Physiol 2008.
- 32670557 RCT n=36, Toxicol Res 2020.

## JSON block
```json
{
 "id": "creatine_monohydrate_plus_eplerenone",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Eplerenone",
 "interaction_type": "CAUTION",
 "severity": 2,
 "name_fr": "Créatine monohydrate + éplérénone",
 "name_en": "Creatine monohydrate + eplerenone",
 "subtitle_fr": "Aucune étude directe ; la créatine fausse la créatinine sérique, repère de suivi de l'éplérénone",
 "subtitle_en": "No direct study; creatine skews serum creatinine, the monitoring marker used with eplerenone",
 "verdict_fr": "Prudence (niveau de preuve indirect). Aucun essai ni cas publié sur l'association n'a été trouvé dans PubMed ; l'absence de données n'est pas une preuve d'innocuité. Parler de la créatine au médecin qui prescrit l'éplérénone.",
 "verdict_en": "Caution (indirect evidence only). No trial or case report of the combination was found in PubMed; absence of data is not proof of safety. Tell the prescriber of eplerenone about creatine use.",
 "mechanism_fr": "Pas d'interaction pharmacologique directe démontrée dans les sources lues. Voie indirecte : la créatine est convertie spontanément en créatinine, donc la créatinine sérique monte sans baisse réelle du DFG (PMID 20060630, 32670557, 36986197). L'éplérénone augmente le risque d'hyperkaliémie grave (5,5 % vs 3,9 % sous placebo dans EPHESUS, PMID 12668699), d'où un suivi de la fonction rénale et du potassium (mémoire, non vérifié : la fiche produit en fait une condition d'usage). Une créatinine biaisée peut brouiller ce suivi.",
 "mechanism_en": "No direct pharmacological interaction was shown in the sources read. Indirect route: creatine converts spontaneously to creatinine, so serum creatinine rises without a true fall in GFR (PMID 20060630, 32670557, 36986197). Eplerenone increases the risk of serious hyperkalemia (5.5% vs 3.9% on placebo in EPHESUS, PMID 12668699), hence kidney function and potassium monitoring (memory, not verified: the product label makes this a condition of use). A biased creatinine can blur that monitoring.",
 "clinical_evidence_fr": "PubMed (recherches creatine + eplerenone et variantes) : aucune étude humaine de l'association. Créatine : une méta-analyse de 21 études (12 poolées pour la créatinine) trouve une hausse faible de la créatinine sérique et pas de changement significatif du DFG (PMID 41199218). Essai randomisé, 18 hommes sains, ~10 g/j 3 mois : cystatine C en baisse, sodium et potassium sériques et urinaires sans différence (PMID 18188581). Essai randomisé, 36 hommes, 3 ou 5 g/j 35 jours : créatinine sérique en hausse et DFG estimé en baisse dans les groupes créatine, restant dans la normale, sans différence entre groupes sur KIM-1 et MCP-1 (PMID 32670557). Cas unique, rein unique, 20 g/j 5 j puis 5 g/j 30 j : DFG mesuré (51Cr-EDTA) 81,6 vers 82,0, créatinine 1,03 vers 1,27 mg/dL (PMID 20060630). La revue narrative note que les patients atteints de maladie rénale préexistante restent à étudier (PMID 36986197). Aucune de ces études n'incluait d'éplérénone, de patients insuffisants cardiaques ni de sujets âgés polymédiqués ; leurs résultats ne se transposent pas avec certitude. Éplérénone : EPHESUS, 6632 patients, mortalité toutes causes RR 0,85 ; hyperkaliémie grave 5,5 % vs 3,9 % (PMID 12668699).",
 "clinical_evidence_en": "PubMed (creatine + eplerenone searches and variants): no human study of the combination. Creatine: a meta-analysis of 21 studies (12 pooled for creatinine) found a small rise in serum creatinine and no significant GFR change (PMID 41199218). Randomized trial, 18 healthy men, ~10 g/day for 3 months: cystatin C fell, serum and urinary sodium and potassium did not differ (PMID 18188581). Randomized trial, 36 men, 3 or 5 g/day for 35 days: serum creatinine rose and eGFR fell in creatine groups, staying in the normal range, with no between-group difference in KIM-1 and MCP-1 (PMID 32670557). Single case, one kidney, 20 g/day for 5 days then 5 g/day for 30 days: measured GFR (51Cr-EDTA) 81.6 to 82.0, creatinine 1.03 to 1.27 mg/dL (PMID 20060630). The narrative review notes people with pre-existing kidney disease still need study (PMID 36986197). None of these studies included eplerenone, heart failure patients or older polymedicated people; results do not transfer with certainty. Eplerenone: EPHESUS, 6,632 patients, all-cause mortality RR 0.85; serious hyperkalemia 5.5% vs 3.9% (PMID 12668699).",
 "guidance_fr": "Discuter avec le médecin ou le pharmacien avant de commencer la créatine sous éplérénone, surtout en cas d'insuffisance rénale ou cardiaque. Signaler la créatine avant toute prise de sang : une créatinine un peu plus haute peut être attribuée à tort à la fonction rénale, et le suivi du potassium reste nécessaire. Le médecin peut demander une cystatine C ou un DFG mesuré. Les essais cités ont utilisé 3 à 10 g/j chez des sujets sains ; ce n'est pas une recommandation de dose. Cette fiche ne remplace pas un avis médical.",
 "guidance_en": "Discuss with the doctor or pharmacist before starting creatine while on eplerenone, especially with kidney or heart failure. Mention creatine before any blood test: a slightly higher creatinine may be wrongly read as kidney decline, and potassium monitoring is still needed. The doctor may request cystatin C or a measured GFR. The cited trials used 3 to 10 g/day in healthy people; this is not a dose recommendation. This card does not replace medical advice.",
 "pmids": [
  "12668699",
  "41199218",
  "36986197",
  "20060630",
  "18188581",
  "32670557"
 ],
 "refs": [
  {
   "label": "12668699",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12668699/"
  },
  {
   "label": "41199218",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
  },
  {
   "label": "36986197",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36986197/"
  },
  {
   "label": "20060630",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20060630/"
  },
  {
   "label": "18188581",
   "url": "https://pubmed.ncbi.nlm.nih.gov/18188581/"
  },
  {
   "label": "32670557",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32670557/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.