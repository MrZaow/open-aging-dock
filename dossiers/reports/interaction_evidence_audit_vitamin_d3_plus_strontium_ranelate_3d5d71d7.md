<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_strontium_ranelate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Strontium Ranelate (OTC × Rx)

### 1. Classification & Overall Verdict
- **Classification:** `SYNERGY` (complementary clinical co-therapy; **severity 2/4** reflecting contextual Rx safety restrictions and calcium co-formulation timing rules rather than a direct toxic interaction).
- **Direct PK Interaction:** **None.** Strontium is a divalent cation (~25% absolute oral bioavailability) that is not metabolized and does not inhibit cytochrome P450 (CYP450) enzymes (EMA SmPC). In a dedicated human overload study, correcting mild vitamin D deficiency did **not** change strontium absorption.
- **Clinical Rationale:** Routine correction of vitamin D insufficiency is standard supportive care with strontium ranelate in osteoporosis and has been tested directly in a phase 3 fixed-dose combination RCT.

### 2. Pharmacokinetic & Pharmacodynamic Mechanisms
- **Absorption (Vilaça et al., 2014, PMID 24394724):** Although calcium and strontium share intestinal transport features, a 4-hour oral strontium overload test in 50 postmenopausal women (25 deficient: 25(OH)D <50 nmol/L vs 25 sufficient: >75 nmol/L) showed no difference in absorbed fraction or AUC between groups, and vitamin D3 repletion did not increase strontium absorption despite raising 1,25(OH)2D (P<0.001) and lowering PTH (P=0.006).
- **Hidden Co-Formulation Trap (EMA SmPC):** Food, milk, dairy, and **calcium supplements** lower strontium ranelate bioavailability by **60–70%**. Because many OTC vitamin D3 products combine **calcium + vitamin D3**, co-ingestion markedly impairs strontium uptake; strontium must be separated by **at least 2 hours** (typically at bedtime).
- **Metabolism & Renal Clearance:** Strontium is not hepatically metabolized via CYP450. Mild-to-moderate renal impairment (CrCl 30–70 mL/min) lowers clearance (~30%, no dose adjustment required); severe renal impairment (CrCl <30 mL/min) is **not recommended** due to lacking safety data.

### 3. Human Clinical Evidence Summary
- **Phase 3 Double-Blind RCT — Fixed-Dose Combination (Rizzoli et al., 2014, PMID 24322182):** 518 adults (≥50 years) with primary osteoporosis (baseline 25(OH)D 44.1 ± 14.6 nmol/L) received strontium ranelate 2 g + vitamin D3 1000 IU daily (n=413) or strontium ranelate 2 g alone (n=105), with calcium 1 g/day. At 3 months, 25(OH)D ≥50 nmol/L was achieved in **84% vs 44%** (adjusted OR 6.7; 95% CI 4.2–10.9; P<0.001; mean 65.1 vs 49.5 nmol/L), sustained at 6 months (**86% vs 40%**, P<0.001). Falls occurred in 17% vs 20%, with no clinically relevant safety difference between arms.
- **Observational BMD Cohort (Catalano et al., 2015, PMID 25952299):** Retrospective analysis of 108 postmenopausal women treated 18 months with strontium ranelate 2 g/day, cholecalciferol (25,000 IU biweekly), and calcium carbonate as appropriate. Lumbar spine BMD rose overall (p<0.0001), whereas significant femoral neck BMD gain occurred only in women with Δ25(OH)D >6.14% (p=0.03). Non-randomized design limits causal inference.
- **Distinct Active Analog Evidence (Abboskhujaeva et al., 2014, PMID 25480348):** A 6-month RCT (n=48) adding Rx **alfacalcidol** (1 μg/day) to strontium ranelate (all arms received baseline calcium + vitamin D3) improved functional tests and reduced β-CrossLaps 24.0% more than strontium alone (P=0.008). This applies to active D-hormone therapy, not plain OTC cholecalciferol.

