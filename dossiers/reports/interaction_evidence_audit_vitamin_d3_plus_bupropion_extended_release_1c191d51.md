<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_bupropion_extended_release | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Verdict: NEUTRAL (Severity 1/4)

Combining standard over-the-counter **vitamin D3 (cholecalciferol)** with prescription **bupropion extended-release (ER/XL/SR)** shows **no clinically established pharmacokinetic or adverse pharmacodynamic drug–supplement interaction**. Major drug-interaction checkers (e.g., Drugs.com) and official prescribing information (NLM DailyMed Wellbutrin XL) report no known direct conflict between the two agents. At the same time, **bupropion-specific clinical synergy is unproven**: the only direct human publications citing both substances describe a single highly confounded case series (`n = 1`, multi-agent regimen).

All clinical decisions involving bupropion ER—a prescription medication carrying a dose-dependent seizure risk—and adjunctive supplementation require **discussion with the prescribing physician or pharmacist**.

## 1. Pharmacokinetic (PK) Audit

- **CYP2B6 bioactivation (bupropion):** Bupropion is extensively metabolized primarily by **CYP2B6** to its active metabolite, hydroxybupropion (PMID 32238417). Concomitant CYP2B6 inhibitors (e.g., ticlopidine, clopidogrel) or inducers (e.g., ritonavir, lopinavir, efavirenz) alter exposure. Cholecalciferol is not a known clinical inhibitor or strong inducer of CYP2B6.
- **CYP2D6 inhibition (bupropion):** Bupropion and its metabolites are potent **CYP2D6 inhibitors** (DailyMed label), elevating plasma concentrations of CYP2D6 substrates (selected SSRIs, TCAs, antipsychotics, metoprolol, propafenone, flecainide). Vitamin D3 is **not** a CYP2D6 substrate and is unaffected by this mechanism.
- **VDR nuclear-receptor crosstalk (theoretical only):** Active calcitriol (`1α,25-(OH)₂D₃`) binds the nuclear vitamin D receptor (VDR), which alongside PXR and CAR can transactivate xenobiotic-response elements regulating phase 0–III drug-metabolizing enzymes (including CYP3A4 pathways; PMID 27478824). Conversely, intestinal and hepatic **CYP3A4** (and CYP3A5) catalyze minor 23-/24-hydroxylation of calcitriol (PMID 16207822), relevant to strong CYP3A4 inducers (e.g., certain antiepileptics) causing osteomalacia. No human PK trial shows that standard OTC cholecalciferol alters bupropion plasma levels or that bupropion alters serum `25(OH)D`.
- **Absorption & formulation:** Bupropion ER is a controlled-release tablet swallowed whole (with or without food). Vitamin D3 is fat-soluble, optimally absorbed with a meal containing fat. No chelation, precipitation, or release-rate interference is documented.

## 2. Pharmacodynamic & Clinical Evidence Audit

- **Direct pair evidence (very low certainty):** All three PubMed-indexed papers citing both vitamin D3 and bupropion (PMID 30323603, 2018; PMID 31627490, 2019; PMID 32878267, 2020) follow the **same single 62-year-old male patient** with multiple sclerosis, asthma, Ehlers-Danlos syndrome, urticaria, later craniopharyngioma/CN6 palsy, and major depressive disorder (MDD). He used physician-assisted auto-experimentation combining **bupropion + S-adenosylmethionine (SAMe) + vitamin D3 + dimethyl fumarate + yoga/self-hypnosis**. Severe confounding precludes attributing mood improvement specifically to vitamin D3 + bupropion.
- **Broader vitamin D3 depression trials (mixed/modest, not bupropion-specific):**
  - **D-Health RCT (PMID 36462182, 2023; `N = 21,315`, adults aged 60–84, monthly high-dose vitamin D3):** Overall **null** on PHQ-9 (`MD 0.02`, 95% CI `-0.06` to `0.11`; `n = 20,487`), clinically relevant depression (`OR 0.99`), and incident antidepressant use (`HR 1.04`). A subgroup taking antidepressants at baseline showed a small PHQ-9 difference (`MD -0.25`, 95% CI `-0.49` to `-0.01`, `p-interaction = 0.02`).
  - **Dose-response meta-analysis (PMID 39552387, 2024; 31 RCTs, `n = 24,189`):** Small-to-moderate short-term reduction per 1,000 IU/day (`SMD -0.32`, 95% CI `-0.43` to `-0.22`; GRADE moderate), stronger in participants with depressive symptoms (`SMD -0.57`) and ≤24 weeks, but **attenuated to null** at 24–≤52 weeks (`SMD -0.13`) and >52 weeks (`SMD 0.14`, `p < 0.001`).
  - **Primary depression meta-analysis (PMID 37852593, 2024; 18 RCTs):** Small overall effect (`SMD -0.15`, 95% CI `-0.26` to `-0.04`), notable heterogeneity across baseline `25(OH)D` strata.
  - **MDD-specific meta-analysis (PMID 29943744, 2019; 4 RCTs, `n = 948`):** Tentative moderate effect (`Cohen's d = 0.58`, 95% CI `0.45–0.72`), limited by small trial count and methodological bias.
  - **Adjunctive trial feasibility (PMID 29458928, 2018):** A placebo-controlled trial of weekly 28,000 IU vitamin D3 adjunct to antidepressants in non-remitted depression terminated for futility (`9/125` enrolled, `7` completers), highlighting ongoing lack of dedicated adjunctive RCT data.

