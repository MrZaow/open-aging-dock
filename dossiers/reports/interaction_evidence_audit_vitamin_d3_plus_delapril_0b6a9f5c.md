<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_delapril | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Evidence Audit: Vitamin D3 + Delapril

## Verdict: NEUTRAL (Severity 1/4)

No direct human pharmacokinetic or clinical interaction studies were found for **Vitamin D3 (cholecalciferol) + Delapril** in PubMed/EuropePMC. Based on delapril's metabolic disposition and class-level randomized controlled trial (RCT) evidence for vitamin D3 alongside renin-angiotensin-aldosterone system (RAAS) inhibitors, standard physiological vitamin D3 supplementation carries **no established direct interaction** with delapril monotherapy.

## 1. Pharmacokinetic Assessment
- **Delapril activation & disposition:** Delapril is a lipophilic, nonsulfhydryl ACE inhibitor prodrug offering sustained 24-hour blood-pressure control and lower cough rates compared with captopril or enalapril (`PMID 23469905`). After oral dosing (30 mg) in hypertensive patients, delapril undergoes de-esterification to two active metabolites: **delapril diacid** (Cmax 635 ng/mL, t1/2 1.21 h, AUC 1859 ng·h/mL) and **5-hydroxy delapril diacid** (Cmax 229 ng/mL, t1/2 1.40 h, AUC 948 ng·h/mL), from a rapidly cleared parent prodrug (t1/2 0.30 h) (`PMID 3802709`).
- **Low PK conflict potential:** Because delapril activation proceeds via ester hydrolysis (de-esterification) rather than cytochrome P450 activation, no clinically relevant PK competition is expected with cholecalciferol's hepatic/renal activation cascade or intestinal absorption.

## 2. Pharmacodynamic Assessment
- **RAAS crosstalk vs clinical reality:** Preclinical data indicate vitamin D negatively regulates renin expression and modulates the RAAS axis (`PMID 40439183`). However, human evidence does **not** establish reliable antihypertensive synergy:
  - **Beveridge et al. (2015, `PMID 25775274`)**: Systematic review and individual-patient-data (IPD) meta-analysis of **46 RCTs (n = 4,541)**; IPD from **27 trials (n = 3,092)**. Trial-level effect: SBP **0.0 mmHg** (95% CI -0.8 to 0.8; P = 0.97) and DBP **-0.1 mmHg** (95% CI -0.6 to 0.5; P = 0.84). IPD effect: SBP **-0.5 mmHg** (95% CI -1.3 to 0.4; P = 0.27) and DBP **0.2 mmHg** (95% CI -0.3 to 0.7; P = 0.38). No baseline subgroup predicted response.
  - **Qi et al. (2017, `PMID 27866065`)**: Meta-analysis of **8 non-CKD RCTs (n = 917, >3 months)** showing a small pooled SBP reduction of **-1.964 mmHg** (95% CI -3.566 to -0.362; P = 0.016), non-significant versus placebo, non-dose-dependent, and no DBP effect (SMD -0.087; P = 0.155). Authors conclude vitamin D is **not an antihypertensive agent**.
  - **Zhao et al. (2014, `PMID 25146624`)**: Meta-analysis of **20 RCTs (n = 1,497)** in diabetic nephropathy showing reduced 24-h proteinuria (**WMD -0.44**, 95% CI -0.54 to -0.34; P < 0.00001) and UACR (**SMD -0.29**, 95% CI -0.48 to -0.10; P = 0.003) independently of BP and HbA1c, **without increasing adverse events (including BP fluctuations) even alongside ACEi/ARBs**. Note that trial quality was limited and this does not prove delapril-specific synergy.

## 3. Indirect Safety Caveats (Not Direct Synergy/Toxicity)
- **High-dose/unregulated vitamin D3 toxicity:** Growing availability of high-dose, unregulated vitamin D formulations has driven rising cases of vitamin D toxicity, presenting from asymptomatic hypercalcemia to acute life-threatening complications (`PMID 32255467`). Severe hypercalcemia can precipitate dehydration and acute kidney injury, which indirectly heightens risk during ACE inhibitor therapy.
- **RAAS-inhibitor hyperkalemia vulnerability:** RAAS inhibitors predispose to hyperkalemia—particularly in older adults, acute illness, or chronic kidney disease (`PMID 43030861`).
- **Fixed-dose combination check:** Clinicians and pharmacists should verify whether delapril is prescribed alone or co-formulated with the thiazide-like diuretic **indapamide**, as thiazide-class diuretics alter renal calcium handling and increase clinical vigilance around concomitant vitamin D intake.