### 4. Safety Profile, Regulatory Context & Clinical Guidance
- **Cardiovascular & VTE Risk (Curtis et al., 2021, PMID 33565045; EMA EPAR):** Strontium ranelate increases **venous thromboembolism (VTE)** risk; EMA added strict cardiovascular contraindications (current/past ischaemic heart disease, peripheral arterial disease, cerebrovascular disease, uncontrolled hypertension) and restricted use to severe osteoporosis lacking alternatives (with baseline and 6–12 month CV reassessment). While an MI signal drove restrictions, wider analyses note uncertainty around excess MI risk outside high-risk patients. Protelos ceased EU marketing in 2017 and its EU authorization was formally withdrawn in April 2020 for commercial reasons; generic formulations remain available in select jurisdictions.
- **Physician/Pharmacist Discussion Only:** Plain vitamin D3 is **not** a substitute for specialist osteoporosis care and never overrides strontium ranelate's contraindications. Patients prescribed strontium ranelate should confirm with their physician or pharmacist: (1) appropriateness and CV/renal eligibility (CrCl ≥30 mL/min), (2) vitamin D3 status and whether a standalone D3 product is clearer than a calcium+D3 combination, and (3) strict ≥2-hour separation from calcium, milk, and meals. Do not start, adjust, or stop prescription therapy without medical advice.