## 3. Safety & Clinical Discussion Points

- **No additive CNS/bleeding/serotonin/QTc toxicity** is established at standard nutritional intakes.
- **Tolerable Upper Intake Level (UL):** Both **NIH ODS** and **EFSA** set the adult UL at **4,000 IU (100 µg)/day** from all sources combined. Chronic unsupervised megadosing above the UL risks **hypercalcemia** (with rare CNS/neurological sequelae), which warrants extra caution alongside any medication lowering the seizure threshold.
- **Key points for physician/pharmacist review:** Disclose vitamin D3 intake; never adjust or discontinue bupropion ER without prescriber guidance; discuss whether baseline serum `25(OH)D` testing is indicated; swallow ER tablets whole; and review all concurrent medications (especially CYP2D6 substrates and CYP2B6 modulators).

## Verified Sources

- Live-verified PMIDs (`esummary.fcgi`): `32878267`, `31627490`, `30323603`, `32238417`, `27478824`, `16207822`, `39552387`, `36462182` (plus contextual verified PMIDs `37852593`, `29943744`, `29458928`).
- NIH Office of Dietary Supplements — Vitamin D Fact Sheet for Health Professionals.
- NLM DailyMed — Wellbutrin XL (bupropion HCl extended-release) Prescribing Information.

