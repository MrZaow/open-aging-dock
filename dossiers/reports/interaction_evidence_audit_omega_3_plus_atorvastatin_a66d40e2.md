<!-- task_key=interaction_evidence_audit:omega_3_plus_atorvastatin | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Classification: SYNERGY (Severity 1 — Benign Interaction Profile)

Co-administration of **Omega-3 fatty acids (EPA/DHA or purified EPA ethyl ester)** with **atorvastatin** represents a well-studied, pharmacodynamically complementary pairing frequently used for mixed dyslipidemia and residual hypertriglyceridemia. Importantly, clinical benefit on hard cardiovascular endpoints depends strongly on the **omega-3 formulation** studied, and all initiation, formulation, or monitoring decisions with atorvastatin require **physician or pharmacist discussion**.

### 1. Pharmacokinetic Interaction Profile (No Major DDI)
Two dedicated steady-state drug-drug interaction trials tested high-dose prescription omega-3 formulations (4 g/d) alongside maximum-dose **atorvastatin 80 mg/d** in healthy adults:
- **Prescription omega-3-acid ethyl esters (P-OM3)** (`PMID 19006470`, n = 50, 14-day crossover): steady-state AUCtau and Cmax,ss of atorvastatin and 2-hydroxyatorvastatin were comparable with and without P-OM3, with good tolerability.
- **Icosapent ethyl / purified EPA ethyl ester** (`PMID 25471740`, 30 enrolled / 26 completed): 90% CIs of geometric mean ratios for Cmax and AUC(0–24) of atorvastatin, 2-hydroxyatorvastatin, and 4-hydroxyatorvastatin remained within standard bioequivalence bounds (0.80–1.25).

Collectively, high-dose omega-3 therapy does not produce clinically relevant steady-state accumulation or loss of atorvastatin exposure.

### 2. Pharmacodynamic Synergy & Direct Atorvastatin Lipid Trials
Atorvastatin lowers LDL-C primarily via HMG-CoA reductase inhibition, whereas marine omega-3 fatty acids target triglyceride-rich lipoproteins:
- **ATOMEGA phase III RCT** (`PMID 31237134`, n = 200 adults with TG 200–499 mg/dL, LDL-C < 110 mg/dL): omega-3 fatty acids 4 g/d plus atorvastatin 20 mg vs atorvastatin 20 mg plus placebo over 8 weeks produced significantly larger reductions in **TG (-29.8% vs +3.6%, P < 0.001)** and **non-HDL-C (-10.1% vs +4.9%, P < 0.001)**, with more participants reaching TG < 200 mg/dL (62.9% vs 22.3%, P < 0.001) and no difference in adverse event rates.
- **Small dense LDL subclass RCT** (`PMID 36050695`, n = 44 on stable statin therapy > 8 weeks): 4 g/d EPA+DHA ethyl esters (3 g EPA + 1 g DHA) vs olive oil for 8 weeks significantly reduced **LDL III (-67.5% vs 0%, P < 0.001)**, **TG (-21.5% vs +6.2%, P < 0.001)**, **VLDL-C (-36.9% vs +4.0%, P < 0.001)**, **non-HDL-C (-9.5% vs +4.7%, P < 0.01)**, and **total cholesterol (-6.6% vs +2.1%, P < 0.001)** in the atorvastatin comparison.

### 3. Cardiovascular Outcomes: Purified EPA vs EPA+DHA
- **REDUCE-IT** (`PMID 30415628`, n = 8,179 statin-treated patients, TG 135–499 mg/dL, median 4.9 years): **icosapent ethyl 4 g/d** vs placebo significantly reduced the primary composite MACE endpoint (**17.2% vs 22.0%; HR 0.75, 95% CI 0.68–0.83, P < 0.001**), the key secondary endpoint (**11.2% vs 14.8%; HR 0.74, 95% CI 0.65–0.83, P < 0.001**), and cardiovascular death (**4.3% vs 5.2%; HR 0.80, 95% CI 0.66–0.98, P = 0.03**).
- **STRENGTH** (`PMID 33190147`, n = 13,078 statin-treated high-CV-risk patients): **EPA+DHA carboxylic acids 4 g/d** vs corn oil was stopped early for futility with **no MACE difference (12.0% vs 12.2%; HR 0.99, 95% CI 0.90–1.09, P = 0.84)** and higher gastrointestinal adverse events (**24.7% vs 14.7%**).

These divergent trials underscore that cardiovascular outcome synergy cannot be generalized from prescription purified EPA to mixed EPA+DHA supplements.

