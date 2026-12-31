<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx — génériques anti-inflammatoires/immunomodulateurs (vague 6)

Verdict : EXPANSION_READY. Huit génériques hors brevet, absents de l'atlas, du backlog, de la liste d'exemples, des noms proposés aux vagues w3-w5 et des audits Rx déjà envoyés (vérification par recherche de nom dans ces fichiers). Chaque PMID a été lu sur PubMed (résumé).

## Candidats et sources lues
- **Rosuvastatine**, PMID 18997196 (JUPITER, NEJM 2008) : 17 802 adultes en bonne santé avec hs-CRP ≥ 2 mg/L ; hs-CRP −37 %, critère vasculaire principal réduit (HR 0,56) ; plus de diabète rapporté par les médecins.
- **Pravastatine**, PMID 11434828 (PRINCE, JAMA 2001) : 1702 adultes sans maladie cardiovasculaire, 24 semaines ; CRP médiane −16,9 % vs placebo, peu liée au LDL-C.
- **Simvastatine**, PMID 17239709 (PIOSTAT, JACC 2007) : 125 sujets, 12 semaines ; baisse de hs-CRP sous simvastatine seule, effet additif avec la pioglitazone.
- **Méloxicam**, PMID 9506875 : 513 patients gonarthrose, essai en double aveugle contre placebo ; efficacité à court terme sur la douleur.
- **Cimétidine**, PMID 8346000 : 14 patients (PESS), immunomodulation ; effet clinique possible mais échantillon minuscule, tests immunologiques sans différence.
- **Naproxène**, PMID 18474729 (ADAPT, Arch Neurol 2008) : essai randomisé sur la fonction cognitive chez les 70 ans et plus ; seule la conception a été lue dans l'extrait du résumé, pas les résultats chiffrés.
- **Indométacine**, PMID 18213383 : 51 patients Alzheimer, 12 mois ; différence non significative, essai sous-dimensionné.
- **Fluvoxamine**, PMID 36070710 (COVID-OUT, NEJM 2022) : aOR 0,94 (IC 0,66-1,36), pas d'effet significatif sur le critère principal.

## Limites
Ce rapport est un avis d'IA sans relecture médicale et ne remplace pas un médecin. Plusieurs essais sont négatifs, inconclusifs ou portent sur des marqueurs (CRP) plutôt que sur le vieillissement ; aucun ne porte spécifiquement sur la sénescence. Les molécules ont des risques propres (diabète sous statines, risques digestifs, rénaux et cardiovasculaires des AINS, interactions de la fluvoxamine) : toute décision relève d'une discussion avec un médecin, et aucune posologie personnelle n'est recommandée ici. Moins de 12 candidats trouvés dans la limite de 30 requêtes PubMed ; pistes non retenues faute de source vérifiée : ibuprofène, hydrocortisone.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Rosuvastatin",
   "pmid": "18997196",
   "rationale": "JUPITER: 17 802 apparently healthy adults with LDL-C <130 mg/dL and hs-CRP ≥2 mg/L, rosuvastatin vs placebo; hs-CRP fell 37% and the primary vascular end point was lower (HR 0.56); higher physician-reported diabetes. Generic statin; inflammation-marker angle."
  },
  {
   "name": "Pravastatin",
   "pmid": "11434828",
   "rationale": "PRINCE: 1702 adults without cardiovascular disease, randomized double-blind pravastatin vs placebo for 24 weeks; median CRP down 16.9% vs placebo, largely independent of LDL-C change. Generic statin; anti-inflammatory marker evidence."
  },
  {
   "name": "Simvastatin",
   "pmid": "17239709",
   "rationale": "PIOSTAT: 125 non-diabetic subjects with CVD and elevated hs-CRP, 12-week double-blind trial; simvastatin alone lowered hs-CRP (3.26 to 2.81 mg/L), additive with pioglitazone (already in atlas)."
  },
  {
   "name": "Meloxicam",
   "pmid": "9506875",
   "rationale": "Double-blind placebo-controlled trial, 513 patients with knee osteoarthritis; 7.5 and 15 mg once daily beat placebo on pain on movement and global efficacy over a short term. Generic NSAID (COX-2-preferential)."
  },
  {
   "name": "Cimetidine",
   "pmid": "8346000",
   "rationale": "Double-blind placebo-controlled study of cimetidine as immunomodulator in subacute sclerosing panencephalitis (7 vs 7 patients, 2 months): neurologic disability stable on cimetidine, worse on placebo; no difference in immune tests. Very small study."
  },
  {
   "name": "Naproxen",
   "pmid": "18474729",
   "rationale": "ADAPT: randomized double-masked trial of naproxen sodium and celecoxib on cognitive function in adults aged 70+ with a family history of Alzheimer disease; anti-inflammatory chemoprevention angle (full results not read beyond design in the abstract excerpt)."
  },
  {
   "name": "Indomethacin",
   "pmid": "18213383",
   "rationale": "Randomized placebo-controlled 12-month trial in 51 mild-moderate Alzheimer patients (with omeprazole): ADAS-cog decline 7.8 vs 9.3, not significant; underpowered and inconclusive. Negative/inconclusive evidence for a classic NSAID."
  },
  {
   "name": "Fluvoxamine",
   "pmid": "36070710",
   "rationale": "COVID-OUT phase 3 factorial trial (1431 randomized; fluvoxamine arm among metformin and ivermectin): no significant effect on the primary composite (aOR 0.94, 95% CI 0.66-1.36). Fluvoxamine as an immunomodulatory repurposing candidate; evidence neutral."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.