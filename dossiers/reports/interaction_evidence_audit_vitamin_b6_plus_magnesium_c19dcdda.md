<!-- task_key=interaction_evidence_audit:vitamin_b6_plus_magnesium | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Classification: SYNERGY (Severity 1/4 — Mild, Well-Tolerated OTC×OTC)

**Vitamin B6 (pyridoxine) + Magnesium** shows a modest, context-dependent **pharmacodynamic synergy** in human randomized controlled trials (RCTs), with no adverse pharmacokinetic conflict between the two micronutrients themselves. Importantly, clinical trial data nuance a common marketing claim: **co-supplementation with vitamin B6 did not measurably raise intracellular (erythrocyte) magnesium levels beyond magnesium alone**.

### 1. Mechanisms & Pharmacokinetics
- **Erythrocyte / cellular Mg hypothesis not confirmed in humans:** In a secondary analysis of an 8-week RCT comparing 300 mg/day Mg alone vs 300 mg Mg + 30 mg/day B6 (*Noah et al., 2020*, PMID 33210604), both arms significantly raised erythrocyte Mg in subjects with low baseline levels (<1.6 mmol/L), but without a statistically significant difference between arms despite a sharp rise in circulating B6 (+314.96 nmol/L, p < 0.0001).
- **Complementary pharmacodynamics:** Both act on overlapping neurobiological pathways linked to stress modulation and neuronal excitability (vitamin B6 as cofactor for neurotransmitter metabolism; magnesium modulating neural excitability and neuromuscular tone).
- **No mutual metabolic clash:** No CYP, P-gp, UGT, or chelation interference is documented between oral B6 and magnesium salts.

### 2. Human Clinical Evidence
- **Severe perceived stress (*Pouteau et al., 2018*, PMID 30562392; EudraCT 2015-003749-24):** Phase IV investigator-blinded RCT (N = 264 mITT, healthy adults with low magnesemia 0.45–0.85 mmol/L and DASS-42 stress >18) testing 300 mg Mg + 30 mg B6/day vs 300 mg Mg/day alone over 8 weeks. In the overall cohort, stress fell substantially in both arms (44.9% vs 42.4%, NS). A significant baseline stress × treatment interaction (p = 0.0097) revealed a **24% greater improvement** with Mg + B6 vs Mg alone in the **severe/extremely severe stress subgroup** (DASS-42 ≥ 25, N = 162; 3.16 points, 95% CI 0.50–5.82, p = 0.0203). Treatment-related adverse events were slightly lower with Mg + B6 (12.1%) than Mg alone (17.4%).
- **Anxiety, depression, and quality of life (*Noah et al., 2021*, PMID 33864354):** Post-hoc analysis of the same trial found significant improvements in DASS-42 anxiety/depression and SF-36 quality of life in both arms, with greater perceived capacity for physical activity at Week 4 under Mg + B6.
- **Premenstrual anxiety (*De Souza et al., 2000*, PMID 10746516):** Double-blind crossover RCT (N = 44 women, 1 cycle per arm) testing 200 mg Mg (oxide), 50 mg B6, both, or placebo. Overall ANOVA was non-significant, while predefined factorial contrasts suggested a **small synergistic effect** of Mg + B6 on anxiety-related premenstrual symptoms (p = 0.040).
- **Idiopathic hyperoxaluria (*Gupta et al., 2021*, PMID 34254834):** 12-week RCT (N = 164 enrolled, 99 completed) in calcium oxalate stone formers. Supplementation with 25 mg B6 + 400 mg MgO reduced 24-h urinary oxalate by −16.0%, less than a low-oxalate diet alone (−31.1%), and adding supplements to diet (−23.9%) conferred no extra benefit (p = 0.007).

### 3. Safety Limits & Prescription Interaction Guardrails
- **Vitamin B6 upper limits:** Peripheral sensory neuropathy is the critical risk of excessive chronic B6. Trial doses (25–50 mg/day for 4–12 weeks) **exceed the 2023 EFSA adult Tolerable Upper Intake Level (UL) of 12 mg/day** (total intake; *EFSA NDA Panel, 2023*, PMID 37207271), while remaining below the US NIH ODS UL of **100 mg/day** (total intake). Rare neuropathy cases have been reported even below 12 mg/day (*Paluszny & Qiu, 2023*, PMID 38098895; 6 mg/day multivitamin).
- **Magnesium supplemental upper limits:** **250 mg/day** (EFSA/SCF, mild transient osmotic diarrhoea; split doses) and **350 mg/day** (NIH ODS, non-food sources only).
- **Third-party Rx & clinical cautions (physician/pharmacist discussion only):**
  - *Impaired kidney function:* Higher risk of hypermagnesemia; consult a clinician before supplemental magnesium.
  - *Levodopa (without carbidopa):* Supplemental B6 accelerates peripheral decarboxylation and reduces drug efficacy (avoid without specialist review).
  - *Oral bisphosphonates:* Separate from magnesium products by ≥ 2 hours.
  - *Tetracycline & fluoroquinolone antibiotics:* Magnesium chelates these agents; discuss spacing (typically ≥ 2 h before or 4–6 h after Mg) with a pharmacist or prescriber.

