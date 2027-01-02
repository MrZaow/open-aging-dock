<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pidotimod | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Pidotimod

## Verdict & Evidence Grade
- **Classification:** `NEUTRAL` (Severity: **1 / 4**)
- **Pair Type:** OTC supplement (`Vitamin D3` / cholecalciferol) × Prescription immunostimulant (`Pidotimod`)
- **Direct Human Interaction Evidence:** No randomized controlled trial (RCT), crossover pharmacokinetic (PK) interaction study, or regulatory alert documents a direct PK or pharmacodynamic (PD) interaction—nor confirmed clinical synergy—between vitamin D3 and pidotimod.

## Regulatory & Clinical Context
- **Pidotimod** is a synthetic dipeptide immunostimulant marketed as a **prescription-only (Rx)** medicine in several countries (e.g., Italy/AIFA for adults and children >3 years with documented cell-mediated immunodepression during respiratory or urinary tract infections; restricted in China to adjunctive use up to 60 days). It is not centrally approved across all major jurisdictions.
- **Vitamin D3 (cholecalciferol)** is an OTC fat-soluble prohormone supporting calcium homeostasis and immune signaling. The NIH Office of Dietary Supplements (ODS) sets the Tolerable Upper Intake Level (UL) at 100 mcg (4,000 IU)/day for ages ≥9 years (75 mcg / 3,000 IU for 4–8 years; 63 mcg / 2,500 IU for 1–3 years).

## Pharmacokinetic (PK) Evaluation
- **Metabolism & Elimination (CYP/P-gp/UGT):** Pidotimod undergoes negligible hepatic metabolism, exhibits minimal plasma protein binding, and is excreted predominantly unchanged via the kidneys. It is therefore not expected to modulate CYP2R1, CYP27B1, or CYP24A1 (key vitamin D activation/catabolism enzymes), and cholecalciferol is not known to alter pidotimod renal clearance.
- **Divergent Meal Timing (Indirect Practical Issue):** No direct chelation or transporter competition is known, but optimal food conditions are **opposite**:
  - In a randomized crossover PK trial (n=12 healthy volunteers; PMID `7857345`), taking pidotimod after a standard meal prolonged `Tmax` and **reduced both `Cmax` and `AUC` by 50%** without changing elimination half-life or MRT. Labeling therefore directs empty-stomach intake (away from meals).
  - Conversely, a systematic review of 46 studies (PMID `29025082`) showed vitamin D is **better absorbed with fat-containing meals** (passive diffusion plus lipid/cholesterol transporters), though some fasting absorption still occurs.
  - Taking both together *with a meal* risks halving pidotimod exposure, whereas taking both *fasting* may yield suboptimal cholecalciferol absorption. Separating intake times resolves this tradeoff.

## Pharmacodynamic (PD) Evaluation
- **Immune Pathways:** Pidotimod stimulates dendritic cells, enhances Toll-like receptor (TLR) expression, and promotes cytokines such as IL-2 and IFN-γ (PMID `40937306`). Vitamin D3 acts via the vitamin D receptor (VDR) to support innate antimicrobial defense while tempering excessive inflammatory signaling.
- **Safety Overlaps:** No overlapping bleeding, serotonergic, QT-prolonging, hepatotoxic, nephrotoxic, or hypercalcemic risk is linked to combining them. Class cautions for pidotimod in autoimmune or hyper-IgE conditions apply independently of vitamin D3.

## Human Clinical Evidence Review
- **Direct Co-Administration:** Only one PubMed-indexed clinical report mentions both agents: an uncontrolled observational series of 32 unvaccinated SARS-CoV-2-infected adults receiving monoclonal antibodies plus home therapy with pidotimod (800 mg twice daily, 10 days) and cholecalciferol (2,000 IU, 20 days) (PMID `36840489`). None were hospitalized, but small sample size, absent controls, and confounding monoclonal antibody treatment preclude synergy or PK conclusions.
- **Consensus & Monotherapy Context:** An international pediatric consensus on recurrent respiratory tract infections (PMID `33213053`) reviews immunostimulants and vitamin D separately without endorsing routine combination therapy.
- **Pidotimod Monotherapy:** Meta-analyses suggest modest pediatric RTI reductions without excess adverse events vs placebo: 29 RCTs (n=4,344; only 8 double-blind; AE RR 1.05, 95% CI 0.72–1.54; PMID `30530167`) and 14 studies (n=2,400; −0.19 RTIs/month; AE RR 1.07, 95% CI 0.66–1.71; PMID `34535904`).
- **Vitamin D Monotherapy:** The updated 2025 *Lancet Diabetes Endocrinol* meta-analysis (40 RCTs, n=61,589; PMID `39993397`) found no statistically significant overall reduction in acute respiratory infections (OR 0.94, 95% CI 0.88–1.00, p=0.057; SAE OR 0.96, 95% CI 0.90–1.04).

