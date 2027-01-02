<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_valsartan | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Verdict: NEUTRAL (Severity 1/4)

Combining over-the-counter **vitamin D3 (cholecalciferol)** with **valsartan** (an angiotensin II receptor blocker, ARB) monotherapy shows **no established pharmacokinetic or adverse pharmacodynamic interaction** in humans at routine supplemental intakes. Neither additive blood-pressure synergy nor systemic renin-angiotensin-aldosterone system (RAAS) suppression is confirmed by direct human randomized controlled trials (RCTs).

## Pharmacokinetic Assessment
- **Valsartan:** Minimally metabolized hepatically via a minor CYP2C9 oxidation pathway to 4-hydroxyvalsartan and predominantly eliminated unchanged; hepatic uptake involves OATP1B1/1B3. Official prescribing data indicate CYP-mediated drug interactions are unlikely because oxidation is minimal and valsartan does not clinically inhibit or induce CYP enzymes.
- **Vitamin D3 (Cholecalciferol):** Undergoes hepatic 25-hydroxylation (e.g., CYP2R1/CYP3A4) and renal 1α-hydroxylation (CYP27B1). No clinically relevant metabolic clash with valsartan is expected.

## Pharmacodynamic & Clinical Trial Evidence
1. **Direct Factorial RCT (PMID 29733445, 2018):** Double-blind, placebo-controlled trial in 81 vitamin D-insufficient postmenopausal women receiving 2 weeks of valsartan 80 mg/d, vitamin D3 70 μg/d (2,800 IU/d), both, or double placebo. Valsartan lowered diastolic blood pressure (p = 0.01) and the aldosterone/renin ratio (p < 0.001) without affecting PTH. Vitamin D3 lowered PTH (−3.4% vs +7.1% placebo, p = 0.01) but **did not alter blood pressure, cardiac conduction, renin, or aldosterone**.
2. **Systemic RAAS & Blood Pressure Trials:** In vitamin D-deficient overweight non-hypertensive adults (PMID 28033130, n = 84), 8 weeks of ergocalciferol normalized 25(OH)D without affecting kidney-specific RAS response to captopril, plasma renin activity, angiotensin II, or 24-hour ambulatory BP. A 2026 synthesis (PMID 41845476) reinforces the disconnect between preclinical RAAS suppression and null population-wide cardiovascular RCT outcomes.
3. **Renal / Antiproteinuric Nuance — Native Vitamin D3 vs. Rx Calcitriol:**
   - **Native vitamin D3 (OTC):** In a 1-month CKD pilot on maximal RAS blockade (PMID 34286472, n = 31), high-dose cholecalciferol (100,000 IU every 10 days) reduced geometric mean UACR from 99.8 to 84.7 mg/mmol (~−15%, p = 0.046) without changing BP, aldosterone, or renin, accompanied by a slight plasma phosphate increase. A systematic review of 5 diabetic kidney disease RCTs (PMID 38033482, n = 377) found proteinuria reductions in 4/5 trials but mixed BP outcomes and incomplete reporting of background RAAS inhibitors.
   - **Activated vitamin D (calcitriol, Rx only):** Two IgA nephropathy RCTs reported additive antiproteinuric benefits when adding calcitriol to valsartan (PMID 31768803, 0.5 μg/d for 24 wk: −40.2% vs −27.6% proteinuria, no significant Ca/K/eGFR shift) or maximal RAS blockers (PMID 41178795, n = 138, 0.25 μg/d for 12 mo: UPCR MD −187 mg/g, slower annual eGFR decline −0.32 vs −3.64 mL/min/1.73 m²). These prescription hormone findings **cannot be extrapolated to OTC cholecalciferol self-supplementation**.

## Safety & Electrolyte Considerations
- **Hyperkalemia:** Valsartan independently increases hyperkalemia risk via aldosterone suppression (especially with CKD, heart failure, potassium supplements, or potassium-sparing diuretics). Standard vitamin D3 does not cause hyperkalemia.
- **Hypercalcemia & Thiazide Co-Formulations:** Unlike valsartan alone, fixed-dose products combining valsartan with a thiazide diuretic (e.g., valsartan/hydrochlorothiazide) reduce renal calcium excretion and can increase hypercalcemia risk alongside high-dose vitamin D or calcium supplements.
- **Upper Intake Limits:** Adult tolerable upper intake level (UL) for vitamin D is **100 μg/day (4,000 IU/day)** without medical supervision (NIH ODS and EFSA). High loading doses or CKD carry hypercalcemia, hypercalciuria, and phosphate-elevation risks.

