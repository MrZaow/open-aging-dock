<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_repaglinide | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit — Creatine Monohydrate + Repaglinide

**Classification:** `CAUTION` | **Severity:** `2 / 4` (Mild–Moderate clinical caution; monitoring & clinician awareness) | **Pair Type:** OTC × Rx (rapid-acting meglitinide insulin secretagogue)

### 1. Direct Evidence Search Outcome
Targeted PubMed searches (`creatine AND (repaglinide OR meglitinide OR nateglinide OR glinide)`) identified **zero direct human pharmacokinetic or pharmacodynamic interaction studies** evaluating creatine monohydrate combined with repaglinide (only one tangential SLC16 monocarboxylate transporter review mentioned both compounds separately). Evidence synthesis therefore relies on repaglinide pharmacology, creatine pharmacokinetics, randomized trials in type 2 diabetes mellitus (T2DM), and renal-biomarker meta-analyses.

### 2. Pharmacokinetic Evaluation (No Expected DDI)
- **Repaglinide (Rx):** Rapid-acting prandial insulin secretagogue (0.5–4 mg up to 30 min pre-meal in approved practice) that lowers postprandial glucose excursions by stimulating early-phase insulin release (PMID 22268393). It is primarily metabolized by **CYP2C8 and CYP3A4** and appears to be a substrate of the hepatic uptake transporter **OATP1B1** (PMID 16198658). Clinically major PK interactions occur with CYP2C8/CYP3A4 or OATP1B1 inhibitors such as cyclosporine.
- **Creatine Monohydrate (OTC):** Absorbed via active intestinal transport, distributed and trapped within skeletal muscle via creatine transporters, non-enzymatically degraded to creatinine, and excreted renally with dose-dependent nonlinear kinetics (PMID 12793840). Creatine is not known to inhibit or induce CYP2C8, CYP3A4, or OATP1B1.
- **PK Conclusion:** A clinically meaningful pharmacokinetic alteration in repaglinide exposure from creatine monohydrate is **not expected**, although formal human DDI studies have not been conducted.

### 3. Pharmacodynamic & Diagnostic Considerations
1. **Additive Glycemic-Lowering Potential (Primarily with Exercise):**
   - In a 12-week double-blind RCT in T2DM patients enrolled in exercise training (n = 25 analyzed; creatine 5 g/day vs placebo), creatine reduced **HbA1c** versus placebo (difference **−1.1%**, 95% CI −1.9% to −0.4%, *p* = 0.004) and lowered meal-tolerance glucose AUC (*p* = 0.05), associated with increased skeletal-muscle **GLUT-4 translocation**; insulin, C-peptide, and reported adverse effects did not differ between groups (PMID 20881878).
   - Systematic review synthesis cautions that glucose-lowering benefits are observed chiefly alongside exercise training, with limited standalone evidence, and **cannot be extrapolated broadly** to older, sedentary, poorly controlled, or variably medicated patients (PMID 27306768). A 2026 critical appraisal similarly highlights small trial sizes, inconsistent evidence, and lack of studies integrated with standard-of-care pharmacotherapy (PMID 41810769).
   - Because repaglinide directly drives insulin secretion and carries an intrinsic risk of **hypoglycemia** (amplified by exercise or delayed/skipped meals), any potential insulin-independent muscle glucose uptake effect warrants routine monitoring rather than assuming synergy or zero risk.
2. **Serum Creatinine / eGFR Monitoring Artifact:**
   - A 2025 systematic review and meta-analysis (21 qualitative studies; 12 studies pooled for serum creatinine, n = 177 creatine vs n = 263 control) found a **modest, transient rise in serum creatinine** (significant at ≤1 week and >12 weeks; non-significant at 1–12 weeks) attributed to metabolic turnover, with **no significant change in GFR** (PMID 41199218).
   - Consistent with this, a 12-week double-blind RCT in T2DM patients showed no deterioration in **⁵¹Cr-EDTA measured GFR**, creatinine clearance, urea, electrolytes, proteinuria, or albuminuria (PMID 20976468).
   - Clinically, unannounced creatine use during routine diabetes follow-up can falsely lower creatinine-based eGFR estimates, risking misdiagnosis of worsening diabetic kidney disease or unnecessary treatment changes.

