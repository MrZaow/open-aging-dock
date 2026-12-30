<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_transdermal_estradiol_mht | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

### Executive Classification
- **Pair:** Vitamin D3 (cholecalciferol, OTC) + Transdermal Estradiol (menopausal hormone therapy [MHT], Rx)
- **Classification:** `SYNERGY` — **Severity `1` (mild/benign, low interaction risk)**
- **Evidence certainty:** Moderate for absence of major pharmacokinetic harm and complementary bone biology; **indirect/limited** for additive clinical fracture benefit specifically with *transdermal* estradiol plus vitamin D3 monotherapy.

### Pharmacokinetic Assessment (CYP / Transport / Route)
- **CYP3A4 / VDR crosstalk:** Active `1,25(OH)2D3` binds VDR-RXR heterodimers and transcriptionally induces `CYP3A4` (and weakly `CYP2B6`/`CYP2C9`) in human hepatocytes (`PMID 11991950`, Drocourt 2002) and intestinal cell lines (`PMID 11723248`, Thummel 2001). Although circulating estradiol undergoes hepatic CYP3A4 oxidative metabolism, **transdermal estradiol bypasses intestinal and hepatic first-pass metabolism**, making clinically significant loss of estrogen exposure from physiological vitamin D3 intake highly unlikely. No human PK trial has demonstrated reduced serum estradiol with standard cholecalciferol supplementation.
- **Vitamin D binding protein (DBP) & free 25(OH)D:** In the 4-year KEEPS longitudinal substudy (`PMID 35969885`, Santoro 2022; n=45, weekly transdermal estradiol patch vs oral CEE 0.45 mg/d, each with cyclical micronized progesterone), serum *total* 25(OH)D did not differ between groups over 48 months, whereas **directly measured free 25(OH)D was significantly higher on transdermal estradiol at 12 months** (and calculated free 25(OH)D at 36 months) before converging by 48 months as DBP declined in both arms. Authors concluded there may be a short-term free-vitamin D bioavailability advantage with transdermal estradiol in women who are vitamin D insufficient or deficient.

### Pharmacodynamic & Clinical Outcome Evidence
- **Complementary skeletal mechanisms:** Estrogen reduces osteoclast-mediated bone resorption, while vitamin D3 supports calcitriol-mediated intestinal calcium absorption and mineralization.
- **WHI fracture interaction (indirect — oral CEE + CaD):** In the WHI partial-factorial double-blind RCT (`PMID 23799356`, Robbins 2014; n=16,089 in both arms, 7.2-yr mean follow-up), active hormone therapy (oral CEE 0.625 mg/d ± MPA 2.5 mg/d) interacted significantly with calcium carbonate (1,000 mg elemental Ca) plus vitamin D3 (400 IU/d) on **hip fracture (`P interaction = 0.01`)**: CaD lowered hip fracture on HT (`HR 0.59; 95% CI 0.38-0.93`) versus HT placebo (`HR 1.20; 95% CI 0.85-1.69`), and HT lowered hip fracture more strongly with CaD (`HR 0.43; 0.28-0.66`) versus CaD placebo (`HR 0.87; 0.60-1.26`), with **no interaction on hip/spine BMD change**. Major caveat: oral CEE (not transdermal estradiol) and combined Ca + D3 (not D3 alone) were tested.
- **Low-dose D3 add-on BMD RCT (null):** In the 5-year OSTPRE RCT (`PMID 10022414`, Komulainen 1999; n=464 healthy non-osteoporotic early postmenopausal women), adding low-dose vitamin D3 (300 IU/d, 100 IU/d in year 5) to oral estradiol valerate/cyproterone acetate yielded no additional lumbar or femoral-neck BMD gain beyond HRT alone.

### Safety, Upper Limits & Guideline Framing
- **Hypercalcemia / nephrolithiasis caveat:** Vitamin D3 itself shows no bleeding, serotonergic, QT, hepatic, or VTE amplification with transdermal estradiol. However, excessive vitamin D or co-supplemented calcium increases hypercalciuria/kidney-stone risk: in the primary WHI CaD trial (`PMID 16481635`, Jackson 2006; n=36,282), **renal calculi rose (`HR 1.17; 95% CI 1.02-1.34`)** alongside a modest +1.06% hip BMD gain.
- **Published reference limits (informational only):** EMAS (`PMID 22100145`) lists adult RDAs of 600 IU/d (800 IU/d at age >=71 y) with monitoring guided by dose and renal status. Both NIH ODS and EFSA (2023) maintain the adult tolerable upper intake level (UL) at **4,000 IU/day (100 mcg/day)** from all sources. The 2024 Endocrine Society guideline (`PMID 38828931`) advises against empiric supplementation above DRI in healthy adults under 75 without an established indication, favoring daily rather than intermittent high dosing when indicated.
- **Clinical framing (physician/pharmacist discussion only):** Because transdermal estradiol is a prescription MHT, combining or adjusting vitamin D3, calcium, or hormone therapy should be reviewed with a prescribing clinician or pharmacist—considering baseline clinical indications, renal/stone history, dietary calcium, and overall MHT benefit-risk.

