<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_topiramate_essential_tremor | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Verdict: CAUTION (Severity 2 / 4)

No formal contraindication or major direct pharmacokinetic block is established between **vitamin D3 (cholecalciferol)** and **topiramate** in humans. Conversely, **no human randomized trial has tested vitamin D3 added to topiramate for essential tremor (ET)**, so synergy cannot be claimed for tremor control. Moderate clinical caution applies because of overlapping **renal stone (nephrolithiasis)** and **bone/mineral metabolism** pathways at typical adult ET doses.

### Pharmacokinetic & Pharmacodynamic Mechanisms

- **CYP3A4 / Vitamin D metabolism:** Official prescribing information (FDA DailyMed label for Topamax) classifies topiramate as a **weak inducer of CYP3A4**. Unlike potent enzyme-inducing antiseizure drugs (e.g., carbamazepine, phenytoin), a monotherapy study in 36 premenopausal women taking topiramate for at least 1 year found **no significant difference in serum 25(OH)D or 1,25(OH)2D3** compared with controls (Heo et al., PMID 21692779). However, that cohort did show lower serum bicarbonate, mild hypocalcemia, lower PTH, and elevated bone turnover markers (bone-specific alkaline phosphatase, osteocalcin, CTX).
- **Carbonic anhydrase inhibition & lithogenicity:** Topiramate inhibits renal carbonic anhydrase, inducing hyperchloremic non-anion-gap metabolic acidosis, elevated urinary pH, and **marked hypocitraturia**. In Welch et al. (n=32 topiramate users vs 50 controls, PMID 16997051), 24-hour urinary citrate fell to 278 ± 226 vs 737 ± 329 mg/day (P < 0.001) and the **brushite (calcium phosphate) relative saturation ratio rose to 3.14 ± 1.69 vs 1.27 ± 1.26 (P < 0.001)**.
- **Interaction with vitamin D3:** Vitamin D3 increases intestinal calcium absorption. Although physiologic correction of deficiency supports bone health, **excessive OTC vitamin D3 intake** (or unmonitored calcium co-supplementation) can promote hypercalciuria and potentially amplify calcium-phosphate stone formation in topiramate-treated patients.

### Human Clinical Evidence Synthesis

- **Essential tremor context:** In a 24-week double-blind RCT (n=208, target 400 mg/day, mean final dose 292 mg/day; Ondo et al., PMID 16436648), topiramate improved overall Fahn-Tolosa-Marin Tremor Rating Scale scores by 29% vs 16% on placebo (P < 0.001), with treatment-limiting adverse events in 31.9% vs 9.5%. A Cochrane systematic review (3 RCTs, n=309; Bruno et al., PMID 28409827) rated evidence certainty as very low to low, noting improved disability alongside higher withdrawal risk (RR 1.78, 95% CI 1.23–2.60).
- **Nephrolithiasis risk at comparable adult doses:** Among 75 adults on long-term topiramate (median 300 mg/day, 48 months; Maalouf et al., PMID 21165738), **10.7%** had symptomatic kidney stones and **20%** of an asymptomatic subset had CT-detected stones.
- **Bone health & vitamin D status:** A 2025 antiseizure-medication review (Gaete et al., PMID 40889081) links topiramate to reduced BMD and elevated PTH via incompletely understood mechanisms and advises fracture-risk assessment (note the divergent PTH direction vs Heo et al. 2011). A 2020 systematic review of hyperkinetic movement disorders (40 studies; Homann et al., PMID 32908795) found vitamin D deficiency in up to 83%–89% of patients across several disorders including tremor, supporting targeted screening.
- **Direct pair trials (non-ET):** The available double-blind RCT combining topiramate + vitamin D3 examined **pediatric migraine prophylaxis** (n=56, 5,000 IU/day for 4 months; Kotb Elmala et al., PMID 35733373), which cannot be extrapolated to adult ET and exceeds standard upper intake levels.

### Physician / Pharmacist Discussion Points

