<!-- task_key=supplement_evidence_audit:vitamin_b6_pyridoxine_p5p | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin B6 (Pyridoxine / P5P)

### Verdict: TIER_2 (Moderate / Subgroup-Specific Human Evidence)

Vitamin B6 is an essential water-soluble coenzyme for amino acid metabolism, heme synthesis, and neurotransmitter biosynthesis (GABA, serotonin, dopamine). While indispensable for deficiency correction and supported by clinical evidence in select targeted settings, **routine high-dose OTC supplementation for healthy aging lacks replicated mortality, myocardial infarction, or cognitive-preservation benefit**—and carries a sharply narrowed EU safety margin for sensory peripheral neuropathy.

### 1. Human Clinical Evidence vs. Preclinical Hype

* **Cardiovascular & Mortality (Cochrane 2017, PMID 28816346):** Across 15 RCTs (N = 71,422) of homocysteine-lowering B vitamins (B6, B9, and/or B12), high-certainty evidence showed **no reduction in MI (RR 1.02, 95% CI 0.95–1.10)** or **all-cause mortality (RR 1.01, 95% CI 0.96–1.06)**; serious adverse events were RR 1.07 (95% CI 1.00–1.14; N = 35,788). Stroke risk fell modestly (**RR 0.90, 95% CI 0.82–0.99**; 10 RCTs, N = 44,224). A 2021 meta-analysis in stroke patients (8 RCTs, N = 8,513, PMID 34123655) reported homocysteine reduction (−3.84 µmol/L, p < 0.00001) and lower composite vascular events (−11%), stroke (−13%), and vascular death (−17%). Notably, folic acid drives most homocysteine lowering; B6's standalone contribution remains unproven.
* **Cognition & Dementia (Cochrane 2018, PMIDs 30556597 & 30383288):** In cognitively healthy older adults (14 RCTs, N = 27,882), B vitamins had little to no effect on global cognition or decline. In MCI (5 RCTs, N = 879; 4 testing B6/B12/B9), no overall cognitive benefit appeared over 6–24 months and dementia incidence was unreported; single-study signals (slower brain atrophy; episodic memory when baseline homocysteine was high) await replication.
* **Nausea & Vomiting of Pregnancy (2023, PMID 36719452):** Across 18 studies, pyridoxine alone or combined significantly improved Rhode's (0.78, 95% CI 0.26–1.31, p = 0.003; I² = 57%) and PUQE (0.75, 95% CI 0.28–1.22, p = 0.002; I² = 0%) scores.
* **Anxiety (Field et al. 2022, PMID 35851507):** A 1-month double-blind RCT (N = 478 recruited; anxiety N = 265, depression N = 146) showed **100 mg/day pyridoxine** reduced self-reported anxiety (trend for depression) and enhanced visual surround suppression (GABAergic proxy). The short duration and dose (>8× EFSA's 2023 UL) preclude routine long-term recommendation.
* **Preclinical Distinction (*In Vitro*):** Claims that P5P avoids neuropathy rely primarily on *in vitro* cell data (SH-SY5Y, PMID 28716455), not head-to-head human RCTs comparing long-term neuropathy rates.

### 2. Oral Bioavailability, Forms & First-Pass Metabolism

Oral **P5P (PLP)** is **not absorbed intact**; intestinal brush-border alkaline phosphatases hydrolyze it to pyridoxal (PL) prior to uptake. After portal transport, hepatic first-pass metabolism relies on **pyridoxal kinase (PDXK)** for re-phosphorylation and **PNPO** to convert PNP/PMP into active PLP. Excess B6 is irreversibly oxidized (aldehyde oxidase) to **4-pyridoxic acid (4-PA)** and excreted in urine. In a 7-day human PK trial of 50 mg/day PN vs. PLP (N = 12, Vrolijk et al. 2020, doi:10.1016/j.phanu.2020.100188), large inter-individual plasma variability and distinct accumulation patterns helped explain uneven neuropathy sensitivity. In vitro (PMID 28716455), only inactive PN caused Bax/caspase-8 cytotoxicity and competitively inhibited PLP-dependent enzymes ("vitamin B6 paradox").

### 3. Safety, Upper Limits, LiverTox & Drug Interactions

* **UL Divergence:** In 2023, **EFSA (PMID 37207271)** halved the adult UL from 25 to **12 mg/day** (human RP 50 mg/day ÷ UF 4 = 12.5; Beagle dog LOAEL 50 mg/kg/day ÷ UF 300 = 11.7) over sensory peripheral neuropathy. **NIH ODS / FNB** retains a legacy **100 mg/day** UL (RDA: 1.3 mg/day adults 19–50 y; 1.7 mg/day men ≥ 51 y).
* **LiverTox & Stacking:** Per **LiverTox (NBK548710)**, B6 causes no liver injury or enzyme elevation at physiologic or OTC doses (<100 mg/day); rare hepatic stress occurs only with pharmacological PLP in *PNPO* deficiency. Real-world OTC risk is driven by **dose stacking** (multivitamins, B-complex, magnesium-B6, energy drinks) exceeding EFSA's UL.
* **Drug Interactions:** **Levodopa monotherapy** (accelerates peripheral decarboxylation, reducing CNS efficacy; buffered by carbidopa/benserazide). **Isoniazid (INH)** (triggers B6-depletion neuropathy; prophylactic 10–25 mg/day prevents neuropathy, **not** INH hepatotoxicity).

```json
{
  "id": "vitamin_b6_pyridoxine_p5p",
  "tier": 2,
  "category": "brain",
  "name_fr": "Vitamine B6 (Pyridoxine / P5P)",
  "name_en": "Vitamin B6 (Pyridoxine / P5P)",
  "subtitle_fr": "Coenzyme clé des neurotransmetteurs : utile sur indications ciblées, mais marge de sécurité européenne étroite (UL 12 mg/j).",
  "subtitle_en": "Key neurotransmitter coenzyme: targeted clinical benefits, yet narrow EU safety margin for neuropathy (UL 12 mg/day).",
  "verdict_fr": "Niveau 2 (preuves modérées et ciblées). La vitamine B6 est indispensable pour corriger une carence (y compris induite par l'isoniazide) et efficace contre les nausées de grossesse (méta-analyse de 18 études). En revanche, chez l'adulte bien nourri, les revues Cochrane ne montrent aucun gain sur l'infarctus, la mortalité toutes causes ou le déclin cognitif. Un essai sur l'anxiété à 100 mg/j est prometteur mais dépasse largement la limite européenne de sécurité (12 mg/j, EFSA 2023). Pour le vieillissement en bonne santé, elle ne justifie pas une supplémentation à forte dose sans carence documentée.",
  "verdict_en": "Tier 2 (moderate, subgroup-specific evidence). Vitamin B6 is essential for deficiency correction (including isoniazid-induced depletion) and effective for pregnancy nausea (18-study meta-analysis). However, in replete adults, Cochrane reviews find no benefit for myocardial infarction, all-cause mortality, or cognitive decline. One anxiety trial using 100 mg/day is notable yet exceeds the EU safety limit by over eightfold (12 mg/day, EFSA 2023). For healthy aging, high-dose routine supplementation is not supported without documented deficiency or a specific clinical indication.",
  "profile_fr": "La vitamine B6 regroupe six vitamères hydrosolubles, dont la pyridoxine (PN, fréquente en OTC) et le pyridoxal-5'-phosphate (P5P ou PLP, forme coenzymatique active). Cofacteur du métabolisme des acides aminés, de l'hémoglobine et de la synthèse de neurotransmetteurs (GABA, sérotonine, dopamine), elle intervient aussi avec les vitamines B9 et B12 dans la dégradation de l'homocystéine. Son statut clinique repose sur le besoin physiologique et non sur un effet anti-âge pharmacologique démontré. Dans les études cardiovasculaires et cognitives combinées, l'effet propre de la B6 reste difficile à isoler de l'acide folique et de la B12.",
  "profile_en": "Vitamin B6 comprises six water-soluble vitamers, chiefly pyridoxine (PN, common in OTC pills) and pyridoxal-5'-phosphate (P5P or PLP, the active coenzyme). As a cofactor for amino acid metabolism, hemoglobin synthesis, and neurotransmitter production (GABA, serotonin, dopamine), it also partners with folate (B9) and B12 in homocysteine catabolism. Its clinical value reflects physiological need rather than proven anti-aging pharmacology. In combined cardiovascular and cognitive trials, B6's independent contribution is difficult to isolate from folic acid and vitamin B12.",
  "dose_form_fr": "Les apports nutritionnels recommandés (NIH ODS) sont de 1,3 mg/j (adultes 19–50 ans) et 1,7 mg/j (hommes ≥ 51 ans), aisément couverts par l'alimentation. En cas de supplémentation ciblée, rester idéalement sous le seuil EFSA de 12 mg/j au long cours (ex. 1,4 à 10 mg/j), hors prescription médicale. La forme P5P (PLP) évite l'accumulation de pyridoxine inactive suspectée d'inhiber les enzymes PLP-dépendantes in vitro (paradoxe B6), mais aucun essai clinique long terme ne prouve encore sa supériorité sur le risque de neuropathie humaine. Éviter les cumuls involontaires (multivitamines, complexes B, magnésium-B6, boissons énergisantes).",
  "dose_form_en": "Recommended Dietary Allowances (NIH ODS) are 1.3 mg/day (adults 19–50 y) and 1.7 mg/day (men ≥ 51 y), typically met through diet. For targeted long-term OTC use, staying below the 2023 EFSA UL of 12 mg/day (e.g., 1.4–10 mg/day) is prudent unless medically supervised. P5P (PLP) avoids accumulating inactive pyridoxine, which competitively inhibits PLP-dependent enzymes in vitro (the B6 paradox), though long-term human RCTs have not yet proven lower neuropathy rates versus low-dose PN. Check cumulative stacking across multivitamins, B-complexes, magnesium-B6, and energy drinks.",
  "safety_fr": "Risque critique : la neuropathie périphérique sensitive dose-dépendante. En 2023, l'EFSA a abaissé la limite supérieure (UL) adulte de 25 à 12 mg/j (point de référence 50 mg/j, facteur d'incertitude 4 ; confirmé chez le chien Beagle). Le NIH/FNB conserve une UL héritée de 100 mg/j, créant un écart réglementaire de facteur 8. Aucune hépatotoxicité OTC selon LiverTox (NBK548710, doses < 100 mg/j sans toxicité hépatique ; hors PLP pharmacologique rare dans les déficits PNPO). Interactions majeures : antagonise la lévodopa en monothérapie (atténué par carbidopa/bensérazide) ; avec l'isoniazide, la B6 (10–25 mg/j) prévient la neuropathie mais pas l'hépatotoxicité. Risque de surdosage par cumul OTC.",
  "safety_en": "Critical hazard: dose-dependent sensory peripheral neuropathy. In 2023, EFSA cut the adult UL from 25 to 12 mg/day (50 mg/day reference point, UF 4; corroborated by Beagle dog data). NIH/FNB retains a legacy 100 mg/day UL, an eightfold regulatory gap. Per LiverTox (NBK548710), B6 shows no hepatotoxicity at physiologic or OTC doses (<100 mg/day), unlike rare high-dose pharmacological PLP in PNPO deficiency. Key interactions: accelerates peripheral decarboxylation of levodopa monotherapy (largely buffered by carbidopa/benserazide); with isoniazid, B6 (10–25 mg/day) prevents neuropathy but not liver injury. Watch for OTC dose stacking.",
  "human_evidence_fr": "Cardiovasculaire (Cochrane 2017, 15 ECR, N = 71 422, B6/B9/B12) : aucun effet sur l'infarctus (RR 1,02 ; IC95 % 0,95–1,10) ni la mortalité (RR 1,01 ; 0,96–1,06), mais baisse modeste des AVC (RR 0,90 ; 0,82–0,99). En prévention secondaire post-AVC (8 ECR, N = 8 513), baisse de l'homocystéine (-3,84 µmol/L) et du risque combiné AVC/IDM/décès vasculaire (-11 %). Cognition (Cochrane 2018) : aucun effet clair chez l'adulte sain (14 ECR, N = 27 882) ni dans le MCI (5 ECR, N = 879 ; seul signal : mémoire épisodique si homocystéine élevée). Nausées de grossesse (18 études, 2023) : amélioration significative des scores Rhode et PUQE. Anxiété (ECR 2022, N = 478 recrutés, 100 mg/j) : baisse de l'anxiété auto-rapportée à 1 mois, mais dose toxique potentielle à long terme.",
  "human_evidence_en": "Cardiovascular (Cochrane 2017, 15 RCTs, N=71,422, B6/B9/B12): no reduction in MI (RR 1.02; 95% CI 0.95–1.10) or all-cause mortality (RR 1.01; 0.96–1.06), but modest stroke reduction (RR 0.90; 0.82–0.99). Post-stroke secondary prevention (8 RCTs, N=8,513): lower homocysteine (-3.84 µmol/L) and composite vascular events (-11%). Cognition (Cochrane 2018): little to no effect in healthy adults (14 RCTs, N=27,882) or MCI (5 RCTs, N=879; single-study signal in high-tHcy episodic memory). Pregnancy nausea (2023, 18 studies): significant Rhode and PUQE improvements. Anxiety (2022 RCT, N=478 recruited, 100 mg/day): reduced self-reported anxiety at 1 month, though at a dose exceeding EFSA's UL.",
  "pk_liver_fr": "Absorption intestinale : la forme phosphorylée P5P (PLP) n'est pas absorbée intacte ; les phosphatases alcalines de la bordure en brosse l'hydrolysent en pyridoxal (PL) avant absorption muqueuse. Premier passage hépatique : le foie capte les vitamères via la veine porte et les re-phosphoryle via la pyridoxal kinase (PDXK), tandis que la PNPO convertit PNP/PMP en PLP. L'excès est irréversiblement oxydé en acide 4-pyridoxique (4-PA), excrété dans les urines. Chez l'humain (Vrolijk 2020, 50 mg/j PN vs PLP, N = 12), la variabilité interindividuelle plasmatique est très marquée, expliquant une sensibilité inégale à la neuropathie. In vitro (SH-SY5Y, 2017), seule la PN induit une cytotoxicité (Bax, caspase-8) et bloque des enzymes PLP-dépendantes.",
  "pk_liver_en": "Intestinal absorption: phosphorylated P5P (PLP) is not absorbed intact; brush-border alkaline phosphatases hydrolyze it to pyridoxal (PL) prior to mucosal uptake. Hepatic first-pass: portal delivery directs vitamers to the liver, where pyridoxal kinase (PDXK) re-phosphorylates them while PNPO converts PNP/PMP into active PLP. Excess vitamers undergo irreversible oxidation (aldehyde oxidase) to 4-pyridoxic acid (4-PA), excreted renally. In humans (Vrolijk 2020, 50 mg/day PN vs PLP, N=12), wide inter-individual plasma variability and distinct accumulation patterns help explain differing neuropathy susceptibility. In vitro (SH-SY5Y, 2017), only PN triggered Bax/caspase-8 cytotoxicity and inhibited PLP-dependent enzymes.",
  "pmids": [
    "37207271",
    "28816346",
    "30556597",
    "30383288",
    "35851507",
    "36719452",
    "34123655",
    "28716455"
  ],
  "refs": [
    {
      "label": "EFSA NDA Panel (2023) — UL Vitamin B6 (12 mg/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37207271/"
    },
    {
      "label": "NIH ODS — Vitamin B6 Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminB6-HealthProfessional/"
    },
    {
      "label": "NCBI LiverTox — Vitamin B (NBK548710)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548710/"
    },
    {
      "label": "NCBI StatPearls — Vitamin B6 Toxicity (NBK554500)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK554500/"
    },
    {
      "label": "Cochrane (2017) — Homocysteine-lowering & CVD (CD006612)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28816346/"
    },
    {
      "label": "Vrolijk et al. (2020) — PN vs PLP human PK (PharmaNutrition)",
      "url": "https://doi.org/10.1016/j.phanu.2020.100188"
    }
  ]
}
```