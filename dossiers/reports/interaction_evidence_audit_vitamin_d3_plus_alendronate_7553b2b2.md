<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_alendronate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

### Clinical Evidence Audit: Vitamin D3 + Alendronate (OTC × Rx)

**Classification:** `SYNERGY` | **Severity:** `1 / 4` (low interaction risk; established co-therapy with standard regulatory administration and electrolyte precautions)

#### 1. Pharmacokinetic & Metabolic Profile
- **No CYP/UGT/P-gp interaction:** Per FDA (`FOSAMAX PLUS D`) and EMA (`Fosavance` EPAR) labels, alendronate is **not metabolized** in humans and is excreted unchanged renally (not recommended if creatinine clearance < 35 mL/min). Cholecalciferol undergoes hepatic/renal hydroxylation to 25(OH)D and active calcitriol.
- **Bioequivalence:** In a randomized 2-period crossover PK study in 68 healthy volunteers (Wright et al., 2015, PMID `26843897`), a once-weekly alendronate 70 mg / vitamin D3 5,600 IU tablet was bioequivalent to separate fasting tablets for alendronate AUC₀₋∞ (GMR 1.081, 90% CI 0.935–1.249) and unadjusted vitamin D3 AUC₀₋₈₀ₕ (0.953, 90% CI 0.827–1.098) and Cₘₐₓ (0.982, 90% CI 0.854–1.130). Slight upper-bound excursions for alendronate AUC₀₋ₗₐₛₜ (1.253) and Cₘₐₓ (1.289) were deemed clinically insignificant.
- **Absorption pitfall (separate supplements):** Oral alendronate bioavailability is ~0.6% fasting and drops sharply with food, non-plain beverages, mineral water, antacids, or divalent cations such as **calcium** (often combined with OTC vitamin D3).

#### 2. Pharmacodynamic Synergy & Human RCT Evidence
- **Recker et al. (2006, PMID `16968578`):** 15-week double-blind RCT (n = 717: 682 postmenopausal women, 35 men) comparing weekly ALN 70 mg + D3 2,800 IU vs ALN alone without sun/extra vitamin D. At week 15, adjusted mean 25(OH)D was 26% higher (p < 0.001), risk of 25(OH)D < 15 ng/mL dropped 64% (11% vs 32%; RR 0.36, 95% CI 0.27–0.48), and < 9 ng/mL dropped 91% (1% vs 13%; RR 0.09). Antiresorptive markers (BSAP, NTX) were unaltered, with no hypercalcemia/hypercalciuria signal.
- **Binkley et al. (2009, PMID `19185560`):** 24-week double-blind extension comparing ALN+D2800 vs ALN+D5600. Hypercalciuria did not differ (4.2% vs 2.8%, p = 0.354), with **zero hypercalcemia**; baseline insufficiency (< 15 ng/mL) fell 92% (ALN+D5600) and 86% (ALN+D2800).
- **FOCUS-D (Ralston et al., 2011, PMID `21479913`) & Post Hoc (Roux et al., 2014, PMID `23912950`):** In osteoporotic postmenopausal women with 25(OH)D 8–20 ng/mL, weekly ALN/D5600 (n = 257) vs standard care (n = 258) cut 12-month insufficiency (11.3% vs 36.9%, p < 0.001), further suppressed turnover at 6 months (uNTX/Cr −57% vs −46%; BSAP −47% vs −40%), and improved 12-month BMD at lumbar spine (+4.9% vs +3.9%, p = 0.047) and total hip (+2.2% vs +1.4%, p = 0.035), without 1-year fall/fracture differences. In standard-care ALN users (n = 134), achieved 25(OH)D correlated with spine (r = 0.23) and femoral neck (r = 0.24) BMD gains.
- **Kim et al. (2014, PMID `24719139`):** 16-week open-label RCT (n = 268 Korean postmenopausal women): ALN/D5600 reduced 25(OH)D < 15 ng/mL to 1.47% vs 41.67% with ALN alone (OR 0.02, 95% CI 0.00–0.08, p < 0.001) and blunted PTH rise (+8.17% vs +29.98%, p = 0.0091) with similar safety.
- **Nuance (Antoniucci et al., 2009, PMID `19043656`):** FIT subanalysis (n = 1,000; 83% assigned calcium 500 mg/d + D3 250 IU/d) found baseline 25(OH)D category did not significantly alter hip/spine BMD response to alendronate (p for heterogeneity = 0.6).