*For discussion with the prescribing clinician or pharmacist only — never personal dosing advice:*
- Screen serum **25(OH)D**, **bicarbonate**, **calcium**, and **renal function** before and during chronic topiramate + vitamin D3 use; consider bone-density/fracture-risk evaluation in older adults with ET.
- Avoid empirical high-dose OTC vitamin D3; note the **adult tolerable upper intake level (NIH ODS / EFSA) of 100 µg (4,000 IU)/day** from all sources.
- Review **personal or family nephrolithiasis history**, **hydration strategy**, and avoid combining unnecessary high-dose calcium supplements unless clinically directed.
- Report acute flank pain, hematuria, or signs of excess vitamin D (nausea, excessive thirst, weakness) promptly.

```json
{
  "id": "vitamin_d3_plus_topiramate_essential_tremor",
  "pair_a": "Vitamin D3",
  "pair_b": "Topiramate (essential tremor)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Topiramate (tremblement essentiel)",
  "name_en": "Vitamin D3 + Topiramate (essential tremor)",
  "subtitle_fr": "Pas de contre-indication directe ni de preuve dans le tremblement essentiel, mais risque lithiasique et bilan osseux à surveiller sous topiramate.",
  "subtitle_en": "No direct contraindication or essential-tremor synergy proven, but kidney-stone risk and bone health warrant monitoring with topiramate.",
  "verdict_fr": "Prudence modérée (sévérité 2/4) : aucune contre-indication formelle ni interaction pharmacocinétique majeure documentée chez l'humain entre la vitamine D3 et le topiramate. Toutefois, aucune étude clinique ne montre que la vitamine D3 améliore le contrôle du tremblement essentiel sous topiramate. La prudence repose sur un chevauchement rénal et phosphocalcique : le topiramate inhibe l'anhydrase carbonique et favorise fortement les calculs rénaux de phosphate de calcium, un risque que des apports excessifs en vitamine D3 (via l'hypercalciurie) peuvent aggraver. La supplémentation doit viser uniquement à corriger une carence confirmée, sous suivi médical.",
  "verdict_en": "Moderate caution (severity 2/4): there is no formal contraindication or major documented human pharmacokinetic clash between vitamin D3 and topiramate. However, no clinical trial shows that vitamin D3 enhances essential-tremor control with topiramate. Caution stems from overlapping renal and calcium-phosphate effects: topiramate inhibits carbonic anhydrase and markedly raises calcium-phosphate kidney stone risk, which excessive vitamin D3 (via hypercalciuria) can compound. Supplementation should target documented deficiency only, with physician oversight.",
  "mechanism_fr": "Pharmacocinétique : le topiramate est un inducteur faible du CYP3A4 (étiquetage FDA DailyMed) et n'a pas abaissé significativement la 25(OH)D ni la 1,25(OH)2D dans une cohorte de monothérapie (Heo et al., 2011), contrairement aux antiépileptiques inducteurs puissants. Pharmacodynamique et métabolisme minéral : par inhibition de l'anhydrase carbonique rénale, le topiramate induit une acidose métabolique hyperchlorémique, une hypocitraturie marquée et une hausse du pH urinaire, augmentant la sursaturation en brushite (phosphate de calcium). Parallèlement, la vitamine D3 accroît l'absorption intestinale du calcium ; à doses élevées, elle peut majorer la calciurie et le risque de lithiase calcique. Sur l'os, l'acidose chronique et l'augmentation du remodelage osseux sous topiramate justifient un suivi minéral adapté.",
  "mechanism_en": "Pharmacokinetics: topiramate is a weak CYP3A4 inducer (FDA DailyMed label) and did not significantly lower 25(OH)D or 1,25(OH)2D in a monotherapy cohort (Heo et al., 2011), unlike potent enzyme-inducing antiseizure drugs. Pharmacodynamics and mineral handling: via renal carbonic anhydrase inhibition, topiramate causes hyperchloremic metabolic acidosis, marked hypocitraturia, and higher urine pH, raising brushite (calcium-phosphate) supersaturation. Meanwhile, vitamin D3 increases intestinal calcium absorption; at high doses, it can drive hypercalciuria and aggravate calcium stone formation. For bone, chronic acidosis and elevated bone turnover under topiramate justify targeted mineral monitoring.",
  "clinical_evidence_fr": "Aucun essai randomisé humain n'a testé vitamine D3 + topiramate dans le tremblement essentiel (TE). Le seul essai direct en double aveugle concerne la migraine pédiatrique (56 enfants, PMID 35733373), non transposable au TE adulte. Dans le TE, le topiramate améliore le score TRS (29 % vs 16 % à 292 mg/j moyens, PMID 16436648), mais une revue Cochrane (n=309, PMID 28409827) juge la certitude faible à très faible avec plus d'arrêts (RR 1,78). Chez l'adulte (médiane 300 mg/j), la lithiase rénale atteint 10,7 % symptomatique et 20 % asymptomatique au scanner (PMID 21165738), avec sursaturation en brushite accrue (3,14 vs 1,27, PMID 16997051). La carence en vitamine D est fréquente dans les troubles hyperkinétiques dont le TE (PMID 32908795), et les revues sur les antiépileptiques signalent un risque de baisse de DMO sous topiramate (PMID 40889081).",
  "clinical_evidence_en": "No human randomized trial has tested vitamin D3 plus topiramate in essential tremor (ET). The available double-blind direct trial studied pediatric migraine prophylaxis (56 children, PMID 35733373), which does not generalize to adult ET. In ET, topiramate improves tremor scores (29% vs 16% on TRS at a mean 292 mg/day, PMID 16436648), yet a Cochrane review (3 RCTs, n=309, PMID 28409827) rates certainty as very low to low with increased discontinuations (RR 1.78). In adult topiramate users (median 300 mg/day), nephrolithiasis occurs in 10.7% symptomatically and 20% asymptomatically on CT (PMID 21165738), with brushite supersaturation elevated (3.14 vs 1.27, PMID 16997051) and hypocitraturia (278 vs 737 mg/day). Observational data show high vitamin D deficiency rates in hyperkinetic disorders including ET (PMID 32908795), while antiseizure-drug bone reviews flag BMD loss risk (PMID 40889081).",
  "guidance_fr": "À discuter exclusivement avec le médecin prescripteur ou le pharmacien (aucune posologie personnelle). Avant toute supplémentation OTC en vitamine D3 sous topiramate, faire doser la 25(OH)D sérique et réévaluer les bicarbonates, la calcémie et la fonction rénale, ainsi que le risque fracturaire en cas de traitement prolongé (surtout chez l'adulte âgé ou avec antécédent de chute). Éviter l'automédication à fortes doses : la limite supérieure tolérable (EFSA/NIH ODS) chez l'adulte est de 100 µg (4 000 UI)/j toutes sources confondues. Signaler tout antécédent de calculs rénaux, privilégier une hydratation adaptée validée par le médecin, et consulter rapidement en cas de douleur lombaire aiguë, sang dans les urines ou symptômes de surdosage en vitamine D (nausées, soif excessive, faiblesse).",
  "guidance_en": "Discuss exclusively with the prescribing physician or pharmacist (not personal dosing advice). Before starting OTC vitamin D3 alongside topiramate, ask about baseline 25(OH)D testing alongside serum bicarbonate, calcium, renal function, and bone/fracture-risk assessment during long-term therapy (especially in older adults or those with fall history). Avoid empirical high-dose stacking: the adult tolerable upper intake level (NIH ODS/EFSA) from all sources is 100 mcg (4,000 IU)/day. Disclose any history of kidney stones, review appropriate daily hydration with a clinician, and seek prompt medical care for flank pain, hematuria, or signs of excess vitamin D/hypercalcemia (nausea, excessive thirst, muscle weakness).",
  "pmids": [
    "21165738",
    "16997051",
    "21692779",
    "40889081",
    "32908795",
    "28409827",
    "16436648",
    "35733373"
  ],
  "refs": [
    {
      "label": "Maalouf NM et al. (2011) Urol Res — Nephrolithiasis in topiramate users",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21165738/"
    },
    {
      "label": "Welch BJ et al. (2006) Am J Kidney Dis — Topiramate stone-risk profile",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16997051/"
    },
    {
      "label": "Heo K et al. (2011) Epilepsia — Topiramate monotherapy, BMD and vitamin D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21692779/"
    },
    {
      "label": "Gaete PV et al. (2025) Neurol Ther — Antiseizure Medications and Bone Health",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40889081/"
    },
    {
      "label": "Bruno E et al. (2017) Cochrane — Topiramate for essential tremor",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28409827/"
    },
    {
      "label": "NIH ODS — Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```