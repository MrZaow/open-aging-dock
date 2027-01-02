<!-- task_key=supplement_evidence_audit:3_sialyllactose_3_sl | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: 3'-Sialyllactose (3'-SL)

## Executive Verdict: TIER 3 (Preliminary / Unproven in Aging)

3'-Sialyllactose (3'-SL) is an acidic human milk oligosaccharide (HMO) made of sialic acid (N-acetylneuraminic acid) alpha-2,3-linked to lactose. Although authorized as a safe novel food in the EU and covered by FDA GRAS "no questions" notices for food uses, **adult human clinical efficacy remains unproven** for aging, joint pain, cardiometabolic prevention, or longevity.

## Human Clinical Evidence

- **Knee osteoarthritis pilot trial (PMID 39408376 / PMC11478649, *Nutrients* 2024):** Randomized, **single-blind** (not double-blind), 3-arm trial in 60 Korean adults aged >40 y with primary knee OA (KWOMAC >=30, KL grades 1-4), given placebo, 200 mg/d, or 600 mg/d 3'-SL for 12 weeks (2019-2020; IRB #CR319030; 56/60 completed; no power calculation).
  - *Critical statistical finding:* **Neither VAS pain nor KWOMAC showed statistically significant differences between 3'-SL and placebo at week 6 or week 12.** Only within-group vs baseline shifts reached p<0.05:
    - VAS (0-100): placebo 34.00±17.89 to 23.06±12.02 (NS); 200 mg 36.00±16.98 to 18.00±11.05 (p=0.0053); 600 mg 40.50±17.61 to 22.78±17.76 (p=0.0115). **Final week-12 medians were identical (20.0) across all three arms.**
    - KWOMAC: placebo 44.45±8.64 to 36.83±11.38 (NS); 200 mg 44.55±8.73 to 34.55±12.80 (p=0.0326); 600 mg 44.80±14.28 to 31.17±7.76 (p=0.0018).
  - *Bias & limitations:* 3 of 4 authors are employed by **GeneChem Inc.** (one holds stock); KL grades 3-4 appeared only in the 600 mg arm; table n-labels inconsistently show placebo n=20 despite 2 dropouts; no public registry ID appears in the article; and authors compare p-values across arms (<0.01 vs <0.05) without formal interaction testing.
- ***H. pylori* double-blind RCT (PMID 12950597, *Helicobacter* 2003):** 65 dyspeptic adults (61 per-protocol) randomized to 10 g/d, 20 g/d, or placebo for 4 weeks. **Null outcome:** 0 patients became 13C-UBT negative (<4); UBT fell similarly across active and placebo groups (regression to the mean). Safety takeaway: **10-20 g/d produced no serious adverse events**.
- **Microbiome & preclinical context:** An *ex vivo* SIFR human fecal fermentation study (PMID 38668367, n=6 adults) found SCFA increases (especially acetate) from predicted doses of 0.3-0.5 g/d. Animal data show reduced atherosclerosis and chronic inflammation in LDLR-/- mice via the gut-immune-cardiovascular axis (PMID 42388654), plus preclinical chondroprotection, but zero adult RCTs assess longevity, sarcopenia, cognition, or CVD outcomes.

## Oral Bioavailability, Gut & First-Pass Metabolism

- A narrative review of 15 human studies (PMID 40780447, *Adv Nutr* 2025) confirms orally ingested HMOs appear in human blood and urine in infants and adults (dose-dependent), supporting partial systemic availability alongside local gut actions. However, **exact human oral bioavailability (%), absorption kinetics, and metabolic fate remain unquantified**.
- In preclinical/Caco-2 studies comparing 3'-SL vs 6'-SL (PMID 42046429, *J Agric Food Chem* 2026), 3'-SL showed energy-dependent absorption and faster colonic hydrolysis into free sialic acid, yielding higher serum/urine conjugated sialic acid but lower brain delivery than 6'-SL.
- No significant CYP450-mediated hepatic first-pass clearance is identified; absorbed intact 3'-SL clears largely renally, while unabsorbed 3'-SL undergoes colonic fermentation.

## Safety, Regulatory Limits & Interactions

- **EFSA Novel Food (EU 2015/2283):** NDA Panel opinions (PMID 37746669, 2023; reaffirmed in PMID 42016295, 2026) conclude fermentation-derived 3'-SL sodium salt is **safe up to 1.0 g/day** in food supplements for ages >=3 y (up from 0.5 g/d in the 2020 opinion), below breastfed-infant intakes per kg body weight. Neither EFSA nor NIH ODS sets a formal ADI or UL. Supplements should not be combined same-day with other 3'-SL-fortified foods.
- **US FDA GRAS:** Multiple notices for microbial 3'-SL received "no questions" letters for infant formula and conventional foods.
- **LiverTox & hepatotoxicity:** No LiverTox entry (food ingredient, not a drug). No hepatotoxicity or DILI signals in toxicology reviews or human trials up to 20 g/d (4 wk) or 600 mg/d (12 wk; 12 mild AEs across 60 subjects, 7 in placebo).
- **Drug interactions:** No formal human DDI studies; no known CYP450 modulation. Account for minor residual lactose and sodium content at high gram doses.