### 4. Safety Signals Requiring Clinical Context
- **Atrial fibrillation (AF):** REDUCE-IT reported higher hospitalization for AF or flutter (**3.1% vs 2.1%, P = 0.004**). An updated meta-analysis of 35 RCTs (`PMID 42517224`, n = 114,592) confirmed increased incident AF specifically in **high-CV-risk adults taking > 1,500 mg/d EPA/DHA** (**OR 1.43, 95% CI 1.14–1.79; absolute risk difference 0.8%, 0.40%–1.1%**), with no significant elevation in low-dose or low-risk strata.
- **Bleeding risk:** REDUCE-IT noted a borderline increase in serious bleeding (**2.7% vs 2.1%, P = 0.06**). A meta-analysis of 11 RCTs (`PMID 38742535`, n = 120,643) found **no overall bleeding increase** with omega-3 PUFAs (**RR 1.09, 95% CI 0.91–1.31, P = 0.34**); high-dose purified EPA increased relative bleeding risk by ~50%, corresponding to a modest **+0.6% absolute risk increase**, independent of background antiplatelet therapy (P = 0.056).

### 5. Clinical Framing
Because atorvastatin (and high-dose icosapent ethyl or omega-3 ethyl esters) are prescription therapies, **any co-use should be discussed exclusively with a physician or pharmacist**. Clinicians weigh triglyceride targets, formulation choice, GI tolerability, AF history, and overall bleeding risk—never as self-directed dosing adjustments.