```json
{
  "id": "vitamin_d3_plus_bupropion_extended_release",
  "pair_a": "Vitamin D3",
  "pair_b": "Bupropion (Extended-Release)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Bupropion à libération prolongée",
  "name_en": "Vitamin D3 + Bupropion (Extended-Release)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique établie aux apports standards ; synergie spécifique non démontrée.",
  "subtitle_en": "No established pharmacokinetic or clinical interaction at standard intakes; bupropion-specific synergy unproven.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune interaction médicamenteuse cliniquement établie n'est documentée entre la vitamine D3 (cholécalciférol) aux doses usuelles en vente libre et le bupropion à libération prolongée (LP/XL/SR). Toutefois, l'absence de conflit pharmacocinétique connu ne démontre pas de synergie antidépressive spécifique à ce duo : les seules publications directes proviennent d'une série de cas hautement confondue (n=1, polythérapie). Comme le bupropion LP est un médicament sur ordonnance à risque convulsif dose-dépendant, toute supplémentation (et tout objectif thymique) doit être discuté avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Rated NEUTRAL (severity 1/4). No clinically established drug-supplement interaction is documented between standard over-the-counter vitamin D3 (cholecalciferol) and extended-release bupropion (ER/XL/SR). However, the absence of a known pharmacokinetic conflict does not establish bupropion-specific antidepressant synergy: the only direct human reports come from a single highly confounded case series (n=1, polytherapy). Because bupropion ER is a prescription medication carrying a dose-dependent seizure risk, any vitamin D3 supplementation—particularly with mood-related goals—should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le bupropion est bioactivé principalement par le CYP2B6 en hydroxybupropion actif (PMID 32238417) ; le bupropion et ses métabolites inhibent le CYP2D6. La vitamine D3 n'est pas un substrat du CYP2D6 ni un inhibiteur connu du CYP2B6, et ne présente aucune chélation ni compétition d'absorption avec le comprimé LP. Sur le plan mécanistique, le calcitriol (1α,25-(OH)₂D₃) active le récepteur nucléaire VDR, capable en laboratoire d'induire l'expression de certains gènes de phase I (notamment CYP3A4, avec un dialogue croisé PXR/CAR/VDR impliquant les voies de métabolisation ; PMID 27478824). Le CYP3A4 contribue lui-même à la 23-/24-hydroxylation du calcitriol (PMID 16207822). Aucune donnée humaine n'indique que le cholécalciférol aux apports usuels modifie cliniquement les concentrations plasmatiques de bupropion ou de 25(OH)D.",
  "mechanism_en": "Bupropion is bioactivated primarily by CYP2B6 into active hydroxybupropion (PMID 32238417), and bupropion plus its metabolites inhibit CYP2D6. Vitamin D3 is neither a CYP2D6 substrate nor a known CYP2B6 inhibitor, and shows no chelation or absorption competition with ER tablets. Mechanistically, active calcitriol (1α,25-(OH)₂D₃) activates the nuclear vitamin D receptor (VDR), which can transcriptionally upregulate phase I drug-metabolizing genes (notably CYP3A4, with PXR/CAR/VDR crosstalk affecting phase 0-III disposition pathways; PMID 27478824). Conversely, CYP3A4 mediates minor 23-/24-hydroxylation of calcitriol (PMID 16207822). No human pharmacokinetic data show that standard OTC cholecalciferol meaningfully alters bupropion exposure or that bupropion alters serum 25(OH)D.",
  "clinical_evidence_fr": "Preuve directe très limitée : les trois publications indexées citant conjointement vitamine D3 et bupropion (PMID 30323603, 31627490, 32878267) décrivent le même patient unique (sclérose en plaques, dépression majeure et pathologies multiples) prenant simultanément diméthyl fumarate, SAMe, bupropion, vitamine D3 et approches non médicamenteuses — niveau de preuve causal nul pour un effet propre du duo. Plus largement, les essais randomisés sur la vitamine D3 dans la dépression sont contrastés : l'essai D-Health (n=21 315 ; PMID 36462182) est globalement neutre (PHQ-9 : MD 0,02, IC95% -0,06 à 0,11), avec un léger écart en sous-groupe déjà sous antidépresseurs (MD -0,25 ; p-int=0,02). Une méta-analyse dose-réponse de 31 ECR (n=24 189 ; PMID 39552387) rapporte un modeste effet à court terme (SMD -0,32 par 1 000 UI/j), atténué après 24 semaines.",
  "clinical_evidence_en": "Direct pair evidence is very weak: all three indexed articles mentioning both vitamin D3 and bupropion (PMID 30323603, 31627490, 32878267) follow the same single patient (multiple sclerosis, major depression, comorbidities) concurrently taking dimethyl fumarate, SAMe, bupropion, vitamin D3, and behavioral measures—providing no causal proof of a pair-specific effect. Broader depression trials are mixed: the large D-Health RCT (n=21,315; PMID 36462182) was null overall on PHQ-9 (MD 0.02, 95% CI -0.06 to 0.11), with a small difference among baseline antidepressant users (MD -0.25; p-interaction=0.02). A 2024 dose-response meta-analysis of 31 RCTs (n=24,189; PMID 39552387) found modest short-term reductions (SMD -0.32 per 1,000 IU/day), attenuated beyond 24 weeks. None isolated bupropion ER.",
  "guidance_fr": "Approche réservée à la discussion avec le médecin prescripteur ou le pharmacien. Signaler toute prise de vitamine D3 lors du renouvellement de bupropion LP, et ne jamais modifier ni arrêter le bupropion LP en raison d'une supplémentation. En cas de doute sur un déficit, demander au médecin si un dosage sérique de la 25(OH)D est pertinent. Rester vigilant face aux doses excessives non supervisées : la limite supérieure de sécurité (UL) pour l'adulte est de 4 000 UI (100 µg)/jour (EFSA / NIH ODS), car une hypervitaminose D chronique expose à une hypercalcémie pouvant entraîner des troubles neurologiques. Précaution générale : avaler les comprimés de bupropion LP entiers, et revoir toute autre co-médication (notamment substrats du CYP2D6 ou inhibiteurs du CYP2B6).",
  "guidance_en": "For physician or pharmacist discussion only—not personal dosing advice. Disclose any vitamin D3 supplement when reviewing or renewing extended-release bupropion, and never adjust or discontinue bupropion ER based on supplement use. Ask your clinician whether checking serum 25(OH)D is appropriate before supplementing for low mood or suspected deficiency. Avoid unsupervised megadosing above the adult Tolerable Upper Intake Level (UL) of 4,000 IU (100 µg)/day (NIH ODS / EFSA), as chronic excess vitamin D can cause hypercalcemia with neurological symptoms. Swallow bupropion ER tablets whole and have your pharmacist review all concomitant medications, especially CYP2D6 substrates or CYP2B6 inhibitors.",
  "pmids": [
    "32878267",
    "31627490",
    "30323603",
    "32238417",
    "27478824",
    "16207822",
    "39552387",
    "36462182"
  ],
  "refs": [
    {
      "label": "Brain Sci (2020) — Bupropion, SAMe, vitamin D3 & DMF case review (PMID 32878267)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32878267/"
    },
    {
      "label": "Int J Geriatr Psychiatry (2023) — D-Health RCT: vitamin D3 & depression (PMID 36462182)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36462182/"
    },
    {
      "label": "Psychol Med (2024) — Dose-response meta-analysis: vitamin D3 & depression (PMID 39552387)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "Drug Metab Dispos (2020) — CYP2B6 bupropion hydroxylation (PMID 32238417)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32238417/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "NLM DailyMed — Prescribing information portal (Wellbutrin XL)",
      "url": "https://dailymed.nlm.nih.gov/"
    }
  ]
}
```