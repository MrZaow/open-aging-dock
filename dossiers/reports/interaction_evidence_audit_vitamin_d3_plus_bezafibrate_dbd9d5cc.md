<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_bezafibrate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Bezafibrate

### Overall Classification: `NEUTRAL` (Severity 1/4)
No human clinical trial, dedicated pharmacokinetic drug-interaction study, or clinical case report demonstrates a clinically meaningful adverse or synergistic interaction between vitamin D3 (cholecalciferol) and bezafibrate. Standard interaction compendia and bezafibrate product information do not list vitamin D3 as an interacting or contraindicated agent.

### 1. Absorption & Distinction from Bile Acid Sequestrants
- Bezafibrate is a pan-PPAR agonist (fibrate), **not** a bile acid sequestrant. Resins such as cholestyramine or colestipol sequester both fat-soluble vitamins and bezafibrate in the gastrointestinal lumen and require dosing separation; bezafibrate does not exert this binding mechanism.
- Bezafibrate is rapidly absorbed orally and eliminated primarily via glucuronidation and renal excretion rather than cytochrome P450 oxidative clearance.

### 2. Pharmacokinetic & Nuclear Receptor Cross-Talk (Indirect / Preclinical)
- **Vitamin D3 pathway (PMID 24529992, PMID 16207822):** Cholecalciferol is converted to 25(OH)D primarily by hepatic CYP2R1 (minor contribution from CYP27A1), activated to 1,25(OH)2D by CYP27B1, and inactivated mainly by CYP24A1. Intestinal and hepatic CYP3A4 also catalyze 23- and 24-hydroxylation of 1,25(OH)2D3, explaining osteomalacia seen with potent PXR-inducing antiepileptics.
- **Bezafibrate PXR/PPAR activity (PMID 22911624):** In 19 patients with early-stage primary biliary cholangitis (PBC) receiving ursodeoxycholic acid (UDCA) plus bezafibrate 400 mg/day for 3 months, bezafibrate increased serum 4β-hydroxycholesterol (an in vivo CYP3A4/5 activity marker), and hepatoma cell assays demonstrated dual PPAR/PXR agonism—up-regulating CYP3A4, MDR1, MDR3, and MRP2 while down-regulating CYP27A1 and CYP7A1. Whether this modest CYP3A4 induction lowers 25(OH)D or 1,25(OH)2D clinically in humans has not been tested.
- **Reciprocal VDR/CYP3A4 and CYP24A1 findings (PMID 35184385, PMID 19667161):** In 2D/3D human hepatocytes, 1α,25(OH)2D3 induced hepatic CYP3A4 with minor changes in other xenobiotic genes, which is unlikely to alter bezafibrate clearance given its renal/conjugative elimination. In vitro in MeWo melanoma cells (preclinical only), bezafibrate reduced 1,25(OH)2D3-induced CYP24A1 expression up to 6-fold and partially antagonized its antiproliferative effect—a mechanistic cross-talk signal of unknown clinical relevance.

### 3. Human Observational & Class-Level Evidence (Mixed, Non-Causal)
- **ALIENOR cohort (PMID 26084364):** In a cross-sectional population study of 697 community-dwelling older adults in Bordeaux, France (27.3% deficient [<25 nmol/L], 55.9% insufficient [25–49 nmol/L]), multivariate analysis linked 25(OH)D deficiency with fibrate use (P < 0.0001). Because of its observational cross-sectional design, confounding by indication, dyslipidemia, or comorbidities cannot be excluded.
- **Fenofibrate comparator cohort (PMID 33098674):** In a non-randomized 6-month study of 61 women with atherogenic dyslipidemia given micronized fenofibrate 200 mg/day (a different fibrate, not bezafibrate), 25(OH)D rose and insulin sensitivity, hsCRP, and uric acid improved only in women who were vitamin D-sufficient or receiving vitamin D supplementation; HDL-C and triglyceride responses were weaker in unsupplemented vitamin D-insufficient women. These class-level data are exploratory and insufficient to classify bezafibrate + vitamin D3 as a proven `SYNERGY`.

