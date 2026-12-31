<!-- task_key=evidence_refresh:otc:magnesium:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue de veille : Magnésium (bisglycinate / citrate), tier 1

**Verdict : UPDATED** (tier 1 maintenu, texte révisé). La fiche actuelle n'a aucun PMID et affirme des « données solides », dont l'aide au sommeil et la tolérance musculaire. Je n'ai lu aucune source qui les étaye. Le texte de la fiche vient de atlas.json (le fichier de tâche ne le contient pas).

## Méthode
PubMed (esearch + esummary + efetch, résumés lus), essais randomisés et méta-analyses 2025-2026 sur le magnésium oral, plus recherches ciblées sommeil et sécurité. Environ 8 requêtes. 15 + 10 + 10 résultats triés sur titre, 4 résumés lus en entier.

## Nouvelles données lues
- **PMID 42588058** (Nutrients 2026) : méta-analyse de 78 essais randomisés. Baisses de PAS −2,50 mmHg (IC95 % −4,08 à −0,91), PAD −1,58, glycémie à jeun −3,60 mg/dL, HbA1c −0,15 %, LDL −3,21 mg/dL, triglycérides −9,24 mg/dL, IL-6 ; HDL +1,45. 79,5 % des essais à ≥ 300 mg/j ; données limitées ≥ 500 mg/j. Les auteurs jugent les effets modestes, pertinence clinique incertaine.
- **PMID 42946992** (BMC Cardiovasc Disord 2026) : 12 essais, 665 participants. Pas d'effet global sur la FMD (p = 0,18) ni la VOP ; CIMT réduit (−0,08) ; tension non significative. Bénéfice FMD seulement à > 400 mg/j, sur 2 études.
- **PMID 41680812** (Trials 2026) : 121 adultes de 50-85 ans avec crampes, magnésium (chlorhydrate) vs placebo vs bas de contention. Magnésium vs placebo : −0,20 crampes/semaine (IC95 % −1,49 à 1,09), non significatif. Pas d'événement grave.
- **PMID 42091979** (Sci Rep 2026) : 24 volontaires masculins, oxyde 750 vs 2000 mg en dose unique, exposition non proportionnelle à la dose ; bien toléré, sans effet digestif. Exploratoire, ne pas extrapoler à l'efficacité.

## Écarts avec la fiche actuelle
1. **Majeur : « données solides » et « aide au sommeil » non étayés par ce que j'ai lu.** Un essai multi-composés sur stress et sommeil (PMID 42829807) existe mais je n'ai pas lu son résumé ; non utilisé. Aucune méta-analyse sommeil lue. Texte corrigé.
2. **Majeur : l'allusion aux crampes nocturnes dans le profil** n'est pas soutenue par PMID 41680812 (négatif, autre sel). Retirée du profil.
3. **Majeur : incohérence interne** : dose 200-350 mg/j alors que le plafond cité est 250 mg/j (EFSA). Remplacée par les régimes observés dans les essais, avec renvoi au plafond et à l'avis médical.
4. **Mineur** : « laxatif » (oxyde) et « éliminé par les reins » non vérifiés ici ; plafonds EFSA/NIH non vérifiés (mémoire). Marqués ainsi.
5. Le champ pmids était vide : quatre PMID lus ajoutés.

## Sécurité
Aucune alerte de sécurité nouvelle trouvée dans la recherche (les résultats étaient hors sujet : cas cliniques sans lien). Recherche limitée aux titres, non exhaustive. Mise en garde insuffisance rénale conservée.

## Non vérifié
Plafonds EFSA et NIH, biodisponibilité comparée bisglycinate/citrate/oxyde, pharmacocinétique rénale, effets sur le sommeil et l'anxiété, rétractations (aucun des 4 PMID n'indiquait de rétractation dans les métadonnées vues, pas de contrôle dédié). Les méta-analyses regroupent différents sels ; aucune ne compare spécifiquement bisglycinate et citrate.

