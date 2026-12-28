<!-- task_key=interaction_evidence_audit:coq10_plus_atorvastatin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Classification & Clinical Framing
**Verdict:** NEUTRAL (Severity: **1/4** — benign co-administration profile; no established human PK hazard, inconsistent symptomatic efficacy).

Atorvastatin is a prescription lipophilic HMG-CoA reductase inhibitor metabolized mainly by CYP3A4. Coenzyme Q10 (CoQ10) is an endogenous lipophilic electron carrier and antioxidant with slow, limited oral absorption (Tmax ~6 h; t1/2 ~33 h) and an excellent safety record (PMID 16551570). Because atorvastatin is an Rx medicine, any decision to start or evaluate CoQ10 should be discussed strictly with the prescribing physician or pharmacist.

### Pharmacokinetics & Mechanism
- **CYP3A4 / Transporters (PK):** Unlike strong CYP3A4 inhibitors, CoQ10 has no established, clinically significant CYP3A4, P-gp, or OATP1B1 interaction altering atorvastatin exposure or LDL-C lowering in humans. A 2026 rat study (PMID 41957824; atorvastatin 80 mg/kg ± CoQ10 10 mg/kg) reported reduced oxidative stress and restored hepatic CYP3A1 activity (~29% to ~90% of control), with lower docking affinity of CoQ10 than atorvastatin/lactone for CYP3A4 and PXR; this preclinical finding is not evidence of a human PK interaction.
- **Mevalonate Pathway & Muscle Tissue (PD):** Statins inhibit HMG-CoA reductase upstream of both cholesterol and CoQ10 synthesis. Meta-analyses confirm lower **plasma** CoQ10: Banach et al. 2015 (PMID 26192349, 8 arms) found WMD -0.44 µmol/L overall and -0.41 µmol/L for atorvastatin (95% CI -0.53 to -0.29, p<0.001); Qu et al. 2018 (PMID 30414615, 12 RCTs, n=1,776) found SMD -2.12 (p=0.001), independent of solubility or duration. Because plasma CoQ10 travels largely on LDL particles, blood drops may not reflect tissue deficit. In skeletal muscle biopsies, LIFESTAT (PMID 30299473, n=64 simvastatin + 20 controls) found unaltered intramuscular CoQ10, and Dohlmann et al. 2022 (PMID 36139772, n=37, 400 mg/d x 8 wk) found no change in muscle CoQ10, mitochondrial respiration, or VAS myalgia.

### Human Clinical Trial & Meta-Analysis Evidence
Results for statin-associated muscle symptoms (SAMS) remain conflicted:
- **Null RCTs & Meta-Analyses:**
  - *Bogsrud et al. 2013 (PMID 23301875):* Atorvastatin 10 mg/d myopathy RCT (n=41; 400 mg/d CoQ10 + 200 µg/d selenium x 12 wk); serum CoQ10 rose markedly with no difference in symptoms or muscle function.
  - *Taylor et al. 2015 (PMID 25545331):* Crossover-confirmed simvastatin myalgia RCT (n=41; 600 mg/d ubiquinol x 8 wk); serum CoQ10 rose (1.3 to 5.2 mcg/mL), yet BPI pain severity (p=0.53), interference (p=0.56), strength, and VO2max were unchanged.
  - *Banach et al. 2015 (PMID 25440725, 6 RCTs, n=302):* No significant effect on pain (SMD -0.53, p=0.20) or CK (MD +11.69 U/L, p=0.38).
  - *Kennedy et al. 2020 (PMID 32179207, 7 RCTs, n=321):* No benefit on myalgia (WMD -0.42, 95% CI -1.47 to 0.62) or statin adherence (RR 0.99, 95% CI 0.81 to 1.20).
  - *Wei et al. 2022 (PMID 33999383, 8 RCTs, n=472):* No benefit on pain (SMD -0.59, p=0.22) or CK (MD +3.29 U/L, p=0.84).