## Practical Clinical Guidance (Physician/Pharmacist Discussion Only)
Patients prescribed valsartan should discuss any vitamin D3 supplementation with their physician or pharmacist, confirm whether their tablet contains hydrochlorothiazide, avoid exceeding routine adult limits without medical supervision, and never alter valsartan therapy or attempt renal/BP self-management with high-dose vitamin D or active analogs without clinician-ordered laboratory monitoring (25(OH)D, serum calcium, phosphate, potassium, creatinine/eGFR).

```json
{
  "id": "vitamin_d3_plus_valsartan",
  "pair_a": "Vitamin D3",
  "pair_b": "Valsartan",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Valsartan",
  "name_en": "Vitamin D3 + Valsartan",
  "subtitle_fr": "Aucune interaction pharmacologique établie en monothérapie ; pas de synergie tensionnelle prouvée chez l’humain.",
  "subtitle_en": "No established drug interaction with monotherapy; no proven additive blood-pressure synergy in human trials.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) avec le valsartan en monothérapie. Aucune interaction pharmacocinétique ou indésirable significative n’est établie chez l’humain aux apports usuels de cholécalciférol. L’hypothèse d’un effet antihypertenseur additif via le système rénine-angiotensine-aldostérone (SRAA) n’est pas confirmée par les essais randomisés directs. Un signal antiprotéinurique additionnel existe surtout avec le calcitriol sur ordonnance, non transposable à la vitamine D3 en vente libre.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) with valsartan monotherapy. No clinically significant pharmacokinetic or adverse pharmacodynamic interaction is established in humans at routine cholecalciferol intakes. The hypothesis of additive blood-pressure lowering via renin-angiotensin-aldosterone system (RAAS) suppression is not supported by direct randomized trials. Additive antiproteinuric signals come mainly from prescription calcitriol rather than OTC vitamin D3, so self-medication is not warranted.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le valsartan subit une oxydation hépatique minime (voie mineure CYP2C9) et n’inhibe ni n’induit cliniquement les enzymes CYP ; son transport hépatique implique OATP1B1/1B3. Le cholécalciférol est hydroxylé en 25(OH)D (CYP2R1/CYP3A4) puis activé au rein (CYP27B1) : aucun chevauchement métabolique cliniquement pertinent n’est attendu. Sur le plan pharmacodynamique, la vitamine D réprime la transcription de la rénine dans les modèles animaux, mais chez l’humain cet effet reste inconstant. Le valsartan seul peut élever la kaliémie (blocage de l’aldostérone), risque non majoré par la vitamine D3 standard ; à l’inverse, l’association fixe valsartan/hydrochlorothiazide expose à une hypercalcémie si des doses élevées de vitamine D (ou du calcium) sont ajoutées.",
  "mechanism_en": "Pharmacokinetically, valsartan undergoes minimal hepatic oxidation (minor CYP2C9 pathway) and does not clinically inhibit or induce CYP enzymes; hepatic uptake involves OATP1B1/1B3. Cholecalciferol undergoes hepatic 25-hydroxylation (CYP2R1/CYP3A4) and renal activation (CYP27B1), leaving no clinically meaningful metabolic clash expected. Pharmacodynamically, vitamin D suppresses renin gene expression in preclinical models, but human systemic RAAS effects are inconsistent. Valsartan monotherapy can raise serum potassium via aldosterone blockade, a risk not driven by standard vitamin D3. However, fixed-dose combinations containing a thiazide diuretic (e.g., valsartan/hydrochlorothiazide) reduce urinary calcium excretion and can increase hypercalcemia risk with high-dose vitamin D or calcium.",
  "clinical_evidence_fr": "Dans l’essai direct en double aveugle évaluant valsartan (80 mg/j) ± cholécalciférol (70 µg/j, 2 semaines) chez 81 femmes ménopausées insuffisantes en vitamine D (PMID 29733445), la vitamine D3 a abaissé la PTH (−3,4 % vs +7,1 %, p = 0,01) sans modifier la tension artérielle, la conduction cardiaque, la rénine ni l’aldostérone. Deux essais sur vitamine D native (PMID 28033130, n = 84 ; pilote MRC PMID 34286472, n = 31) confirment l’absence d’effet sur la pression artérielle ou le SRAA systémique, malgré une baisse modeste d’albuminurie (−15 %, p = 0,046) et une légère hausse du phosphate sous fortes doses de charge dans le pilote. Les essais positifs sur la protéinurie en néphropathie à IgA (PMID 31768803 et PMID 41178795, n = 138) utilisent du calcitriol actif sur ordonnance, et non de la vitamine D3 OTC. Une revue de 2026 (PMID 41845476) souligne l’absence de bénéfice cardiovasculaire global dans les grands essais.",
  "clinical_evidence_en": "In the direct factorial RCT testing valsartan (80 mg/d) ± cholecalciferol (70 mcg/d, 2 weeks) in 81 vitamin D-insufficient postmenopausal women (PMID 29733445), vitamin D3 lowered PTH (−3.4% vs +7.1%, p = 0.01) without affecting blood pressure, cardiac conduction, renin, or aldosterone. Native vitamin D RCTs confirm no meaningful effect on systemic RAAS or blood pressure (PMID 28033130, n = 84; CKD pilot PMID 34286472, n = 31), though the high-dose pilot reduced UACR (~−15%, p = 0.046) with a slight phosphate rise. Positive antiproteinuric trials in IgA nephropathy (PMID 31768803; PMID 41178795, n = 138) tested prescription calcitriol (active 1,25(OH)2D3), not OTC vitamin D3. A systematic review of DKD trials (PMID 38033482) noted mixed BP findings, and a 2026 review (PMID 41845476) highlights the lack of population-wide cardiovascular benefit in large RCTs.",
  "guidance_fr": "Point à valider avec le médecin ou le pharmacien (médicament sur ordonnance). La vitamine D3 en vente libre peut généralement être discutée en toute sérénité avec le valsartan seul, en respectant les limites supérieures de sécurité (100 µg/j, soit 4 000 UI/j chez l’adulte hors prescription médicale ; NIH ODS et EFSA). Vérifier impérativement si le traitement contient un diurétique thiazidique (ex. valsartan/hydrochlorothiazide), qui impose une prudence accrue vis-à-vis de la calcémie. Ne jamais modifier ou substituer le valsartan ni utiliser de fortes doses de vitamine D pour viser un effet rénal ou tensionnel sans suivi biologique (25(OH)D, calcémie, phosphatémie, kaliémie, créatinine/DFGe).",
  "guidance_en": "Discuss with your physician or pharmacist (prescription drug framing only). Routine OTC vitamin D3 is generally compatible for discussion alongside valsartan monotherapy while staying within adult tolerable upper intake limits (100 mcg / 4,000 IU per day without medical supervision per NIH ODS and EFSA). Confirm whether the prescription is a fixed combination containing a thiazide diuretic (e.g., valsartan/hydrochlorothiazide), as thiazides heighten hypercalcemia risk with high-dose vitamin D or calcium. Never adjust, replace, or supplement valsartan with high-dose vitamin D or active analogs for blood pressure or kidney protection without clinician-ordered monitoring (25(OH)D, calcium, phosphate, potassium, creatinine/eGFR).",
  "pmids": [
    "29733445",
    "31768803",
    "41178795",
    "34286472",
    "28033130",
    "38033482",
    "41845476"
  ],
  "refs": [
    {
      "label": "RCT: Valsartan ± Vitamin D3 on PTH, BP, RAAS (Clin Endocrinol, 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29733445/"
    },
    {
      "label": "RCT: Valsartan + Calcitriol vs Valsartan in IgAN (Int Urol Nephrol, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31768803/"
    },
    {
      "label": "RCT: Calcitriol + RAS Blockers in IgAN (Nephrol Dial Transplant, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41178795/"
    },
    {
      "label": "Pilot RCT: Native Vitamin D & Albuminuria on RASB (Int Urol Nephrol, 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34286472/"
    },
    {
      "label": "RCT: Vitamin D on RAS Activation & 24-h BP (J Hypertens, 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28033130/"
    },
    {
      "label": "Review: Vitamin D–Cardiovascular Nexus (Nutr Metab, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41845476/"
    }
  ]
}
```