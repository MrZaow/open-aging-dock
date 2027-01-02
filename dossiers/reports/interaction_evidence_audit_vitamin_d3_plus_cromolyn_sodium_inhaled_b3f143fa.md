<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_cromolyn_sodium_inhaled | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Cromolyn sodium (inhaled)

**Verdict:** `NEUTRAL` | **Severity:** `1` (mild/benign) | **Evidence class:** OTC × Rx

### 1. Executive Assessment
There is **no documented pharmacokinetic (PK) or adverse pharmacodynamic (PD) interaction** between oral vitamin D3 (cholecalciferol) and inhaled prescription cromolyn sodium (sodium cromoglycate), and **no direct human clinical trial** establishing synergy for the pair. Although preclinical models link active vitamin D signaling to mast-cell stabilization, broader human asthma trials remain negative overall (Cochrane 2023) with limited pediatric heterogeneity. Consequently, the pair is classified as **NEUTRAL (severity 1/4)** rather than `SYNERGY` or `CAUTION`.

### 2. Pharmacokinetic Profile (CYP / UGT / P-gp / Absorption / Elimination)
- **Inhaled cromolyn sodium:** Acts locally in the airways with low systemic exposure. In a human IV/inhalation study using a 20 mg inhaled dose via Spinhaler, a mean total of 2.84 mg was absorbed systemically with rapid two-compartment clearance (PMID `3094571`). A randomized crossover urinary excretion study (n = 11) confirmed markedly higher lung-derived bioavailability after inhalation than after oral ingestion, with no drug detected in urine following oral cromolyn plus activated charcoal (PMID `10383538`). In elderly adults (55–75 years, n = 26) receiving 17.1 or 34.2 mg inhaled cromolyn, terminal elimination half-life was approximately 1.8 h (PMID `28856569`).
- **Absence of metabolism:** Per FDA/DailyMed labeling, cromolyn sodium is **not metabolized** and is excreted rapidly unchanged in approximately equal proportions via urine and bile. Targeted PubMed queries identified **zero** reports implicating CYP3A4, CYP2D6, CYP2C9, UGT, or P-glycoprotein pathways for cromolyn.
- **Vitamin D3 (cholecalciferol):** Hepatically 25-hydroxylated and renally 1α-hydroxylated. A systematic review of 109 human drug–vitamin D reports highlights interactions mainly involving CYP3A4-metabolized drugs (e.g., atorvastatin) and hypercalcemia risk with thiazide diuretics plus calcium/vitamin D, with no signal involving cromolyn (PMID `23307906`).
- **Route/formulation note:** Because vitamin D3 is oral and cromolyn sodium is inhaled, gastrointestinal chelation or absorption interference is irrelevant. FDA labeling cautions against mixing cromolyn inhalation solution with other agents inside a nebulizer reservoir.

### 3. Pharmacodynamic Profile & Clinical Trial Evidence
- **Direct pair literature:** PubMed yielded no human randomized trial combining vitamin D3 and inhaled cromolyn sodium. The pre-fetched hit (PMID `2168354`, 1990) is a rat hemithorax irradiation model testing 13 drugs separately (including cromolyn and vitamin D3) for effects on lung vascular permeability—not a human or combination efficacy trial.
- **Preclinical mast-cell parallel:** In vitro cell-line and murine bone-marrow mast-cell studies show that calcitriol/VDR complexes with Lyn to dampen FcεRI/MyD88-mediated Syk, MAPK, and NF-κB activation and repress TNF-α transcription (PMID `27998003`). While directionally similar to cromolyn's mast-cell stabilizing role, this remains preclinical and does not prove clinical synergy in humans.
- **Human asthma RCT syntheses (broad class):**
  - **Cochrane Review (2023; PMID `36744416`):** 20 double-blind RCTs (15 pediatric, n = 1,155; 5 adult, n = 1,070; mostly cholecalciferol). Vitamin D did **not** reduce severe asthma exacerbations requiring systemic corticosteroids (OR 1.04, 95% CI 0.81–1.34; I² = 0%; 14 studies, n = 1,778; high-quality evidence), exacerbation rate (RR 0.86, 95% CI 0.62–1.19), or serious adverse events (OR 0.89, 95% CI 0.56–1.41).
  - **Pediatric meta-analysis (2024; PMID `39421966`):** 10 RCTs (n = 1,243 children) reported fewer exacerbations with vitamin D3 (RR 0.62, 95% CI 0.44–0.87; p = 0.01). Neither meta-analysis isolated inhaled cromolyn co-administration.