## Entrée proposée
```json
{
 "id": "magnesium",
 "tier": 1,
 "category": "brain",
 "name_fr": "Magnésium (Bisglycinate / Citrate)",
 "name_en": "Magnesium (Bisglycinate / Citrate)",
 "subtitle_fr": "Apport alimentaire, tension artérielle & métabolisme · Cofacteur de 300+ enzymes",
 "subtitle_en": "Dietary shortfalls, blood pressure & metabolism · 300+ enzymatic reactions",
 "verdict_fr": "Utile pour combler un apport alimentaire insuffisant ; effets cardiométaboliques réels mais modestes, et le choix du sel compte.",
 "verdict_en": "Practical for dietary shortfalls; cardiometabolic effects are real but modest, and the salt form matters.",
 "profile_fr": "Adultes dont l'alimentation est pauvre en noix, légumineuses et légumes verts ; personnes intéressées par un soutien modeste de la tension artérielle et de la glycémie.",
 "profile_en": "Adults with diets low in nuts, legumes and leafy greens; people interested in modest support for blood pressure and glycaemia.",
 "dose_form_fr": "Forme : bisglycinate ou citrate plutôt qu'oxyde (peu soluble, faible biodisponibilité). Dans la méta-analyse de 78 essais, 79,5 % des essais utilisaient ≥ 300 mg/j de magnésium ; données limitées au-delà de 500 mg/j. Ne pas dépasser le plafond des suppléments (EFSA 250 mg/j ; NIH 350 mg/j) sans avis médical.",
 "dose_form_en": "Form: bisglycinate or citrate rather than oxide (poorly soluble, low bioavailability). In the meta-analysis of 78 trials, 79.5% of trials used ≥300 mg/day magnesium; data above 500 mg/day are limited. Do not exceed the supplemental upper limit (EFSA 250 mg/day; NIH 350 mg/day) without medical advice.",
 "safety_fr": "Plafond suppléments EFSA : 250 mg/j (NIH : 350 mg/j) pour éviter les troubles digestifs (mémoire, non vérifié ici). À éviter sans avis médical en cas d'insuffisance rénale.",
 "safety_en": "Supplemental upper limit: 250 mg/day (EFSA) / 350 mg/day (NIH) to prevent GI upset (from memory, not verified here). Avoid without medical advice in kidney impairment.",
 "human_evidence_fr": "Une méta-analyse de 78 essais randomisés (PMID 42588058) montre des baisses modestes de la tension (systolique −2,5 mmHg), de la glycémie à jeun (−3,6 mg/dL), de l'HbA1c (−0,15 %) et du LDL, avec une pertinence clinique incertaine. Effet sur la fonction endothéliale incertain (PMID 42946992). Un essai randomisé sur les crampes des 50-85 ans n'a pas trouvé de différence avec le placebo (PMID 41680812, chlorhydrate de magnésium).",
 "human_evidence_en": "A meta-analysis of 78 randomized trials (PMID 42588058) shows modest reductions in blood pressure (systolic −2.5 mmHg), fasting glucose (−3.6 mg/dL), HbA1c (−0.15%) and LDL, with uncertain clinical relevance. Effect on endothelial function is uncertain (PMID 42946992). A randomized trial in adults aged 50–85 with leg cramps found no difference from placebo (PMID 41680812, magnesium hydrochloride).",
 "pk_liver_fr": "Absorption supérieure sous forme chélatée (bisglycinate) ou citrate à l'oxyde (mémoire, non vérifié ici). Une étude PK chez 24 volontaires montre une exposition non proportionnelle à la dose pour l'oxyde (750 vs 2000 mg) (PMID 42091979). Élimination surtout rénale (mémoire, non vérifié).",
 "pk_liver_en": "Higher absorption as bisglycinate or citrate than oxide (from memory, not verified here). A PK study in 24 volunteers shows non-dose-proportional exposure for oxide (750 vs 2000 mg) (PMID 42091979). Mainly renal elimination (from memory, not verified).",
 "pmids": [
  "42588058",
  "42946992",
  "41680812",
  "42091979"
 ],
 "refs": [
  {
   "label": "NIH ODS — Magnesium Fact Sheet",
   "url": "https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/"
  },
  {
   "label": "PubMed 42588058 — Mg and cardiometabolic risk factors, dose-response meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42588058/"
  },
  {
   "label": "PubMed 42946992 — oral Mg and vascular/endothelial function, meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42946992/"
  },
  {
   "label": "PubMed 41680812 — leg cramps, compression stockings or magnesium RCT",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41680812/"
  },
  {
   "label": "PubMed 42091979 — short-term PK of oral magnesium oxide",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42091979/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.