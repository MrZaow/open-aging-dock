<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_trazodone_low_dose_50_mg | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Executive Assessment

**Classification:** `CAUTION` | **Severity:** `1 / 4` (mild, indirect pharmacokinetic signal; **no contraindication**)

No human clinical trial, pharmacokinetic interaction study, or published case report directly evaluates co-administration of **vitamin D3 (cholecalciferol)** with **low-dose trazodone (50 mg)**. Unlike potent CYP3A4 inhibitors (which trigger clinically significant trazodone accumulation), vitamin D3 has **no established major clinical hazard** with trazodone. However, **indirect human evidence supports a mild VDR-mediated CYP3A4 induction mechanism** that warrants low-level clinical awareness rather than unqualified dismissal—framed strictly for **physician/pharmacist discussion only**.

## Pharmacokinetic Evaluation (VDR–CYP3A4 Axis)

1. **Trazodone 50 mg is a clinically sensitive CYP3A4 substrate.**
   - *In vitro*, Rotzinger et al. (PMID 9616194, 1998) showed across 16 human liver microsomal preparations and cDNA-expressed P450 isoforms that **CYP3A4** is the major enzyme converting trazodone to its active serotonergic metabolite, *meta*-chlorophenylpiperazine (**mCPP**), inhibited concentration-dependently by ketoconazole.
   - *In vivo*, Greenblatt et al. (PMID 12723462, 2003) proved CYP3A4 sensitivity even at **50 mg trazodone**: short-term ritonavir (4 x 200 mg) halved apparent oral clearance (155 +/- 23 to 75 +/- 12 mL/min, p < 0.001), prolonged half-life (6.7 +/- 0.7 to 14.9 +/- 3.9 h, p < 0.05), raised Cmax (842 +/- 64 to 1125 +/- 111 ng/mL, p < 0.05), and provoked nausea, dizziness, or hypotension (n = 3) and syncope (n = 1).

2. **Vitamin D can modestly induce CYP3A4 via VDR.**
   - In human hepatocytes, Pavek et al. (PMID 35184385, 2022) demonstrated that 1alpha,25(OH)2D3 selectively induces hepatic **CYP3A4** expression (confirmed in 2D cultures and 3D spheroids) and midazolam 1'-hydroxylation activity (2D), with minor effects on other phase I/II enzymes and transporters.
   - Indirect human CYP3A4 substrate evidence:
     - **Atorvastatin (PMID 18754003, 2009):** Vitamin D3 (800 IU/day, 6 weeks; n = 16) significantly lowered atorvastatin and active metabolite concentrations (p < 0.001) while raising 25(OH)D (p < 0.0001) and unexpectedly lowering LDL/total cholesterol further (p < 0.005).
     - **Oral midazolam (PMID 35678297, 2022):** Daily cholecalciferol repletion (up to 16 weeks; baseline 25(OH)D < 30 ng/mL) increased oral midazolam clearance in all **5/5 non-CKD controls** (median +10.5 L/h, IQR 0.62–16.7 L/h); no PK change occurred in 14 CKD participants.
     - **CYP3A4 antipsychotics (PMID 35380747, 2022):** In 80 patients with schizophrenia (107 serum samples), higher vitamin D status correlated negatively with dose-adjusted aripiprazole and quetiapine levels, with more subtherapeutic concentrations above median vitamin D.

3. **Expected directionality for trazodone 50 mg:** Mild CYP3A4 induction, if clinically expressed *in vivo*, trends toward **slightly faster trazodone clearance / modestly reduced parent exposure and altered initial mCPP formation**—opposite to inhibitor toxicity. No chelation, protein-binding, serotonin-syndrome, bleeding, or renal/electrolyte/hepatic toxicity interaction links these agents.

## Pharmacodynamic Context (Not Classified as Synergy)

