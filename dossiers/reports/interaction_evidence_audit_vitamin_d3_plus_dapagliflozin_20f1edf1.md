<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dapagliflozin | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit: Vitamine D3 + dapagliflozine (Vitamin D3 + dapagliflozin)

**Verdict : CAUTION (sévérité 1/4)**

## Résumé (FR)
Aucune interaction dangereuse n'est démontrée. Les données humaines sont minces : un petit essai randomisé (PMID 40055713) rapporte un bénéfice cardio-métabolique de l'association chez des patients apnéiques hypertendus et obèses (résumé lu seulement). La dapagliflozine augmente phosphate, PTH et FGF23 (PMID 30559106), ce qui justifie la prudence. **L'absence de données n'est pas une preuve de neutralité** : aucun essai n'a étudié la sécurité de l'association (calcémie, hypercalcémie). Cadre : à discuter avec le médecin, sans conseil de dose personnel.

## Summary (EN)
No dangerous interaction has been shown. Human data are thin: one small randomized trial (PMID 40055713) reports a cardio-metabolic benefit of the combination in hypertensive, obese sleep-apnea patients (abstract only read). Dapagliflozin raises phosphate, PTH and FGF23 (PMID 30559106), which warrants caution. **Absence of data is not proof of neutrality**: no trial studied the safety of the combination (calcium, hypercalcemia). Framing: discuss with the doctor; no personal dose advice.

## Preuves lues / Evidence read (résumés PubMed / PubMed abstracts)
- **40055713** (J Transl Med 2025): randomisé 4 bras, 16 semaines, 163 inclus/153 terminé, dapagliflozine, D3, association ou témoin ; l'association améliore paramètres métaboliques, fréquence cardiaque nocturne, HRV, ESS et qualité de vie. Enregistré rétrospectivement (NCT06690723). Population très spécifique ; non conçu pour la sécurité.
- **30559106** (CJASN 2019): analyse post hoc, essai croisé en double aveugle, n=31 ; phosphate +9 %, PTH +16 %, FGF23 +19 %, 1,25(OH)2D -12 % (P=0,12, non significatif), calcium et 25(OH)D inchangés.
- **39701607** (Nefrologia 2024): cohorte prospective observationnelle, diabète avec atteinte rénale ; FGF23, sclérostine et OPG diminuent à 3 mois sous dapagliflozine. Le résumé lu ne détaille pas la vitamine D en dehors du critère d'inclusion.
- **40052404** (J Biochem Mol Toxicol 2025): modèle de rat, synergie vitamine D + dapagliflozine sur résistance à l'insuline et lésion rénale ; données animales, non extrapolables.
- **42301927** (J Nephrol 2026): revue systématique ; sur os et fractures, résultats globalement rassurants chez l'insuffisant rénal mais preuves limitées, et un signal de fracture dans un essai et une cohorte non répliqué.

## Limites / Limits
- Seuls les résumés ont été lus ; textes complets non consultés.
- Aucune donnée directe sur l'hypercalcémie ou sur des doses élevées de D3 avec une gliflozine. Le mécanisme additif sur phosphate/calcium est une **hypothèse**.
- Le résumé de 40055713 ne chiffre pas les effets ; je n'ai donc pas repris de chiffres.
- Une requête PubMed a été limitée (rate limit) puis relancée avec succès.
- No direct data on hypercalcemia or on high-dose D3 with a gliflozin. Full texts were not read.

## Cadre / Framing
Dapagliflozine = médicament sur ordonnance : toute association est à discuter avec le médecin ou le pharmacien. Aucune dose personnelle n'est proposée ; seuls des régimes observés dans les essais pourraient être cités (non rapportés ici).

