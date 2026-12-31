<!-- task_key=evidence_refresh:otc:milk_thistle_silymarin:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Milk Thistle (Silymarin) — evidence refresh q2026q4

**Verdict : UPDATED** (palier 2 conservé ; texte révisé). Recherche PubMed (RCT / méta-analyses / revues systématiques, 2024-06 → 2026-12 ; plus une recherche sécurité/hépatotoxicité/interactions). Les 8 PMID actuels ont été relus : aucun rétracté (types de publication PubMed vérifiés).

## Pourquoi une mise à jour
- **Revue Cochrane 2025 (PMID 40552569)** absente de la fiche : 17 ECR, n=2 069 ; conclusion « bénéfices et risques incertains » ; ALAT −7,21 U/L (monothérapie vs placebo, certitude très faible) ; complexes de silymarine sans baisse nette ; ni mortalité ni qualité de vie rapportées. La formulation « preuves humaines modérées » était donc trop favorable.
- **Revue systématique 2026 (PMID 43030311)** : ALAT −7,25 UI/L, ASAT −5,36 UI/L vs placebo ; rigidité hépatique −0,60 kPa (exploratoire, 3 ECR). Financement partiel par un laboratoire (déclaré).
- **ECR 2024 (PMID 39097726)**, n=83, 103,2 mg/j, 24 semaines : rigidité hépatique et GGT en baisse, pas d'effet sur aminotransférases ni CAP.
- Nuance sécurité (PMID 19221727) : l'AUC du losartan augmente seulement chez CYP2C9*1/*1 (12 hommes sains) ; la fiche le généralisait.

## Conforme (relu contre les résumés)
28419855 (32,7 % vs 26,0 %, P=0,467 ; 700 mg 3×/j, n=99), 22797645 (n=154, nul), 16279916 (13 ECR, n=915, RR 0,78 [0,53–1,15] ; la revue porte sur maladies alcooliques/VHB/VHC), 38579127 (26 ECR, n=2 375), 38505782 (9 ECR, ALAT MD −17,12), 33019400 (16 études, n=1 358 ; FBG, HbA1c, LDL-C, CRP en baisse).

## Erreurs
- Critique : aucune. Majeure : omission de la Cochrane 2025 (corrigée). Mineure : généralisation du résultat losartan (corrigée).