### 4. Practical Medical-Safety Guidance (Clinician Discussion Only)
- **No self-adjustment:** Patients prescribed repaglinide should **not** alter prescription therapy independently and should review any OTC creatine plan with their **physician or pharmacist**.
- **Exercise & hypoglycemia awareness:** If a clinician approves concurrent use, disclosing initiation or discontinuation—especially alongside new exercise routines—helps guide individualized blood-glucose monitoring.
- **Laboratory interpretation:** Inform the ordering clinician and laboratory about creatine supplementation prior to kidney-function panels so any isolated serum creatinine increase is interpreted carefully (and confirmed with alternative non-creatinine renal assessment if clinically indicated).

```json
{
  "id": "creatine_monohydrate_plus_repaglinide",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Repaglinide",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Répaglinide",
  "name_en": "Creatine Monohydrate + Repaglinide",
  "subtitle_fr": "Aucune étude clinique directe ; vigilance glycémique (surtout avec l’exercice) et biais possible sur la créatininémie.",
  "subtitle_en": "No direct clinical trials; mild additive glycemic vigilance (mainly with exercise) and serum creatinine monitoring caveat.",
  "verdict_fr": "Prudence modérée (aucune contre-indication documentée). Aucune étude humaine n’a évalué directement l’association créatine monohydrate et répaglinide. Sur le plan pharmacocinétique, aucune interaction enzymatique ou via les transporteurs du répaglinide n’est attendue. En revanche, deux points justifient une vigilance clinique : un effet hypoglycémiant additif plausible lorsque la créatine accompagne un programme d’exercice (s’ajoutant à un insulinosécrétagogue à risque d’hypoglycémie), et une légère hausse transitoire de la créatininémie susceptible de fausser l’estimation du DFG lors du suivi du diabète de type 2. Parlez-en à votre médecin ou pharmacien avant toute association.",
  "verdict_en": "Moderate caution (no documented contraindication). No human study has directly evaluated combined creatine monohydrate and repaglinide use. Pharmacokinetically, no metabolic or transporter-mediated interaction affecting repaglinide exposure is expected. However, two practical factors warrant clinical vigilance: a plausible additive glucose-lowering effect when creatine is paired with structured exercise (on top of an insulin secretagogue that carries hypoglycemia risk), and a modest, transient serum creatinine elevation that can confound creatinine-based eGFR monitoring in type 2 diabetes. Discuss this combination with a physician or pharmacist before starting or stopping creatine.",
  "mechanism_fr": "Pharmacocinétique : le répaglinide est un insulinosécrétagogue prandial rapide (classe des méglitinides), métabolisé principalement par les cytochromes CYP2C8 et CYP3A4 et substrat du transporteur hépatique OATP1B1 (PMID 16198658 ; 22268393). La créatine est absorbée activement par l’intestin, captée dans le muscle squelettique par transporteurs spécifiques, dégradée en créatinine et éliminée par voie rénale (PMID 12793840). Elle n’est pas connue pour inhiber ou induire CYP2C8, CYP3A4 ou OATP1B1. Pharmacodynamie : la créatine combinée à l’exercice favorise la translocation musculaire du transporteur GLUT-4 et la captation du glucose (PMID 20881878), créant un risque théorique d’abaissement glycémique additif avec un insulinosécrétagogue. Enfin, le renouvellement métabolique de la créatine augmente légèrement la créatinine sérique sans traduire nécessairement une atteinte rénale (PMID 41199218).",
  "mechanism_en": "Pharmacokinetics: repaglinide is a rapid-acting prandial insulin secretagogue (meglitinide class) primarily metabolized by CYP2C8 and CYP3A4 and transported into hepatocytes via OATP1B1 (PMID 16198658; 22268393). Creatine undergoes active intestinal absorption, transporter-mediated skeletal muscle trapping, non-enzymatic conversion to creatinine, and renal elimination (PMID 12793840). It is not known to inhibit or induce CYP2C8, CYP3A4, or OATP1B1. Pharmacodynamics: creatine paired with exercise enhances skeletal muscle GLUT-4 translocation and glucose uptake (PMID 20881878), creating a theoretical additive glucose-lowering signal alongside an insulin secretagogue. Separately, metabolic turnover of creatine mildly raises serum creatinine without necessarily reflecting true loss of glomerular filtration (PMID 41199218).",
  "clinical_evidence_fr": "Aucun essai clinique direct n’évalue l’association créatine + répaglinide (ni méglitinides). Dans un essai randomisé de 12 semaines chez des diabétiques de type 2 suivant un entraînement physique (n = 25), la créatine (5 g/j) a réduit l’HbA1c vs placebo (−1,1 %, IC 95 % −1,9 à −0,4 % ; p = 0,004) et l’aire glycémique postprandiale (p = 0,05), sans hausse d’effets indésirables (PMID 20881878). Un essai randomisé de 12 semaines chez des diabétiques de type 2 n’a montré aucune altération de la clairance au 51Cr-EDTA ni de l’albuminurie (PMID 20976468). Une revue systématique (PMID 27306768) et une critique de 2026 (PMID 41810769) soulignent de petits effectifs, un effet surtout lié à l’exercice et l’absence d’études avec les traitements standards. Une méta-analyse de 2025 confirme une hausse modeste et transitoire de la créatininémie sans baisse du DFG (PMID 41199218).",
  "clinical_evidence_en": "No clinical drug-interaction trial directly evaluates creatine with repaglinide or other meglitinides. In a 12-week RCT in adults with type 2 diabetes undergoing exercise training (n = 25), creatine (5 g/day) lowered HbA1c versus placebo (−1.1%, 95% CI −1.9% to −0.4%; p = 0.004) and meal-tolerance glucose AUC (p = 0.05), with comparable insulin, C-peptide, and adverse events (PMID 20881878). A 12-week T2DM RCT showed no impairment in 51Cr-EDTA measured GFR, creatinine clearance, or albuminuria (PMID 20976468). However, a systematic review (PMID 27306768) and a 2026 critical appraisal (PMID 41810769) cite small samples, exercise-dependent effects, and unstudied pharmacotherapy integration. A 2025 meta-analysis confirms a modest, transient serum creatinine rise without GFR loss (PMID 41199218).",
  "guidance_fr": "Discussion préalable avec le médecin ou le pharmacien indispensable : le répaglinide étant un médicament sur ordonnance à risque d’hypoglycémie, ne modifiez jamais sa dose de votre propre initiative. Informez votre équipe soignante avant de débuter, modifier ou arrêter la créatine, en particulier si vous entreprenez un nouveau programme d’exercice physique. Un médecin pourra proposer un suivi glycémique adapté (repérage d’épisodes d’hypoglycémie) et en tenir compte lors des bilans sanguins rénaux : une hausse isolée de la créatininémie sous créatine peut résulter du métabolisme du supplément plutôt que d’une dégradation du DFG réel, et un praticien pourra décider si un marqueur alternatif ou une mesure de confirmation est nécessaire. Ce contenu est strictement informatif et ne constitue pas une recommandation posologique.",
  "guidance_en": "Physician or pharmacist discussion only: because repaglinide is a prescription insulin secretagogue with hypoglycemia risk, never adjust your prescribed dose on your own. Inform your clinician and pharmacist before starting, changing, or stopping creatine monohydrate, particularly when beginning or intensifying an exercise program. Your care team can advise whether closer blood-glucose monitoring is appropriate (watching for hypoglycemia symptoms) and account for creatine use during routine diabetes kidney checks: an isolated rise in serum creatinine may reflect supplement turnover rather than true GFR decline, and a clinician can determine whether alternative renal assessment is warranted. This entry is purely educational and provides no personal dosing guidance.",
  "pmids": [
    "20881878",
    "20976468",
    "27306768",
    "41810769",
    "41199218",
    "12793840",
    "22268393",
    "16198658"
  ],
  "refs": [
    {
      "label": "Gualano et al. 2011 — Creatine RCT in T2DM (HbA1c/GLUT-4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20881878/"
    },
    {
      "label": "Gualano et al. 2011 — Creatine & 51Cr-EDTA GFR in T2DM",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20976468/"
    },
    {
      "label": "Pinto et al. 2016 — Creatine & Glycemic Control SR",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27306768/"
    },
    {
      "label": "Naeini et al. 2025 — Creatine & Kidney Function SR/MA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
    },
    {
      "label": "Scott 2012 — Repaglinide Clinical Review (Drugs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22268393/"
    },
    {
      "label": "Kajosaari et al. 2005 — Repaglinide CYP2C8/CYP3A4/OATP1B1",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16198658/"
    }
  ]
}
```