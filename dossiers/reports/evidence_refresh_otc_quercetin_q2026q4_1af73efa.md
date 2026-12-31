<!-- task_key=evidence_refresh:otc:quercetin:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

## Revue de preuves : quercétine (OTC, palier 3), T4 2026

**Méthode** : recherche PubMed (essais randomisés, méta-analyses, revues systématiques, humain, depuis août 2022 ; 49 résultats ciblés + recherche tension/sécurité) ; résumés lus pour les PMID cités. Aucune alerte de sécurité nouvelle trouvée.

**Comparaison avec atlas.json** : l'entrée existante (palier 3, PMID 35948195) a été retrouvée. Le texte du verdict (« aucune preuve de sénolyse seule chez l'humain ») et de la section preuves (« les protocoles sénolytiques humains testent D+Q, jamais la quercétine seule ») est désormais trop absolu.

**Nouveaux PMID lus (résumé)**
- 40375481 (Aging Cell 2025) : essai randomisé en double aveugle, 97 patients en pontage, quercétine 500 mg x2/j vs placebo ; relaxation endothéliale améliorée (p = 0,049), fibrillation atriale post-op 4 % vs 18 % (p = 0,033) ; effets chez les hommes, pas chez les femmes, signal pro-inflammatoire chez les femmes. Critères secondaires/exploratoires, petit effectif.
- 39032786 (Am J Clin Nutr 2024) : croisé randomisé, 41 patients NAFLD, 500 mg/j 12 semaines ; graisse hépatique 11,5 % → 9,6 % vs placebo, avec perte de poids de 1,5 kg ; pas d'événement indésirable lié.
- 42823536 (Nat Metab 2026) : phase 2, 31 patients MASH, dasatinib 100 mg + quercétine 1 000 mg ; amélioration de la fibrose 47 % vs 7 % ; événements indésirables 82 % vs 43 %. Teste l'association médicamenteuse, ne soutient pas la quercétine seule.
- 42827146 (Eur J Clin Pharmacol 2026) : revue systématique ; interactions cliniquement démontrées pour peu de substrats (CYP2C9, CYP2E1, P-gp), le plus souvent non confirmées chez l'humain.

**Verdict : UPDATED, palier 3 maintenu.** Les preuves restent faibles (petits essais, critères exploratoires, effet sexe-dépendant). Seuls le texte (nuance sur la sénolyse, sécurité, preuves) et les références changent. rx:false, aucune recommandation de dose personnelle.

**Non vérifié** : résumé complet de 35948195 (méta-analyse déjà en base, seul le titre/type a été confirmé) ; texte intégral des essais ; PMID 40037045 (biodisponibilité) non lu, non cité.

```json
{
 "id": "quercetin",
 "tier": 3,
 "category": "cells",
 "rx": false,
 "name_fr": "Quercétine",
 "name_en": "Quercetin",
 "subtitle_fr": "Polyphénol « sénolytique » supposé · Oignon, câpres, pommes",
 "subtitle_en": "Hyped 'senolytic' polyphenol · Onions, capers, apples",
 "verdict_fr": "Pas de preuve solide qu'elle élimine les cellules sénescentes seule chez l'humain : un seul petit essai randomisé en chirurgie coronarienne (hommes surtout) est encourageant, sans confirmation.",
 "verdict_en": "No solid human proof of senolysis on its own: one small randomized trial in coronary surgery (benefit in men only) is encouraging but unconfirmed.",
 "profile_fr": "Effet tensionnel très modeste à ≥500 mg/j dans les essais ; faible intérêt anti-âge prouvé hors alimentation végétale.",
 "profile_en": "Only a modest blood-pressure effect at ≥500 mg/day in trials; weak evidence for standalone anti-aging use.",
 "dose_form_fr": "Dans les essais : 500 à 1 000 mg/j (tension, foie gras) ; formes phytosome mieux absorbées mais sans essai longévité. Pas de recommandation de dose personnelle : en parler à un médecin ou un pharmacien.",
 "dose_form_en": "In trials: 500–1,000 mg/day (blood pressure, fatty liver); phytosome forms are better absorbed but lack aging RCTs. No personal dose advice: discuss with a doctor or pharmacist.",
 "safety_fr": "Bien tolérée en cure courte (≤12 semaines) dans les essais. Interactions possibles avec certains médicaments (CYP2C9, CYP2E1, P-gp), cliniquement démontrées pour peu de substrats : avis du médecin ou du pharmacien en cas de traitement (anticoagulants, quinolones). Un essai suggère un effet pro-inflammatoire chez les femmes (données exploratoires).",
 "safety_en": "Generally well tolerated in short courses (≤12 weeks) in trials. Possible drug interactions (CYP2C9, CYP2E1, P-gp), clinically shown for only a few substrates: check with a doctor or pharmacist if on treatment (anticoagulants, quinolones). One trial suggests a pro-inflammatory effect in women (exploratory data).",
 "human_evidence_fr": "La méta-analyse de Popiolek-Kalisz (Curr Probl Cardiol 2022) observe une baisse modeste de la tension. Un essai randomisé de 97 patients en pontage coronarien (500 mg x2/j, quelques jours) montre une amélioration de la relaxation endothéliale et moins de fibrillation atriale post-opératoire (4 % vs 18 %), surtout chez les hommes, sans bénéfice chez les femmes (Aging Cell 2025). Un essai de 41 patients NAFLD (500 mg/j, 12 semaines, croisé) montre une baisse modeste de la graisse hépatique, peut-être liée à une petite perte de poids. L'essai de phase 2 dasatinib + quercétine dans la MASH fibrosante (31 patients) est positif mais teste l'association, pas la quercétine seule.",
 "human_evidence_en": "The Popiolek-Kalisz meta-analysis (Curr Probl Cardiol 2022) shows a modest blood-pressure reduction. A randomized trial of 97 coronary bypass patients (500 mg twice daily, a few days) found better endothelial relaxation and less post-operative atrial fibrillation (4% vs 18%), mainly in men, with no benefit in women (Aging Cell 2025). A 41-patient NAFLD crossover trial (500 mg/day, 12 weeks) showed a modest liver-fat reduction, possibly explained by slight weight loss. The phase 2 dasatinib + quercetin trial in fibrotic MASH (31 patients) is positive but tests the combination, not quercetin alone.",
 "pk_liver_fr": "Très faible biodisponibilité sous forme libre : rapidement conjuguée par glucuronidation et sulfatation dans l'intestin et le foie.",
 "pk_liver_en": "Very low free oral bioavailability due to rapid intestinal and hepatic glucuronidation and sulfation.",
 "pmids": [
  "35948195",
  "40375481",
  "39032786",
  "42823536",
  "42827146"
 ],
 "refs": [
  {
   "label": "PubMed – Quercetin Blood Pressure Meta-Analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35948195/"
  },
  {
   "label": "PubMed – Quercetin, vascular senescence, CAD patients (Aging Cell 2025)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40375481/"
  },
  {
   "label": "PubMed – Quercetin and hepatic fat in NAFLD (Am J Clin Nutr 2024)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39032786/"
  },
  {
   "label": "PubMed – Dasatinib + quercetin in MASH (Nat Metab 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42823536/"
  },
  {
   "label": "PubMed – Quercetin and xenobiotic metabolism / drug interactions (Eur J Clin Pharmacol 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42827146/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.