- **Positive / Mixed Evidence:**
  - *Skarlovnik et al. 2014 (PMID 25375075, n=50):* 50 mg BID x 30 days reduced BPI pain severity (-33.1%) and interference (-40.3%) vs placebo (both p<0.05), without altering lipids or liver/muscle enzymes.
  - *Qu et al. 2018 (PMID 30371340, 12 RCTs, n=575):* Improved pain (WMD -1.60, p<0.001), weakness, cramps, and tiredness; CK unchanged (WMD 0.09, p=0.23).
  - *Kovacic & Habicht 2025 (PMID 41158831, 7 RCTs, n=389):* Modest pain drop (WMD -0.96, 95% CI -1.88 to -0.03, p<0.05; 4 positive vs 3 null trials), calling for further research.
  - *Pourmoghaddas et al. 2014 (PMID 24963306, n=62):* Adding CoQ10 (100 mg BID) to atorvastatin 10 mg/d in CHF improved LVEF (p=0.006) and NYHA class (p=0.002) at 4 months; NT-proBNP, lipids, ESR, and CRP did not differ between groups.

### Guidelines & Safety Framing
The **2018 AHA/ACC Cholesterol Guideline** (Circulation 2019, PMID 30586774) does not recommend CoQ10 for routine use in statin-treated patients or for SAMS (**Class III: No Benefit, LOE B-R**). Clinical care prioritizes ruling out secondary causes, checking CK when warranted, accounting for nocebo effects, and applying validated dechallenge/rechallenge, adjustment, or switching approaches. If warfarin is also prescribed, rare case-report interactions warrant INR review with a clinician (PMID 9621803).

