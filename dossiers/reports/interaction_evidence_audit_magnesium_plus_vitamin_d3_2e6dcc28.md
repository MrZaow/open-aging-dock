<!-- task_key=interaction_evidence_audit:magnesium_plus_vitamin_d3 | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Interaction Overview: Magnesium + Vitamin D3

- **Classification**: `SYNERGY` (severity **1 / 4** — benign, supportive OTC×OTC physiological cofactor interaction in healthy adults within established upper intake levels).
- **Evidence base**: Double-blind randomized controlled trials (PPCCT ancillary trial, n=180; 3-arm cardiometabolic RCT, n=95 / completers n=78; precision microbiome PPCCT trial, n=226), NHANES cross-sectional and prospective cohorts, and mechanistic clinical reviews.

### 1. Pharmacokinetic & Pharmacodynamic Mechanisms
- **Enzymatic cofactor dependency**: Magnesium is required by hepatic and renal enzymes governing vitamin D synthesis, transport, activation, and catabolism (PMID `29480918`, `40431395`). Inadequate magnesium status can blunt circulating 25(OH)D responsiveness to vitamin D supplementation.
- **Bidirectional regulation**: Vitamin D promotes intestinal magnesium absorption, while magnesium acts bidirectionally on circulating vitamin D metabolites—boosting `25(OH)D3` near insufficiency (~30 ng/mL) while dampening excess elevations (~30–50 ng/mL) and modulating `24,25(OH)2D3` catabolism (PMID `30541089`).
- **Emerging gut microbiome axis**: In a double-blind precision trial (PPCCT, n=226 analyzed), magnesium supplementation interacted with `TRPM7` genotype to increase rectal-swab abundance of vitamin D–synthesizing commensals *Carnobacterium maltaromaticum* (P=0.006, Q=0.05) and *Faecalibacterium prausnitzii* (P=0.04) in carriers without the missense variant (PMID `40946805`).

### 2. Human Clinical Evidence Summary
- **Dai et al., *Am J Clin Nutr* 2018 (PMID `30541089`)**: Double-blind 2×2 factorial RCT (n=180, aged 40–85 y, NCT03265483) using customized magnesium doses based on baseline intake. Magnesium status significantly modified changes in plasma `25(OH)D3`, `25(OH)D2`, and `24,25(OH)2D3` depending on baseline `25(OH)D` (persisting after Bonferroni correction), supporting an optimizing rather than linearly additive effect.
- **Cheung et al., *Nutrition* 2022 (PMID `35576873`)**: 12-week double-blind 3-arm RCT in overweight/obese adults (n=95 randomized: 360 mg magnesium glycinate + 1,000 IU vitamin D3/day vs 1,000 IU vitamin D3/day vs placebo). Combined supplementation produced the largest serum `25(OH)D` gain (+6.3 ± 8.36 ng/mL; P<0.05) and lowered systolic blood pressure (-7.5 ± 8.26 mmHg; P<0.05) in participants with baseline SBP >132 mmHg, with no significant changes in PTH or inflammatory markers.
- **Dall et al., *Nutr Res* 2023 (PMID `36640582`)**: Companion analysis of the same 12-week trial (NCT03134417, n=78 completers). Despite significant `25(OH)D` gains vs placebo (P=0.001), combined magnesium + vitamin D3 did **not** significantly alter total osteocalcin, fasting glucose, insulin, adiponectin, HOMA-IR, or bone turnover markers (all P>0.05). Avoid overclaiming short-term glycemic or bone-marker synergy.
- **Deng et al., *BMC Med* 2013 (PMID `23981518`)**: NHANES 2001–2006 and NHANES III analyses showed higher total/dietary/supplemental magnesium intake was independently associated with lower vitamin D deficiency/insufficiency risk and interacted significantly with vitamin D intake; inverse associations between `25(OH)D` and cardiovascular or colorectal cancer mortality appeared primarily when magnesium intake exceeded the median.
- **Clinical reviews (PMID `29480918`, `28471760`, `40431395`)**: Highlight widespread concurrent insufficiency (79% of US adults below magnesium RDA per NHANES cited in `30541089`; ~75% worldwide with `25(OH)D` <30 ng/mL cited in `28471760`) and endorse ensuring adequate magnesium alongside vitamin D repletion.

