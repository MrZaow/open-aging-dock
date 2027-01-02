<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_enalapril | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 (Cholecalciferol) + Enalapril

**Verdict:** `NEUTRAL` (Severity: `1` — benign/no established direct interaction at standard nutritional doses)  
**Interaction class:** OTC × Rx (fat-soluble secosteroid vitamin × ACE inhibitor prodrug)

### 1. Pharmacokinetic Assessment (No Direct Interaction)
- **Enalapril** is an oral prodrug activated via hepatic/serum esterase hydrolysis to **enalaprilat** and eliminated predominantly unchanged by renal excretion; it does not meaningfully rely on hepatic CYP450, UGT, or P-glycoprotein pathways.
- **Vitamin D3 (cholecalciferol)** undergoes intestinal absorption with dietary fat, hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal 1α-hydroxylation (CYP27B1) to calcitriol, and catabolism via CYP24A1/CYP3A4.
- **Conclusion:** No shared metabolic enzyme inhibition/induction, transporter conflict, or gastrointestinal chelation/absorption interference occurs between these agents.

### 2. Pharmacodynamic & Clinical Evidence Review
- **Blood pressure (null synergy):** Although Mendelian randomization linked genetically higher 25(OH)D to modestly lower blood pressure (Vimaleswaran et al., *Lancet Diabetes Endocrinol* 2014, n=146,581; -0.10 mm Hg SBP per allele, p=0.0498, PMID 24974252) and short-term cholecalciferol suppressed circulating RAAS markers (Carrara et al., *J Hypertens* 2016, n=33, 50,000 IU/week for 8 weeks; lower PRA, renin, and angiotensin II without BP change, PMID 27648718), definitive trial synthesis is null. The individual-patient-data meta-analysis by Beveridge et al. (*JAMA Intern Med* 2015, 46 RCTs, n=4,541; IPD 27 RCTs, n=3,092, PMID 25775274) found no effect on office SBP (0.0 mm Hg; 95% CI -0.8 to 0.8) or DBP (-0.1 mm Hg; -0.6 to 0.5), with IPD showing -0.5 mm Hg SBP (p=0.27) and +0.2 mm Hg DBP (p=0.38). In hypertensive patients during winter, Larsen et al. (*Am J Hypertens* 2012, n=112 completers, 3,000 IU/day, PMID 22854639) showed nonsignificant overall 24-h BP change (-3/-1 mm Hg, p=0.26/0.18), with central BP reduction (-7/-2 mm Hg, p=0.007/0.15) and post-hoc subgroup reductions in baseline 25(OH)D <32 ng/mL (-4/-3 mm Hg, p=0.05/0.01).
- **Albuminuria / renal protection (uncertain & analog-driven):** The multinational VITAL RCT (de Zeeuw et al., *Lancet* 2010, n=281 with T2D nephropathy on ACEi/ARB, PMID 21055801) tested *paricalcitol* (a prescription selective VDR analog, not OTC cholecalciferol). Combined paricalcitol (1–2 µg/day) missed the primary UACR endpoint (-15% vs placebo, p=0.071); the 2 µg/day arm showed -18% (p=0.053) with sustained reductions (-18% to -28%, p=0.014). An uncontrolled observational study of oral cholecalciferol in T2D nephropathy on RAAS blockade (Kim et al., *Kidney Int* 2011, n=49 completers, PMID 21832985) reported lower albuminuria and urinary TGF-β1 at 4 months. Directly combining **enalapril + calcitriol** versus enalapril alone in pediatric CKD (Meena et al., *Int Urol Nephrol* 2025, n=72, 6 months, PMID 40583089) yielded no statistically significant extra proteinuria reduction (60.4% vs 50.1%, p=0.48; median -1.05 vs -0.49 g/day, p=0.54).
- **Why not `SYNERGY`?** For OTC cholecalciferol specifically, additive clinical BP lowering is refuted by RCT IPD meta-analysis, and direct randomized evidence for extra proteinuria reduction on top of enalapril is negative to inconclusive.