## Research Priorities

Independent, preregistered, adequately powered **double-blind** placebo-controlled RCTs using ANCOVA between-group testing are required before considering Tier 2.

```json
{
  "id": "3_sialyllactose_3_sl",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "3'-Sialyllactose (3'-SL)",
  "name_en": "3'-Sialyllactose (3'-SL)",
  "subtitle_fr": "Oligosaccharide acide du lait humain (HMO) autorisé en UE mais sans preuve clinique adulte supérieure au placebo",
  "subtitle_en": "Acidic human milk oligosaccharide (HMO) with solid EU safety but no adult RCT efficacy superior to placebo",
  "verdict_fr": "Niveau 3 (émergent / non démontré chez l'adulte). Le 3'-SL bénéficie d'un excellent profil de sécurité réglementaire (EFSA jusqu'à 1,0 g/j) et de pistes mécanistiques prébiotiques et anti-inflammatoires prometteuses. Cependant, aucun essai randomisé en double aveugle ne démontre de bénéfice clinique lié au vieillissement chez l'adulte : le seul essai pilote sur l'arthrose du genou (n=60, simple aveugle) n'a pas battu le placebo entre groupes, et l'essai H. pylori (10-20 g/j) est négatif. Intérêt OTC actuellement prématuré hors recherche.",
  "verdict_en": "Tier 3 (preliminary / unproven in adults). 3'-SL has a strong regulatory safety profile (EFSA safe up to 1.0 g/day) and plausible prebiotic and anti-inflammatory mechanisms. However, no double-blind human RCT demonstrates clinically meaningful aging or joint outcomes superior to placebo: the sole knee osteoarthritis pilot trial (n=60, single-blind) failed between-group significance versus placebo, and the H. pylori trial (10-20 g/day) was null. Current OTC anti-aging claims remain ahead of human evidence.",
  "profile_fr": "Trisaccharide acide naturellement présent dans le lait humain (acide N-acétylneuraminique lié en α-2,3 au lactose), généralement commercialisé sous forme de sel de sodium produit par fermentation microbienne (souches E. coli modifiées). Mécanismes étudiés : modulation du microbiote colique (production d'acétate), fonction de récepteur-leurre muqueux et atténuation de voies pro-inflammatoires (NF-κB, cytokines, axe intestin-immunité). Pertinent biologiquement pour l'inflammation de bas grade, mais les effets chez l'adulte vieillissant restent surtout précliniques (souris LDLR-/-, modèles d'arthrose).",
  "profile_en": "Acidic trisaccharide naturally occurring in human milk (N-acetylneuraminic acid α-2,3-linked to lactose), commercially produced as a sodium salt via precision fermentation (engineered E. coli strains). Proposed mechanisms include selective colonic fermentation (acetate/SCFA production), mucosal decoy-receptor binding, and attenuation of pro-inflammatory signaling (NF-κB, cytokines, gut-immune axis). Biologically relevant to inflammaging, yet evidence for systemic adult outcomes remains largely preclinical (LDLR-/- mice and osteoarthritis models).",
  "dose_form_fr": "Forme commerciale standard : sel de sodium de 3'-SL (pureté élevée, résidus mineurs de lactose et d'acide sialique libre). En Europe, le niveau maximal autorisé comme Novel Food dans les compléments alimentaires (≥ 3 ans) est de 1,0 g/jour (avis EFSA 2023 confirmé en 2026 ; 0,5 g/j en 2020), à ne pas cumuler le même jour avec d'autres aliments enrichis en 3'-SL. Les doses étudiées chez l'adulte varient de 200-600 mg/j (pilote arthrose) à 0,3-0,5 g/j (fermentation ex vivo SIFR) et 10-20 g/j (essai tolérance H. pylori). Aucune posologie anti-âge validée.",
  "dose_form_en": "Standard commercial form: 3'-SL sodium salt (high purity, with trace residual lactose and free sialic acid). Under EU Novel Food evaluations, the maximum authorized level in food supplements (ages >=3 y) is 1.0 g/day (EFSA 2023, reaffirmed 2026; up from 0.5 g/d in 2020), not to be combined on the same day with other 3'-SL-fortified foods. Studied adult doses span 200-600 mg/d (knee OA pilot), 0.3-0.5 g/d (ex vivo SIFR fermentation), and 10-20 g/d (H. pylori safety). No clinically validated anti-aging dose exists.",
  "safety_fr": "Profil globalement très rassurant : pas d'UL ni de DJA formels établis par l'EFSA ou le NIH ODS, mais l'EFSA juge 1,0 g/j sûr (inférieur aux apports du nourrisson allaité ramenés au poids corporel). Aucun événement indésirable grave dans les essais humains à 200-600 mg/j (12 semaines ; 12 effets bénins sur 60 sujets, dont 7 sous placebo) ni à 10-20 g/j (4 semaines). Absent de la base LiverTox (aucun signal d'hépatotoxicité ni de DILI). Aucune étude formelle d'interactions médicamenteuses ; pas d'inhibition/induction CYP450 connue. Surveiller les traces de lactose et le sodium à fortes doses.",
  "safety_en": "Favorable safety profile: no formal UL or ADI is set by EFSA or NIH ODS, though EFSA deems 1.0 g/day safe (below breastfed-infant intakes per kg body weight). Zero serious adverse events occurred in adult trials at 200-600 mg/d (12 weeks; 12 mild AEs across 60 subjects, 7 in placebo) or 10-20 g/d (4 weeks). Not listed in LiverTox (food ingredient; no hepatotoxicity or DILI signals). No formal human drug-interaction trials exist and no CYP450 modulation is reported. Account for trace residual lactose and sodium content at high gram doses.",
  "human_evidence_fr": "Preuves adultes très limitées. Essai pilote arthrose du genou (PMID 39408376, Nutrients 2024 ; n=60 randomisés, 56 analysés, simple aveugle, 12 sem., 200 ou 600 mg/j) : baisse VAS (36,0→18,0 et 40,5→22,8) et KWOMAC uniquement par rapport à la base ; AUCUNE différence significative vs placebo entre groupes (médianes VAS finales identiques à 20,0). Biais majeurs : absence de double aveugle, 3/4 auteurs affiliés à GeneChem Inc., grades KL 3-4 uniquement dans le bras 600 mg, pas de calcul de puissance ni d'ID de registre public. Essai double aveugle H. pylori (PMID 12950597 ; n=65, 10-20 g/j, 4 sem.) : nul vs placebo. Aucune étude RCT sur longévité, cognition, sarcopénie ou risque cardiovasculaire.",
  "human_evidence_en": "Very limited adult efficacy data. Knee OA pilot (PMID 39408376, Nutrients 2024; n=60 randomized, 56 completed, single-blind, 12 wk, 200 or 600 mg/d): VAS (36.0->18.0 and 40.5->22.8) and KWOMAC declined vs baseline only; NO statistically significant difference versus placebo between groups (final VAS medians all 20.0). Key flaws: single-blind design, 3/4 authors employed by GeneChem Inc. (stockholder included), KL grades 3-4 solely in 600 mg arm, no power calculation or registry ID. Double-blind H. pylori RCT (PMID 12950597; n=65, 10-20 g/d, 4 wk): null vs placebo. Zero RCTs on longevity, cognition, sarcopenia, or CVD events.",
  "pk_liver_fr": "La revue de 15 études humaines (PMID 40780447, Adv Nutr 2025) montre que les HMO oraux sont détectables dans le sang et l'urine chez le nourrisson et l'adulte (corrélation dose-dépendante), prouvant une disponibilité systémique partielle. Toutefois, la biodisponibilité orale exacte (%), la cinétique d'absorption et le devenir métabolique chez l'humain restent non quantifiés. En préclinique (PMID 42046429, 2026), le 3'-SL est absorbé activement (Caco-2), hydrolysé rapidement par le microbiote colique en acide sialique libre, avec élimination urinaire élevée et passage cérébral moindre que le 6'-SL. Aucun métabolisme hépatique CYP450 majeur ni effet de premier passage toxique identifié.",
  "pk_liver_en": "A review of 15 human studies (PMID 40780447, Adv Nutr 2025) confirms orally ingested HMOs appear in human blood and urine in both infants and adults (dose-dependent), supporting partial systemic availability alongside local gut effects. However, exact human oral bioavailability (%), absorption kinetics, and metabolic fate remain unquantified. In preclinical/Caco-2 work (PMID 42046429, 2026), 3'-SL shows energy-dependent intestinal absorption, faster microbial hydrolysis to free sialic acid, higher serum/urinary conjugated sialic acid, and lower brain delivery than 6'-SL. No major CYP450 hepatic first-pass clearance is known.",
  "pmids": [
    "39408376",
    "12950597",
    "40780447",
    "42046429",
    "38668367",
    "37746669",
    "42016295",
    "42388654"
  ],
  "refs": [
    {
      "label": "PubMed — Knee OA Pilot RCT (PMID 39408376)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39408376/"
    },
    {
      "label": "PMC Full Text — Knee OA Pilot (PMC11478649)",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11478649/"
    },
    {
      "label": "PubMed — H. pylori DB-RCT (PMID 12950597)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12950597/"
    },
    {
      "label": "PubMed — HMO Systemic Availability (PMID 40780447)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40780447/"
    },
    {
      "label": "PubMed — EFSA 2023 Safety 1.0 g/d (PMID 37746669)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37746669/"
    },
    {
      "label": "PubMed — EFSA 2026 Safety Update (PMID 42016295)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42016295/"
    }
  ]
}
```