- **Low-dose trazodone for insomnia:** Yang et al. (PMID 43018915, 2026; 13 RCTs, n = 1,366) found moderate subjective sleep-quality improvement versus placebo (Cohen's d = 0.67, 95% CI 0.36–0.98; I2 = 80.86%; p < 0.01), approaching a plateau around **50 mg/day** (exploratory ED50 15.2 mg, ED95 38.2 mg), with a possible dose-related rise in adverse-event discontinuations.
- **Vitamin D and sleep:** Abboud (PMID 35268051, 2022; 19 studies, 13 RCTs; 3 RCTs meta-analyzed) reported lower PSQI scores versus placebo (MD -2.33, 95% CI -3.09 to -1.57; p < 0.001; I2 = 0%; moderate certainty), though effects on sleep quantity and sleep disorders were inconsistent.
- Without a combined RCT—and given the opposing direction of the indirect CYP3A4 signal—`SYNERGY` is not supported.

## Safety Framing & Evidence Gaps

- **Prescription-drug framing:** Guidance is strictly for **physician or pharmacist discussion only**; patients should never self-adjust trazodone.
- **Clinical discussion points:** Flag starting, stopping, or changing vitamin D3 (especially high-dose repletion), review concurrent CYP3A4 modulators and chronic kidney disease, and report unexpected changes in sleep efficacy, daytime sedation, dizziness, or anxiety.
- **Key gap:** No crossover human PK study has measured trazodone and mCPP exposure before and after cholecalciferol repletion.

```json
{
  "id": "vitamin_d3_plus_trazodone_low_dose_50_mg",
  "pair_a": "Vitamin D3",
  "pair_b": "Trazodone (Low-Dose 50 mg)",
  "interaction_type": "CAUTION",
  "severity": 1,
  "name_fr": "Vitamine D3 + Trazodone (faible dose 50 mg)",
  "name_en": "Vitamin D3 + Trazodone (Low-Dose 50 mg)",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; signal pharmacocinétique indirect léger via l'axe VDR–CYP3A4",
  "subtitle_en": "No direct clinical interaction proven; mild indirect pharmacokinetic signal via the VDR–CYP3A4 axis",
  "verdict_fr": "Prudence légère (niveau 1/4, absence de contre-indication). Aucun essai clinique humain ni cas publié ne documente d'interaction directe dangereuse entre la vitamine D3 (cholécalciférol) et la trazodone à faible dose (50 mg). Toutefois, la trazodone est un substrat majeur du CYP3A4 et des données humaines indirectes montrent que la vitamine D peut induire légèrement le CYP3A4 via le récepteur VDR, ce qui pourrait théoriquement accélérer la clairance de la trazodone et moduler son métabolite actif mCPP. Aucun risque aigu de syndrome sérotoninergique, d'hémorragie ou d'allongement du QT n'est démontré par cette association. Parler de l'ajout ou de l'arrêt de vitamine D3 à son médecin ou pharmacien.",
  "verdict_en": "Mild caution (severity 1/4; no contraindication). No human clinical trial or published case report demonstrates a direct hazardous interaction between vitamin D3 (cholecalciferol) and low-dose trazodone (50 mg). However, trazodone is a major CYP3A4 substrate, and indirect human studies show that vitamin D status and supplementation can modestly induce CYP3A4 via the vitamin D receptor (VDR), which could theoretically increase trazodone clearance and shift exposure to its active metabolite mCPP. No acute risk of serotonin syndrome, bleeding, or QT prolongation has been linked to this pair. Discuss starting, stopping, or changing vitamin D3 with a physician or pharmacist.",
  "mechanism_fr": "La trazodone est principalement métabolisée par le CYP3A4 hépatique en m-chlorophénylpipérazine (mCPP), un métabolite sérotoninergique actif (PMID 9616194). Sa sensibilité clinique au CYP3A4 dès 50 mg est établie : l'inhibiteur puissant ritonavir réduit de moitié sa clairance orale et prolonge sa demi-vie de 6,7 à 14,9 h (PMID 12723462). À l'inverse, la vitamine D active (1α,25(OH)2D3) active le récepteur nucléaire VDR et induit sélectivement l'expression du CYP3A4 dans les hépatocytes humains en culture 2D/3D ainsi que l'activité de 1'-hydroxylation du midazolam en 2D (PMID 35184385). En théorie, une supplémentation en vitamine D3 pourrait induire faiblement le CYP3A4 et tendre à réduire légèrement l'exposition à la trazodone parentale tout en modulant la formation initiale de mCPP, sans effet de chélation ni d'inhibition enzymatique notable.",
  "mechanism_en": "Trazodone is primarily converted by hepatic CYP3A4 into its active serotonergic metabolite, meta-chlorophenylpiperazine (mCPP) (PMID 9616194). Even a 50 mg dose is clinically sensitive to CYP3A4 modulation: the potent inhibitor ritonavir halved apparent oral clearance and prolonged elimination half-life from 6.7 to 14.9 h (PMID 12723462). Conversely, active 1α,25(OH)2D3 binds the nuclear vitamin D receptor (VDR) and selectively upregulates CYP3A4 expression in 2D/3D human hepatocyte models and midazolam 1'-hydroxylation activity in 2D cultures (PMID 35184385). Theoretically, vitamin D3 supplementation could mildly induce CYP3A4—trending toward slightly lower parent trazodone exposure and altered initial mCPP formation—rather than causing CYP3A4 inhibition toxicity, chelation, or additive CNS depression.",
  "clinical_evidence_fr": "Aucune étude pharmacocinétique ou randomisée directe n'a évalué vitamine D3 + trazodone 50 mg. Les preuves reposent sur des substrats CYP3A4 analogues : 800 UI/j de vitamine D3 pendant 6 semaines ont réduit significativement les concentrations d'atorvastatine et de ses métabolites actifs (p < 0,001 ; n = 16 ; PMID 18754003). La réplétion en cholécalciférol a accru la clairance du midazolam oral chez 5/5 témoins sains (médiane +10,5 L/h ; aucun effet dans l'IRC, n = 14 ; PMID 35678297). En psychiatrie (n = 80), des taux plus élevés de vitamine D étaient associés à des concentrations ajustées plus basses d'antipsychotiques CYP3A4 (aripiprazole, quétiapine ; PMID 35380747). Par ailleurs, des méta-analyses montrent une amélioration modeste de la qualité du sommeil sous trazodone ~50 mg (d = 0,67 ; 13 ECR ; PMID 43018915) et une baisse du score PSQI sous vitamine D (DM −2,33 ; PMID 35268051).",
  "clinical_evidence_en": "No direct pharmacokinetic or randomized trial has tested vitamin D3 plus low-dose trazodone. Indirect CYP3A4 substrate evidence informs this audit: in 16 patients, 800 IU/day vitamin D3 for 6 weeks significantly lowered atorvastatin and active metabolite concentrations (p < 0.001; PMID 18754003). Oral cholecalciferol repletion increased midazolam clearance in all 5 non-CKD controls (median +10.5 L/h; no change in 14 CKD patients; PMID 35678297). Among 80 patients with schizophrenia, higher vitamin D levels correlated with lower dose-adjusted serum concentrations of CYP3A4-metabolized antipsychotics (aripiprazole, quetiapine; PMID 35380747). Separately, meta-analyses report moderate subjective sleep-quality gains with trazodone around 50 mg/day (d = 0.67; 13 RCTs; PMID 43018915) and lower PSQI scores with vitamin D (MD −2.33; PMID 35268051).",
  "guidance_fr": "Discussion avec le médecin prescripteur ou le pharmacien uniquement (aucun conseil posologique individuel). La trazodone étant un médicament sur ordonnance, toute introduction, modification ou interruption de vitamine D3 doit être signalée à l'équipe soignante, notamment en cas de cure à forte dose, d'insuffisance rénale chronique ou d'association à d'autres modulateurs du CYP3A4 (antifongiques azolés, macrolides, inhibiteurs de protéase, antiépileptiques). Aucun ajustement autonome de la trazodone n'est recommandé. Si la qualité du sommeil, la somnolence matinale, les vertiges ou l'anxiété évoluent après un changement de statut en vitamine D, en informer son médecin. La trazodone expose par ailleurs, indépendamment de la vitamine D, à une somnolence résiduelle et une hypotension orthostatique.",
  "guidance_en": "Physician or pharmacist discussion only (no personal dosing advice). Because trazodone is a prescription medication, review starting, stopping, or changing vitamin D3 supplementation with the prescribing clinician or pharmacist—particularly with high-dose repletion regimens, chronic kidney disease, or concomitant CYP3A4 modulators (e.g., azole antifungals, macrolides, protease inhibitors, enzyme-inducing anticonvulsants). Do not self-adjust trazodone. Inform your clinician if sleep quality, next-day drowsiness, dizziness, or anxiety shifts noticeably after changing vitamin D status. Independently of vitamin D3, low-dose trazodone carries intrinsic risks of sedation and orthostatic hypotension that warrant routine clinical oversight.",
  "pmids": [
    "9616194",
    "12723462",
    "18754003",
    "35678297",
    "35380747",
    "35184385",
    "43018915",
    "35268051"
  ],
  "refs": [
    {
      "label": "Rotzinger et al. (1998) — CYP3A4 metabolism of trazodone to mCPP (PubMed 9616194)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9616194/"
    },
    {
      "label": "Greenblatt et al. (2003) — Ritonavir and 50 mg trazodone PK (PubMed 12723462)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12723462/"
    },
    {
      "label": "Schwartz (2009) — Vitamin D3 lowering atorvastatin exposure (PubMed 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Tuey et al. (2022) — Cholecalciferol repletion and midazolam clearance (PubMed 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Gaebler et al. (2022) — Vitamin D and CYP3A4 antipsychotic levels (PubMed 35380747)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35380747/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```