## Clinical Guidance
Because pidotimod is a prescription-only agent, any initiation or concurrent use with OTC vitamin D3 should be reviewed exclusively with a **physician or pharmacist**. If both are clinically appropriate, separating pidotimod (empty stomach) from vitamin D3 (with a fat-containing meal) preserves absorption without requiring pair-specific lab monitoring.

```json
{
  "id": "vitamin_d3_plus_pidotimod",
  "pair_a": "Vitamin D3",
  "pair_b": "Pidotimod",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pidotimod",
  "name_en": "Vitamin D3 + Pidotimod",
  "subtitle_fr": "Aucune interaction directe démontrée ; décaler les prises (à jeun vs repas) et valider avec le médecin",
  "subtitle_en": "No direct interaction shown; separate timing (fasting vs meal) and review with a physician",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol, OTC) et le pidotimod (immunostimulant sur ordonnance), et aucun essai randomisé ne démontre de synergie clinique. Le seul point pratique concerne la prise alimentaire : le pidotimod s'administre à jeun alors que la vitamine D3 est mieux absorbée avec un repas contenant des lipides. Toute association doit être discutée avec un médecin ou un pharmacien.",
  "verdict_en": "No clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented between OTC vitamin D3 (cholecalciferol) and prescription pidotimod, and no randomized trial proves additive clinical synergy. The main practical nuance is divergent meal timing: pidotimod requires an empty stomach while vitamin D3 is best absorbed with a fat-containing meal. Any combined use should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Le pidotimod est un dipeptide synthétique à métabolisme hépatique négligeable, faiblement lié aux protéines plasmatiques et éliminé majoritairement sous forme inchangée par voie rénale ; il n'interfère donc théoriquement ni avec les enzymes CYP (CYP2R1, CYP27B1, CYP24A1) du métabolisme de la vitamine D, ni avec son élimination. Aucun conflit de transporteurs ou de toxicité d'organe n'est établi. Un décalage alimentaire indirect existe toutefois : un repas standard réduit la Cmax et l'AUC du pidotimod de 50 % (PMID 7857345), tandis que les graisses alimentaires favorisent l'absorption intestinale de la vitamine D3 (PMID 29025082). Sur le plan pharmacodynamique, le pidotimod stimule les cellules dendritiques, les récepteurs TLR et l'IL-2/IFN-γ (PMID 40937306), sans antagonisme direct établi avec la signalisation VDR.",
  "mechanism_en": "Pidotimod is a synthetic dipeptide with negligible hepatic metabolism, minimal plasma protein binding, and predominantly unchanged renal excretion, so it is not expected to alter CYP2R1/CYP27B1/CYP24A1 vitamin D metabolism or compete for systemic clearance. No shared transporter antagonism or overlapping organ toxicity is established. However, an indirect meal-timing conflict exists: a standard meal lowers pidotimod Cmax and AUC by 50% (PMID 7857345), whereas dietary fat improves intestinal absorption of vitamin D3 (PMID 29025082). Pharmacodynamically, pidotimod stimulates dendritic cells, TLR expression, and IL-2/IFN-γ cytokines (PMID 40937306), with no demonstrated direct antagonism against vitamin D receptor (VDR) immunomodulatory signaling.",
  "clinical_evidence_fr": "Aucun essai randomisé contrôlé ne teste spécifiquement vitamine D3 + pidotimod. Une seule cohorte non contrôlée (n=32, COVID-19 non vaccinés) rapporte leur co-prescription (pidotimod 800 mg 2x/j, 10 j ; cholécalciférol 2000 UI, 20 j) avec des anticorps monoclonaux, sans hospitalisation mais sans preuve causale de synergie ni d'interaction (PMID 36840489). Un consensus pédiatrique les évalue séparément sans protocole combiné (PMID 33213053). En monothérapie, le pidotimod réduit modestement les infections respiratoires pédiatriques sans excès d'effets indésirables (29 ECR, n=4344, qualité hétérogène, RR EI 1,05 ; PMID 30530167 ; 14 études, n=2400, RR EI 1,07 ; PMID 34535904). Pour la vitamine D, la méta-analyse 2025 (40 ECR, n=61 589) n'atteint pas la significativité globale (OR 0,94 ; IC 95 % 0,88–1,00 ; p=0,057 ; PMID 39993397).",
  "clinical_evidence_en": "No RCT specifically tests vitamin D3 plus pidotimod versus monotherapy. One uncontrolled cohort (n=32 unvaccinated COVID-19 patients) co-prescribed pidotimod (800 mg bid, 10 d) and cholecalciferol (2,000 IU, 20 d) with monoclonal antibodies; no hospitalizations occurred, but confounding prevents synergy or PK claims (PMID 36840489). A pediatric consensus evaluates both separately without combined protocols (PMID 33213053). Monotherapy meta-analyses show modest pediatric RTI reductions without excess adverse events for pidotimod (29 RCTs, n=4,344, AE RR 1.05; PMID 30530167; 14 studies, n=2,400, AE RR 1.07; PMID 34535904). For vitamin D, the 2025 meta-analysis (40 RCTs, n=61,589) showed no significant overall ARI reduction (OR 0.94, 95% CI 0.88–1.00, p=0.057; PMID 39993397).",
  "guidance_fr": "Le pidotimod étant un médicament sur ordonnance dont les indications et durées varient selon les pays, toute prise concomitante avec de la vitamine D3 en vente libre doit impérativement être validée avec votre médecin ou votre pharmacien (pas d'automédication ni de conseil de posologie personnalisé). Si le médecin confirme l'association, demander si les prises peuvent être espacées : le pidotimod se prend généralement à jeun (à distance des repas) pour éviter une baisse de 50 % de son absorption, tandis que la vitamine D3 s'absorbe mieux pendant un repas contenant des lipides. Signaler tout terrain auto-immun ou allergique sévère avant d'utiliser un immunostimulant et respecter les plafonds de sécurité de la vitamine D (limite supérieure NIH ODS : 100 µg / 4 000 UI/j dès 9 ans).",
  "guidance_en": "Because pidotimod is a prescription-only medication with country-specific indications and duration limits, any concurrent use with OTC vitamin D3 must be reviewed solely with your physician or pharmacist (never self-directed dosing). If both are clinically approved, ask about separating administration times: pidotimod is typically taken on an empty stomach (away from meals) to avoid a 50% drop in absorption, whereas vitamin D3 absorbs best with a meal containing fat. Disclose any autoimmune condition or severe atopic history prior to immunostimulant therapy, and stay within established vitamin D safety ceilings (NIH ODS Tolerable Upper Intake Level: 100 mcg / 4,000 IU/day for ages 9 years and older).",
  "pmids": [
    "36840489",
    "33213053",
    "7857345",
    "29025082",
    "30530167",
    "34535904",
    "39993397",
    "40937306"
  ],
  "refs": [
    {
      "label": "Ucciferri et al. (2023) - Immun Inflamm Dis (SARS-CoV-2 cohort: pidotimod + cholecalciferol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36840489/"
    },
    {
      "label": "Arzneimittelforschung (1994) - Effect of food on pidotimod bioavailability",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7857345/"
    },
    {
      "label": "Silva & Furlanetto (2018) - Nutr Rev (Intestinal absorption of vitamin D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29025082/"
    },
    {
      "label": "Jolliffe et al. (2025) - Lancet Diabetes Endocrinol (Vitamin D & ARI meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39993397/"
    },
    {
      "label": "Int Immunopharmacol (2019) - Pidotimod pediatric RRTI meta-analysis (29 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30530167/"
    },
    {
      "label": "J Clin Pharmacol (2022) - Pidotimod pediatric RTI modeling meta-analysis (14 studies)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34535904/"
    }
  ]
}
```