### 3. Electrolyte, Renal Safety & EFSA Context
- Unlike thiazide diuretics (calcium retention) or potassium supplements/NSAIDs (hyperkalemia/AKI with ACEi), vitamin D3 does **not** directly promote hyperkalemia or pharmacodynamically compound ACEi-induced potassium retention.
- In both VITAL (PMID 21055801) and the direct calcitriol+enalapril RCT (PMID 40583089), hypercalcemia and adverse events were not increased relative to control (zero hypercalcemia or hyperkalemia cases in Meena et al.).
- However, chronic excessive vitamin D intake increases the risk of persistent hypercalciuria and hypercalcemia, which can stress renal function in patients taking enalapril—especially with CKD or dehydration. The **EFSA NDA Panel (2023, PMID 37560437)** set the adult Tolerable Upper Intake Level (UL) at **100 µg VDE/day (4,000 IU/day)** (ages 11–17 same; 50 µg/day for ages 1–10), based on persistent hypercalciuria (LOAEL 250 µg/day; UF 2.5).

### 4. Practical Medical Framing (Rx Co-Administration)
Because enalapril is a prescription medication, decisions on starting, combining, or adjusting vitamin D3 (particularly above maintenance intakes or in the presence of chronic kidney disease, diabetes, nephrolithiasis, or concurrent calcium/thiazide use) should be discussed with the prescribing physician or pharmacist. Routine monitoring of serum calcium, potassium, creatinine/eGFR, and 25(OH)D may be appropriate in higher-risk patients.

