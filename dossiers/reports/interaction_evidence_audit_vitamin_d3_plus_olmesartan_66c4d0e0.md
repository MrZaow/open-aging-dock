<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_olmesartan | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Verdict: NEUTRAL (Severity 1/4)

Combining standard nutritional over-the-counter (OTC) **vitamin D3 (cholecalciferol)** with **olmesartan** monotherapy (a prescription angiotensin II receptor blocker, ARB) shows **no established pharmacokinetic interaction** and **no clinically meaningful additive blood-pressure-lowering synergy** in randomized human trials. Overall safety is favorable for routine deficiency correction, provided a physician or pharmacist confirms the exact formulation (monotherapy vs. fixed-dose combination with hydrochlorothiazide) and reviews renal and calcium status.

### Pharmacokinetic Assessment

- **Olmesartan medoxomil** is an ester prodrug rapidly bioactivated mainly via intestinal and hepatic **carboxymethylenebutenolidase (CMBL)** (PMID 23946449). Unlike losartan or irbesartan, olmesartan is **not metabolized by CYP450 enzymes** and requires no CYP-based dosage adjustments (PMID 27216792).
- **Vitamin D3 (cholecalciferol)** undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal 1α-hydroxylation (CYP27B1), and CYP24A1 catabolism. Because metabolic clearance pathways do not overlap meaningfully, no clinically significant pharmacokinetic interaction is expected between cholecalciferol and olmesartan monotherapy.

### Pharmacodynamic Rationale vs. Human Clinical Evidence

- **Theoretical RAAS link**: Active 1,25(OH)2D acts via the vitamin D receptor (VDR) as a negative regulator of renin transcription in preclinical models, raising the hypothesis of complementary renin-angiotensin-aldosterone system (RAAS) suppression alongside AT1 receptor blockade.
- **Null blood-pressure effect for OTC vitamin D3 in RCTs**:
  - **Beveridge et al. 2015** (*JAMA Intern Med*, PMID 25775274; 46 trials, n = 4,541; IPD in 27 trials, n = 3,092) found no trial-level effect on systolic BP (**0.0 mmHg**, 95% CI -0.8 to 0.8; P = 0.97) or diastolic BP (**-0.1 mmHg**, 95% CI -0.6 to 0.5; P = 0.84).
  - **Golzarand et al. 2016** (*Nutr Metab Cardiovasc Dis*, PMID 27287826; 30 RCTs, 41 arms, n = 4,744) likewise found no overall effect on SBP (**-0.68 mmHg**, 95% CI -2.19 to 0.84) or DBP (**-0.57 mmHg**, 95% CI -1.36 to 0.22). Notably, vitamin D3 combined with **calcium** modestly *elevated* SBP (**+3.64 mmHg**, 95% CI 3.15 to 4.13) and DBP (**+1.71 mmHg**, 95% CI 1.25 to 2.18).
  - **Kunutsor et al. 2014** (*Eur J Epidemiol*, PMID 24374742; 16 RCTs plus Mendelian randomization) found non-significant overall BP changes (-0.94/-0.52 mmHg), with only a minor DBP signal (-1.31 mmHg, 95% CI -2.28 to -0.34) in pre-existing cardiometabolic disease and no strong genetic causal effect.
- **Important distinction — Prescription active vitamin D analogs (calcitriol, paricalcitol) vs. OTC D3**:
  - In CKD patients on ACEi/ARB therapy (84% background RAAS blockade), active vitamin D analogs reduced residual proteinuria by **-16%** vs. **+6%** in controls (**OR 2.72**, 95% CI 1.82 to 4.07; 6 RCTs, n = 688; **de Borst et al. 2013**, PMID 23929770).
  - **Tiryaki et al. 2016** (*Ren Fail*, PMID 26707134; n = 98, 24 weeks) reported reduced urinary albumin:creatinine and angiotensinogen:creatinine ratios when Rx calcitriol (0.25 µg/day) was added to ACEi/ARB.
  - A direct clinical report (**Liu & Lv 2026**, *Am J Transl Res*, PMID 43208162; n = 203 early-stage type 2 diabetic nephropathy, olmesartan + calcitriol vs. olmesartan) observed improved renal markers and similar total adverse-reaction rates, but used **prescription calcitriol** (not OTC cholecalciferol) and the abstract does not confirm double-blind randomization. These findings must not be extrapolated to OTC vitamin D3 as proven synergy.