### 3. Safety Profile, Upper Limits & Clinical Guidance
- **Supplemental Upper Limits (adults)**:
  - *Magnesium (supplements/medications only)*: **250 mg/day** (EU SCF easily dissociable salts) / **350 mg/day** (US NIH ODS). Primary adverse effects above UL are gastrointestinal (osmotic diarrhea, nausea, cramping). Dietary food sources are excluded.
  - *Vitamin D (total from all sources)*: **100 µg/day (4,000 IU/day)** (EFSA 2023, DOI `10.2903/j.efsa.2023.8145`; US NIH ODS). Critical endpoints: persistent hypercalciuria (EFSA 2023) and hypercalcemia (NIH ODS).
- **No clinically significant antagonism or major toxicity** is expected in healthy adults adhering to these limits.
- **Populations requiring physician or pharmacist discussion**: Individuals with chronic kidney disease (impaired magnesium and calcium/vitamin D clearance), hypercalcemia, nephrolithiasis, or taking prescription medications (e.g., diuretics, electrolyte-modulating therapies, or oral drugs susceptible to divalent-cation chelation) should consult their physician or pharmacist before combining supplements—never self-adjust prescription regimens or exceed upper intake limits.

```json
{
  "id": "magnesium_plus_vitamin_d3",
  "pair_a": "Magnesium",
  "pair_b": "Vitamin D3",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Magnésium + Vitamine D3",
  "name_en": "Magnesium + Vitamin D3",
  "subtitle_fr": "Synergie enzymatique bidirectionnelle : le magnésium est cofacteur de l'activation et de la régulation de la vitamine D3",
  "subtitle_en": "Bidirectional enzymatic synergy: magnesium acts as an essential cofactor for vitamin D3 activation and regulation",
  "verdict_fr": "Synergie physiologique favorable (sévérité 1/4) chez l'adulte sain respectant les limites supérieures. Le magnésium est nécessaire aux enzymes hépatiques et rénales qui synthétisent, transportent, activent et catabolisent la vitamine D. Les essais randomisés montrent qu'un statut adéquat en magnésium optimise la réponse en 25(OH)D3 (avec effet régulateur bidirectionnel selon le taux initial) et améliore modestement la pression artérielle systolique chez des adultes en surpoids ou obèses avec PAS > 132 mmHg. Aucun bénéfice significatif à court terme sur la glycémie ou le remodelage osseux n'a toutefois été confirmé. L'association est globalement bien tolérée aux apports recommandés.",
  "verdict_en": "Favorable physiological synergy (severity 1/4) in healthy adults staying within established upper intake limits. Magnesium is required by the hepatic and renal enzymes that synthesize, transport, activate, and catabolize vitamin D. Randomized trials show adequate magnesium status optimizes 25(OH)D3 response—bidirectionally based on baseline status—and modestly lowers systolic blood pressure in overweight or obese adults with baseline SBP >132 mmHg. However, no short-term benefit on glycemic indices or bone turnover markers has been confirmed. The combination is generally well tolerated at recommended intakes.",
  "mechanism_fr": "Le magnésium agit comme cofacteur indispensable des réactions enzymatiques hépatiques et rénales de synthèse, de transport, d'activation et de dégradation de la vitamine D. Loin d'un simple effet additif, l'essai factoriel PPCCT démontre une modulation bidirectionnelle : le magnésium élève la 25(OH)D3 lorsque le taux initial est proche de 30 ng/mL, la diminue vers 30–50 ng/mL et module la 24,25(OH)2D3. En retour, la vitamine D facilite l'absorption intestinale du magnésium. Un axe microbiotique émerge aussi : selon le génotype TRPM7, le magnésium augmente des bactéries intestinales synthétisant la vitamine D (C. maltaromaticum, F. prausnitzii). Aucune toxicité pharmacocinétique majeure n'est documentée chez l'adulte à fonction rénale normale.",
  "mechanism_en": "Magnesium serves as an essential cofactor for hepatic and renal enzymatic reactions governing vitamin D synthesis, transport, activation, and catabolism. Rather than a purely linear effect, the factorial PPCCT trial showed bidirectional modulation: magnesium raised 25(OH)D3 when baseline levels were near 30 ng/mL, lowered it when baseline levels were ~30–50 ng/mL, and modulated 24,25(OH)2D3. Conversely, vitamin D supports intestinal magnesium absorption. An emerging microbiome axis has also been identified: depending on TRPM7 genotype, magnesium increased rectal-swab abundance of vitamin D–synthesizing bacteria (C. maltaromaticum, F. prausnitzii). No major pharmacokinetic toxicity is documented in adults with normal renal function.",
  "clinical_evidence_fr": "L'essai contrôlé randomisé en double aveugle PPCCT (n = 180, NCT03265483, AJCN 2018) a confirmé une interaction significative entre le statut en magnésium et l'évolution plasmatique de 25(OH)D3, 25(OH)D2 et 24,25(OH)2D3 selon le niveau initial de vitamine D (après correction de Bonferroni). Un essai de 12 semaines en 3 bras chez des adultes en surpoids/obèses (n = 95, Nutrition 2022) a observé la plus forte hausse de 25(OH)D (+6,3 ± 8,36 ng/mL ; p < 0,05) et une baisse de PAS (-7,5 ± 8,26 mmHg ; p < 0,05 si PAS > 132 mmHg) avec 360 mg de glycinate de magnésium + 1 000 UI de vitamine D3/j vs vitamine D3 seule ou placebo, sans effet sur la PTH ni l'inflammation. L'analyse secondaire (n = 78, Nutr Res 2023) n'a montré aucun effet sur HOMA-IR, glycémie ou ostéocalcine. Dans NHANES (BMC Med 2013), un apport élevé en magnésium réduisait le risque d'insuffisance en vitamine D et modulait la mortalité associée.",
  "clinical_evidence_en": "The double-blind PPCCT ancillary RCT (n=180, NCT03265483, AJCN 2018) demonstrated significant interactions between magnesium treatment and plasma 25(OH)D3, 25(OH)D2, and 24,25(OH)2D3 depending on baseline vitamin D status (persisting after Bonferroni correction). A 12-week 3-arm RCT in overweight/obese adults (n=95, Nutrition 2022) found the greatest 25(OH)D rise (+6.3 ± 8.36 ng/mL; P<0.05) and lower SBP (-7.5 ± 8.26 mmHg; P<0.05 if baseline SBP >132 mmHg) with 360 mg magnesium glycinate + 1,000 IU vitamin D3/day vs vitamin D3 alone or placebo, with no PTH or inflammation changes. Its companion analysis (n=78, Nutr Res 2023) showed no effect on HOMA-IR, glucose, insulin, or osteocalcin. In NHANES (BMC Med 2013), higher magnesium intake lowered vitamin D insufficiency risk and modified mortality associations.",
  "guidance_fr": "Association sûre chez l'adulte sain en privilégiant d'abord les apports alimentaires en magnésium. Respecter les limites supérieures pour adultes : magnésium issu des compléments ≤ 250 mg/j (SCF/UE) ou ≤ 350 mg/j (NIH ODS ; risque de diarrhée osmotique, nausées, crampes au-delà), et vitamine D totale toutes sources ≤ 100 µg/j soit 4 000 UI/j (EFSA 2023 et NIH ODS ; risque d'hypercalciurie persistante et d'hypercalcémie). Avant d'associer ces compléments en cas d'insuffisance rénale chronique, d'hypercalcémie, de lithiase urinaire ou de traitement sur ordonnance (diurétiques, médicaments chélatés par le magnésium), demander systématiquement l'avis d'un médecin ou d'un pharmacien.",
  "guidance_en": "Generally safe for healthy adults when prioritizing dietary magnesium first. Respect adult tolerable upper intake levels: supplemental magnesium ≤250 mg/day (EU SCF) or ≤350 mg/day (US NIH ODS; higher supplemental doses risk osmotic diarrhea, nausea, and cramping), and total vitamin D from all sources ≤100 µg/day or 4,000 IU/day (EFSA 2023 and US NIH ODS; risk of persistent hypercalciuria and hypercalcemia). Individuals with chronic kidney disease, hypercalcemia, kidney stones, or taking prescription medications (such as diuretics or oral drugs susceptible to chelation by magnesium) should discuss supplementation and timing strictly with a physician or pharmacist before combining these products.",
  "pmids": [
    "30541089",
    "35576873",
    "36640582",
    "29480918",
    "28471760",
    "23981518",
    "40946805",
    "40431395"
  ],
  "refs": [
    {
      "label": "Dai et al. (2018) Am J Clin Nutr — Mg & vitamin D RCT (PPCCT, NCT03265483)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30541089/"
    },
    {
      "label": "Cheung et al. (2022) Nutrition — Combined Mg + vitamin D3 RCT (25(OH)D & BP)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35576873/"
    },
    {
      "label": "Dall et al. (2023) Nutr Res — Combined Mg + D3 bone/glycemic RCT (NCT03134417)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36640582/"
    },
    {
      "label": "Uwitonze & Razzaque (2018) JAOA — Role of Mg in vitamin D activation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29480918/"
    },
    {
      "label": "Deng et al. (2013) BMC Med — NHANES Mg, vitamin D status & mortality",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23981518/"
    },
    {
      "label": "Sun et al. (2025) Am J Clin Nutr — Mg & vitamin D microbiome RCT (NCT04229992)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40946805/"
    }
  ]
}
```