#### 3. Safety Caveats & Physician/Pharmacist Discussion (Rx Framing)
- **Hypocalcemia & severe deficiency:** Pre-existing hypocalcemia is contraindicated on FDA/EMA labels; symptomatic hypocalcemia occurred 12 weeks after initiating alendronate in a patient with uncorrected 25(OH)D of 3 ng/mL (Endocr Pract 2006, PMID `16524863`). Fixed-dose ALN/D3 alone is **not** indicated to treat severe vitamin D deficiency.
- **Duplicate vitamin D3:** Verify whether prescribed alendronate already includes D3 (`Fosamax Plus D` / `Fosavance`) before adding OTC vitamin D3.
- **Administration:** Discuss fasting intake with plain water (not mineral water), remaining upright ≥ 30 minutes and until after the first food of the day, and spacing food, drinks, calcium, antacids, and other oral supplements by ≥ 30 minutes.

```json
{
  "id": "vitamin_d3_plus_alendronate",
  "pair_a": "Vitamin D3",
  "pair_b": "Alendronate",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Alendronate",
  "name_en": "Vitamin D3 + Alendronate",
  "subtitle_fr": "Association thérapeutique synergique établie (ostéoporose), sans interaction CYP, sous précautions de prise et de calcémie.",
  "subtitle_en": "Established synergistic osteoporosis combination with no CYP interaction, requiring standard dosing and calcium precautions.",
  "verdict_fr": "SYNERGIE clinique établie (risque d'interaction faible, sévérité 1/4) : la vitamine D3 (cholécalciférol) et l'alendronate sont co-formulés en comprimé hebdomadaire approuvé par la FDA (Fosamax Plus D) et l'EMA (Fosavance) pour traiter l'ostéoporose. L'association soutient le statut en 25(OH)D et limite la hausse compensatoire de PTH sans altérer l'effet antirésorptif. Deux nuances clés doivent toutefois être discutées avec le médecin ou le pharmacien : corriger toute hypocalcémie ou carence sévère avant l'initiation (les formes combinées ne traitent pas seules une carence sévère) et éviter de doubler une supplémentation D3 ou de co-ingérer du calcium, de l'eau minérale ou des aliments au même moment que l'alendronate.",
  "verdict_en": "Established clinical SYNERGY (low interaction risk, severity 1/4): vitamin D3 (cholecalciferol) and alendronate are co-formulated in FDA-approved (Fosamax Plus D) and EMA-approved (Fosavance) once-weekly tablets for osteoporosis. Co-administration supports 25(OH)D status and blunts compensatory PTH elevation without impairing antiresorptive activity. Two practical caveats require discussion with a physician or pharmacist: pre-existing hypocalcemia or severe vitamin D deficiency must be corrected before starting alendronate (fixed-dose combos alone do not treat severe deficiency), and patients should avoid duplicate vitamin D3 dosing or taking calcium, mineral water, or food alongside alendronate.",
  "mechanism_fr": "Absence d'interaction pharmacocinétique CYP/UGT/P-gp : l'alendronate n'est pas métabolisé et est éliminé sous forme inchangée par voie rénale (non recommandé si clairance de la créatinine < 35 mL/min), tandis que le cholécalciférol est hydroxylé en 25(OH)D puis en calcitriol. Un comprimé combiné 70 mg/5 600 UI s'est montré bioéquivalent aux comprimés séparés à jeun (PMID 26843897). En pharmacodynamie, la synergie est complémentaire : l'alendronate inhibe la résorption ostéoclastique et la vitamine D3 favorise l'absorption intestinale du calcium, freinant l'hyperparathyroïdie secondaire induite par l'hypocalcémie transitoire. Point d'absorption : l'alendronate a une biodisponibilité orale très faible (~0,6 %), fortement réduite par les aliments, le café, l'eau minérale et les cations (calcium souvent associé aux suppléments de D3).",
  "mechanism_en": "There is no CYP, UGT, or P-gp pharmacokinetic interaction: alendronate is not metabolized and is excreted unchanged renally (not recommended if creatinine clearance < 35 mL/min), whereas cholecalciferol undergoes hepatic/renal activation to 25(OH)D and calcitriol. A fixed-dose 70 mg/5,600 IU tablet is bioequivalent to separate fasting tablets (PMID 26843897). Pharmacodynamically, their mechanisms are complementary: alendronate suppresses osteoclast-mediated bone resorption while vitamin D3 enhances intestinal calcium absorption, attenuating compensatory PTH rises. Absorption caveat: alendronate oral bioavailability is very low (~0.6%) and sharply reduced by food, coffee, mineral water, and divalent cations such as calcium—which is frequently bundled with OTC vitamin D3 supplements.",
  "clinical_evidence_fr": "Dans un essai randomisé double aveugle de 15 semaines (n = 717, PMID 16968578), alendronate 70 mg + D3 2 800 UI/semaine a réduit de 64 % le risque de 25(OH)D < 15 ng/mL (11 % vs 32 %, RR 0,36, p < 0,001), à effet antirésorptif égal (BSAP, NTX). L'extension à 24 semaines avec 5 600 UI (PMID 19185560) n'a montré aucune hypercalcémie ni excès d'hypercalciurie (4,2 % vs 2,8 %, p = 0,354). Dans FOCUS-D (PMID 21479913), ALN/D5600 a réduit l'insuffisance en vitamine D à 12 mois (11,3 % vs 36,9 %, p < 0,001) et augmenté la DMO lombaire (+4,9 % vs +3,9 %, p = 0,047) et de hanche totale (+2,2 % vs +1,4 %, p = 0,035), cohérent avec l'analyse post-hoc (PMID 23912950) et l'essai coréen (n = 268, PMID 24719139). Nuance : dans FIT (PMID 19043656), le statut D initial n'altérait pas la DMO sous calcium/D3 ; une carence sévère non corrigée expose à l'hypocalcémie (PMID 16524863).",
  "clinical_evidence_en": "In a 15-week double-blind RCT (n = 717, PMID 16968578), weekly alendronate 70 mg + D3 2,800 IU cut 25(OH)D < 15 ng/mL risk by 64% (11% vs 32%, RR 0.36, p < 0.001) with unchanged antiresorptive markers (BSAP, NTX); a 24-week extension at 5,600 IU (PMID 19185560) showed zero hypercalcemia and similar hypercalciuria (4.2% vs 2.8%, p = 0.354). In FOCUS-D (PMID 21479913), ALN/D5600 reduced 12-month insufficiency (11.3% vs 36.9%, p < 0.001) and modestly increased spine (+4.9% vs +3.9%, p = 0.047) and hip BMD (+2.2% vs +1.4%, p = 0.035), consistent with post hoc data (PMID 23912950) and a Korean RCT (n = 268, PMID 24719139). Nuance: FIT (PMID 19043656) found baseline D status did not impair BMD gains with calcium/D3 co-therapy; uncorrected severe deficiency risks hypocalcemia (PMID 16524863).",
  "guidance_fr": "Médicament de prescription (Rx) : le choix entre comprimé combiné ou prise séparée, les doses et le suivi biologique relèvent exclusivement du médecin ou du pharmacien. Points à vérifier avec eux : (1) contrôler calcémie, fonction rénale (vigilance si ClCr < 35 mL/min) et 25(OH)D avant l'initiation afin de corriger toute hypocalcémie ou carence profonde préalable ; (2) vérifier si le comprimé prescrit contient déjà de la vitamine D3 (Fosavance / Fosamax Plus D) avant d'ajouter un complément OTC afin d'éviter un cumul excessif ; (3) prendre l'alendronate à jeun avec un grand verre d'eau plate en restant debout ou assis ≥ 30 min et jusqu'après le premier repas, en espaçant d'≥ 30 min aliments, eau minérale, calcium et autres compléments oraux.",
  "guidance_en": "Prescription medication (Rx): dosing, fixed-dose versus separate regimens, and lab monitoring must be determined strictly with a physician or pharmacist. Key points to discuss: (1) confirm normal serum calcium, kidney function (not recommended if CrCl < 35 mL/min), and baseline 25(OH)D so hypocalcemia or severe deficiency is corrected beforehand; (2) verify whether a prescribed alendronate tablet already contains vitamin D3 (Fosamax Plus D / Fosavance) before adding an OTC D3 supplement to avoid duplication; and (3) take alendronate fasting with plain water, stay upright for ≥ 30 minutes and until after the first food of the day, and separate food, mineral water, calcium, and other oral supplements by ≥ 30 minutes.",
  "pmids": [
    "16968578",
    "19185560",
    "21479913",
    "23912950",
    "24719139",
    "26843897",
    "19043656",
    "16524863"
  ],
  "refs": [
    {
      "label": "FDA/DailyMed — FOSAMAX PLUS D Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=10307e7e-9a84-4aa1-8c5c-4b209cffe4d1"
    },
    {
      "label": "EMA — Fosavance (alendronic acid / colecalciferol) EPAR",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/fosavance"
    },
    {
      "label": "PubMed 16968578 — Recker et al. (2006) 15-week ALN+D3 RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16968578/"
    },
    {
      "label": "PubMed 21479913 — Ralston et al. (2011) FOCUS-D RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21479913/"
    },
    {
      "label": "PubMed 26843897 — Wright et al. (2015) PK bioequivalence",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26843897/"
    },
    {
      "label": "PubMed 16524863 — Bisphosphonate-induced hypocalcemia (2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16524863/"
    }
  ]
}
```