### Key Practical & Safety Nuances (Physician/Pharmacist Discussion)

1. **Check for fixed-dose HCTZ combinations**: Olmesartan is frequently prescribed combined with **hydrochlorothiazide (HCTZ)**. Per the NIH Office of Dietary Supplements, thiazide diuretics decrease urinary calcium excretion; adding high-dose vitamin D3 can elevate **hypercalcemia** risk, especially in older adults, impaired renal function, or hyperparathyroidism.
2. **Avoid supraphysiologic dosing & routine extra calcium**: Excess vitamin D-induced hypercalcemia may impair renal hemodynamics alongside ARBs, and calcium co-supplementation modestly raised BP in pooled RCTs (PMID 27287826).
3. **Unproven alternative claims**: Older hypotheses framing olmesartan as a VDR agonist requiring strict vitamin D avoidance (e.g., Marshall Protocol; PMID 19758226) lack RCT validation and clinical guideline endorsement. Patients should never alter olmesartan or vitamin D3 based on such protocols without consulting their physician.
4. **Medical oversight**: Frame any supplementation around documented 25(OH)D status, reviewing serum calcium, potassium, and eGFR with a physician or pharmacist—never as a substitute for antihypertensive therapy.

```json
{
  "id": "vitamin_d3_plus_olmesartan",
  "pair_a": "Vitamin D3",
  "pair_b": "Olmesartan",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Olmésartan",
  "name_en": "Vitamin D3 + Olmesartan",
  "subtitle_fr": "Aucune interaction pharmacocinétique majeure ; synergie tensionnelle non démontrée pour la D3 OTC (vigilance si association fixe HCTZ)",
  "subtitle_en": "No major pharmacokinetic interaction; additive blood pressure synergy unproven for OTC D3 (check for HCTZ combination pills)",
  "verdict_fr": "Neutre pour l'association vitamine D3 (cholécalciférol OTC) et olmésartan seul aux apports nutritionnels usuels. Aucune interaction pharmacocinétique significative n'est documentée, et les essais randomisés ne montrent pas d'effet hypotenseur additif cliniquement pertinent pour la vitamine D3 seule. Attention toutefois à ne pas confondre la vitamine D3 OTC avec les analogues actifs prescrits (calcitriol, paricalcitol), et à vérifier l'absence de diurétique thiazidique (HCTZ) dans le comprimé avant toute supplémentation, avec l'avis du médecin ou du pharmacien.",
  "verdict_en": "Neutral for OTC vitamin D3 (cholecalciferol) paired with olmesartan monotherapy at standard nutritional intakes. No clinically significant pharmacokinetic interaction is established, and randomized trials show no meaningful additive blood-pressure reduction from vitamin D3 overall. Do not extrapolate prescription active vitamin D analogs (calcitriol, paricalcitol) to OTC vitamin D3. Confirm with a physician or pharmacist whether the prescription is olmesartan alone or a fixed-dose combination containing hydrochlorothiazide (HCTZ) before supplementing.",
  "mechanism_fr": "L'olmésartan médoxomil est un promédicament activé par hydrolyse (enzyme CMBL intestinale et hépatique), sans métabolisation ni inhibition significative des cytochromes P450 (CYP). Le cholécalciférol emprunte des voies distinctes (CYP2R1/CYP27A1, CYP27B1 et CYP24A1) : aucune interférence métabolique pertinente n'est attendue avec l'olmésartan seul. Sur le plan pharmacodynamique, la forme active 1,25(OH)2D réprime la transcription du gène de la rénine via le récepteur VDR dans les modèles précliniques, créant un rationnel théorique complémentaire au blocage AT1. En clinique humaine, cet effet reste marginal avec la vitamine D3 nutritionnelle.",
  "mechanism_en": "Olmesartan medoxomil is a prodrug bioactivated by hydrolysis via intestinal and hepatic carboxymethylenebutenolidase (CMBL), with no CYP450-mediated metabolism or clinically relevant CYP inhibition. Cholecalciferol relies on distinct hydroxylation pathways (CYP2R1/CYP27A1, CYP27B1, and CYP24A1), so no meaningful metabolic drug-drug interaction is expected with olmesartan monotherapy. Pharmacodynamically, active 1,25(OH)2D downregulates renin gene transcription via the vitamin D receptor (VDR) in preclinical models, offering a theoretical complement to AT1 blockade, though human effects of nutritional D3 are minimal.",
  "clinical_evidence_fr": "Les méta-analyses d'essais randomisés sur la vitamine D (cholécalciférol) ne démontrent pas de baisse tensionnelle additive cliniquement significative : 0,0 mmHg sur la PAS (IC 95 % −0,8 à 0,8) et −0,1 mmHg sur la PAD sur 46 essais (n = 4 541 ; Beveridge 2015), et −0,68 / −0,57 mmHg sur 30 essais (n = 4 744 ; Golzarand 2016), où l'ajout de calcium augmentait même la PA (+3,64 / +1,71 mmHg). Une réduction modeste de protéinurie résiduelle est rapportée sous analogues actifs prescrits (calcitriol/paricalcitol) ajoutés aux IEC/ARA2 (−16 % vs +6 % ; de Borst 2013) et dans une cohorte olmésartan + calcitriol en néphropathie diabétique précoce (n = 203 ; tolérance comparable ; Liu 2026), mais ces données ne s'étendent pas à la D3 OTC.",
  "clinical_evidence_en": "Meta-analyses of vitamin D randomized trials show no clinically meaningful additive blood-pressure effect: SBP 0.0 mmHg (95% CI -0.8 to 0.8) and DBP -0.1 mmHg (-0.6 to 0.5) across 46 trials (n=4,541; Beveridge 2015), and SBP -0.68 / DBP -0.57 mmHg across 30 trials (n=4,744; Golzarand 2016), where adding calcium modestly raised BP (+3.64/+1.71 mmHg). Modest reductions in residual proteinuria have been reported with prescription active VDR activators (calcitriol, paricalcitol) added to ACEi/ARB (-16% vs +6%; de Borst 2013) and in one olmesartan plus calcitriol cohort in early diabetic nephropathy (n=203; similar adverse events; Liu 2026), but these Rx findings cannot be extrapolated to OTC cholecalciferol.",
  "guidance_fr": "Discussion médecin ou pharmacien recommandée pour confirmer le médicament exact (olmésartan seul vs association fixe olmésartan/hydrochlorothiazide). L'HCTZ diminue l'excrétion urinaire de calcium et peut majorer le risque d'hypercalcémie en cas de vitamine D3 à forte dose, surtout chez le sujet âgé ou en cas d'insuffisance rénale. Ne prenez pas de vitamine D3 OTC dans l'objectif de renforcer l'effet antihypertenseur et évitez l'auto-supplémentation à forte dose ou combinée au calcium sans bilan (25(OH)D, calcémie, kaliémie, créatinine/DFG). N'arrêtez ni la vitamine D3 ni l'olmésartan sur la base d'hypothèses non validées (ex. protocole de Marshall) sans avis médical.",
  "guidance_en": "Discuss with a physician or pharmacist to confirm the exact prescription (olmesartan monotherapy vs fixed-dose olmesartan/hydrochlorothiazide). Because HCTZ reduces urinary calcium excretion, high-dose vitamin D3 adds hypercalcemia risk, especially in older adults or those with impaired kidney function or hyperparathyroidism. Do not take OTC vitamin D3 expecting added blood-pressure lowering, and avoid high-dose vitamin D3 or combined calcium supplements without medical review of 25(OH)D, serum calcium, potassium, and renal function. Do not stop either agent due to unproven hypotheses (e.g., Marshall Protocol) without physician guidance.",
  "pmids": [
    "25775274",
    "27287826",
    "24374742",
    "23929770",
    "26707134",
    "43208162",
    "23946449",
    "27216792"
  ],
  "refs": [
    {
      "label": "Beveridge et al. 2015 — JAMA Intern Med (Vitamin D & BP IPD meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Golzarand et al. 2016 — Nutr Metab Cardiovasc Dis (VD3 & BP meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27287826/"
    },
    {
      "label": "de Borst et al. 2013 — J Am Soc Nephrol (Active vit D & proteinuria)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23929770/"
    },
    {
      "label": "Liu & Lv 2026 — Am J Transl Res (Olmesartan + calcitriol in early T2DN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43208162/"
    },
    {
      "label": "Ishizuka et al. 2013 — Drug Metab Dispos (Olmesartan CMBL bioactivation)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23946449/"
    },
    {
      "label": "Yang et al. 2016 — Curr Drug Metab (ARBs & CYP450 interactions)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27216792/"
    }
  ]
}
```