## Non vérifié / non lu
Résumés 39855603 (HOMA-IR, 6 ECR : effet limité, pas d'effet dans la NAFLD) lus mais non intégrés. Non lus : 23835761 (PK) ; scores LiverTox, plages de dose (140–420 mg/j, 70–80 % flavonolignanes), mentions EFSA/NIH ODS/NCCIH de la fiche (mémoire, non vérifié). Aucune alerte de sécurité ni nouvel essai majeur négatif trouvé dans la recherche ; plusieurs résultats récents sont précliniques ou in vitro (non retenus).

## Entrée proposée

```json
{
 "id": "milk_thistle_silymarin",
 "tier": 2,
 "category": "cells",
 "name_fr": "Chardon-Marie (Silymarine)",
 "name_en": "Milk Thistle (Silymarin)",
 "subtitle_fr": "Extrait à flavonolignanes (silymarine) — adjuvant hépato-métabolique, longévité non prouvée",
 "subtitle_en": "Flavonolignan extract (silymarin) — hepatometabolic adjunct, unproven for general longevity",
 "verdict_fr": "Palier 2 — Preuves humaines limitées et ciblées (marqueurs MASLD/métaboliques) avec bonne marge de sécurité ; la revue Cochrane 2025 juge la certitude des preuves faible à très faible et les bénéfices/risques dans la MASLD « incertains » ; résultats nuls dans l'hépatite C et sur le critère principal de l'essai NASH ; aucun bénéfice démontré sur la longévité.",
 "verdict_en": "Tier 2 — Limited, targeted human evidence (MASLD/metabolic markers) with a strong safety margin; the 2025 Cochrane review rates certainty as low to very low and benefits/harms in MASLD as unclear; null in HCV and in the primary NASH endpoint; no proven longevity benefit.",
 "profile_fr": "Extrait standardisé de graines de Silybum marianum riche en flavonolignanes (silybine A/B, isosilybine A/B, silychristine et silydianine). Les données précliniques soulignent des voies antioxydantes, antifibrotiques et anti-inflammatoires hépatiques, mais les preuves humaines se concentrent sur des sous-groupes métaboliques/hépatiques précis (MASLD/NAFLD, dysglycémie/dyslipidémie) plutôt que sur la longévité générale.",
 "profile_en": "Standardized seed extract of Silybum marianum rich in flavonolignans (primarily silybin A/B, isosilybin A/B, silychristin, and silydianin). Preclinical data highlight antioxidant, antifibrotic, and anti-inflammatory liver pathways, but human efficacy concentrates on specific metabolic/hepatic subgroups (MASLD/NAFLD, mild dysglycemia/dyslipidemia) rather than proven general longevity.",
 "dose_form_fr": "Fourchette typique des essais cliniques : 140 à 420 mg/j de silymarine standardisée (70–80 % flavonolignanes), en 2–3 prises au repas ; certains essais ont utilisé jusqu'à 700 mg 3×/j. Les complexes phytosomes (silybine-phosphatidylcholine) ou capsules lipidiques améliorent l'absorption par rapport aux comprimés secs, sans preuve définitive de supériorité sur des critères cliniques durs. Privilégier des lots testés par un tiers (pureté, mycotoxines).",
 "dose_form_en": "Typical RCT range: 140–420 mg/day standardized silymarin (70–80% flavonolignans), split 2–3× daily with meals; specialized trials used up to 700 mg TID. Silybin-phosphatidylcholine phytosome complexes or lipid softgels improve plasma absorption over plain dry tablets, though superiority on hard clinical outcomes is unproven. Look for third-party tested products (purity/mycotoxins).",
 "safety_fr": "Aucune limite supérieure tolérable (UL) n'est fixée par l'EFSA ni par le NIH ODS. Généralement bien toléré : troubles digestifs légers (ballonnements, nausées, effet laxatif) et risque d'allergie croisée aux Astéracées (ambroisie, marguerites). Une étude croisée humaine montre une inhibition du CYP2C9 (12 hommes sains, 140 mg 3×/j pendant 14 jours : hausse de l'AUC du losartan chez les porteurs CYP2C9*1/*1 mais pas *1/*3, baisse de l'AUC du métabolite actif E-3174 dans les deux groupes ; PMID 19221727). Dans la MASLD, la revue Cochrane 2025 (PMID 40552569) ne relève pas de différence nette sur les événements indésirables graves (certitude faible à modérée selon la comparaison) ; aucun jugé lié au traitement dans l'essai qui en rapportait : prudence avec les substrats CYP2C9/P-gp à marge thérapeutique étroite (ex. warfarine, immunosuppresseurs) et les antidiabétiques. Le NCCIH signale des risques de qualité (dosage réel variable, pesticides, mycotoxines). À éviter sans avis médical en cas de grossesse, allaitement ou pathologie hormonodépendante.",
 "safety_en": "No EFSA or NIH ODS Tolerable Upper Intake Level (UL) is established. Generally well tolerated with mild GI upset (bloating, nausea, laxative effect) and potential Asteraceae/Compositae allergies. Human crossover data show CYP2C9 inhibition (12 healthy men, 140 mg three times daily for 14 days: losartan AUC rose in CYP2C9*1/*1 but not *1/*3 carriers, while AUC of the active metabolite E-3174 fell in both groups; PMID 19221727). In MASLD, the 2025 Cochrane review (PMID 40552569) found little to no difference in serious adverse events (low to moderate certainty depending on comparison), none judged treatment-related in the trial that reported them; use caution with narrow-therapeutic-index CYP2C9/P-gp drugs (e.g., warfarin, immunosuppressants) and glucose-lowering medications. NCCIH warns of variable label accuracy, pesticides, and mycotoxin contamination in untested supplements. Avoid without medical advice in pregnancy, lactation, or hormone-sensitive conditions.",
 "human_evidence_fr": "La revue Cochrane 2025 (17 ECR, n=2 069 ; PMID 40552569) conclut que les bénéfices et les risques de la silymarine dans la MASLD sont incertains : la monothérapie versus placebo/absence de traitement pourrait réduire l'ALAT (DM −7,21 U/L ; 6 essais, n=409), mais avec une certitude très faible ; les complexes de silymarine n'ont montré aucune baisse nette de l'ALAT/ASAT, et aucun essai n'a rapporté la mortalité ni la qualité de vie. Une revue systématique de 2026 (47 études ; PMID 43030311, financement partiel par un laboratoire pharmaceutique) trouve, versus placebo, ALAT −7,25 UI/L et ASAT −5,36 UI/L pour la monothérapie, et une baisse exploratoire de la rigidité hépatique (−0,60 kPa ; 3 ECR). Des méta-analyses antérieures rapportent des effets plus marqués avec une forte hétérogénéité : 26 ECR (n=2 375 ; PMID 38579127) et 9 ECR (ALAT DM −17,12 U/L ; PMID 38505782) ; sur le versant métabolique (16 ECR, n=1 358 ; PMID 33019400), glycémie à jeun, HbA1c, LDL-C et CRP diminuent. Un ECR de 24 semaines (n=83, 103,2 mg/j ; PMID 39097726) réduit la rigidité hépatique et la GGT mais pas les aminotransférases ni le CAP. En revanche, l'ECR sur la NASH confirmée par biopsie (n=99 ; PMID 28419855) manque son critère principal NAS (32,7 % vs 26,0 %, P=0,467) malgré des signaux secondaires sur la fibrose/élasticité, l'essai JAMA 2012 dans l'hépatite C (n=154 ; PMID 22797645) est totalement négatif, et la revue Cochrane de 2005 (13 ECR, n=915 ; PMID 16279916) n'observe aucune baisse de mortalité toutes causes (RR 0,78 [0,53–1,15]).",
 "human_evidence_en": "The 2025 Cochrane review (17 RCTs, n=2,069; PMID 40552569) concludes that the benefits and harms of silymarin in MASLD are unclear: versus placebo/no intervention, monotherapy may lower ALT (MD −7.21 U/L; 6 trials, n=409) but with very-low-certainty evidence; silymarin complexes showed no clear ALT/AST reduction, and no trial reported mortality or quality of life. A 2026 systematic review (47 studies; PMID 43030311, partly funded by a pharmaceutical company) found, versus placebo, ALT −7.25 IU/L and AST −5.36 IU/L for monotherapy and an exploratory liver stiffness reduction (−0.60 kPa; 3 RCTs). Earlier meta-analyses reported larger effects with high heterogeneity: 26 RCTs (n=2,375; PMID 38579127) and 9 RCTs (ALT MD −17.12 U/L; PMID 38505782); in the metabolic meta-analysis (16 RCTs, n=1,358; PMID 33019400) fasting glucose, HbA1c, LDL-C and CRP fell. A 24-week RCT (n=83, 103.2 mg/day; PMID 39097726) lowered liver stiffness and GGT but not aminotransferases or CAP. However, the 48-week biopsy-proven NASH RCT (n=99; PMID 28419855) missed its primary NAS endpoint (32.7% vs 26.0%, P=0.467) despite secondary fibrosis/stiffness gains, the JAMA 2012 HCV RCT (n=154; PMID 22797645) was completely null, and the 2005 Cochrane review (13 RCTs, n=915; PMID 16279916) found no all-cause mortality benefit (RR 0.78 [0.53–1.15]).",
 "pk_liver_fr": "La biodisponibilité orale native de la silybine libre est très faible (<1 %, ~0,95 %) en raison d'une solubilité aqueuse limitée, de l'efflux intestinal (P-gp/BCRP) et d'une conjugaison de phase II intense (glucuronidation/sulfatation) au premier passage hépatique et intestinal, suivie d'excrétion biliaire et de cycle entéro-hépatique. La pharmacocinétique humaine à doses croissantes (PMID 23835761) révèle une exposition rapide, brève et stéréosélective (tendance NS sur le 8-epi-PGF2α urinaire, P=0,076). Score LiverTox : E (cause improbable de lésion hépatique cliniquement apparente ; NBK548817). La silibinine IV (intoxication à l'amanite) est distincte des gélules OTC.",
 "pk_liver_en": "Native oral bioavailability of free silybin is very low (<1%, ~0.95%) due to poor aqueous solubility, P-gp/BCRP intestinal efflux, and extensive Phase II glucuronidation and sulfation in the gut and liver, followed by biliary excretion and enterohepatic recirculation. Human dose-escalation PK (PMID 23835761) shows rapid, short-lived, stereoselective exposure (urinary 8-epi-PGF2α trend NS, P=0.076). LiverTox score is E (unlikely cause of clinically apparent liver injury; NBK548817). IV silibinin for Amanita poisoning is distinct from OTC oral use.",
 "pmids": [
  "38579127",
  "38505782",
  "28419855",
  "22797645",
  "16279916",
  "33019400",
  "23835761",
  "19221727",
  "40552569",
  "43030311",
  "39097726"
 ],
 "refs": [
  {
   "label": "PubMed 38579127 — Ann Hepatol 2024 (NAFLD/NASH meta-analysis, 26 RCTs)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38579127/"
  },
  {
   "label": "PubMed 38505782 — Can Liver J 2024 (MASLD meta-analysis, 9 RCTs)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38505782/"
  },
  {
   "label": "PubMed 28419855 — Clin Gastroenterol Hepatol 2017 (Biopsy-proven NASH RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28419855/"
  },
  {
   "label": "PubMed 22797645 — JAMA 2012 (SyNCH chronic HCV RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22797645/"
  },
  {
   "label": "PubMed 16279916 — Am J Gastroenterol 2005 (Cochrane liver diseases review)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16279916/"
  },
  {
   "label": "PubMed 33019400 — Medicine 2020 (Glucose/lipid meta-analysis, 16 RCTs)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33019400/"
  },
  {
   "label": "PubMed 40552569 — Cochrane Database Syst Rev 2025 (silymarin for MASLD, 17 RCTs)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40552569/"
  },
  {
   "label": "PubMed 43030311 — Nutrients 2026 (silymarin in chronic liver disease, systematic review)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43030311/"
  },
  {
   "label": "PubMed 39097726 — Lipids Health Dis 2024 (24-week MASLD RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39097726/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.