```json
{
  "id": "vitamin_d3_plus_transdermal_estradiol_mht",
  "pair_a": "Vitamin D3",
  "pair_b": "Transdermal Estradiol (MHT)",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Estradiol transdermique (THM)",
  "name_en": "Vitamin D3 + Transdermal Estradiol (MHT)",
  "subtitle_fr": "Complémentarité osseuse et biodisponibilité favorable, sans interaction pharmacocinétique clinique démontrée",
  "subtitle_en": "Complementary bone-health support and favorable free 25(OH)D profile, with no proven clinical PK conflict",
  "verdict_fr": "Synergie complémentaire de faible risque (sévérité 1) : aucune interaction pharmacocinétique cliniquement significative n'est établie entre le cholécalciférol et l'estradiol transdermique. L'association repose sur une complémentarité osseuse biologiquement cohérente et sur des données indirectes favorables (fractures de hanche dans WHI avec THM oral + calcium/vitamine D3 ; fraction libre de 25(OH)D transitoirement supérieure avec l'estradiol transdermique versus estrogène équin oral dans KEEPS). Toutefois, aucun essai randomisé n'a testé spécifiquement l'estradiol transdermique associé à la vitamine D3 seule sur les fractures.",
  "verdict_en": "Low-risk complementary synergy (severity 1): no clinically meaningful pharmacokinetic interaction is established between cholecalciferol and transdermal estradiol. The pairing rests on biologically complementary skeletal actions and supportive indirect human data (hip-fracture interaction in WHI with oral CEE plus calcium/vitamin D3; transiently higher directly measured free 25(OH)D with transdermal estradiol versus oral conjugated equine estrogen in KEEPS). However, no randomized trial has directly evaluated transdermal estradiol plus vitamin D3 monotherapy for fracture prevention.",
  "mechanism_fr": "Sur le plan pharmacodynamique, l'estradiol freine la résorption osseuse ostéoclastique tandis que la vitamine D3 (via le calcitriol) soutient l'absorption intestinale du calcium et la minéralisation osseuse. Sur le plan pharmacocinétique, la voie transdermique contourne le premier passage hépatique et intestinal, limitant l'induction des protéines porteuses (comme la DBP) et réduisant la pertinence clinique d'une induction théorique du CYP3A4 observée in vitro avec le calcitriol via le récepteur VDR (Drocourt 2002 ; Thummel 2001). Dans KEEPS (Santoro 2022), la 25(OH)D libre mesurée était plus élevée à 12 mois sous patch transdermique que sous estrogène équin oral, sans différence sur la 25(OH)D totale ni à 48 mois.",
  "mechanism_en": "Pharmacodynamically, estradiol suppresses osteoclast-mediated bone resorption while vitamin D3 (via active calcitriol) drives intestinal calcium absorption and skeletal mineralization. Pharmacokinetically, transdermal delivery bypasses intestinal and hepatic first-pass metabolism, blunting hepatic binding-protein shifts (such as DBP) and minimizing the clinical relevance of in vitro VDR-mediated CYP3A4 induction reported with 1,25(OH)2D3 in human hepatocytes and enterocytes (Drocourt 2002; Thummel 2001). In KEEPS (Santoro 2022), directly measured free 25(OH)D was higher at 12 months on transdermal estradiol versus oral CEE, with no difference in total 25(OH)D or at 48 months.",
  "clinical_evidence_fr": "L'essai longitudinal KEEPS (Santoro 2022, PMID 35969885, n=45, 4 ans) montre une 25(OH)D libre mesurée plus élevée à 12 mois (et calculée à 36 mois) sous patch d'estradiol que sous estrogène oral, puis une convergence à 48 mois. Dans le plan factoriel partiel WHI (Robbins 2014, PMID 23799356, n=16 089, 7,2 ans), une interaction significative apparaît sur la fracture de hanche (P=0,01) entre THM oral et CaD (1 000 mg Ca + 400 UI D3) : HR 0,59 (IC 95 % 0,38-0,93) sous THM contre 1,20 (0,85-1,69) sous placebo, sans interaction sur la DMO. Dans WHI CaD seul (Jackson 2006, PMID 16481635), les calculs rénaux ont augmenté (HR 1,17 ; 1,02-1,34). À l'inverse, l'essai OSTPRE à 5 ans (Komulainen 1999, PMID 10022414, n=464) n'observe aucun gain de DMO additionnel avec une faible dose de D3 (300 UI/j) ajoutée au THM oral.",
  "clinical_evidence_en": "In the 4-year KEEPS substudy (Santoro 2022, PMID 35969885, n=45), directly measured free 25(OH)D at 12 months (and calculated free 25(OH)D at 36 months) was higher on transdermal estradiol than oral CEE, converging by 48 months with unchanged total 25(OH)D. In WHI's partial-factorial trial (Robbins 2014, PMID 23799356, n=16,089, 7.2 yr), oral HT and CaD (1,000 mg Ca + 400 IU D3) showed a significant hip-fracture interaction (P=0.01): CaD HR 0.59 (95% CI 0.38-0.93) on HT versus 1.20 (0.85-1.69) on HT placebo, with no BMD interaction. In WHI CaD overall (Jackson 2006, PMID 16481635), kidney stones rose (HR 1.17; 1.02-1.34). Conversely, the 5-year OSTPRE RCT (Komulainen 1999, PMID 10022414, n=464) showed no added BMD benefit from low-dose D3 (300 IU/d) combined with oral HRT in non-osteoporotic women.",
  "guidance_fr": "Le THM par estradiol transdermique est un traitement de prescription : toute décision de l'associer à la vitamine D3 doit être discutée avec le médecin ou le pharmacien (jamais d'ajustement autonome). Les repères généraux publiés (EMAS, PMID 22100145) situent les apports de référence adultes autour de 600 à 800 UI/j selon l'âge, et la limite supérieure de sécurité adulte (NIH ODS, EFSA 2023) à 4 000 UI/j (100 µg/j) toutes sources confondues. Selon l'Endocrine Society 2024 (PMID 38828931), une supplémentation empirique au-delà des apports recommandés n'est pas préconisée avant 75 ans hors indication. À discuter avec le clinicien : statut 25(OH)D si indiqué, apports calciques (risque lithiasique en cas d'excès), fonction rénale et protection progestative si l'utérus est intact.",
  "guidance_en": "Transdermal estradiol MHT is a prescription therapy; any decision to co-use vitamin D3 must be reviewed with a physician or pharmacist rather than self-adjusted. Published reference benchmarks (EMAS, PMID 22100145) cite adult RDAs of 600-800 IU/day by age, and both NIH ODS and EFSA (2023) place the adult tolerable upper intake level at 4,000 IU/day (100 mcg/day) from all sources. The 2024 Endocrine Society guideline (PMID 38828931) advises against empiric vitamin D above DRI in healthy adults under 75 without an established indication, favoring daily over intermittent high doses when indicated. Discuss targeted 25(OH)D evaluation, dietary/supplemental calcium (kidney-stone risk if excessive), renal function, and individualized MHT risk-benefit with your prescriber.",
  "pmids": [
    "35969885",
    "23799356",
    "16481635",
    "10022414",
    "38828931",
    "22100145",
    "11991950",
    "11723248"
  ],
  "refs": [
    {
      "label": "Santoro et al., Menopause 2022 (KEEPS: transdermal E2 vs oral CEE & vitamin D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35969885/"
    },
    {
      "label": "Robbins et al., Menopause 2014 (WHI HT × CaD hip-fracture interaction)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23799356/"
    },
    {
      "label": "Jackson et al., N Engl J Med 2006 (WHI CaD trial: BMD, fractures & kidney stones)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16481635/"
    },
    {
      "label": "Komulainen et al., JCEM 1999 (OSTPRE 5-yr RCT: HRT ± low-dose vitamin D3)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10022414/"
    },
    {
      "label": "Demay et al., JCEM 2024 (Endocrine Society Vitamin D Guideline)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38828931/"
    },
    {
      "label": "Pérez-López et al., Maturitas 2012 (EMAS Position Statement: Vitamin D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22100145/"
    }
  ]
}
```