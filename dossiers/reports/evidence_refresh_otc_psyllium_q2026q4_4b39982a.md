<!-- task_key=evidence_refresh:otc:psyllium:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue q2026q4 — Psyllium (OTC)

## Comparaison avec atlas.json
La fiche existante (tier 1) n'a **aucun PMID** (`pmids: []`) et ne renvoie qu'à une recherche PubMed générique. Elle affirme « plusieurs méta-analyses (AJCN) » et un effet additif avec une statine : je n'ai lu aucune source pour ces deux points, ils sont retirés. Le texte de la tâche ne fournit pas de PMID de départ ; la comparaison porte donc sur atlas.json.

## Recherche PubMed (6 requêtes de recherche + 3 de lecture)
Essais randomisés, méta-analyses et revues systématiques sur le psyllium, 2023–2026, lipides/glycémie et sécurité. Lus (résumés) :
- **38688104** (Nutr Res, 2024) : 29 essais, 2 769 participants ; cholestérol total −0,28 mmol/L, LDL-C −0,35 mmol/L ; pas d'effet net sur HDL-C ni triglycérides.
- **38844885** (BMC Endocr Disord, 2024) : 19 essais, 962 participants ; glycémie à jeun (DMP −6,89), HbA1c (−0,75), HOMA-IR (−1,17) en baisse, insuline non significative ; HbA1c non significatif sous 10 g/j.
- **43181281** (2026) : cas clinique d'obstruction œsophagienne par bézoard de psyllium après une seule prise d'un laxatif au psyllium ; résolution après retrait endoscopique. Un cas isolé, pas une alerte officielle.

## Verdict : UPDATED
Le tier 1 reste défendable (deux méta-analyses d'essais randomisés concordantes). Mais la fiche n'avait pas de source vérifiable, une affirmation non vérifiée (AJCN, statine) et un « très sûr » qui omet le risque d'obstruction rapporté. Entrée bilingue complète ci-dessous ; rx:false, sans conseil de dose personnel.

```json
{
 "id": "psyllium",
 "tier": 1,
 "category": "cardio",
 "rx": false,
 "name_fr": "Psyllium blond (fibres solubles)",
 "name_en": "Psyllium Husk (Soluble Fiber)",
 "subtitle_fr": "Cholestérol LDL, glycémie & microbiote · Plantago ovata",
 "subtitle_en": "LDL cholesterol, glycemia & gut health · Plantago ovata",
 "verdict_fr": "Une fibre peu coûteuse dont les méta-analyses d'essais randomisés montrent une baisse du LDL-C et de la glycémie à jeun.",
 "verdict_en": "An inexpensive fiber whose randomized-trial meta-analyses show lower LDL-C and fasting glucose.",
 "profile_fr": "Adultes avec LDL modérément élevé, glycémie à jeun élevée ou faible apport en fibres.",
 "profile_en": "Adults with mildly elevated LDL, raised fasting glucose, or low dietary fiber intake.",
 "dose_form_fr": "Poudre ou tégument de psyllium, pris avec beaucoup d'eau selon la notice du produit. Les doses et durées étudiées varient selon les essais : à discuter avec un pharmacien ou un médecin.",
 "dose_form_en": "Powdered or whole psyllium husk, taken with plenty of water as directed on the product label. Doses and durations studied vary across trials: discuss with a pharmacist or physician.",
 "safety_fr": "Généralement bien toléré. Prendre avec suffisamment d'eau : un cas rapporté (PMID 43181281) décrit une obstruction de l'œsophage par un bézoard de psyllium après une seule prise d'un laxatif au psyllium. Les fibres pouvant ralentir l'absorption de certains médicaments (mémoire, non vérifié), demander conseil au pharmacien sur l'espacement des prises.",
 "safety_en": "Generally well tolerated. Take with enough water: one case report (PMID 43181281) describes esophageal obstruction by a psyllium bezoar after a single dose of a psyllium laxative. Fiber may slow absorption of some medicines (memory, not verified), so ask a pharmacist about spacing doses.",
 "human_evidence_fr": "Méta-analyse de 29 essais randomisés (2 769 participants) : baisse du cholestérol total (−0,28 mmol/L) et du LDL-C (−0,35 mmol/L) avec les produits à base de Plantago, sans effet net sur le HDL-C ni les triglycérides (PMID 38688104). Méta-analyse de 19 essais (962 participants) : baisse de la glycémie à jeun, de l'HbA1c et du HOMA-IR par rapport au placebo, sans effet significatif sur l'insuline ; l'effet sur l'HbA1c n'est pas significatif sous 10 g/j (PMID 38844885).",
 "human_evidence_en": "Meta-analysis of 29 randomized trials (2,769 participants): Plantago products lowered total cholesterol (−0.28 mmol/L) and LDL-C (−0.35 mmol/L), with no clear effect on HDL-C or triglycerides (PMID 38688104). Meta-analysis of 19 trials (962 participants): lower fasting glucose, HbA1c and HOMA-IR versus placebo, no significant effect on insulin; the HbA1c effect was not significant below 10 g/day (PMID 38844885).",
 "pk_liver_fr": "Fibre non absorbée : elle agit dans l'intestin et n'a pas de métabolisme hépatique propre (mémoire, non vérifié).",
 "pk_liver_en": "Unabsorbed fiber: acts in the gut with no hepatic metabolism of its own (memory, not verified).",
 "pmids": [
  "38688104",
  "38844885",
  "43181281"
 ],
 "refs": [
  {
   "label": "PubMed 38688104 — Plantago and blood lipids, systematic review and meta-analysis (Nutr Res 2024)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38688104/"
  },
  {
   "label": "PubMed 38844885 — Psyllium and glycemic markers, meta-analysis (BMC Endocr Disord 2024)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38844885/"
  },
  {
   "label": "PubMed 43181281 — Psyllium-associated esophageal bezoar, case report (2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43181281/"
  }
 ]
}
```

## Non lu / limites
- 41880158 (psyllium comme allergène caché, cas clinique, 2026) : aucun résumé disponible, non cité.
- Autres essais récents (SII, gaz colique, dialyse péritonéale, douleur abdominale pédiatrique) repérés par titre seulement ; hors sujet lipides/glycémie, non cités.
- Pas d'alerte de sécurité officielle (agence) recherchée sur PubMed.
- Les méta-analyses regroupent des essais hétérogènes ; effets moyens, non individuels.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
