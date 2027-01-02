<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_escitalopram_post_stroke_depression | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Executive Verdict — CAUTION (Severity 2/4)

**Pair:** Vitamin D3 (OTC supplement) × Escitalopram (Rx SSRI, post-stroke depression)
**Classification:** `CAUTION` · **Severity:** 2/4 (mild-to-moderate monitoring; *not* contraindicated)

There is **no absolute contraindication** and no direct additive toxicity between nutritional vitamin D3 and escitalopram. However, **antidepressant synergy is unproven**: no randomized controlled trial (RCT) evaluates this pair in post-stroke depression (PSD), and the sole direct double-blind RCT adding vitamin D to escitalopram in severely deficient major depressive disorder (MDD) missed its primary endpoint (P = 0.92). In post-stroke polypharmacy, clinician oversight is warranted to monitor 25(OH)D/calcium and review CYP3A4 substrates, diuretics, and antithrombotics.

## 1. Pharmacokinetics & Mechanism

- **Escitalopram clearance (PMID 25154506):** Primarily metabolized by **CYP2C19** (16 studies, n = 987: exposure +95% [95% CI 40–149%] in PM/PM and −36% [95% CI 27–46%] in UM/UM vs EM/EM). **CYP3A4** is a secondary pathway; **CYP2D6** contributes minimally. Escitalopram modestly inhibits CYP2D6 in vivo, with negligible effects on CYP3A4/2C19.
- **VDR-CYP3A4 induction (PMID 22903070; PMID 18754003):** Calcitriol activates the vitamin D receptor (VDR), upregulating hepatic/intestinal **CYP3A4**. In humans (n = 16, 6 wk), 800 IU/day vitamin D lowered atorvastatin and active metabolite levels (P < 0.001), yet further reduced LDL-C (97 ± 28 vs 83 ± 30 mg/dL) and total cholesterol (169 ± 35 vs 157 ± 37 mg/dL, P < 0.005).
- **Clinical implication:** Major escitalopram loss is unlikely (secondary CYP3A4 pathway), but **post-stroke co-medications** metabolized by CYP3A4 (e.g., atorvastatin, simvastatin) merit monitoring. No chelation or absorption interference is known.

## 2. Human Clinical Evidence

| Study (PMID) | Design & Cohort | Outcome |
| :--- | :--- | :--- |
| **Kumar et al., 2022** (35843459) | Double-blind RCT, 12 wk, MDD, baseline 25(OH)D 11.5 ng/mL (n = 59), VitD 60,000 IU q5d + escitalopram 10–20 mg/d | **Null primary endpoint:** HAMD 25.7→5.7 vs 25.8→5.0 (P = 0.92); endpoint escitalopram was 4 mg/d lower on VitD (exploratory). |
| **Khoraminya et al., 2013** (23093054) | Double-blind RCT, 8 wk, MDD (n = 40 completed), D3 1,500 IU/d + fluoxetine 20 mg/d | Small positive trial: HDRS-24 and BDI-21 favored D3 + fluoxetine from week 4. |
| **Rahman et al., 2023** (36462182) | D-Health RCT, 60–84 y (N = 21,315), monthly D3 | Overall PHQ-9 **null** (MD 0.02, 95% CI −0.06 to 0.11). Baseline antidepressant subgroup: MD −0.25 (95% CI −0.49 to −0.01; p-int = 0.02). |
| **Ghaemi et al., 2024** (39552387) | Meta-analysis (31 RCTs, n = 24,189) | Per 1,000 IU/d D3: SMD −0.32 (95% CI −0.43 to −0.22; GRADE moderate); stronger ≤24 wk, attenuated >24 wk. |
| **Yan & Hu, 2024** (38750479) | RCT, 8 wk, PSD (n = 60), escitalopram vs sertraline | Escitalopram improved HAMD-24/HAMA-14 in PSD with mild adverse effects. |
| **Han 2015** (25438665) & **Li 2026** (42542873) | Stroke cohorts (n = 189; n = 802 older AF stroke) | Low 25(OH)D linked to PSD (OR 8.82 for ≤37.1 nmol/L; OR 1.54 for <20 ng/mL) and falls (HR 1.29). Association ≠ causation. |

## 3. Post-Stroke Safety & Physician Discussion

All Rx adjustments require **physician, neurologist, or pharmacist discussion** (no personal dosing advice):