```json
{
  "id": "vitamin_d3_plus_strontium_ranelate",
  "pair_a": "Vitamin D3",
  "pair_b": "Strontium ranelate",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine D3 + Ranélate de strontium",
  "name_en": "Vitamin D3 + Strontium Ranelate",
  "subtitle_fr": "Co-thérapie osseuse complémentaire sans interaction pharmacocinétique ; restrictions cardiovasculaires Rx et espacement du calcium",
  "subtitle_en": "Complementary bone co-therapy with no PK interaction; Rx cardiovascular restrictions and calcium spacing apply",
  "verdict_fr": "Association complémentaire cliniquement soutenue (sévérité 2/4 en raison du contexte Rx) : aucun antagonisme pharmacocinétique n'est observé entre la vitamine D3 (cholécalciférol) et le ranélate de strontium. Dans un essai randomisé de phase 3, leur association corrige efficacement l'insuffisance en vitamine D sans surrisque supplémentaire par rapport au strontium seul. Cette classification concerne uniquement la compatibilité entre les deux substances et ne banalise pas les restrictions majeures du ranélate de strontium (risque thromboembolique et cardiovasculaire, retrait européen de Protelos en 2020).",
  "verdict_en": "Clinically supported complementary co-therapy (severity 2/4 for Rx context): vitamin D3 (cholecalciferol) shows no pharmacokinetic antagonism with strontium ranelate. In a phase 3 randomized trial, combining them effectively corrected vitamin D insufficiency with no additional safety signal versus strontium alone. This rating reflects compatibility between the two agents only and does not override major prescription restrictions on strontium ranelate (thromboembolic and cardiovascular risks, 2020 EU withdrawal of Protelos).",
  "mechanism_fr": "Le strontium est un cation divalent non métabolisé (biodisponibilité orale ~25 %) qui n'inhibe pas les enzymes CYP450. Contrairement au calcium, le statut en vitamine D ne modifie pas l'absorption intestinale du strontium : dans une étude d'épreuve orale (n=50), la correction d'un déficit léger en 25(OH)D élève la 1,25(OH)2D et abaisse la PTH (P=0,006) sans changer la fraction absorbée ni l'AUC du strontium. En revanche, l'alimentation, le lait et les suppléments de calcium réduisent de 60 à 70 % sa biodisponibilité, ce qui expose à un piège pratique avec les compléments combinés calcium + vitamine D3 pris simultanément. L'élimination est notamment rénale (déconseillé si clairance <30 mL/min).",
  "mechanism_en": "Strontium is an unmetabolized divalent cation (~25% oral bioavailability) that does not inhibit CYP450 enzymes. Despite shared divalent-cation pathways with calcium, vitamin D status does not alter intestinal strontium absorption: in an oral overload study (n=50), correcting mild 25(OH)D deficiency raised 1,25(OH)2D and lowered PTH (P=0.006) without changing strontium absorbed fraction or AUC. Conversely, food, milk, and calcium supplements cut bioavailability by 60–70%, creating a practical pitfall with OTC calcium-plus-vitamin D3 combination tablets if taken concurrently. Strontium clearance declines with renal impairment (not recommended if CrCl <30 mL/min).",
  "clinical_evidence_fr": "Un essai international de phase 3 en double aveugle (Rizzoli et al., 2014, n=518, PMID 24322182) a comparé ranélate de strontium 2 g + vitamine D3 1000 UI/j au strontium 2 g seul (avec calcium 1 g/j) : à 3 mois, 84 % vs 44 % atteignent 25(OH)D ≥50 nmol/L (OR ajusté 6,7 ; IC 95 % 4,2–10,9 ; P<0,001), effet maintenu à 6 mois (86 % vs 40 %, P<0,001), sans différence clinique de tolérance (chutes 17 % vs 20 %). Une étude cinétique (Vilaça et al., 2014, n=50, PMID 24394724) confirme l'absence d'effet de la vitamine D3 sur l'absorption du strontium. Une cohorte rétrospective (Catalano et al., 2015, n=108, PMID 25952299) relie un gain de 25(OH)D >6,14 % à une hausse significative de DMO au col fémoral (p=0,03). L'essai positif avec l'alfacalcidol (PMID 25480348) concerne un analogue actif sur ordonnance, non la vitamine D3 OTC.",
  "clinical_evidence_en": "An international double-blind phase 3 RCT (Rizzoli et al., 2014, n=518, PMID 24322182) compared strontium ranelate 2 g + vitamin D3 1000 IU daily versus strontium 2 g alone (with calcium 1 g/day): at 3 months, 84% vs 44% achieved 25(OH)D ≥50 nmol/L (adjusted OR 6.7; 95% CI 4.2–10.9; P<0.001), sustained at 6 months (86% vs 40%, P<0.001), with comparable safety (falls 17% vs 20%). A pharmacokinetic study (Vilaça et al., 2014, n=50, PMID 24394724) confirmed vitamin D3 does not enhance strontium absorption. A retrospective cohort (Catalano et al., 2015, n=108, PMID 25952299) linked Δ25(OH)D >6.14% to significant femoral neck BMD gain (p=0.03). Separately, a positive alfacalcidol RCT (PMID 25480348) tested an active Rx analog, not plain OTC vitamin D3.",
  "guidance_fr": "Discussion médecin ou pharmacien uniquement (médicament sur prescription). Ne jamais initier, modifier ou arrêter un traitement anti-ostéoporotique ni sa supplémentation sans avis médical. En cas de traitement par ranélate de strontium (générique encore disponible dans certains pays hors retrait européen de Protelos), vérifier avec le prescripteur l'éligibilité cardiovasculaire et thromboembolique (contre-indications : cardiopathie ischémique, artériopathie périphérique, AVC/AIT, HTA non contrôlée) ainsi que la fonction rénale (clairance ≥30 mL/min). Si la vitamine D3 est fournie dans un comprimé combiné avec du calcium, maintenir un écart minimal de 2 heures avec la prise de strontium (habituellement au coucher à distance des repas et produits laitiers).",
  "guidance_en": "Physician or pharmacist discussion only (prescription medicine). Never start, adjust, or stop osteoporosis medication or supplementation without medical advice. For patients prescribed strontium ranelate (still available as a generic in select markets despite the 2020 EU withdrawal of Protelos), confirm cardiovascular and thromboembolic eligibility with the prescriber (contraindicated in ischaemic heart disease, peripheral arterial disease, cerebrovascular disease, or uncontrolled hypertension) and renal function (CrCl ≥30 mL/min). Verify whether an OTC vitamin D3 supplement also contains calcium; if so, keep it strictly at least 2 hours apart from strontium ranelate (typically taken at bedtime away from food and dairy).",
  "pmids": [
    "24322182",
    "24394724",
    "25952299",
    "25480348",
    "33565045"
  ],
  "refs": [
    {
      "label": "Rizzoli et al. (2014) — Phase 3 RCT: strontium ranelate 2 g / vitamin D3 1000 IU (Eur J Endocrinol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24322182/"
    },
    {
      "label": "Vilaça et al. (2014) — Vitamin D status & strontium ranelate absorption (Eur J Endocrinol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24394724/"
    },
    {
      "label": "Catalano et al. (2015) — 25(OH)D change & femoral neck BMD with SrR (J Endocrinol Invest)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25952299/"
    },
    {
      "label": "Abboskhujaeva et al. (2014) — SrR + alfacalcidol vs SrR alone (Drugs R D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25480348/"
    },
    {
      "label": "Curtis et al. (2021) — Cardiovascular safety of Ca, Mg & strontium (Aging Clin Exp Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33565045/"
    },
    {
      "label": "EMA EPAR — Protelos (strontium ranelate): status & EU withdrawal (2020)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/protelos"
    }
  ]
}
```