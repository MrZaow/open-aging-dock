<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_pioglitazone | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit des preuves : créatine monohydrate + pioglitazone / Evidence audit

## Résumé (FR)
Aucune étude clinique humaine associant créatine et pioglitazone n'a été trouvée dans PubMed (recherches : creatine + pioglitazone, creatine + thiazolidinedione, creatine + diabète de type 2 + glycémie ; les résultats « thiazolidinedione » étaient surtout du bruit animal/in vitro). **L'absence de données n'est pas une preuve de neutralité** : l'association n'est pas étudiée. Classement prudent NEUTRAL, gravité 1, à réviser si des données émergent.

## Summary (EN)
No human clinical study combining creatine and pioglitazone was found in PubMed. **Absence of data is not evidence of neutrality**: the combination is unstudied. Cautious classification NEUTRAL, severity 1, to be revisited if data emerge.

## Ce que disent les sources lues / What the sources say
- PMID 24937012 (Ren Fail 2014) : in vitro, cellules HK-2 + cisplatine ; ni créatine ni pioglitazone n'ont eu d'effet protecteur additionnel. Pas de donnée d'interaction humaine.
- PMID 34931982 (Curr Diabetes Rev 2022) : 3 RCT, 87 participants, DT2 ; baisse de glycémie/HbA1c vs placebo, certitude faible, risque de biais flou à élevé ; comparateurs placebo, metformine, glibenclamide ; pas d'effet indésirable majeur rapporté.
- PMID 27306768 (Amino Acids 2016) : revue ; effets glycémiques surtout avec exercice ; non extrapolable aux patients sous autres traitements.
- PMID 41810769 (Nutr Health 2026) : commentaire ; preuves cliniques limitées et incohérentes.
- PMID 40944248 (Nutrients 2025) : revue narrative ; créatine bien tolérée aux doses recommandées, pas de signal rénal/hépatique constant.

## Limites / Limits
- Seuls les résumés ont été lus ; pas de texte intégral.
- Pas de donnée sur l'œdème/rétention hydrique combinés (la pioglitazone peut provoquer une rétention hydrique, créatine aussi : mémoire, non vérifié) ; non étudié ici.
- Pas de donnée pharmacocinétique pour la paire. Aucune posologie personnelle donnée ; discussion avec le médecin pour tout médicament.

## Bloc JSON
```json
{
 "id": "creatine_monohydrate_plus_pioglitazone",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Pioglitazone",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + pioglitazone",
 "name_en": "Creatine monohydrate + pioglitazone",
 "subtitle_fr": "Aucune donnée clinique directe ; absence de preuve n'est pas preuve d'absence",
 "subtitle_en": "No direct clinical data; absence of evidence is not evidence of absence",
 "verdict_fr": "Aucune interaction cliniquement documentée chez l'humain n'a été trouvée dans PubMed pour cette association. Ce n'est pas une preuve de neutralité : l'association n'a simplement pas été étudiée chez l'humain. Classement prudent : NEUTRAL, gravité 1.",
 "verdict_en": "No clinically documented human interaction was found in PubMed for this combination. This is not proof of neutrality: the combination has simply not been studied in humans. Cautious classification: NEUTRAL, severity 1.",
 "mechanism_fr": "Aucun mécanisme d'interaction pharmacocinétique n'est établi par les sources lues. Les deux agents ont des effets glycémiques potentiels (la créatine pourrait abaisser modestement la glycémie, surtout avec l'exercice ; la pioglitazone est un sensibilisateur à l'insuline), donc un effet additif est théoriquement plausible mais non démontré.",
 "mechanism_en": "No pharmacokinetic interaction mechanism is established by the sources read. Both agents have potential glycemic effects (creatine may modestly lower glycemia, especially with exercise; pioglitazone is an insulin sensitizer), so an additive effect is theoretically plausible but unproven.",
 "clinical_evidence_fr": "Seule étude trouvée associant les deux : une étude in vitro sur cellules rénales HK-2 exposées au cisplatine, sans effet protecteur additionnel ni de la créatine ni de la pioglitazone (PMID 24937012) ; non transposable à l'humain. Revue systématique de 3 essais randomisés (87 participants) dans le diabète de type 2 : créatine associée à une baisse de la glycémie et de l'HbA1c versus placebo, certitude faible, sans effet indésirable majeur rapporté (PMID 34931982) ; les contrôles étaient placebo, metformine, glibenclamide, pas la pioglitazone. Une revue de 2016 note que les résultats ne sont pas extrapolables aux patients sous d'autres traitements pharmacologiques (PMID 27306768). Un commentaire de 2026 souligne le manque de données cliniques et d'intégration aux traitements de référence (PMID 41810769). Une revue de 2025 juge la créatine bien tolérée aux doses recommandées, sans signal rénal ou hépatique constant (PMID 40944248).",
 "clinical_evidence_en": "The only study found combining both is an in vitro HK-2 renal cell study with cisplatin, in which neither creatine nor pioglitazone gave additional protection (PMID 24937012); not transferable to humans. A systematic review of 3 RCTs (87 participants) in type 2 diabetes: creatine associated with lower glycemia and HbA1c versus placebo, low certainty, no major adverse events reported (PMID 34931982); comparators were placebo, metformin and glibenclamide, not pioglitazone. A 2016 review states findings cannot be extrapolated to patients on other pharmacological treatments (PMID 27306768). A 2026 commentary stresses limited clinical evidence and the lack of integration with standard-of-care drugs (PMID 41810769). A 2025 review describes creatine as well tolerated at recommended doses with no consistent renal or hepatic signal (PMID 40944248).",
 "guidance_fr": "Pioglitazone = médicament sur ordonnance : en parler avec le médecin ou le pharmacien avant d'ajouter de la créatine, surtout en cas de diabète traité, d'insuffisance rénale ou cardiaque. Le suivi glycémique habituel reste pertinent ; tout changement doit être discuté avec le médecin. Cette fiche ne donne pas de posologie personnelle.",
 "guidance_en": "Pioglitazone is a prescription drug: discuss with your doctor or pharmacist before adding creatine, especially with treated diabetes, kidney or heart disease. Usual glucose monitoring remains relevant; any change should be discussed with your doctor. This card gives no personal dosing advice.",
 "pmids": [
  "24937012",
  "34931982",
  "27306768",
  "41810769",
  "40944248"
 ],
 "refs": [
  {
   "label": "PubMed 24937012 — creatine + pioglitazone, HK-2 cells (Ren Fail 2014)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24937012/"
  },
  {
   "label": "PubMed 34931982 — creatine in T2D, systematic review of RCTs (2022)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34931982/"
  },
  {
   "label": "PubMed 27306768 — creatine and glycemic control, systematic review (2016)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27306768/"
  },
  {
   "label": "PubMed 41810769 — creatine in T2D, evidence gap (2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41810769/"
  },
  {
   "label": "PubMed 40944248 — creatine + exercise, T2D prevention review (2025)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40944248/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.