<!-- task_key=evidence_refresh:otc:resveratrol:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Resveratrol (OTC, tier 3) — evidence refresh q2026q4

**Verdict : UPDATED (tier 3 maintenu).** Le texte existant dans atlas.json était disponible et a été comparé ; il avait `pmids: []`.

## Recherche
PubMed (esearch + esummary + efetch), RCT/méta-analyses/revues systématiques chez l'humain 2024-2026 (132 résultats, 40 plus récents examinés par titre) et recherche sécurité/toxicité 2025-2026 (aucune alerte de sécurité humaine trouvée ; résultats surtout précliniques). Abstracts lus : PMID 41987155, 43245188, 43028182, 42954735.

## Nouvelles preuves lues
- **41987155** (Nutr J 2026) : revue parapluie, 45 revues de méta-analyses d'essais randomisés. Certitude élevée (GRADE) pour 4 associations : tour de taille −0,80 cm, cholestérol total −0,19 mmol/L (adultes en surpoids), PAD −3,55 et PAS −7,97 mmHg (diabète de type 2). Certitude modérée : glycémie, fonction rénale, endothélium, mémoire de travail, stéatose, inflammation. Effets petits, confirmant le tier 3 plutôt que le contredisant.
- **43245188** (Medicine 2026) : revue systématique, 6 essais, 283 participants (Alzheimer/MCI). Aucun bénéfice clair sur le critère cognitif principal ; deux essais rapportent une perte de volume cérébral plus importante sous resvératrol (cause incertaine) ; fortes doses : symptômes digestifs et perte de poids. C'est l'élément qui justifie la mise à jour du champ sécurité.
- 43028182 (RCT, thalassémie, n=30, 250 mg x2/j) : pas d'effet significatif sur la ferritine, bien toléré, pas d'événement grave ; sous-puissant. Non retenu dans la fiche (hors sujet vieillissement).
- 42954735 (RCT ouvert, DMLA, n=38, combinaison résvératrol+quercétine+curcumine vs curcumine) : drusen −13,4 % vs +6,9 % ; préliminaire, combinaison, conflit d'intérêts déclaré. Non retenu.

## Ce qui est changé
Verdict, preuves humaines (chiffres de 41987155 et 43245188), sécurité (signal de volume cérébral, digestif/poids), dose reformulée comme régimes observés dans les essais sans conseil personnel ; ajout de `rx:false`.

## Non vérifié
Interactions avec anticoagulants/CYP450 et pharmacocinétique (glucuronidation) : reprises de l'entrée existante, marquées « mémoire, non vérifié ». Les doses 150–500 mg/j de l'entrée existante n'ont pas été vérifiées en détail ; seul 250 mg x2/j (43028182) a été lu. Les autres titres 2024-2026 n'ont pas été lus en abstract.

```json
{
 "id": "resveratrol",
 "tier": 3,
 "category": "cells",
 "rx": false,
 "name_fr": "Resvératrol",
 "name_en": "Resveratrol",
 "subtitle_fr": "L'exemple classique « star sur la souris, bloqué chez l'humain »",
 "subtitle_en": "Classic case: mouse longevity star, blocked by human metabolism",
 "verdict_fr": "Très populaire, mais les essais humains randomisés montrent surtout des effets faibles sur quelques marqueurs métaboliques et pas de bénéfice démontré sur la cognition ; un signal de perte de volume cérébral reste à clarifier.",
 "verdict_en": "Very popular, but human randomized trials mostly show small effects on a few metabolic markers and no demonstrated cognitive benefit; a brain-volume-loss signal still needs clarification.",
 "profile_fr": "Non prioritaire aujourd'hui pour un budget santé rationnel.",
 "profile_en": "Not a priority for an evidence-first longevity budget today.",
 "dose_form_fr": "Dans les essais, des régimes d'environ 150 à 500 mg/j (parfois plus) ont été utilisés (trans-resvératrol, parfois micronisé). Ce n'est pas une recommandation personnelle ; en parler avec un médecin ou un pharmacien.",
 "dose_form_en": "Trials have used regimens of roughly 150–500 mg/day (sometimes higher) of trans-resveratrol, sometimes micronized. This is not personal dosing advice; discuss with a physician or pharmacist.",
 "safety_fr": "Généralement bien toléré dans les essais. Une revue systématique d'essais dans la maladie d'Alzheimer/trouble cognitif léger note, à forte dose, des symptômes digestifs et une perte de poids, et deux essais ont rapporté une perte de volume cérébral plus marquée avec le resvératrol (cause et portée incertaines). Interactions possibles avec les anticoagulants et certains CYP450 (mémoire, non vérifié) : avis médical en cas de traitement.",
 "safety_en": "Generally well tolerated in trials. A systematic review of trials in Alzheimer's disease/mild cognitive impairment notes gastrointestinal symptoms and weight loss at high doses, and two trials reported greater brain-volume loss with resveratrol (cause and significance uncertain). Possible interactions with blood thinners and CYP450 enzymes (from memory, not verified): seek medical advice if on treatment.",
 "human_evidence_fr": "Malgré des résultats célèbres chez le rongeur (voie SIRT1), une revue parapluie de 45 revues d'essais randomisés (PMID 41987155) trouve des preuves de certitude élevée seulement pour de petits effets : tour de taille −0,8 cm, cholestérol total −0,19 mmol/L chez l'adulte en surpoids, tension artérielle chez les diabétiques de type 2 ; effets de certitude modérée sur glycémie, inflammation, etc. En maladie d'Alzheimer/trouble cognitif léger (6 essais, 283 participants, PMID 43245188), aucun essai n'a montré de bénéfice clair sur son critère cognitif principal.",
 "human_evidence_en": "Despite famous rodent/SIRT1 findings, an umbrella review of 45 systematic reviews of randomized trials (PMID 41987155) found high-certainty evidence only for small effects: waist circumference −0.8 cm, total cholesterol −0.19 mmol/L in overweight adults, and blood pressure in type 2 diabetes; moderate-certainty effects on glucose metabolism, inflammation, etc. In Alzheimer's disease/mild cognitive impairment (6 trials, 283 participants, PMID 43245188), no trial showed clear benefit on its prespecified primary cognitive outcome.",
 "pk_liver_fr": "Biodisponibilité libre quasi nulle : conjugaison ultra-rapide (glucuronidation/sulfatation) dans l'intestin et le foie dès le 1ᵉʳ passage (mémoire, non vérifié dans cette revue).",
 "pk_liver_en": "Near-zero free oral bioavailability due to rapid Phase II glucuronidation and sulfation in the gut and liver (from memory, not verified in this review).",
 "pmids": [
  "41987155",
  "43245188"
 ],
 "refs": [
  {
   "label": "PubMed — Umbrella review of resveratrol meta-analyses of RCTs (Nutr J 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41987155/"
  },
  {
   "label": "PubMed — Resveratrol in Alzheimer's disease/MCI, systematic review (Medicine 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43245188/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.