```json
{
  "id": "omega_3_plus_atorvastatin",
  "pair_a": "Omega-3",
  "pair_b": "Atorvastatin",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Oméga-3 (EPA/DHA) + Atorvastatine",
  "name_en": "Omega-3 (EPA/DHA) + Atorvastatin",
  "subtitle_fr": "Synergie lipidique complémentaire sans interaction pharmacocinétique majeure ; bénéfice cardiovasculaire prouvé pour l'EPA purifié, vigilance rythmique à forte dose",
  "subtitle_en": "Complementary lipid synergy without major pharmacokinetic interaction; cardiovascular benefit proven for purified EPA, rhythm vigilance at high doses",
  "verdict_fr": "Synergie favorable et bien tolérée sur le plan pharmacologique (sévérité 1 — bénigne sur le plan des interactions). L'association est couramment co-prescrite pour corriger une hypertriglycéridémie résiduelle sous atorvastatine sans augmenter son exposition plasmatique à l'état d'équilibre. Toutefois, le bénéfice clinique majeur dépend de la formulation : l'icosapent éthyle (EPA purifié) réduit significativement les événements cardiovasculaires en ajout d'une statine, contrairement au mélange EPA+DHA sous forme d'acides carboxyliques dans l'essai STRENGTH. Une discussion avec le médecin ou le pharmacien reste indispensable avant tout ajout à l'atorvastatine.",
  "verdict_en": "Favorable, well-tolerated pharmacological synergy (severity 1 — benign interaction profile). This pairing is commonly co-prescribed to address residual hypertriglyceridemia on atorvastatin without increasing steady-state statin exposure. However, hard cardiovascular benefit is formulation-dependent: purified eicosapentaenoic acid (icosapent ethyl) significantly reduced ischemic events on background statin therapy, whereas EPA+DHA carboxylic acids did not in STRENGTH. Because atorvastatin and high-dose omega-3 formulations are prescription medicines, any combination should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Synergie pharmacodynamique complémentaire : l'atorvastatine inhibe l'HMG-CoA réductase pour abaisser principalement le LDL-C, tandis que les oméga-3 (EPA/DHA) réduisent les triglycérides (TG), les VLDL, le cholestérol non-HDL et les particules LDL petites et denses (LDL III). Sur le plan pharmacocinétique, deux études d'interaction à l'état d'équilibre avec l'atorvastatine 80 mg/j n'ont montré aucune modification cliniquement significative de la Cmax ni de l'ASC de l'atorvastatine et de ses métabolites actifs (intervalles de confiance à 90 % dans la zone 0,80–1,25 pour l'icosapent éthyle). Les effets indésirables notables à forte dose (fibrillation atriale, saignement léger sous EPA purifié) relèvent de l'action intrinsèque des oméga-3.",
  "mechanism_en": "Complementary pharmacodynamic synergy: atorvastatin inhibits HMG-CoA reductase to lower LDL-C, whereas omega-3 fatty acids (EPA/DHA) lower triglycerides (TG), VLDL, non-HDL-C, and small dense LDL III particles. Pharmacokinetically, two steady-state drug-drug interaction trials using maximum-dose atorvastatin (80 mg/d) showed no clinically meaningful change in Cmax or AUC of atorvastatin or its active hydroxy metabolites (90% CIs within the 0.80–1.25 bioequivalence range for icosapent ethyl). Notable adverse signals at high doses (atrial fibrillation and modest bleeding with purified EPA) reflect intrinsic dose-dependent omega-3 pharmacology rather than statin accumulation.",
  "clinical_evidence_fr": "Dans l'essai ATOMEGA (n = 200), ajouter des oméga-3 (4 g/j) à l'atorvastatine 20 mg a réduit les TG (-29,8 % vs +3,6 %) et le non-HDL-C (-10,1 % vs +4,9 %, P < 0,001), sans excès d'effets indésirables. Un ECR (n = 44) a réduit les LDL III (-67,5 % vs 0 %, P < 0,001). Sous statine, REDUCE-IT (n = 8 179, icosapent éthyle 4 g/j) a baissé les événements majeurs (HR 0,75 ; P < 0,001), avec plus d'hospitalisations pour fibrillation atriale (FA ; 3,1 % vs 2,1 %, P = 0,004) et de saignements graves (2,7 % vs 2,1 %, P = 0,06). STRENGTH (n = 13 078, EPA+DHA carboxyliques) fut neutre (HR 0,99 ; P = 0,84) avec plus de troubles digestifs (24,7 % vs 14,7 %). Les méta-analyses confirment un risque de FA à > 1 500 mg/j chez les sujets à haut risque (OR 1,43 ; +0,8 %) et un risque hémorragique global nul (RR 1,09 ; P = 0,34), modeste sous EPA purifié (+0,6 %).",
  "clinical_evidence_en": "In ATOMEGA (n = 200), adding omega-3 (4 g/d) to atorvastatin 20 mg lowered TG (-29.8% vs +3.6%) and non-HDL-C (-10.1% vs +4.9%, P < 0.001) with similar adverse event rates. Another RCT (n = 44) cut LDL III (-67.5% vs 0%, P < 0.001) on atorvastatin. On background statins, REDUCE-IT (n = 8,179, icosapent ethyl 4 g/d) reduced MACE (HR 0.75, P < 0.001), with higher atrial fibrillation/flutter (AF) hospitalization (3.1% vs 2.1%, P = 0.004) and serious bleeding (2.7% vs 2.1%, P = 0.06). STRENGTH (n = 13,078, EPA+DHA carboxylic acids) was neutral (HR 0.99, P = 0.84) with more GI events (24.7% vs 14.7%). Meta-analyses show increased AF risk only with >1,500 mg/d EPA/DHA in high-CV-risk adults (OR 1.43, ARD +0.8%) and no overall bleeding excess (RR 1.09, P = 0.34), except a modest +0.6% absolute rise with high-dose purified EPA.",
  "guidance_fr": "Ne jamais initier, modifier ni arrêter un traitement par atorvastatine ou oméga-3 de prescription sans l'avis d'un médecin ou d'un pharmacien. Si une supplémentation en vente libre est envisagée chez un patient sous atorvastatine, vérifier avec le professionnel de santé la pertinence clinique (les compléments EPA+DHA courants ne reproduisent pas les preuves de l'icosapent éthyle), la tolérance digestive, les antécédents de fibrillation atriale ou de troubles du rythme, et le risque hémorragique global (notamment en cas d'antiagrégant ou d'anticoagulant associé). Un suivi lipidique et clinique biologique adapté reste défini exclusivement par le médecin traitant ou le cardiologue.",
  "guidance_en": "Never start, adjust, or discontinue atorvastatin or prescription omega-3 therapy without guidance from a physician or pharmacist. Patients taking atorvastatin who consider over-the-counter fish oil should discuss with their clinician whether supplementation matches their clinical goal (standard EPA+DHA supplements do not replicate purified icosapent ethyl outcome data), alongside digestive tolerability, personal history of atrial fibrillation or arrhythmia, and overall bleeding risk (especially if taking antiplatelets or anticoagulants). Any laboratory monitoring or formulation choice should be determined solely by the prescribing physician or cardiologist.",
  "pmids": [
    "30415628",
    "33190147",
    "31237134",
    "36050695",
    "19006470",
    "25471740",
    "38742535",
    "42517224"
  ],
  "refs": [
    {
      "label": "REDUCE-IT — Icosapent Ethyl for Hypertriglyceridemia (N Engl J Med, 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415628/"
    },
    {
      "label": "STRENGTH — Omega-3 Carboxylic Acids vs Corn Oil on MACE (JAMA, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33190147/"
    },
    {
      "label": "ATOMEGA — Omega-3 Fatty Acids + Atorvastatin Phase III RCT (Diabetes Metab J, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31237134/"
    },
    {
      "label": "EPA+DHA + Statin/Atorvastatin LDL Subclasses RCT (Lipids Health Dis, 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36050695/"
    },
    {
      "label": "Icosapent Ethyl + Atorvastatin Steady-State PK DDI (Clin Drug Investig, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25471740/"
    },
    {
      "label": "Omega-3 & Atrial Fibrillation Meta-Analysis, 35 RCTs (Circ Arrhythm Electrophysiol, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42517224/"
    }
  ]
}
```