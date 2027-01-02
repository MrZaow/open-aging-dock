<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_aripiprazole_augmentation_in_treatment_resistant | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Aripiprazole Augmentation in TRLLD

**Classification:** `CAUTION` | **Severity:** `2 / 4` (moderate monitoring signal, not a contraindication) | **Type:** OTC × Rx

### 1. Executive Summary
No prospective randomized controlled trials (RCTs) have tested vitamin D3 added to aripiprazole augmentation specifically for treatment-resistant late-life depression (TRLLD), so clinical antidepressant synergy is **unproven**. However, mechanistic and observational therapeutic drug monitoring (TDM) data raise a biologically plausible **pharmacokinetic (PK) caution signal**: higher vitamin D status may induce CYP3A4 and modestly lower serum exposure to CYP3A4-metabolized antipsychotics such as aripiprazole. Because the data are indirect and partly conflicting, this warrants monitoring rather than withholding medically indicated deficiency correction.

### 2. PK & PD Mechanisms
- **CYP3A4 / CYP2D6 pathway:** Aripiprazole is cleared primarily via hepatic CYP2D6 and CYP3A4 to active dehydroaripiprazole. Human intestinal and hepatic cell models show active vitamin D (via VDR) transcriptionally upregulates **CYP3A4**, linked to seasonal clearance shifts for oral CYP3A4 substrates (Lindh et al., 2012, PMID `22903070`). The relationship is reciprocal because CYP3A4 also participates in vitamin D catabolism (Wang et al., 2013, PMID `22985909`).
- **Augmentation context:** In TRLLD, aripiprazole augments a baseline antidepressant. If a co-prescribed antidepressant inhibits CYP2D6 (e.g., certain SSRIs or bupropion), metabolic reliance shifts toward CYP3A4, making any modest CYP3A4-inductive signal theoretically more pertinent.
- **Pharmacodynamic risks:** No direct additive serotonin syndrome, bleeding, QT prolongation, or acute toxicity is established between vitamin D3 alone and aripiprazole. Separate geriatric safety priorities include aripiprazole-related akathisia, parkinsonism, and falls, plus hypercalcemia/renal risk from excessive unmonitored vitamin D3.

### 3. Human Clinical Evidence
- **Pre-fetched check:** PMID `33275251` (Sjögren syndrome and OCD) was unrelated to this pair and excluded.
- **Direct interaction signal (indirect cohort):** In a non-interventional TDM study of 80 patients with schizophrenia (107 samples), **Gaebler et al. (2022, PMID `35380747`)** found a negative association between serum vitamin D and dose-adjusted concentrations of CYP3A4-metabolized antipsychotics—specifically **aripiprazole and quetiapine**—with more therapeutically insufficient dose-normalized levels above median vitamin D. Path analysis suggested any relieving effect of vitamin D was counteracted by lower antipsychotic exposure; the authors recommended TDM when supplementing vitamin D with these drugs.
- **Divergent observation:** Conversely, a schizophrenia case-control study (**Yuan et al., 2020, PMID `32428979`**; n=163 patients, 75 controls) found a *positive* correlation between aripiprazole and vitamin D levels (*r* = 0.319, *p* = 0.025). Potential confounding (sunlight, seasonality, adherence) means causality in prospective supplementation remains unproven.
- **Component RCTs in late-life depression / TRLLD:**
  - *Aripiprazole augmentation:* **IRL-GRey** (Lenze et al., 2015, PMID `26423182`; n=181, >60 y; remission 44% vs 29%, OR 2.0, *p* = 0.03, NNT 6.6; akathisia 26% vs 12%) and **OPTIMUM** (Lenze et al., 2023, PMID `36867173`; n=619, ≥60 y; well-being +4.83 vs +2.04 vs bupropion switch, *p* = 0.014; remission 28.9% vs 19.3%).
  - *Vitamin D3:* **VITAL-DEP** (Okereke et al., 2020, PMID `32749491`; n=18,353, ≥50 y, 2,000 IU/d, median 5.3 y) was negative for depression prevention (HR 0.97, 95% CI 0.87–1.09, *p* = 0.62; PHQ-8 diff 0.01). A 41-RCT meta-analysis (**Mikola et al., 2023, PMID `35816192`**; n=53,235) found modest symptom reduction (*g* = -0.317, *p* < 0.001) but high heterogeneity (*I²* = 88.16%) and **very low GRADE certainty**.

### 4. Clinical Guidance (Physician / Pharmacist Discussion Only)
Never start, adjust, or stop aripiprazole or prescribed antidepressants independently. Discuss baseline **25(OH)D** testing before prolonged supplementation, staying below the NIH ODS/EFSA adult Tolerable Upper Intake Level (**100 mcg / 4,000 IU daily** from all sources) unless medically supervised. When starting, escalating, or stopping vitamin D3 alongside aripiprazole, review mood response, tolerability (akathisia, parkinsonism, falls), serum calcium/renal function, CYP2D6/CYP3A4 co-medications, and optional **aripiprazole TDM** if altered exposure is suspected.