### 4. Clinical Safety & Physician-Discussion Guidance
- In the 24-month phase 3 BEZURSO trial (n=100 PBC patients; PMID 29874528), bezafibrate 400 mg/day increased serum creatinine by 5% from baseline versus −3% with placebo (myalgia 20% vs 10%).
- **Physician/pharmacist discussion only:** Because bezafibrate is a prescription agent cleared renally and vitamin D toxicity can affect calcium homeostasis, patients should consult their physician or pharmacist before initiating or modifying vitamin D3 supplementation—without adjusting bezafibrate independently. Periodic monitoring of renal function (creatinine/eGFR), serum calcium, and 25(OH)D may be clinically appropriate in chronic kidney disease, cholestatic liver disease, or high-dose supplementation settings.

```json
{
  "id": "vitamin_d3_plus_bezafibrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Bezafibrate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Bézafibrate",
  "name_en": "Vitamin D3 + Bezafibrate",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; signaux indirects PXR/CYP3A4 et de classe fibrate à contextualiser avec un médecin",
  "subtitle_en": "No direct clinical interaction proven; indirect PXR/CYP3A4 and fibrate-class observational signals warrant context",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucun essai clinique humain, aucune étude pharmacocinétique ni aucun cas rapporté n'établit d'interaction cliniquement significative entre la vitamine D3 (cholécalciférol) et le bézafibrate. Contrairement aux résines chélatrices des acides biliaires (cholestyramine, colestipol), le bézafibrate n'entrave pas l'absorption intestinale des vitamines liposolubles. Des signaux mécanistiques indirects (activation PXR/CYP3A4) et des données observationnelles de classe restent exploratoires et justifient simplement un suivi médical habituel.",
  "verdict_en": "Classified NEUTRAL (severity 1/4): no human clinical trial, pharmacokinetic drug-interaction study, or case report establishes a clinically significant interaction between vitamin D3 (cholecalciferol) and bezafibrate. Unlike bile acid sequestrants (cholestyramine, colestipol), bezafibrate does not bind fat-soluble vitamins in the gut lumen or block vitamin D absorption. Indirect mechanistic pathways (PXR/CYP3A4 induction) and observational fibrate-class findings remain hypothesis-generating and warrant standard physician-supervised monitoring rather than avoidance.",
  "mechanism_fr": "La vitamine D3 est 25-hydroxylée principalement par CYP2R1 (avec contribution mineure de CYP27A1), activée par CYP27B1 puis catabolisée par CYP24A1 et CYP3A4 intestinal/hépatique (PMID 24529992, 16207822). Le bézafibrate n'est pas principalement éliminé par les CYP mais par conjugaison et excrétion rénale. Toutefois, chez l'humain, le bézafibrate agit comme agoniste dual PPAR/PXR, augmentant la 4β-hydroxycholestérolémie (marqueur CYP3A4/5), induisant CYP3A4 et réprimant CYP27A1 in vitro (PMID 22911624). Inversement, la 1,25(OH)2D3 induit CYP3A4 dans des hépatocytes humains (PMID 35184385), et le bézafibrate atténue in vitro l'induction de CYP24A1 par la 1,25(OH)2D3 dans des cellules de mélanome (PMID 19667161). La portée clinique humaine de ce dialogue PPAR/PXR/VDR reste non démontrée.",
  "mechanism_en": "Vitamin D3 undergoes 25-hydroxylation mainly via CYP2R1 (with a minor CYP27A1 pathway), activation via CYP27B1, and catabolism by CYP24A1 alongside intestinal and hepatic CYP3A4 (PMID 24529992, 16207822). Bezafibrate is cleared predominantly via glucuronidation and renal excretion rather than CYP metabolism, limiting direct CYP inhibition risk. However, bezafibrate acts as a dual PPAR/PXR agonist in humans, raising serum 4β-hydroxycholesterol (a CYP3A4/5 activity marker), up-regulating CYP3A4, and down-regulating CYP27A1 in hepatoma cells (PMID 22911624). Conversely, 1,25(OH)2D3 induces hepatic CYP3A4 in 2D/3D human hepatocytes (PMID 35184385), and bezafibrate reduced 1,25(OH)2D3-driven CYP24A1 expression in melanoma cells in vitro (PMID 19667161). Human clinical impact of this PPAR/PXR/VDR cross-talk remains unproven.",
  "clinical_evidence_fr": "Aucune étude clinique directe ne teste l'association cholécalciférol + bézafibrate. Chez 19 patients atteints de cholangite biliaire primitive (CBP) sous AUDC + bézafibrate 400 mg/j pendant 3 mois, une activation CYP3A4/5 a été documentée sans mesure du statut vitaminique D (PMID 22911624). À l'échelle de la classe, l'étude transversale ALIENOR (n=697 seniors) associe la carence en 25(OH)D (<25 nmol/L) à la prise de fibrates en analyse multivariée (P<0,0001), sans lien causal démontré (PMID 26084364). À l'inverse, chez 61 femmes sous fénofibrate 200 mg/j (comparateur de classe, non bézafibrate), la hausse de 25(OH)D et l'amélioration de la sensibilité à l'insuline n'ont été observées qu'avec un statut vitaminique D suffisant ou supplémenté (PMID 33098674). Dans l'essai BEZURSO (n=100 CBP, 24 mois), le bézafibrate a élevé la créatinine de 5 % versus -3 % sous placebo (myalgies 20 % vs 10 %) (PMID 29874528).",
  "clinical_evidence_en": "No direct clinical study evaluates cholecalciferol coadministered with bezafibrate. In 19 primary biliary cholangitis (PBC) patients receiving UDCA plus bezafibrate 400 mg/day for 3 months, CYP3A4/5 activation was documented, though vitamin D status was not measured (PMID 22911624). At the class level, the cross-sectional ALIENOR cohort (n=697 older adults) linked 25(OH)D deficiency (<25 nmol/L) to fibrate use in multivariate analysis (P<0.0001), without establishing causality (PMID 26084364). Conversely, in 61 women taking fenofibrate 200 mg/day (a class comparator, not bezafibrate), 25(OH)D increased and cardiometabolic markers improved only in vitamin D-sufficient or supplemented groups (PMID 33098674). In the 24-month BEZURSO phase 3 RCT (n=100 PBC patients), bezafibrate raised serum creatinine by 5% vs -3% with placebo (myalgia 20% vs 10%) (PMID 29874528).",
  "guidance_fr": "Discuter de cette association avec le médecin traitant ou le pharmacien avant d'initier ou de modifier une supplémentation en vitamine D3 pendant un traitement par bézafibrate. Aucun espacement de prise spécifique n'est généralement requis (à la différence des résines chélatrices type cholestyramine, qui exigent un intervalle). Aucune recommandation posologique individuelle ne peut être fournie ici : en particulier chez les patients atteints d'insuffisance rénale, de cholestase chronique ou prenant des doses élevées de vitamine D, le médecin pourra envisager un suivi périodique de la fonction rénale (créatinine/DFGe), de la calcémie et du taux de 25(OH)D, et réévaluer tout symptôme musculaire ou digestif inhabituel.",
  "guidance_en": "Discuss this combination with your prescribing physician or pharmacist before starting or changing vitamin D3 supplementation while taking bezafibrate. No routine dosing separation is typically required, unlike bile acid sequestrants such as cholestyramine. Do not self-adjust prescription therapy or follow generalized dosing targets without clinical supervision: especially in patients with chronic kidney disease, cholestatic liver disease, or high-dose vitamin D use, a clinician may consider periodic monitoring of renal function (creatinine/eGFR), serum calcium, and 25(OH)D levels, and evaluate any unexplained muscle symptoms or gastrointestinal complaints.",
  "pmids": [
    "22911624",
    "26084364",
    "33098674",
    "29874528",
    "16207822",
    "24529992",
    "19667161",
    "35184385"
  ],
  "refs": [
    {
      "label": "Honda et al., Hepatology 2013 — Bezafibrate dual PPAR/PXR agonism (PMID 22911624)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22911624/"
    },
    {
      "label": "Cougnard-Grégoire et al., J Nutr 2015 — ALIENOR fibrates & 25(OH)D (PMID 26084364)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26084364/"
    },
    {
      "label": "Krysiak et al., Clin Exp Pharmacol Physiol 2021 — Fenofibrate & vitamin D (PMID 33098674)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33098674/"
    },
    {
      "label": "Corpechot et al., N Engl J Med 2018 — BEZURSO trial: bezafibrate safety (PMID 29874528)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29874528/"
    },
    {
      "label": "NCBI PubChem — Bezafibrate compound summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Bezafibrate"
    },
    {
      "label": "NIH Office of Dietary Supplements — Vitamin D Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```