```json
{
  "id": "vitamin_d3_plus_enalapril",
  "pair_a": "Vitamin D3",
  "pair_b": "Enalapril",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Énalapril",
  "name_en": "Vitamin D3 + Enalapril",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe établie ; pas de synergie tensionnelle prouvée, vigilance rénale en cas de fortes doses.",
  "subtitle_en": "No established direct pharmacokinetic interaction; unproven blood pressure synergy, with renal/calcium oversight at high doses.",
  "verdict_fr": "Interaction classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ni pharmacodynamique délétère directe n’est démontrée entre la vitamine D3 (cholécalciférol) aux apports nutritionnels usuels et l’énalapril. Contrairement à l’hypothèse mécanistique liée à la rénine, les essais randomisés ne confirment pas de synergie hypotensive clinique, et les signaux antiprotéinuriques restent limités à des études observationnelles ou aux analogues actifs du récepteur VDR.",
  "verdict_en": "Rated NEUTRAL (severity 1/4): no direct adverse pharmacokinetic or pharmacodynamic interaction is established between nutritional-dose vitamin D3 (cholecalciferol) and enalapril. Despite the renin-suppression hypothesis, randomized trials do not confirm clinically meaningful antihypertensive synergy, and residual albuminuria findings remain largely restricted to observational data or active prescription VDR analogs.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l’énalapril est une prodrogue hydrolysée par des estérases en énalaprilate puis éliminée par voie rénale sans dépendance majeure aux cytochromes P450, à la P-gp ou à l’UGT ; le cholécalciférol est absorbé avec les lipides, activé via CYP2R1/CYP27B1 et catabolisé par CYP24A1/CYP3A4. Il n’existe donc ni conflit enzymatique ni chélation intestinale. Sur le plan pharmacodynamique, la vitamine D peut freiner la transcription de la rénine, mais ne renforce pas directement l’hyperkaliémie liée aux IEC ni la rétention calcique (contrairement aux diurétiques thiazidiques). En revanche, un excès chronique de vitamine D peut induire une hypercalciurie ou une hypercalcémie susceptible de fragiliser le rein.",
  "mechanism_en": "Pharmacokinetically, enalapril is a prodrug hydrolyzed by esterases to enalaprilat and cleared predominantly unchanged by the kidneys, with minimal CYP450, UGT, or P-gp involvement; cholecalciferol is fat-absorbed, activated via CYP2R1/CYP27B1, and catabolized by CYP24A1/CYP3A4. No metabolic clash, transporter competition, or gut chelation occurs. Pharmacodynamically, vitamin D signaling can downregulate renin transcription, yet it does not directly compound ACE-inhibitor-related potassium retention or cause thiazide-like calcium retention. Chronic vitamin D excess can, however, trigger hypercalciuria or hypercalcemia, indirectly stressing renal function.",
  "clinical_evidence_fr": "La méta-analyse sur données individuelles de Beveridge et al. (2015, 46 essais, n=4 541 ; IPD 27 essais, n=3 092, PMID 25775274) montre un effet nul sur la pression artérielle (PAS 0,0 mm Hg ; IC95% -0,8 à 0,8), malgré un signal de randomisation mendélienne modeste (PMID 24974252) et une baisse des marqueurs du SRAA sous 50 000 UI/semaine sans effet tensionnel (Carrara 2016, PMID 27648718). Un essai hivernal (3 000 UI/j, n=112, PMID 22854639) reste non significatif sur la MAPA 24 h (-3/-1 mm Hg). Concernant la protéinurie, l’étude VITAL sous paricalcitol (analogue VDR, PMID 21055801) manque son critère principal (-15 %, p=0,071) ; une étude observationnelle sous cholécalciférol (n=49, PMID 21832985) suggère une baisse d’albuminurie, mais un essai randomisé direct énalapril + calcitriol dans la MRC pédiatrique (n=72, PMID 40583089) est négatif (60,4 % vs 50,1 %, p=0,48) sans hypercalcémie ni hyperkaliémie.",
  "clinical_evidence_en": "Beveridge et al.’s 2015 meta-analysis (46 RCTs, n=4,541; IPD 27 trials, n=3,092, PMID 25775274) found no BP reduction (trial-level SBP 0.0 mm Hg, 95% CI -0.8 to 0.8), contrasting with small Mendelian randomization estimates (PMID 24974252) and RAAS biomarker drops without BP change on 50,000 IU/week (Carrara 2016, PMID 27648718). A winter RCT (3,000 IU/day, n=112, PMID 22854639) showed nonsignificant 24-h BP change (-3/-1 mm Hg). For proteinuria, the VITAL RCT using the VDR analog paricalcitol (PMID 21055801) missed its primary endpoint (-15%, p=0.071); an observational cholecalciferol cohort (n=49, PMID 21832985) noted lower albuminuria, whereas a direct pediatric CKD RCT of enalapril plus calcitriol (n=72, PMID 40583089) showed no significant added reduction (60.4% vs 50.1%, p=0.48) and no hypercalcemia or hyperkalemia.",
  "guidance_fr": "L’énalapril étant un médicament sur prescription, toute introduction ou modification d’une supplémentation en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel ici). La vitamine D3 ne remplace ni ne renforce de façon fiable le traitement antihypertenseur. Par prudence, le médecin peut recommander de rester en dessous de la limite supérieure de sécurité adulte fixée par l’EFSA à 100 µg/j (4 000 UI/j, fondée sur l’hypercalciurie persistante ; PMID 37560437) et d’envisager un suivi de la calcémie, de la kaliémie, de la créatinine/DFGe et de la 25(OH)D en cas d’insuffisance rénale chronique, de diabète, de lithiase ou de co-médication calcique ou thiazidique.",
  "guidance_en": "Because enalapril is a prescription medication, initiating or adjusting vitamin D3 supplementation should be discussed with the prescribing physician or pharmacist (not individual dosing advice). Vitamin D3 should not be relied upon to enhance blood pressure control. For general safety context, the EFSA 2023 adult Tolerable Upper Intake Level is 100 mcg/day (4,000 IU/day), anchored to persistent hypercalciuria (PMID 37560437). A clinician may decide to monitor serum calcium, potassium, creatinine/eGFR, and 25(OH)D—especially in chronic kidney disease, diabetes, kidney stone history, or concurrent calcium/thiazide use.",
  "pmids": [
    "25775274",
    "21055801",
    "40583089",
    "21832985",
    "27648718",
    "22854639",
    "24974252",
    "37560437"
  ],
  "refs": [
    {
      "label": "Beveridge LA et al., JAMA Intern Med 2015 — Vitamin D & BP IPD Meta-Analysis (PMID 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "de Zeeuw D et al., Lancet 2010 — VITAL Trial: Paricalcitol + ACEi/ARB (PMID 21055801)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21055801/"
    },
    {
      "label": "Meena J et al., Int Urol Nephrol 2025 — Calcitriol + Enalapril CKD RCT (PMID 40583089)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40583089/"
    },
    {
      "label": "Kim MJ et al., Kidney Int 2011 — Cholecalciferol + RAAS Blockade (PMID 21832985)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21832985/"
    },
    {
      "label": "Carrara D et al., J Hypertens 2016 — Cholecalciferol & RAAS Markers (PMID 27648718)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27648718/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2023 — Vitamin D Upper Intake Level 100 mcg/d (PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```