<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_gliclazide_modified_release | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Gliclazide (Modified Release)

### 1. Executive Classification
- **Verdict / Interaction Type:** `NEUTRAL`
- **Severity:** `1 / 4` (no known direct adverse PK or PD interaction)
- **Regulatory & Direct-Evidence Status:** Targeted PubMed searches (`gliclazide AND ("vitamin D" OR cholecalciferol)`) yielded **zero** human interaction trials, PK studies, or relevant adverse case reports (the sole hit was an unrelated glucagonoma-associated cardiomyopathy report, excluded). Major screening databases (e.g., Drugs.com) and EU/UK SmPCs for gliclazide modified release (MR) list no known interaction with cholecalciferol.

### 2. Pharmacokinetic Evaluation (Non-Overlapping Pathways)
- **Gliclazide MR Clearance:** Human pharmacogenetic and PBPK studies show gliclazide (including the 30 mg MR tablet) is cleared primarily by hepatic **CYP2C19** and **CYP2C9**, with **OATP1B1** uptake noted in vitro. In healthy Chinese volunteers taking gliclazide MR 30 mg (PMID 17298483), CYP2C19 poor metabolizers showed a **3.4-fold higher AUC0-∞** (95% CI 2.5–4.7; P < 0.01), while CYP2C9*1/*3 and *1/*13 carriers did not differ significantly in the single-dose arm. In a 2023 Korean single-dose 80 mg study (PMID 37097441), two defective CYP2C9/CYP2C19 alleles raised AUC0-∞ **2.34-fold** (57.1% lower CL/F) without significant acute glucose/insulin shifts. PBPK modeling verified clinically (PMID 34063566) illustrates CYP2C19 inhibition with **omeprazole**, predicting 1.4–1.6-fold higher gliclazide AUC after 5 days of 20 mg omeprazole outside poor metabolizers.
- **Vitamin D3 Disposition:** Cholecalciferol undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation; known drug-interaction liability centers on **CYP3A4** and calcium homeostasis. A systematic review of **109 human drug–vitamin D reports** (PMID 23307906, mostly class C/D) reported lower **atorvastatin** levels during vitamin D supplementation and **hypercalcemia** with vitamin D + calcium + **thiazide diuretics** (elderly, renal impairment, hyperparathyroidism). No sulfonylurea interaction was identified.
- **Absorption & Matrix:** No chelation, pH conflict, or hydrophilic MR matrix interference is known between oral vitamin D3 and breakfast gliclazide MR.

### 3. Pharmacodynamic Evaluation (Modest Indirect Glycemic Signal)
Why `NEUTRAL` rather than `SYNERGY` or `CAUTION`?
- **Chen et al., 2024 (PMID 39355942):** Meta-analysis of **39 RCTs (n = 2,982 T2D adults)** reported modest reductions in fasting glucose (**−0.49 mmol/L**, 95% CI −0.69 to −0.28), HbA1c (**−0.30%**, −0.43 to −0.18), HOMA-IR (**−0.39**, −0.64 to −0.14), and fasting insulin (**−1.31 μIU/mL**, −2.06 to −0.56), stronger in baseline vitamin D deficiency, overweight, or HbA1c ≥ 8%.
- **Probosari et al., 2025 (PMID 40806075):** Meta-analysis of **9 trials** noted 12-week HbA1c MD **−0.30%** (−0.54 to −0.06), insulin MD **−3.59**, hs-CRP **−2.51**, and 24-week HOMA-IR MD **−0.38**, emphasizing effects are **modest and may diminish over time** (3/9 trials had potential risk of bias).
- **Cojic et al., 2021 (PMID 34489860):** 6-month RCT in **130 T2D patients on metformin** showed improved HbA1c at 3 and 6 months without significant HOMA-IR change.
- Because **no RCT isolated vitamin D3 + gliclazide MR**, and pooled fasting insulin *declined* rather than mimicking sulfonylurea hyperinsulinemia, neither pair-specific `SYNERGY` nor a hypoglycemia `CAUTION` alarm is supported.

### 4. Safety Ceiling & Clinical Discussion Points
- **EFSA Adult UL (PMID 37560437, 2023):** Tolerable upper intake level is **100 µg VDE/day (4,000 IU/day)** for adults (including pregnant/lactating women) and ages 11–17, derived from a 250 µg/day LOAEL based on persistent **hypercalciuria**.
- **Physician/Pharmacist Framing Only:** Because gliclazide MR is a prescription sulfonylurea with intrinsic hypoglycemia risk, review any vitamin D3 supplementation—particularly with thiazides, calcium, atorvastatin, CYP2C19 inhibitors, or renal impairment—with the prescriber or pharmacist alongside routine 25(OH)D, calcium, renal, and glycemic monitoring.

```json
{
  "id": "vitamin_d3_plus_gliclazide_modified_release",
  "pair_a": "Vitamin D3",
  "pair_b": "Gliclazide (Modified Release)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Gliclazide (libération modifiée)",
  "name_en": "Vitamin D3 + Gliclazide (Modified Release)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe connue ; effets glycémiques indirects modestes à encadrer avec le médecin ou le pharmacien.",
  "subtitle_en": "No known direct pharmacokinetic interaction; modest indirect glycemic effects warrant routine physician or pharmacist oversight.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou clinique directe n'est documentée entre la vitamine D3 (cholécalciférol) et le gliclazide à libération modifiée (LM). Les bases de référence (ex. Drugs.com) et les RCP du gliclazide LM ne signalent aucun conflit connu. Des méta-analyses d'essais randomisés observent toutefois une baisse modeste de la glycémie à jeun et de l'HbA1c sous vitamine D dans le diabète de type 2, surtout en cas de carence initiale, sans preuve d'une synergie spécifique avec le gliclazide LM ni de signal d'hypoglycémie dédié. La gestion du gliclazide (sur ordonnance) et de toute supplémentation relève strictement d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no direct pharmacokinetic or clinically established adverse interaction is documented between vitamin D3 (cholecalciferol) and gliclazide modified release (MR). Major interaction checkers (e.g., Drugs.com) and EU/UK SmPCs for gliclazide MR report no known conflict. Meta-analyses of randomized trials note modest reductions in fasting glucose and HbA1c with vitamin D in type 2 diabetes, mainly in baseline deficiency, but no trial has tested vitamin D3 specifically with gliclazide MR or shown a dedicated hypoglycemia signal. Because gliclazide MR is a prescription sulfonylurea, any supplementation decision and glycemic follow-up belong strictly in discussion with a physician or pharmacist.",
  "mechanism_fr": "Les voies métaboliques des deux composés se chevauchent très peu. Chez l'humain, le gliclazide (y compris LM) est surtout métabolisé par CYP2C19 et CYP2C9, avec un rôle décrit du transporteur OATP1B1 ; son exposition varie nettement selon le génotype CYP2C19/CYP2C9 et les inhibiteurs de CYP2C19 (ex. oméprazole). À l'inverse, les interactions documentées de la vitamine D3 impliquent surtout CYP3A4 (ex. atorvastatine) et l'équilibre calcique (diurétiques thiazidiques avec calcium). Aucune chélation, interférence avec la matrice à libération modifiée ni modulation clinique de CYP2C9/CYP2C19 par le cholécalciférol n'est établie. Sur le plan pharmacodynamique, corriger une carence en 25(OH)D peut légèrement améliorer la sensibilité à l'insuline.",
  "mechanism_en": "Metabolic pathways for the two agents do not meaningfully overlap. In humans, gliclazide (including MR) undergoes hepatic clearance primarily via CYP2C19 and CYP2C9, with hepatic uptake also involving OATP1B1; systemic exposure shifts substantially with CYP2C19/CYP2C9 genotypes and CYP2C19 inhibitors such as omeprazole. By contrast, human drug-vitamin D interaction concerns center on CYP3A4-related clearance (e.g., atorvastatin) and calcium balance (e.g., thiazide diuretics with calcium supplements). No chelation, interference with the hydrophilic modified-release matrix, or clinically established CYP2C9/CYP2C19 induction or inhibition by cholecalciferol is documented. Pharmacodynamically, correcting 25(OH)D deficiency may modestly improve insulin sensitivity, creating a mild indirect glycemic effect rather than a direct receptor-level synergy with the sulfonylurea.",
  "clinical_evidence_fr": "Aucun essai clinique, étude pharmacocinétique ni cas publié sur PubMed n'évalue directement l'association vitamine D3 + gliclazide LM. Une revue systématique de 109 rapports d'interactions médicaments-vitamine D ne signale pas de conflit établi avec les sulfamides (contrairement à l'atorvastatine ou aux thiazidiques + calcium). Indirectement, une méta-analyse de 2024 (39 essais, n = 2 982 DT2) observe de modestes baisses de la glycémie à jeun (-0,49 mmol/L), de l'HbA1c (-0,30 %), du HOMA-IR (-0,39) et de l'insulinémie à jeun (-1,31 µUI/mL), surtout en cas de carence initiale ou d'HbA1c ≥ 8 %. Une méta-analyse de 2025 (9 études) juge ces effets modestes et potentiellement transitoires. L'EFSA (2023) fixe la limite supérieure adulte à 100 µg/jour (4 000 UI/jour) selon l'hypercalciurie.",
  "clinical_evidence_en": "No clinical trial, pharmacokinetic study, or documented interaction report in PubMed directly evaluates vitamin D3 combined with gliclazide MR. A systematic review of 109 human drug-vitamin D reports flags atorvastatin and thiazide plus calcium hypercalcemia risk, but identifies no sulfonylurea interaction. Indirectly, a 2024 meta-analysis (39 RCTs, n = 2,982 T2D adults) found modest reductions in fasting glucose (-0.49 mmol/L), HbA1c (-0.30%), HOMA-IR (-0.39), and fasting insulin (-1.31 μIU/mL), mainly with baseline deficiency, overweight, or HbA1c ≥ 8%. A 2025 meta-analysis (9 studies) similarly noted modest effects that may diminish over time. EFSA (2023) sets the adult tolerable upper intake level at 100 µg/day (4,000 IU/day), anchored to persistent hypercalciuria.",
  "guidance_fr": "Discuter avec le médecin traitant ou le pharmacien avant d'initier ou de modifier une supplémentation en vitamine D3 en cours de traitement par gliclazide LM, notamment en présence de co-traitements (diurétiques thiazidiques, calcium, atorvastatine, inhibiteurs de CYP2C19) ou d'insuffisance rénale. Ne jamais ajuster soi-même la dose de gliclazide LM ni recourir à de fortes doses prolongées de vitamine D3 sans avis médical : la limite supérieure de sécurité européenne pour l'adulte (EFSA, 2023) est de 100 µg/jour (4 000 UI/jour) en raison du risque d'hypercalciurie et d'hypercalcémie. Un bilan biologique (25(OH)D, calcémie, fonction rénale) et le suivi glycémique habituel (autosurveillance, HbA1c) permettent à l'équipe soignante d'évaluer l'intérêt d'une correction de carence et de prévenir toute hypoglycémie liée au traitement prescrit.",
  "guidance_en": "Discuss any vitamin D3 supplementation with your prescribing physician or pharmacist before starting or changing it while taking gliclazide MR, especially with concomitant medications (thiazide diuretics, calcium supplements, atorvastatin, or CYP2C19 inhibitors) or reduced kidney function. Never self-adjust gliclazide MR or take prolonged high-dose vitamin D3 without medical supervision: EFSA's adult tolerable upper intake level (2023) is 100 µg/day (4,000 IU/day), anchored to persistent hypercalciuria and downstream hypercalcemia risk. Routine clinical monitoring selected by the care team—such as baseline 25(OH)D, serum calcium, renal function, and standard glycemic follow-up (self-monitoring and HbA1c)—supports safe deficiency correction and ensures any shifts in glucose control are reviewed promptly.",
  "pmids": [
    "39355942",
    "40806075",
    "34489860",
    "37097441",
    "17298483",
    "34063566",
    "23307906",
    "37560437"
  ],
  "refs": [
    {
      "label": "Chen W et al. (2024) — Diabetes Obes Metab: Vitamin D & glycaemic control meta-analysis (39 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39355942/"
    },
    {
      "label": "Probosari E et al. (2025) — Nutrients: Vitamin D & T2DM systematic review and meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40806075/"
    },
    {
      "label": "Zhang Y et al. (2007) — Br J Clin Pharmacol: CYP2C9/CYP2C19 & gliclazide MR pharmacokinetics",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17298483/"
    },
    {
      "label": "Kang P et al. (2023) — Arch Pharm Res: CYP2C9 & CYP2C19 impact on gliclazide PK/PD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37097441/"
    },
    {
      "label": "Robien K et al. (2013) — Nutr Clin Pract: Systematic review of drug-vitamin D interactions",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "EFSA NDA Panel (2023) — EFSA Journal: Tolerable Upper Intake Level for vitamin D (100 µg/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```