```json
{
 "id": "vitamin_d3_plus_dapagliflozin",
 "pair_a": "Vitamin D3",
 "pair_b": "Dapagliflozin",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Vitamine D3 + dapagliflozine",
 "name_en": "Vitamin D3 + dapagliflozin",
 "subtitle_fr": "Pas d'interaction nocive établie ; effets minéraux à surveiller, données cliniques minces",
 "subtitle_en": "No established harmful interaction; mineral effects worth monitoring, thin clinical data",
 "verdict_fr": "Aucune interaction dangereuse n'est démontrée, mais les données humaines sont rares (un petit essai randomisé dans l'apnée du sommeil) et la dapagliflozine modifie phosphate, PTH et FGF23. L'absence de données n'est pas une preuve de neutralité : à discuter avec le médecin ou le pharmacien.",
 "verdict_en": "No dangerous interaction has been shown, but human data are scarce (one small randomized trial in sleep apnea) and dapagliflozin alters phosphate, PTH and FGF23. Absence of data is not proof of neutrality: discuss with the doctor or pharmacist.",
 "mechanism_fr": "Voies différentes. Dans un essai croisé post hoc (n=31, diabète avec néphropathie précoce), la dapagliflozine a augmenté le phosphate (+9 %), la PTH (+16 %) et le FGF23 (+19 %) ; la 1,25(OH)2D a baissé de 12 % (non significatif) ; calcium et 25(OH)D inchangés. La vitamine D3 agit sur l'absorption du calcium et du phosphate : un effet additif sur ces paramètres est plausible mais non étudié (hypothèse).",
 "mechanism_en": "Different pathways. In a post hoc crossover analysis (n=31, type 2 diabetes with early kidney disease), dapagliflozin raised phosphate (+9%), PTH (+16%) and FGF23 (+19%); 1,25(OH)2D fell 12% (not significant); calcium and 25(OH)D were unchanged. Vitamin D3 acts on calcium and phosphate absorption: an additive effect on these markers is plausible but unstudied (hypothesis).",
 "clinical_evidence_fr": "Un essai randomisé de 16 semaines (n=163 inclus, 153 ayant terminé ; apnée obstructive du sommeil, hypertension, obésité) a comparé dapagliflozine, vitamine D3, les deux, ou rien : l'association a amélioré des paramètres métaboliques, la fréquence cardiaque nocturne et la qualité de vie par rapport aux témoins (essai enregistré rétrospectivement ; résumé seul lu). Un travail chez le rat montre un effet synergique sur la résistance à l'insuline et le rein (données animales). Une cohorte (n≈80) a vu FGF23, sclérostine et OPG baisser sous dapagliflozine. Une revue systématique 2026 juge le profil osseux des gliflozines plutôt rassurant chez l'insuffisant rénal, preuves limitées. Aucun essai ne cible la sécurité de l'association (calcémie, hypercalcémie).",
 "clinical_evidence_en": "A 16-week randomized trial (163 enrolled, 153 completed; obstructive sleep apnea, hypertension, obesity) compared dapagliflozin, vitamin D3, both, or no treatment: the combination improved metabolic parameters, nocturnal heart rate and quality of life versus control (retrospectively registered; abstract only read). A rat study reports synergy on insulin resistance and kidney injury (animal data). A cohort (about 80 patients) saw FGF23, sclerostin and OPG fall on dapagliflozin. A 2026 systematic review finds the skeletal profile of gliflozins fairly reassuring in kidney disease, with limited evidence. No trial targets the safety of the combination (calcium levels, hypercalcemia).",
 "guidance_fr": "À discuter avec le médecin ou le pharmacien avant d'ajouter de la vitamine D3 à la dapagliflozine, surtout en cas de maladie rénale, de calculs, d'hyperparathyroïdie ou de prise de calcium. Un bilan (calcium, phosphate, fonction rénale) peut être pertinent selon l'avis du médecin. Cette fiche ne donne aucune dose personnelle.",
 "guidance_en": "Discuss with the doctor or pharmacist before adding vitamin D3 to dapagliflozin, especially with kidney disease, kidney stones, hyperparathyroidism or calcium supplements. Blood tests (calcium, phosphate, kidney function) may be relevant at the doctor's discretion. This card gives no personal dose.",
 "pmids": [
  "40055713",
  "30559106",
  "39701607",
  "40052404",
  "42301927"
 ],
 "refs": [
  {
   "label": "PubMed 40055713",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40055713/"
  },
  {
   "label": "PubMed 30559106",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30559106/"
  },
  {
   "label": "PubMed 39701607",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39701607/"
  },
  {
   "label": "PubMed 40052404",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40052404/"
  },
  {
   "label": "PubMed 42301927",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42301927/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.