## 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Patients taking prescription delapril should discuss any OTC vitamin D3 supplement—dose, formulation quality, and comorbidities—with their prescribing physician or pharmacist. No personal dosing recommendations are provided here. Baseline and follow-up laboratory review (25(OH)D, serum calcium, renal function, and potassium) may be appropriate in older adults, CKD, or patients taking high-dose vitamin D or combination antihypertensive products.

## 5. Evidence Gaps & Verification Note
- Zero direct human trials exist specifically for **Vitamin D3 + Delapril**; class extrapolation applies.
- All 8 cited PMIDs (`25775274`, `27866065`, `25146624`, `3802709`, `23469905`, `40439183`, `32255467`, `43030861`) were live-verified via NCBI PubMed `esummary.fcgi` in this audit session.

```json
{
  "id": "vitamin_d3_plus_delapril",
  "pair_a": "Vitamin D3",
  "pair_b": "Delapril",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 (cholécalciférol) + Délapril",
  "name_en": "Vitamin D3 (Cholecalciferol) + Delapril",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe établie ; absence de synergie tensionnelle démontrée aux doses usuelles.",
  "subtitle_en": "No established direct pharmacokinetic interaction; no proven blood-pressure synergy at standard doses.",
  "verdict_fr": "Association globalement neutre (sévérité 1/4) aux doses usuelles en vente libre de vitamine D3. Aucune étude clinique directe ni interaction pharmacocinétique majeure n'a été identifiée entre le cholécalciférol et le délapril. Malgré une régulation négative expérimentale de la rénine par la vitamine D, les méta-analyses d'essais randomisés ne confirment pas d'effet antihypertenseur additif cliniquement significatif. Toutefois, tout ajout ou maintien de vitamine D3 avec un inhibiteur de l'enzyme de conversion sur ordonnance doit être discuté avec le médecin ou le pharmacien, notamment pour écarter un surdosage hypercalcémiant ou une association fixe contenant de l'indapamide.",
  "verdict_en": "Overall neutral interaction profile (severity 1/4) at standard over-the-counter vitamin D3 intakes. No direct clinical interaction study or major pharmacokinetic conflict has been established between cholecalciferol and delapril. Although vitamin D can downregulate renin experimentally, randomized-trial meta-analyses do not confirm a clinically meaningful additive blood-pressure reduction. Because delapril is a prescription ACE inhibitor, any concurrent vitamin D3 supplementation should still be discussed with a physician or pharmacist—particularly to avoid unregulated megadoses linked to hypercalcemia and to check whether delapril is prescribed as a fixed-dose combination with indapamide.",
  "mechanism_fr": "Les voies métaboliques principales divergent : le délapril est une prodrogue ester hydrolysée (hydrolyse ester) en métabolites actifs, le délapril diacide (t1/2 ~1,21 h) et le 5-hydroxy-délapril diacide (t1/2 ~1,40 h), à partir d'une molécule mère brève (t1/2 ~0,30 h) [PMID 3802709]. Il n'existe donc pas de compétition démontrée sur l'activation estérase ni sur les cytochromes hépatiques ou rénaux d'activation de la vitamine D3 (cholécalciférol). Sur le plan pharmacodynamique, la vitamine D module négativement le système rénine-angiotensine-aldostérone (SRAA) dans des modèles mécanistiques [PMID 40439183], mais la transposition clinique humaine reste discordante. Indirectement, une intoxication à la vitamine D peut provoquer une hypercalcémie et des complications rénales aiguës [PMID 32255467] susceptibles d'aggraver le risque d'hyperkaliémie connu sous inhibiteurs du SRAA [PMID 43030861].",
  "mechanism_en": "Primary metabolic pathways are largely distinct: delapril is an ester prodrug activated via de-esterification (ester hydrolysis) into two active metabolites—delapril diacid (t1/2 ~1.21 h) and 5-hydroxy delapril diacid (t1/2 ~1.40 h)—from a short-lived parent molecule (t1/2 ~0.30 h) [PMID 3802709]. No clinically relevant competition is expected for esterase activation, absorption, or the hepatic/renal activation pathway of vitamin D3. Pharmacodynamically, active vitamin D acts as a negative regulator of the renin-angiotensin-aldosterone system (RAAS) in preclinical models [PMID 40439183], yet human translation remains inconsistent. Indirectly, excessive vitamin D toxicity can trigger hypercalcemia and serious systemic complications [PMID 32255467], which could worsen renal vulnerability and compound the baseline hyperkalemia risk associated with RAAS inhibitors in older adults or chronic kidney disease [PMID 43030861].",
  "clinical_evidence_fr": "La recherche directe PubMed ne retrouve aucun essai clinique évaluant spécifiquement le couple vitamine D3 + délapril. Les données reposent donc sur les preuves de classe. Une méta-analyse sur données individuelles (46 ECR, n = 4 541 ; IPD 27 essais, n = 3 092) conclut à l'absence d'effet tensionnel de la vitamine D : PAS 0,0 mmHg (IC 95 % -0,8 à 0,8 ; P = 0,97) et PAD -0,1 mmHg (IC 95 % -0,6 à 0,5 ; P = 0,84) [PMID 25775274]. Chez des sujets sans MRC (8 ECR, n = 917), une baisse modeste de PAS (-1,964 mmHg ; P = 0,016) n'était ni dose-dépendante ni significative face au placebo [PMID 27866065]. Dans la néphropathie diabétique (20 ECR, n = 1 497), la vitamine D3 réduisait la protéinurie (WMD -0,44) et le ratio albumine/créatinine (SMD -0,29) sans augmenter les effets indésirables, y compris avec des IEC/ARA2, mais sans effet tensionnel significatif [PMID 25146624].",
  "clinical_evidence_en": "Direct PubMed searches identify zero human trials testing vitamin D3 specifically with delapril; assessment relies on class-level evidence. A landmark individual-patient-data meta-analysis (46 RCTs, n = 4,541; IPD from 27 trials, n = 3,092) found no blood-pressure lowering with vitamin D: trial-level SBP 0.0 mmHg (95% CI -0.8 to 0.8; P = 0.97) and DBP -0.1 mmHg (95% CI -0.6 to 0.5; P = 0.84) [PMID 25775274]. Across 8 non-CKD RCTs (n = 917), a slight SBP change (-1.964 mmHg; P = 0.016) was non-dose-dependent and non-significant versus placebo [PMID 27866065]. In diabetic nephropathy (20 RCTs, n = 1,497), vitamin D3 lowered 24-h proteinuria (WMD -0.44) and UACR (SMD -0.29) independently of blood pressure without increasing adverse events—including alongside ACEi/ARBs—though higher-quality RCTs remain limited [PMID 25146624].",
  "guidance_fr": "Aucun ajustement ni espacement de prise spécifique n'est généralement requis entre une supplémentation standard en vitamine D3 et le délapril seul, mais toute décision relève strictement d'un échange avec le médecin prescripteur ou le pharmacien. La vitamine D3 ne remplace jamais un antihypertenseur. Signalez toute supplémentation (en particulier si elle est fortement dosée ou non réglementée) afin de prévenir une toxicité vitaminique D [PMID 32255467]. Vérifiez si le traitement contient une association fixe délapril + indapamide (diurétique apparenté thiazidique), qui augmente l'attention portée à la calcémie. Chez le sujet âgé ou insuffisant rénal chronique, discutez d'un suivi biologique adapté (25-OH-D, calcémie, créatinine/DFG, kaliémie) [PMID 43030861] et consultez rapidement en cas de soif intense, nausées, faiblesse musculaire ou malaise.",
  "guidance_en": "No routine dose adjustment or timing separation is typically noted between standard vitamin D3 supplementation and delapril monotherapy; however, all treatment decisions belong strictly to a discussion with your prescribing physician or pharmacist. Vitamin D3 should never replace prescribed antihypertensive therapy. Disclose all OTC or high-dose unregulated vitamin D products to prevent vitamin D toxicity and hypercalcemia [PMID 32255467]. Confirm whether delapril is dispensed alone or in a fixed-dose combination with the thiazide-like diuretic indapamide, where calcium monitoring warrants extra clinical attention. In older adults or patients with chronic kidney disease, ask your clinician whether periodic checks of 25(OH)D, serum calcium, renal function, and potassium are appropriate [PMID 43030861], and seek prompt evaluation for persistent nausea, thirst, weakness, or dizziness.",
  "pmids": [
    "25775274",
    "27866065",
    "25146624",
    "3802709",
    "23469905",
    "40439183",
    "32255467",
    "43030861"
  ],
  "refs": [
    {
      "label": "Beveridge et al. (2015) — Vitamin D & BP IPD Meta-Analysis (JAMA Intern Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Zhao et al. (2014) — Vitamin D3 in Diabetic Nephropathy & ACEi/ARB (Chin Med J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25146624/"
    },
    {
      "label": "Qi et al. (2017) — Vitamin D & Hypertension in Non-CKD (Int J Cardiol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27866065/"
    },
    {
      "label": "Shionoiri et al. (1987) — Delapril Human PK & De-esterification (Clin Pharmacol Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3802709/"
    },
    {
      "label": "Loh et al. (2025) — Vitamin D, RAAS & Hypertension Review (J Hypertens)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40439183/"
    },
    {
      "label": "Brici et al. (2026) — Drug-Induced Electrolyte Disturbances & RAASi (J Clin Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43030861/"
    }
  ]
}
```