- **EFSA (2023) & NIH ODS UL:** 4,000 IU (100 µg)/day total intake for adults (critical endpoint: hypercalciuria/hypercalcemia). High-dose boluses require lab monitoring, especially with **thiazide diuretics** (hypercalcemia risk).
- **Escitalopram-intrinsic post-stroke risks (FDA label):** Platelet serotonin depletion increases **bleeding risk** (amplified by aspirin, clopidogrel, warfarin, or DOACs); **SIADH/hyponatremia** risk rises in older adults and diuretic users (confusion, falls).
- **Bottom line:** Correcting documented vitamin D deficiency under medical care is sensible after stroke, but evidence does not support vitamin D3 as a proven escitalopram booster or PSD antidepressant substitute.

```json
{
  "id": "vitamin_d3_plus_escitalopram_post_stroke_depression",
  "pair_a": "Vitamin D3",
  "pair_b": "Escitalopram (post-stroke depression)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Escitalopram (dépression post-AVC)",
  "name_en": "Vitamin D3 + Escitalopram (post-stroke depression)",
  "subtitle_fr": "Aucune contre-indication directe, mais synergie antidépressive non démontrée avec l'escitalopram ; prudence sur le CYP3A4 et les co-traitements post-AVC.",
  "subtitle_en": "No direct contraindication, yet antidepressant synergy with escitalopram is unproven; caution for VDR-CYP3A4 and post-stroke co-medications.",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication absolue. Aucun essai randomisé n'a évalué cette association spécifiquement dans la dépression post-AVC, et le seul essai direct en double aveugle avec l'escitalopram dans la dépression majeure sévèrement carencée en vitamine D s'est révélé négatif sur son critère principal (P = 0,92). Compatible sous suivi médical, mais la vitamine D3 ne remplace pas l'escitalopram et impose de vérifier les interactions des co-médications post-AVC (statines CYP3A4, diurétiques thiazidiques, antithrombotiques) et le bilan phosphocalcique.",
  "verdict_en": "Mild-to-moderate caution (2/4), with no absolute contraindication. No randomized trial has tested this pair specifically in post-stroke depression (PSD), and the only direct double-blind RCT adding vitamin D to escitalopram in severely deficient major depression was null on its primary endpoint (P = 0.92). Compatible under clinician oversight, yet vitamin D3 is not a substitute for escitalopram and warrants reviewing post-stroke co-medications (CYP3A4 statins, thiazide diuretics, antithrombotics) plus serum 25(OH)D and calcium monitoring.",
  "mechanism_fr": "L'escitalopram est surtout métabolisé par le CYP2C19 (+95 % d'exposition chez les métaboliseurs lents PM/PM, -36 % chez les ultrarapides UM/UM), avec le CYP3A4 en voie secondaire et un rôle mineur du CYP2D6. Le calcitriol active le récepteur nucléaire VDR et peut induire le CYP3A4 hépatique et intestinal : chez l'humain, 800 UI/j de vitamine D pendant 6 semaines ont abaissé les concentrations d'atorvastatine et de ses métabolites actifs (P < 0,001). Une chute majeure de l'escitalopram est improbable (CYP3A4 secondaire), mais ce mécanisme concerne les statines et autres substrats CYP3A4 fréquents post-AVC. Aucune chélation ni incompatibilité d'absorption n'est connue. Aucun cumul toxique direct (saignement, syndrome sérotoninergique, QT) n'est établi aux apports usuels.",
  "mechanism_en": "Escitalopram is primarily metabolized by CYP2C19 (+95% exposure in PM/PM, -36% in UM/UM), with CYP3A4 as a secondary pathway and minor CYP2D6 involvement. Active calcitriol activates the nuclear vitamin D receptor (VDR) and can induce intestinal/hepatic CYP3A4: in humans, 800 IU/day of vitamin D for 6 weeks lowered atorvastatin and active metabolite concentrations (P < 0.001). Because CYP3A4 is secondary for escitalopram, a major exposure drop is unlikely, though CYP3A4 interactions matter for co-prescribed post-stroke drugs (e.g., statins). No chelation or absorption interference is known. No additive bleeding, serotonergic, or QT toxicity is established between vitamin D3 and escitalopram at nutritional intakes; bleeding and SIADH/hyponatremia risks are SSRI-intrinsic.",
  "clinical_evidence_fr": "Dans l'unique ECR direct vitamine D (60 000 UI/5 j) + escitalopram (10-20 mg/j) sur 12 sem. (dépression majeure, 25(OH)D moyen 11,5 ng/mL, n = 59), la baisse HAMD était identique (25,7→5,7 vs 25,8→5,0 ; P = 0,92), avec une dose finale d'escitalopram moindre de 4 mg/j sous vitamine D (signal exploratoire). Un petit ECR sous fluoxétine (1 500 UI/j, n = 40, 8 sem.) était positif. En méta-analyse (31 ECR, n = 24 189), 1 000 UI/j réduisent modestement la dépression (DMS -0,32 ; IC 95 % -0,43 à -0,22), surtout ≤24 sem. Dans D-Health (N = 21 315, 60-84 ans), l'effet global était nul (DM PHQ-9 0,02), avec un léger signal sous antidépresseurs (-0,25 ; p-int = 0,02). Post-AVC, des cohortes (n = 189 ; 802) lient 25(OH)D basse à la dépression (OR 8,82 et 1,54) et aux chutes (HR 1,29), sans preuve causale.",
  "clinical_evidence_en": "In the sole direct RCT adding vitamin D (60,000 IU q5d) to escitalopram (10–20 mg/day) for 12 wk in MDD with severe deficiency (mean 25(OH)D 11.5 ng/mL, n = 59), HAMD dropped identically (25.7→5.7 vs 25.8→5.0; P = 0.92); endpoint escitalopram was 4 mg/day lower on vitamin D (exploratory only). A small fluoxetine RCT (1,500 IU/day, n = 40, 8 wk) favored adjunctive D3. A dose-response meta-analysis (31 RCTs, n = 24,189) found a modest short-term reduction per 1,000 IU/day (SMD -0.32; 95% CI -0.43 to -0.22; attenuated >24 wk). In D-Health (N = 21,315, 60–84 y), overall PHQ-9 was null (MD 0.02), with a small subgroup signal in antidepressant users (-0.25; p-int = 0.02). Post-stroke cohorts (n = 189; 802) link low 25(OH)D to PSD (OR 8.82; 1.54) and falls (HR 1.29), without proving causation.",
  "guidance_fr": "Discussion indispensable avec le médecin traitant, le neurologue ou le pharmacien avant d'ajouter ou d'ajuster la vitamine D3 sous escitalopram après un AVC (aucun conseil posologique personnel). En pratique, faire évaluer le taux de 25(OH)D et la calcémie avant toute supplémentation, notamment chez les patients âgés ou exposés à un risque de chute. Ne pas dépasser sans encadrement médical la limite supérieure de sécurité adulte EFSA/NIH de 4 000 UI (100 µg)/jour toutes sources confondues (risque d'hypercalcémie/hypercalciurie, accru sous thiazidiques). Revoir la liste complète des traitements post-AVC : statines et autres substrats CYP3A4, diurétiques (hyponatrémie SIADH sous ISRS, hypercalcémie sous D3), antiplaquettaires ou anticoagulants (risque hémorragique sous escitalopram). Ne jamais interrompre ni modifier l'escitalopram sans avis médical.",
  "guidance_en": "Discuss adding or modifying vitamin D3 alongside escitalopram with the prescribing physician, neurologist, or pharmacist before use (no personal dosing advice). Ask whether baseline serum 25(OH)D and calcium testing are appropriate, especially in older post-stroke adults at risk of falls. Avoid exceeding the EFSA/NIH adult tolerable upper intake level of 4,000 IU (100 mcg)/day from all sources without medical supervision (hypercalcemia/hypercalciuria risk, amplified by thiazide diuretics). Review the full post-stroke medication list: statins and other CYP3A4 substrates, diuretics (SIADH/hyponatremia risk with SSRIs, hypercalcemia with D3), and antiplatelets or anticoagulants (SSRI bleeding risk). Never stop, skip, or change escitalopram dose without clinician approval.",
  "pmids": [
    "35843459",
    "23093054",
    "36462182",
    "39552387",
    "25438665",
    "42542873",
    "25154506",
    "18754003"
  ],
  "refs": [
    {
      "label": "Kumar et al., J Affect Disord 2022 — VitD + Escitalopram RCT (PMID 35843459)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35843459/"
    },
    {
      "label": "Schwartz, Clin Pharmacol Ther 2009 — VitD + Atorvastatin PK (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Ghaemi et al., Psychol Med 2024 — D3 Dose-Response Meta-Analysis (PMID 39552387)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "Li et al., Clin Interv Aging 2026 — 25(OH)D & Post-Stroke PSD/Falls (PMID 42542873)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42542873/"
    },
    {
      "label": "Chang et al., Clin Pharmacokinet 2014 — CYP2C19 & Escitalopram (PMID 25154506)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25154506/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```