- **Organ toxicity / adverse risks:** No bleeding, serotonin, renal, hepatic, or electrolyte interaction is linked to combining oral vitamin D3 with inhaled cromolyn sodium.

### 4. Clinical & Safety Framing (Rx Discussion Only)
Because inhaled cromolyn sodium is a **prescription** preventive medication, patients should discuss any vitamin D3 supplementation with their **physician or pharmacist**. Vitamin D3 does not replace a prescribed controller inhaler or treat acute bronchospasm, and no oral supplement should be mixed into nebulizer solutions. Outside medically supervised correction of documented deficiency, both EFSA and NIH ODS set the adult tolerable upper intake level (UL) for vitamin D at **100 mcg (4,000 IU)/day** from all sources. Review any concomitant medications that *do* interact with vitamin D (e.g., systemic corticosteroids, thiazide diuretics, statins, orlistat) during clinician counseling.

```json
{
  "id": "vitamin_d3_plus_cromolyn_sodium_inhaled",
  "pair_a": "Vitamin D3",
  "pair_b": "Cromolyn sodium (inhaled)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Cromoglicate de sodium (inhalé)",
  "name_en": "Vitamin D3 + Cromolyn sodium (inhaled)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ni clinique documentée ; pas de synergie humaine démontrée malgré une piste préclinique mastocytaire.",
  "subtitle_en": "No documented pharmacokinetic or clinical interaction; no proven human synergy despite a preclinical mast-cell biology overlap.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique indésirable n'est documentée entre la vitamine D3 orale (cholécalciférol) et le cromoglicate de sodium inhalé (sur ordonnance). Les données cliniques humaines ne démontrent toutefois pas de synergie prouvée pour cette association précise : le niveau d'évidence justifie une classification NEUTRE (sévérité 1/4).",
  "verdict_en": "No pharmacokinetic or adverse pharmacodynamic interaction is documented between oral vitamin D3 (cholecalciferol) and inhaled prescription cromolyn sodium. However, human clinical data do not establish proven synergy for this specific combination, supporting a NEUTRAL classification (severity 1/4).",
  "mechanism_fr": "Le cromoglicate de sodium inhalé agit localement comme stabilisateur des mastocytes avec une faible exposition systémique (environ 2,84 mg absorbés en moyenne sur 20 mg inhalés ; biodisponibilité orale minime de la fraction déglutie). Non métabolisé, il n'implique ni CYP450 (ex. CYP3A4), ni UGT, ni glycoprotéine P : il est éliminé rapidement sous forme inchangée (demi-vie ~1,8 h) par voies rénale et biliaire. Les interactions connues de la vitamine D3 concernent plutôt les substrats/inducteurs du CYP3A4, l'orlistat, les corticoïdes ou les diurétiques thiazidiques. In vitro et chez la souris, la vitamine D active (calcitriol/VDR) module aussi la stabilité mastocytaire via l'axe Lyn/Syk/MAPK/NF-κB et TNF-α, sans chevauchement métabolique ni preuve d'amplification clinique chez l'humain.",
  "mechanism_en": "Inhaled cromolyn sodium acts locally as a mast-cell stabilizer with limited systemic exposure (mean 2.84 mg absorbed from a 20 mg inhaled dose; minimal oral bioavailability of the swallowed fraction). Because it is not metabolized, it avoids hepatic CYP450 (e.g., CYP3A4), UGT, and P-glycoprotein pathways and is cleared rapidly unchanged (t1/2 ~1.8 h) via urinary and biliary excretion. Known vitamin D3 interactions instead involve CYP3A4 drugs, orlistat, corticosteroids, or thiazide diuretics. In vitro and in mice, active vitamin D (calcitriol/VDR) also supports mast-cell stability via Lyn/Syk/MAPK/NF-κB and TNF-α repression, representing a theoretical biological parallel without metabolic overlap or proven clinical potentiation in humans.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué directement l'association vitamine D3 + cromoglicate de sodium inhalé. Les rares références PubMed mentionnant les deux molécules sont précliniques, comme une étude chez le rat sur la perméabilité pulmonaire radio-induite (PMID 2168354) testant 13 agents séparément. Concernant la vitamine D dans l'asthme en général, la revue Cochrane 2023 (20 ECR, 1 155 enfants et 1 070 adultes ; PMID 36744416) ne montre aucun effet sur les exacerbations sévères (OR 1,04 ; IC 95 % 0,81–1,34 ; preuve de haute qualité) ni sur les événements indésirables graves (OR 0,89 ; IC 95 % 0,56–1,41). Une méta-analyse pédiatrique 2024 (10 ECR, n = 1 243 ; PMID 39421966) suggère moins d'exacerbations (RR 0,62 ; IC 95 % 0,44–0,87), mais hors co-administration spécifique avec le cromoglicate. La revue systématique des interactions vitamine D-médicaments (PMID 23307906) ne signale aucun risque avec le cromoglicate.",
  "clinical_evidence_en": "No human clinical trial has directly evaluated vitamin D3 combined with inhaled cromolyn sodium. PubMed overlap is limited to preclinical work, such as a 1990 rat radiation-induced lung permeability study (PMID 2168354) testing 13 drugs separately. For vitamin D in asthma broadly, the 2023 Cochrane Review (20 RCTs; 1,155 children, 1,070 adults; PMID 36744416) found no effect on severe exacerbations requiring systemic corticosteroids (OR 1.04, 95% CI 0.81–1.34; high-quality evidence) or serious adverse events (OR 0.89, 95% CI 0.56–1.41). A 2024 pediatric meta-analysis (10 RCTs, n=1,243; PMID 39421966) reported fewer exacerbations (RR 0.62, 95% CI 0.44–0.87), underscoring pediatric heterogeneity, yet not specific to inhaled cromolyn. A systematic review of 109 human drug–vitamin D reports (PMID 23307906) identified no cromolyn interaction signal.",
  "guidance_fr": "Le cromoglicate de sodium inhalé étant un médicament sur ordonnance, toute prise concomitante de vitamine D3 doit être discutée avec votre médecin ou pharmacien dans le cadre de votre suivi respiratoire. Ne remplacez jamais ni n'ajustez un traitement prophylactique inhalé sans avis médical : la vitamine D3 ne constitue pas un substitut au cromoglicate ni un traitement de crise d'asthme. Ne mélangez aucun complément ou autre liquide dans la chambre du nébuliseur. Pour un usage général chez l'adulte hors déficit suivi médicalement, la limite supérieure tolérable (EFSA et NIH ODS) est de 100 µg (4 000 UI)/jour toutes sources confondues. Signalez au professionnel de santé tout autre médicament associé (corticoïdes, diurétiques thiazidiques, statines).",
  "guidance_en": "Because inhaled cromolyn sodium is a prescription medication, review concurrent vitamin D3 use with your physician or pharmacist as part of routine asthma care. Never replace or modify a prescribed preventive inhaler based on supplement intake: vitamin D3 is not a substitute for cromolyn or rescue therapy. Keep oral vitamin D3 strictly separate from nebulizer administration, as mixing cromolyn solution with other agents in a nebulizer is not established. For general adult safety outside medically supervised deficiency treatment, EFSA and NIH ODS set the tolerable upper intake level at 100 mcg (4,000 IU)/day from all sources. Inform your clinician of any other concurrent drugs (e.g., corticosteroids, thiazide diuretics, statins).",
  "pmids": [
    "2168354",
    "3094571",
    "10383538",
    "28856569",
    "23307906",
    "27998003",
    "36744416",
    "39421966"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label: Cromolyn Sodium Inhalation Solution",
      "url": "https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0209cd6c-5c43-0b93-e063-6294a90ac964"
    },
    {
      "label": "NIH ODS: Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "Cochrane 2023: Vitamin D for the management of asthma (PMID 36744416)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36744416/"
    },
    {
      "label": "Allergy 2017: Vitamin D and mast cell stabilization (PMID 27998003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27998003/"
    },
    {
      "label": "Br J Clin Pharmacol 1986: Sodium cromoglycate PK (PMID 3094571)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3094571/"
    },
    {
      "label": "Nutr Clin Pract 2013: Drug-vitamin D interactions (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    }
  ]
}
```