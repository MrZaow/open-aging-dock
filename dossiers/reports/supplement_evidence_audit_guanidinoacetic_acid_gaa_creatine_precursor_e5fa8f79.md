<!-- task_key=supplement_evidence_audit:guanidinoacetic_acid_gaa_creatine_precursor | type=supplement_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit de preuves : acide guanidinoacétique (GAA, précurseur de la créatine), tier 4

**Verdict : TIER_4.** Complément OTC (rx: false). Absent de atlas.json et backlog.json (vérifié). Aucun conseil posologique personnel : les doses citées sont celles des essais.

## Méthode
Recherches PubMed (esearch, esummary, efetch) sur « guanidinoacetic acid / guanidinoacetate » croisé avec humains, supplémentation, essai randomisé, sécurité, homocystéine. La grande majorité des résultats concerne l'élevage (poulets, bovins, ovins, poissons) ou les déficits congénitaux en créatine (GAMT), hors sujet pour un complément chez l'adulte sain. J'ai lu le résumé de chaque PMID cité.

## Ce qui a été lu
- **42669527** (J Nutr Sci Vitaminol 2026, essai pilote randomisé exploratoire, double aveugle) : 25 adultes de 65 ans et plus, GAA 2,0 g/j contre créatine monohydrate équimolaire, 8 semaines, 21 analysés (11 GAA, 10 créatine). Force de préhension en hausse avec le GAA (p=0,01), interaction temps x traitement p=0,04, g=0,91 (IC95 % 0,00 à 1,81). Hausses intra-groupe de la masse maigre, de la masse cellulaire et de l'eau corporelle avec le GAA seulement ; myostatine en baisse dans les deux groupes. Aucun événement indésirable. Les auteurs parlent de résultats préliminaires, génératrices d'hypothèses, intervalles larges ; IGF-1 sous le seuil de détection.
- **42730704** (J Int Soc Sports Nutr 2026, essai exploratoire randomisé en double aveugle, ISRCTN68542582) : 58 adultes en bonne santé, 6 semaines, placebo contre GAA 2 g/j contre GAA 2 g/j + créatine 10 g/j. Temps de réaction globaux : tendance (p=0,10) avec le GAA ; interactions significatives (p=0,031 et p=0,004) mais la plupart des tests cognitifs inchangés ; effets sur stress perçu, sommeil et qualité de vie mixtes, certains à la limite de la significativité. Pas de changement cliniquement significatif des marqueurs sanguins ni des effets secondaires rapportés. Auteurs : conclusions impossibles avant davantage de recherche. Un auteur déclare être consultant rémunéré auprès du président du comité scientifique d'un fabricant de GAA.
- **39569437** (Nutr Health 2025, pilote croisé, n=19) : 2 g de créatine + 2 g de GAA sur 7 jours contre placebo ; saturation en oxygène préfrontale plus élevée au repos, en méditation et en récupération (p=0,028, 0,026, 0,018). Critère de substitution ; l'auteur senior déclare des liens avec un fabricant de GAA.
- **39434888** (J Nutr Metab 2024, pilote croisé, n=23) : même mélange sur 7 jours contre créatine seule ; différences sur la masse extracellulaire (p=0,009), variables selon le sexe, mesures par impédancemétrie.
- **42904673** (Nutr Health 2026, essai randomisé, n=22) : créatine-GAA en prise aiguë après 24 h de privation de sommeil : saturation en oxygène frontale et temporale en hausse, aucune amélioration des performances d'attention.
- **39135558** (Front Nutr 2024, surveillance post-commercialisation, sans groupe témoin) : 38 adultes suivis 6 mois sous mélange créatine-GAA ; pas d'effet grave, nausées passagères chez 2 (5,3 %), aucun arrêt ; homocystéine totale de 11,6 à 9,3 µmol/L (p=0,028). Recrutement via les réseaux sociaux, sans témoin : faible niveau de preuve.
- **41439404** (J Diet Suppl 2026, article conceptuel) : modèle théorique d'utilisation et d'élimination du GAA (GAMT, transporteur SLC6A8) pour 1 à 4 g/j ; paramètres à valider in vivo. Ne mesure rien chez l'humain.