```json
{
  "id": "coq10_plus_atorvastatin",
  "pair_a": "CoQ10",
  "pair_b": "Atorvastatin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "CoQ10 + Atorvastatine",
  "name_en": "CoQ10 + Atorvastatin",
  "subtitle_fr": "Déplétion plasmatique documentée, mais bénéfice musculaire incertain et sans risque PK humain établi",
  "subtitle_en": "Documented plasma CoQ10 drop, mixed muscle-symptom evidence, no established human PK hazard",
  "verdict_fr": "Interaction classée NEUTRE (sévérité 1/4) : aucun risque pharmacocinétique humain établi via CYP3A4 ou P-gp et bonne tolérance globale de la co-administration. Si l'atorvastatine abaisse nettement la CoQ10 plasmatique, l'efficacité clinique de la supplémentation sur les symptômes musculaires associés aux statines (SAMS) reste contradictoire. Les recommandations AHA/ACC 2018 ne préconisent pas son usage systématique (Classe III : aucun bénéfice, LOE B-R).",
  "verdict_en": "Classified NEUTRAL (severity 1/4): no clinically significant human CYP3A4 or P-gp pharmacokinetic hazard is established, and co-administration shows good overall safety. Although atorvastatin lowers plasma CoQ10, clinical efficacy of supplementation for statin-associated muscle symptoms (SAMS) remains inconsistent. The 2018 AHA/ACC guidelines advise against routine use in statin-treated patients or for SAMS (Class III: No Benefit, LOE B-R).",
  "mechanism_fr": "L'atorvastatine inhibe l'HMG-CoA réductase (voie du mévalonate), réduisant la synthèse de cholestérol et d'isoprénoïdes précurseurs de la CoQ10. Comme la CoQ10 circule surtout sur les LDL, sa baisse plasmatique reflète en partie celle des lipoprotéines. Chez l'humain, les biopsies musculaires ne montrent ni déplétion constante de la CoQ10 intramusculaire ni recharge significative après supplémentation orale. L'atorvastatine est métabolisée par le CYP3A4, sans interaction pharmacocinétique clinique démontrée avec la CoQ10 (un modèle rat récent décrit une modulation indirecte du stress oxydatif hépatique et de CYP3A1, non extrapolable à l'humain).",
  "mechanism_en": "Atorvastatin inhibits HMG-CoA reductase in the mevalonate pathway, decreasing cholesterol and downstream isoprenoid precursors shared with CoQ10 synthesis. Because circulating CoQ10 travels mainly within LDL particles, lower plasma levels partly track LDL lowering. Human skeletal muscle biopsies show neither consistent intramuscular CoQ10 depletion nor tissue replenishment after oral dosing. Atorvastatin undergoes CYP3A4 metabolism, yet CoQ10 has no established clinically significant human CYP3A4, P-gp, or OATP1B1 interaction; preclinical rat modulation of hepatic oxidative stress and CYP3A1 is not directly translatable to humans.",
  "clinical_evidence_fr": "Banach et al. (2015) confirment une baisse plasmatique de CoQ10 sous atorvastatine (DMP -0,41 µmol/L ; IC 95 % -0,53 à -0,29 ; p<0,001). Sur les SAMS, plusieurs essais et méta-analyses sont négatifs : Bogsrud et al. (2013, n=41 sous atorvastatine 10 mg, CoQ10 + sélénium), Taylor et al. (2015, n=41, myalgie confirmée, ubiquinol), Dohlmann et al. (2022, n=37, biopsie musculaire) et Kennedy et al. (2020, 7 ECR, n=321 ; ni douleur ni observance améliorées, RR 0,99). À l'inverse, Kovacic & Habicht (2025, 7 ECR, n=389) relèvent une réduction modeste de la douleur (DMP -0,96 ; p<0,05 ; 4 essais positifs contre 3 neutres). En insuffisance cardiaque (n=62, atorvastatine 10 mg + CoQ10), Pourmoghaddas et al. (2014) observent une amélioration de la FEVG (p=0,006) et de la classe NYHA (p=0,002).",
  "clinical_evidence_en": "Banach et al. (2015) confirmed lower plasma CoQ10 with atorvastatin (WMD -0.41 µmol/L; 95% CI -0.53 to -0.29; p<0.001). For SAMS, key null RCTs and reviews include Bogsrud et al. (2013, n=41 on atorvastatin 10 mg, CoQ10 + selenium), Taylor et al. (2015, n=41, confirmed myalgia, ubiquinol), Dohlmann et al. (2022, n=37, muscle biopsy), and Kennedy et al. (2020, 7 RCTs, n=321; no pain or adherence benefit, RR 0.99). Conversely, Kovacic & Habicht (2025, 7 RCTs, n=389) reported modest pain reduction (WMD -0.96; 95% CI -1.88 to -0.03; p<0.05; 4 positive vs 3 null trials). In CHF (n=62, atorvastatin 10 mg ± CoQ10), Pourmoghaddas et al. (2014) reported improved LVEF (p=0.006) and NYHA class (p=0.002).",
  "guidance_fr": "Ne jamais arrêter, espacer ou modifier l'atorvastatine (médicament sur ordonnance) sans avis médical. En cas de douleurs musculaires, faiblesse ou crampes, consulter le médecin ou le pharmacien pour écarter les causes secondaires, contrôler les créatine kinases (CK) si indiqué et appliquer les stratégies validées (pause/réintroduction, ajustement ou changement de traitement). Un essai de CoQ10 peut se discuter strictement avec le prescripteur ou le pharmacien, sans retarder la prise en charge ni garantir de bénéfice. Signaler aussi toute polymédication, notamment les antivitamines K (warfarine).",
  "guidance_en": "Never stop, skip, or modify prescription atorvastatin without medical supervision. If muscle pain, weakness, or cramps occur, discuss them with the prescribing physician or pharmacist to rule out secondary causes, check creatine kinase (CK) when indicated, and apply guideline-backed strategies (dechallenge/rechallenge, adjustment, or switching therapy). Any adjunctive CoQ10 trial should be reviewed strictly with a physician or pharmacist as a low-risk option with uncertain efficacy, never replacing standard care. Also disclose all concomitant medicines, especially vitamin K antagonists (warfarin).",
  "pmids": [
    "26192349",
    "24963306",
    "23301875",
    "25545331",
    "36139772",
    "32179207",
    "41158831",
    "30586774"
  ],
  "refs": [
    {
      "label": "Banach et al. 2015 - Statin therapy & plasma CoQ10 meta-analysis (Pharmacol Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26192349/"
    },
    {
      "label": "AHA/ACC 2018 Blood Cholesterol Guideline (Circulation 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30586774/"
    },
    {
      "label": "Kovacic & Habicht 2025 - CoQ10 & SAMS meta-analysis (J Nutr Sci)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41158831/"
    },
    {
      "label": "Kennedy et al. 2020 - CoQ10 on statin myalgia & adherence (Atherosclerosis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32179207/"
    },
    {
      "label": "Taylor et al. 2015 - CoQ10 in confirmed statin myopathy RCT (Atherosclerosis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25545331/"
    },
    {
      "label": "Pourmoghaddas et al. 2014 - Atorvastatin + CoQ10 CHF RCT (ARYA Atheroscler)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24963306/"
    }
  ]
}
```