```json
{
  "id": "vitamin_d3_plus_aripiprazole_augmentation_in_treatment_resistant",
  "pair_a": "Vitamin D3",
  "pair_b": "Aripiprazole (augmentation in treatment-resistant late-life depression)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Aripiprazole (dépression tardive résistante)",
  "name_en": "Vitamin D3 + Aripiprazole (late-life resistant depression)",
  "subtitle_fr": "Signal pharmacocinétique via CYP3A4 (baisse possible d'exposition à l'aripiprazole), sans synergie prouvée en dépression tardive résistante",
  "subtitle_en": "Observational CYP3A4 signal of lower aripiprazole exposure; no clinical synergy proven in treatment-resistant late-life depression",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication. Aucun essai clinique randomisé n'a évalué l'ajout de vitamine D3 à une potentialisation par aripiprazole dans la dépression tardive résistante, et aucune synergie antidépressive n'est démontrée pour ce duo. En revanche, une étude observationnelle chez des patients atteints de schizophrénie a observé une baisse des concentrations sériques ajustées à la dose des antipsychotiques métabolisés par CYP3A4 (dont l'aripiprazole) lorsque la vitamine D est plus élevée, via une possible induction transcriptionnelle du CYP3A4 médiée par le récepteur VDR. Ces données restent indirectes et nuancées par une étude divergente. Toute supplémentation ou adaptation de suivi doit être discutée avec le médecin prescripteur ou le pharmacien, en particulier avant de modifier ou d'arrêter un traitement.",
  "verdict_en": "Moderate caution (severity 2/4), not a contraindication. No randomized clinical trial has evaluated adding vitamin D3 to aripiprazole augmentation in treatment-resistant late-life depression (TRLLD), so antidepressant synergy is unproven for this specific pair. However, an observational study in schizophrenia found lower dose-adjusted serum concentrations of CYP3A4-metabolized antipsychotics—including aripiprazole—at higher vitamin D levels, biologically plausible via VDR-mediated CYP3A4 upregulation. Because the clinical evidence is indirect and partly conflicting, this is a monitoring signal rather than a ban on correcting deficiency. Any supplementation plan, laboratory testing, or drug-level follow-up should be discussed exclusively with the prescribing physician or pharmacist.",
  "mechanism_fr": "L'aripiprazole est principalement métabolisé par CYP2D6 et CYP3A4 en déhydroaripiprazole actif. Or, des travaux mécanistiques montrent que la vitamine D active (via le récepteur VDR) peut augmenter la transcription de CYP3A4 dans les entérocytes et les hépatocytes humains, un phénomène évoqué pour expliquer des variations saisonnières de clairance de substrats oraux de CYP3A4. Une élévation du statut en vitamine D pourrait donc théoriquement accélérer l'élimination de l'aripiprazole et abaisser son exposition plasmatique — un effet potentiellement plus sensible si l'antidépresseur associé inhibe CYP2D6 (contexte fréquent en potentialisation). L'interaction est aussi bidirectionnelle : CYP3A4 intervient dans le catabolisme de la vitamine D. Aucun risque pharmacodynamique direct (syndrome sérotoninergique, saignement, QTc) n'est établi pour la vitamine D3 seule avec l'aripiprazole.",
  "mechanism_en": "Aripiprazole is cleared primarily via hepatic CYP2D6 and CYP3A4 to its active metabolite dehydroaripiprazole. Experimental human cell studies show that vitamin D, signaling through the vitamin D receptor (VDR), can upregulate CYP3A4 transcription in intestinal and hepatic tissue, potentially contributing to seasonal variation in oral drug clearance. Higher vitamin D status could therefore modestly accelerate CYP3A4-mediated aripiprazole clearance and reduce serum exposure—a pathway that warrants closer attention when aripiprazole augments a co-prescribed antidepressant that inhibits CYP2D6. The interplay is reciprocal, as CYP3A4 also participates in vitamin D inactivation. No direct pharmacodynamic toxicity (e.g., serotonin syndrome, bleeding, or QT prolongation) is established between vitamin D3 alone and aripiprazole.",
  "clinical_evidence_fr": "Aucune étude prospective n'a testé ce duo dans la dépression tardive résistante (DTR). L'efficacité de l'aripiprazole en potentialisation dans la DTR repose sur des essais dédiés (IRL-GRey, n=181, rémission 44 % vs 29 %, NNT 6,6 ; OPTIMUM, n=619, amélioration supérieure du bien-être vs switch au bupropion). Pour la vitamine D3, l'essai VITAL-DEP (n=18 353, ≥50 ans, 2 000 UI/j, 5,3 ans) a été négatif en prévention de la dépression (HR 0,97 ; p=0,62), et une méta-analyse de 41 ECR (n=53 235) rapporte un effet modeste mais à certitude GRADE très faible (I²=88 %). Sur l'interaction, Gaebler et al. (2022, schizophrénie, 80 patients, 107 dosages) observent plus de concentrations insuffisantes d'aripiprazole et de quétiapine chez les sujets au-dessus de la médiane de vitamine D, alors que Yuan et al. (2020) trouvent au contraire une corrélation positive (r=0,319 ; p=0,025).",
  "clinical_evidence_en": "No prospective trial has tested vitamin D3 plus aripiprazole in TRLLD. Aripiprazole augmentation itself is supported by two landmark TRLLD RCTs: IRL-GRey (n=181, >60 y; remission 44% vs 29%, NNT 6.6; akathisia 26% vs 12%) and OPTIMUM (n=619, ≥60 y; greater well-being gain vs bupropion switch, p=0.014). By contrast, VITAL-DEP (n=18,353, ≥50 y, 2,000 IU/d, median 5.3 y) found no depression-prevention benefit for vitamin D3 (HR 0.97, p=0.62), and a 41-RCT meta-analysis (n=53,235) showed modest symptom reduction (Hedges' g -0.317) with extreme heterogeneity (I²=88.16%) and very low GRADE certainty. Directly regarding the pair, cross-sectional TDM data in schizophrenia (Gaebler et al., 2022; 80 patients, 107 samples) linked higher vitamin D to subtherapeutic dose-adjusted aripiprazole/quetiapine levels, whereas Yuan et al. (2020) observed a positive correlation (r=0.319, p=0.025).",
  "guidance_fr": "Discussion médicale et pharmaceutique indispensable : ne jamais débuter, majorer ou interrompre l'aripiprazole ni modifier une prescription sans l'avis du médecin. Avant toute supplémentation prolongée en vitamine D3 chez un senior traité par aripiprazole, le médecin peut évaluer le statut 25(OH)D afin de corriger une carence avérée de façon encadrée, sans dépasser la limite supérieure de sécurité adulte (100 µg ou 4 000 UI/j toutes sources confondues selon l'EFSA et le NIH) hors suivi médical. En cas d'introduction ou d'arrêt d'une supplémentation notable, discuter avec le psychiatre ou le pharmacien d'une surveillance clinique de la réponse dépressive et de la tolérance (akathisie, chutes, symptômes parkinsoniens), et éventuellement d'un suivi thérapeutique pharmacologique (dosage plasmatique) de l'aripiprazole, ainsi que des co-prescriptions inhibant CYP2D6 ou CYP3A4 et de la calcémie.",
  "guidance_en": "For physician and pharmacist discussion only—never start, adjust, or stop aripiprazole or alter prescribed therapy independently. Before long-term vitamin D3 supplementation in an older adult taking aripiprazole, clinicians typically assess baseline 25(OH)D so documented deficiency is treated safely while avoiding chronic intakes above the adult tolerable upper intake level (100 mcg / 4,000 IU daily from all sources per NIH ODS and EFSA) unless medically supervised. If vitamin D3 supplementation is started, increased, or discontinued alongside aripiprazole, discuss monitoring mood response and tolerability (akathisia, parkinsonism, falls), considering therapeutic drug monitoring (serum aripiprazole levels) if exposure changes are suspected, checking serum calcium/renal status, and reviewing co-prescribed antidepressants or other drugs affecting CYP2D6 or CYP3A4.",
  "pmids": [
    "35380747",
    "32428979",
    "22985909",
    "22903070",
    "36867173",
    "26423182",
    "32749491",
    "35816192"
  ],
  "refs": [
    {
      "label": "Gaebler et al. (2022) Br J Clin Pharmacol — Vitamin D & antipsychotic/aripiprazole exposure (PMID 35380747)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35380747/"
    },
    {
      "label": "Yuan et al. (2020) J Clin Pharmacol — Atypical antipsychotics & vitamin D levels (PMID 32428979)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32428979/"
    },
    {
      "label": "Wang et al. (2013) J Steroid Biochem Mol Biol — Vitamin D & CYP3A4 interplay (PMID 22985909)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    },
    {
      "label": "Lenze et al. (2023) N Engl J Med — OPTIMUM aripiprazole augmentation in TRLLD (PMID 36867173)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36867173/"
    },
    {
      "label": "Lenze et al. (2015) Lancet — IRL-GRey aripiprazole augmentation in TRLLD (PMID 26423182)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26423182/"
    },
    {
      "label": "Okereke et al. (2020) JAMA — VITAL-DEP vitamin D3 & late-life depression RCT (PMID 32749491)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32749491/"
    }
  ]
}
```