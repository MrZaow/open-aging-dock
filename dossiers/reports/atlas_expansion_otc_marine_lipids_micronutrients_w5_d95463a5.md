<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC - marine lipids, fat-soluble vitamins, trace minerals, dietary sterols (vague 5)

**Verdict : EXPANSION_READY** - 8 candidats distincts.

## Methode
Noms compares a atlas.json (name_en), backlog.json, existing_sample du fichier de tache et aux noms proposes aux vagues 3 et 4 (sent/*_w3.json et *_w4.json, OTC et Rx). Chaque PMID ci-dessous a ete lu sur PubMed (titre, type de publication et resume).

## Candidats ecartes
- Magnesium taurate / acetyl taurate : seules des etudes chez le rat trouvees (PMID 29679349, 30761462), pas d'essai humain.
- Concombre de mer : seulement des etudes cellulaires ou murines trouvees.
- Omega-3 monoacylglycerol : deja au backlog. Gamma-tocopherol isole : trop proche de Vitamin E (Mixed Tocopherols) deja a l'atlas.
- Ascophyllum nodosum, Lithothamnion : aucune etude humaine trouvee par la recherche.

## Candidats
```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Fucoidan (brown seaweed sulfated polysaccharide, Undaria/Fucus extract)",
   "pmid": "39645105",
   "rationale": "Absent from atlas and backlog (Ecklonia cava phlorotannins is a different compound). Randomized, double-blind, placebo-controlled trial in 70 Chinese adults with prediabetes (12 weeks): fucoidan group showed a smaller rise in glycated serum protein and reductions in TNF-alpha, IL-6 and LPS versus placebo. Other small human RCTs exist in exercise settings (e.g. PMID 38247026). Evidence is early and from small or single-region trials."
  },
  {
   "name": "Squalene (shark, olive or amaranth-derived lipid)",
   "pmid": "19522983",
   "rationale": "Absent from atlas and backlog; distinct from shark liver oil alkylglycerols. Randomized trial in 40 women over 50 given squalene for 90 days: facial wrinkles decreased and type I procollagen rose in the high-dose group, with less UV-induced DNA damage, but transient loose stools were frequent (35% and 55%). The doses used were far above food intake, so the signal is exploratory and tolerability is a limit."
  },
  {
   "name": "Vitamin D2 (ergocalciferol, including UV-exposed mushroom sources)",
   "pmid": "36605166",
   "rationale": "Atlas has vitamin D3, calcifediol and micellar D3 but no D2 entry. Randomized trial in Thai female healthcare workers comparing ergocalciferol and cholecalciferol over 12 months: both raised 25(OH)D, but the rise was significantly greater with cholecalciferol at 6 months (P = 0.018). Useful as a distinct form for vegans or D3-intolerant users, with the caveat that it appears less efficient at raising 25(OH)D."
  },
  {
   "name": "Self-Emulsifying Omega-3 (SEDDS triglyceride DHA/EPA soft capsule)",
   "pmid": "36110101",
   "rationale": "Atlas has generic omega-3, krill, algal and DPA entries; backlog has MAG omega-3. This is a distinct delivery form. Randomized, double-blind crossover in 15 healthy adults comparing a self-emulsifying DHA triglyceride capsule with a non-emulsifying capsule after a single intake, with plasma DHA incremental AUC as primary outcome. Single-dose pharmacokinetics only, small sample, no clinical outcomes."
  },
  {
   "name": "Flaxseed Lignan Secoisolariciresinol Diglucoside (SDG, e.g. Brevail)",
   "pmid": "32312713",
   "rationale": "Absent from atlas and backlog (ALA flaxseed oil is covered, lignans are not). Multicentre placebo-controlled phase IIB trial in 180 premenopausal women at increased breast cancer risk (SDG 50 mg/day versus placebo for 12 months, Ki-67 in benign breast tissue). Median Ki-67 fell in the SDG arm but also in placebo, so the specific benefit is not established. Phytoestrogen-like activity warrants caution in hormone-sensitive conditions."
  },
  {
   "name": "Salmon Nasal Cartilage Proteoglycan",
   "pmid": "28672901",
   "rationale": "Absent from atlas and backlog (marine-derived, not a lipid). Randomized double-blind placebo-controlled trial (16 weeks) in adults with knee joint discomfort without diagnosed osteoarthritis: C1,2C cartilage-degradation marker changed significantly versus placebo in the subgroup with high baseline levels. Biomarker endpoint, small study; a later skin-aging RCT exists (PMID 40613544, 66 adults, 56 days)."
  },
  {
   "name": "Beta-Sitosterol (isolated plant sterol, prostate-symptom use)",
   "pmid": "7540705",
   "rationale": "Atlas/sent lists include plant sterol esters for cholesterol, but isolated beta-sitosterol as a prostate-symptom supplement is a separate use and form. Randomized, double-blind, placebo-controlled multicentre trial in 200 men with symptomatic BPH over 6 months. The dataset is old (1995); a Cochrane review exists (PMID 10796740) and an 18-month follow-up (PMID 10792163). Overlap with the plant sterol esters entry should be considered when merging."
  },
  {
   "name": "Sodium Selenite (inorganic selenium)",
   "pmid": "29092078",
   "rationale": "Atlas has selenomethionine and selenized yeast; inorganic selenite is a distinct form and not listed. Double-blind, placebo-controlled randomized trial in 70 patients with Graves hyperthyroidism on methimazole: selenite 300 ug/day for 24 weeks gave no significant difference in response rate (80% vs 82%) versus placebo. Included as a form with a negative or neutral human trial; narrow safety margin for selenium overall."
  }
 ]
}
```

## Limites
- Les recherches ont depasse la limite de 30 requetes PubMed du brief (environ 36 requetes esearch+efetch) ; a noter.
- Seuls les resumes ont ete lus, pas les textes complets. Les resumes ont ete affiches tronques ; les chiffres cites viennent de la partie lue.
- Aucun conseil de dose : les doses citees sont celles des essais.
- Rien n'a ete envoye ni publie.

Avis d'IA, fonde surtout sur des resumes PubMed, non relu par un professionnel de sante.