```json
{
  "id": "vitamin_b6_plus_magnesium",
  "pair_a": "Vitamin B6",
  "pair_b": "Magnesium",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine B6 + Magnésium",
  "name_en": "Vitamin B6 + Magnesium",
  "subtitle_fr": "Synergie pharmacodynamique modeste sur le stress sévère ; pas de hausse érythrocytaire prouvée du Mg",
  "subtitle_en": "Modest pharmacodynamic synergy in severe stress; no proven boost in erythrocyte Mg uptake",
  "verdict_fr": "Synergie modeste et contextuelle (gravité 1/4, OTC×OTC bien toléré). L'association vitamine B6 + magnésium ne présente aucune interaction négative entre les deux micronutriments et montre un bénéfice additionnel dans le sous-groupe souffrant de stress sévère et de magnésémie basse (Pouteau 2018) ainsi qu'un faible effet synergique sur l'anxiété prémenstruelle (De Souza 2000). En revanche, les données cliniques ne confirment pas l'argument courant selon lequel la B6 augmenterait davantage le magnésium érythrocytaire. Attention toutefois aux doses chroniques de B6 dépassant la limite supérieure européenne (UL EFSA 2023 : 12 mg/j).",
  "verdict_en": "Modest, context-dependent synergy (severity 1/4, well-tolerated OTC×OTC). Combining vitamin B6 and magnesium produces no negative interaction between the two nutrients and showed added benefit in adults with severe stress and low magnesemia (Pouteau 2018), plus a small synergistic signal for anxiety-related premenstrual symptoms (De Souza 2000). However, RCT data do not confirm the popular claim that B6 further raises erythrocyte magnesium levels. Caution remains warranted regarding chronic B6 intakes exceeding the 2023 EFSA adult UL of 12 mg/day.",
  "mechanism_fr": "Aucune interférence pharmacocinétique (CYP, P-gp, UGT ou chélation) n'est documentée entre la vitamine B6 et le magnésium. L'hypothèse selon laquelle la B6 favoriserait l'entrée intracellulaire du magnésium n'a pas été confirmée chez l'humain : dans l'analyse secondaire de Noah et al. (2020, PMID 33210604), la magnésémie érythrocytaire a augmenté significativement sous Mg seul et sous Mg + B6 chez les sujets carencés (<1,6 mmol/L), sans différence entre les groupes malgré une hausse marquée de la B6 sérique (+314,96 nmol/L, p < 0,0001). La synergie observée semble donc pharmacodynamique, via des rôles complémentaires sur l'excitabilité neuronale et la réponse au stress.",
  "mechanism_en": "No pharmacokinetic conflict (CYP, P-gp, UGT, or chelation) is documented between oral vitamin B6 and magnesium. The widely cited hypothesis that B6 enhances intracellular magnesium uptake was not confirmed in humans: in the secondary RCT analysis by Noah et al. (2020, PMID 33210604), erythrocyte magnesium rose significantly in both Mg-only and Mg + B6 arms among subjects with low baseline levels (<1.6 mmol/L), with no between-group difference despite serum B6 rising +314.96 nmol/L (p < 0.0001). The observed synergy therefore appears pharmacodynamic, reflecting complementary roles in neural excitability and stress regulation.",
  "clinical_evidence_fr": "Stress sévère (Pouteau 2018, PMID 30562392, EudraCT 2015-003749-24) : ECR de phase IV (N = 264 mITT, magnésémie 0,45–0,85 mmol/L, DASS-42 >18) comparant 300 mg Mg + 30 mg B6/j vs 300 mg Mg/j durant 8 semaines. Réduction globale similaire (44,9 % vs 42,4 %, NS), mais interaction significative (p = 0,0097) : chez les adultes en stress sévère/extrême (DASS-42 ≥ 25, N = 162), amélioration supérieure de 24 % sous Mg + B6 (3,16 pts, IC 95 % 0,50–5,82, p = 0,0203) et effets indésirables de 12,1 % vs 17,4 %. Analyse post-hoc (Noah 2021, PMID 33864354) : meilleure capacité physique perçue à S4. SPM (De Souza 2000, PMID 10746516, N = 44) : faible effet synergique sur l'anxiété prémenstruelle (p = 0,040). Hyperoxalurie idiopathique (Gupta 2021, PMID 34254834, N = 99 complétés) : 25 mg B6 + 400 mg MgO (−16,0 % d'oxalate urinaire) inférieur au régime pauvre en oxalate (−31,1 %, p = 0,007).",
  "clinical_evidence_en": "Severe stress (Pouteau 2018, PMID 30562392, EudraCT 2015-003749-24): Phase IV RCT (N = 264 mITT, serum Mg 0.45–0.85 mmol/L, DASS-42 >18) comparing 300 mg Mg + 30 mg B6/d vs 300 mg Mg/d for 8 weeks. Overall reduction was similar (44.9% vs 42.4%, NS), but a baseline-stress interaction (p = 0.0097) showed 24% greater improvement with Mg + B6 in severe/extremely severe stress (DASS-42 ≥ 25, N = 162; 3.16 pts, 95% CI 0.50–5.82, p = 0.0203); treatment-related AEs were 12.1% vs 17.4%. Post-hoc (Noah 2021, PMID 33864354): greater Week-4 perceived physical activity capacity. PMS (De Souza 2000, PMID 10746516, N = 44): small synergistic reduction in anxiety-related symptoms (p = 0.040). Hyperoxaluria (Gupta 2021, PMID 34254834, N = 99 completers): 25 mg B6 + 400 mg MgO (−16.0% urinary oxalate) trailed a low-oxalate diet (−31.1%, p = 0.007).",
  "guidance_fr": "Aucun schéma posologique personnel n'est fourni ici ; discutez de toute supplémentation avec votre médecin ou pharmacien. Les doses testées dans les essais (25–50 mg/j de B6 sur 4–12 semaines) dépassent la limite supérieure de sécurité adulte EFSA 2023 (12 mg/j apport total, risque de neuropathie périphérique ; PMID 37207271), tout en restant sous l'UL américaine NIH (100 mg/j). De rares neuropathies ont été signalées dès 6 mg/j (PMID 38098895). Pour le magnésium supplémentaire, les UL sont de 250 mg/j (EFSA/SCF, diarrhée osmotique) et 350 mg/j (NIH). Avis médical/pharmaceutique indispensable en cas d'insuffisance rénale (risque d'hypermagnésémie) ou de traitement prescrit : lévodopa sans carbidopa (B6 réduit son efficacité), bisphosphonates oraux (espacer d'au moins 2 h du Mg), tétracyclines et fluoroquinolones (espacer selon avis du pharmacien, en général 2 h avant ou 4–6 h après le Mg).",
  "guidance_en": "No personal dosing advice is provided; discuss any supplementation with your physician or pharmacist. Trial B6 doses (25–50 mg/day for 4–12 weeks) exceed the 2023 EFSA adult UL of 12 mg/day (total intake; sensory neuropathy risk, PMID 37207271), while staying below the US NIH ODS UL of 100 mg/day. Rare neuropathy cases are reported even at 6 mg/day (PMID 38098895). Supplemental magnesium ULs are 250 mg/day (EFSA/SCF, mild osmotic diarrhoea) and 350 mg/day (NIH ODS). Physician or pharmacist discussion is essential for kidney disease (hypermagnesemia risk) or prescription drugs: levodopa without carbidopa (B6 reduces efficacy), oral bisphosphonates (separate from Mg by at least 2 hours), and tetracycline or fluoroquinolone antibiotics (pharmacist-guided spacing, typically at least 2 hours before or 4–6 hours after Mg).",
  "pmids": [
    "30562392",
    "33210604",
    "33864354",
    "10746516",
    "34254834",
    "37207271",
    "38098895"
  ],
  "refs": [
    {
      "label": "Pouteau et al. (2018) - PLoS One, Mg + B6 severe stress RCT (PMID 30562392)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30562392/"
    },
    {
      "label": "Noah et al. (2020) - Magnes Res, erythrocyte Mg secondary analysis (PMID 33210604)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33210604/"
    },
    {
      "label": "De Souza et al. (2000) - PMS anxiety crossover RCT (PMID 10746516)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10746516/"
    },
    {
      "label": "EFSA NDA Panel (2023) - Vitamin B6 UL 12 mg/day opinion (PMID 37207271)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37207271/"
    },
    {
      "label": "NIH ODS - Magnesium Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/"
    },
    {
      "label": "NIH ODS - Vitamin B6 Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminB6-HealthProfessional/"
    }
  ]
}
```