## Pourquoi le tier 4
Seulement de petits essais pilotes de 1 à 8 semaines (plus un suivi sans témoin de 6 mois), des critères de substitution, des résultats parfois à la limite de la significativité, des auteurs liés à un fabricant, ni méta-analyse ni essai de longue durée, aucune donnée chez les patients. Le bénéfice sur la force ne repose que sur 21 personnes et un intervalle de confiance touchant zéro.

## Non vérifié / non lu
- Limite supérieure EFSA ou NIH chez l'humain : non trouvée ni vérifiée. J'ai vu seulement des titres d'avis EFSA sur le GAA comme additif pour l'alimentation animale (non ouverts, sans portée pour l'humain).
- LiverTox (hépatotoxicité, interactions médicamenteuses) : non consulté, aucune affirmation.
- Biodisponibilité orale et premier passage hépatique chez l'humain : non lus ; seul un modèle théorique a été lu.
- Une hausse de l'homocystéine par consommation de groupes méthyle est une préoccupation théorique (mémoire, non vérifié) ; seule l'étude non contrôlée ci-dessus a mesuré le paramètre, et elle observe une baisse.

## Bloc fiche

```json
{
 "id": "guanidinoacetic_acid_gaa_creatine_precursor",
 "tier": 4,
 "category": "muscle",
 "name_fr": "Acide guanidinoacétique (GAA, précurseur de la créatine)",
 "name_en": "Guanidinoacetic acid (GAA, creatine precursor)",
 "subtitle_fr": "Précurseur direct de la créatine — preuves humaines préliminaires, sécurité à long terme inconnue",
 "subtitle_en": "Direct creatine precursor — preliminary human evidence, long-term safety unknown",
 "verdict_fr": "Pas de recommandation : seulement de petits essais pilotes courts (quelques semaines), souvent liés à un fabricant, sans méta-analyse ni donnée de sécurité à long terme. La créatine monohydrate reste l'option documentée.",
 "verdict_en": "Not recommended: only small, short pilot trials (a few weeks), often manufacturer-linked, with no meta-analysis and no long-term safety data. Creatine monohydrate remains the documented option.",
 "profile_fr": "Adultes en bonne santé étudiés dans des essais pilotes (jeunes adultes, adultes actifs, personnes de 65 ans et plus). Aucune preuve chez des patients ni sur des critères cliniques durs. Réservé à la recherche à ce stade.",
 "profile_en": "Healthy adults studied in pilot trials (young adults, active adults, people aged 65 and over). No evidence in patients or on hard clinical outcomes. Research use only at this stage.",
 "dose_form_fr": "Régimes observés dans les essais seulement : 2 g/j de GAA pendant 6 à 8 semaines, ou 2 g de GAA associés à 2 g de créatine pendant 7 jours. Aucune dose recommandée ici ; parlez-en à un professionnel de santé.",
 "dose_form_en": "Regimens observed in trials only: 2 g/day GAA for 6 to 8 weeks, or 2 g GAA combined with 2 g creatine for 7 days. No dose is recommended here; discuss with a healthcare professional.",
 "safety_fr": "Dans les essais lus, pas d'effet indésirable grave ; nausées passagères chez 2 participants sur 38 dans une étude de suivi de 6 mois (créatine + GAA, sans groupe témoin). Le GAA est un précurseur nécessitant une méthylation : une hausse de l'homocystéine est une préoccupation théorique (mémoire, non vérifié) ; une seule étude non contrôlée a observé une baisse. Pas de limite supérieure EFSA/NIH humaine vérifiée ; hépatotoxicité LiverTox et interactions médicamenteuses non vérifiées. Prudence en cas de maladie rénale ou hépatique, de grossesse ou de traitement en cours : avis médical.",
 "safety_en": "In the trials read, no serious adverse events; transient nausea in 2 of 38 participants in a 6-month surveillance study (creatine + GAA, no control group). GAA requires methylation to become creatine, so a rise in homocysteine is a theoretical concern (memory, not verified); one uncontrolled study observed a decrease. No human EFSA/NIH upper limit verified; LiverTox hepatotoxicity and drug interactions not verified. Caution with kidney or liver disease, pregnancy or ongoing treatment: seek medical advice.",
 "human_evidence_fr": "Pilote randomisé de 8 semaines chez 25 adultes de 65 ans et plus (21 analysés), GAA 2 g/j contre créatine équimolaire : force de préhension en hausse avec le GAA (p=0,01), écart entre groupes g=0,91 (IC95 % 0,00 à 1,81), auteurs : préliminaire, génératrice d'hypothèses (PMID 42669527). Essai de 6 semaines, 58 adultes, GAA 2 g/j : la plupart des tests cognitifs inchangés, quelques temps de réaction améliorés, résultats incohérents, plusieurs à la limite de la significativité (PMID 42730704). Petits essais croisés avec mélange créatine + GAA sur 7 jours : saturation en oxygène préfrontale (n=19, PMID 39569437), composition corporelle (n=23, PMID 39434888), oxygénation cérébrale après privation de sommeil sans gain d'attention (n=22, PMID 42904673). Plusieurs études impliquent des auteurs liés à un fabricant de GAA ; pas de méta-analyse ni d'essai de longue durée.",
 "human_evidence_en": "8-week randomized pilot in 25 adults aged 65+ (21 analyzed), GAA 2 g/day vs equimolar creatine: handgrip strength rose with GAA (p=0.01), between-group effect g=0.91 (95% CI 0.00 to 1.81); authors call it preliminary and hypothesis-generating (PMID 42669527). 6-week trial in 58 adults, GAA 2 g/day: most cognitive tests unchanged, some reaction times improved, findings inconsistent and several borderline (PMID 42730704). Small 7-day crossover trials of a creatine + GAA mixture: prefrontal oxygen saturation (n=19, PMID 39569437), body composition (n=23, PMID 39434888), brain oxygenation after sleep deprivation with no attention gain (n=22, PMID 42904673). Several studies involve authors linked to a GAA manufacturer; no meta-analysis and no long-term trial.",
 "pk_liver_fr": "Aucune mesure pharmacocinétique humaine lue. Un modèle conceptuel (PMID 41439404) suggère que l'enzyme GAMT, qui convertit le GAA en créatine, est proche de la saturation à faible apport, et que le transporteur de la créatine entre en compétition avec la créatine ; ce sont des estimations théoriques à valider in vivo. Biodisponibilité orale, passage intestinal et premier passage hépatique : non vérifiés (mémoire : la méthylation en créatine se ferait surtout au foie, non vérifié).",
 "pk_liver_en": "No human pharmacokinetic measurements read. A conceptual model (PMID 41439404) suggests that the enzyme GAMT, which converts GAA to creatine, is near saturation at low intakes and that creatine transport competes with creatine; these are theoretical estimates needing in vivo validation. Oral bioavailability, gut transit and hepatic first-pass: not verified (memory: methylation to creatine occurs largely in the liver, not verified).",
 "rx": false,
 "pmids": [
  "42669527",
  "42730704",
  "39569437",
  "39434888",
  "42904673",
  "39135558",
  "41439404"
 ],
 "refs": [
  {
   "label": "PubMed 42669527 — GAA vs creatine in older adults (pilot RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42669527/"
  },
  {
   "label": "PubMed 42730704 — 6-week GAA RCT, cognition (J Int Soc Sports Nutr)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42730704/"
  },
  {
   "label": "PubMed 39135558 — creatine-GAA post-marketing safety surveillance",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39135558/"
  },
  {
   "label": "PubMed 41439404 — GAA utilization and clearance model",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41439404/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
