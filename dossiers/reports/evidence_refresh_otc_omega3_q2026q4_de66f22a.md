<!-- task_key=evidence_refresh:otc:omega3:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Omega-3 (EPA + DHA), OTC : actualisation T4 2026

**Verdict : UPDATED** (tier 1 conservé ; champs de sécurité et de dose révisés).

## Méthode
Aucun PMID n'est enregistré dans la tâche (current_pmids vide) ni dans l'entrée atlas.json (pmids vide). L'entrée atlas a été lue : texte disponible, une seule référence, un lien de recherche PubMed et non un PMID. Recherche PubMed (2 requêtes esearch, 2 esummary, 1 efetch) sur les essais randomisés et méta-analyses humains publiés depuis juin 2025 (essais, fibrillation auriculaire, triglycérides, mortalité, sécurité).

## Nouveau PMID lu (résumé complet)
- **42517224** (Circ Arrhythm Electrophysiol, août 2026) : méta-analyse de 35 essais randomisés (37 jeux de données, 114 592 personnes), doses ≥ 500 mg/j d'EPA + DHA, ≥ 12 mois, âge ≥ 50 ans. Seul le groupe « haut risque cardiovasculaire + dose > 1 500 mg/j » montre un surrisque de fibrillation auriculaire : OR 1,43 (IC 95 % 1,14–1,79), différence absolue 0,8 % (0,40–1,1 %). Autres groupes non significatifs (OR 1,07 haut risque/faible dose ; 1,06 faible risque/faible dose ; 1,03 faible risque/forte dose). Conflits d'intérêts déclarés (liens avec l'industrie des oméga-3 et un laboratoire de dosage).

## Pourquoi UPDATED
L'entrée actuelle situe le surrisque de FA à ≥ 4 g/j. Ce résumé le situe à > 1,5 g/j chez les personnes à haut risque cardiovasculaire, et le plage « 1 à 2 g/j » de l'entrée recoupe ce seuil. Le texte de sécurité et le champ dose/forme sont donc précisés (description des régimes des essais, sans conseil de dose personnel). Le tier 1 reste défendable : l'effet est limité à un sous-groupe et à des doses élevées.

## Lu, mais sans modification de l'entrée
- **41201837** (NEJM, janv. 2026, PISCES) : essai randomisé en hémodialyse (1 228 patients, 4 g/j d'oméga-3 dont 1,6 g EPA et 0,8 g DHA contre placebo huile de maïs, 3,5 ans) ; événements cardiovasculaires graves HR 0,57 (IC 95 % 0,47–0,70) ; événements indésirables sans différence notable. Population spécifique (dialyse), non extrapolable à l'adulte général, donc non ajouté aux affirmations. Le résumé ne mentionne pas de signal de FA.
- Autres résultats de recherche (titres seulement, non lus en détail, donc non utilisés) : méta-analyses en dialyse, syndrome métabolique, migraine, etc.

## Non vérifié
- La méta-analyse de Hu et al. (JAHA) citée dans human_evidence n'a pas été lue ici ; son chiffre (13 essais, > 120 000 adultes) est repris tel quel de l'entrée (mémoire, non vérifié). Son lien est une recherche PubMed, sans PMID : à remplacer par un PMID vérifié.
- « Prudence sous anticoagulants » et les affirmations pharmacocinétiques : non revérifiées.
- Seuil historique de 4 g/j : source non lue.

```json
{
 "id": "omega3",
 "tier": 1,
 "category": "cardio",
 "name_fr": "Oméga-3 (EPA + DHA)",
 "name_en": "Omega-3 (EPA + DHA)",
 "subtitle_fr": "Santé cardiovasculaire, triglycérides & cerveau · Huile de poisson ou microalgues",
 "subtitle_en": "Cardiovascular health, triglycerides & brain · Fish oil or microalgae",
 "verdict_fr": "Pilier solide si vous mangez peu de poissons gras (moins de 2 fois par semaine).",
 "verdict_en": "Strong foundational option if you eat fatty fish fewer than twice per week.",
 "profile_fr": "Adultes consommant peu de poissons gras, prévention cardiovasculaire, triglycérides élevés.",
 "profile_en": "Adults eating little fatty fish, cardiovascular support, or elevated triglycerides.",
 "dose_form_fr": "Les essais cliniques utilisent souvent 1 à 2 g/j d'EPA + DHA cumulés ; le risque de fibrillation auriculaire observé concerne les doses > 1,5 g/j chez les personnes à haut risque cardiovasculaire. Forme triglycérides ré-estérifiés (rTG) peu oxydée (indice TOTOX bas) ou microalgues, au cours d'un repas. Aucune dose personnelle n'est recommandée ici.",
 "dose_form_en": "Trials often use 1–2 g/day of combined EPA + DHA; the observed atrial fibrillation excess concerns doses > 1.5 g/day in people at high cardiovascular risk. Low-oxidation re-esterified triglyceride (rTG) or microalgae form, taken with a meal. No personal dose is recommended here.",
 "safety_fr": "Bien toléré dans la plupart des essais. Prudence sous anticoagulants (point non revérifié ici). Une méta-analyse de 35 essais (114 592 personnes, ≥ 12 mois, ≥ 500 mg/j d'EPA + DHA) trouve un surrisque de fibrillation auriculaire seulement chez les personnes à haut risque cardiovasculaire recevant plus de 1,5 g/j (OR 1,43 ; IC 95 % 1,14–1,79 ; différence absolue 0,8 %), pas aux doses plus faibles ni chez les personnes à faible risque. Si vous avez un risque cardiovasculaire élevé ou une arythmie, parlez-en à votre médecin avant de supplémenter.",
 "safety_en": "Well tolerated in most trials. Caution with blood thinners (point not rechecked here). A meta-analysis of 35 trials (114,592 people, ≥12 months, ≥500 mg/day EPA + DHA) found an atrial fibrillation excess only in people at high cardiovascular risk receiving more than 1.5 g/day (OR 1.43; 95% CI 1.14–1.79; absolute difference 0.8%), not at lower doses nor in low-risk people. If you have high cardiovascular risk or an arrhythmia, discuss it with your doctor before supplementing.",
 "human_evidence_fr": "Méta-analyse de 13 grands essais randomisés (>120 000 adultes, Hu et al., JAHA) associant les oméga-3 marins à une baisse significative des infarctus et décès coronariens.",
 "human_evidence_en": "Meta-analysis of 13 large RCTs (>120,000 adults, Hu et al., JAHA) links marine omega-3 supplementation to significantly lower myocardial infarction and coronary death risk.",
 "pk_liver_fr": "Excellente absorption en forme triglycéride avec un repas gras. S'incorpore durablement dans les membranes cellulaires (mesurable via l'Index Oméga-3).",
 "pk_liver_en": "Strong absorption in triglyceride form alongside dietary fat. Incorporates directly into cell membranes (measurable via the Omega-3 Index).",
 "pmids": [
  "42517224"
 ],
 "refs": [
  {
   "label": "Hu et al., JAHA (Harvard meta-analysis)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/?term=Hu+omega-3+JAHA+2019+meta-analysis"
  },
  {
   "label": "Abuknesha et al., Circ Arrhythm Electrophysiol 2026 (méta-analyse FA, 35 essais)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42517224/"
  }
 ],
 "rx": false
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.