<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_telmisartan_arb | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Telmisartan (ARB)

**Classification:** `NEUTRAL` | **Severity:** `1/4` (Mild / Benign) | **Interaction Class:** OTC × Rx (no direct human drug-drug interaction trial)

### 1. Pharmacokinetic Profile
- **Telmisartan clearance:** Primarily excreted unchanged in bile after minor conjugation to an inactive acylglucuronide by **UGT1A3** and hepatic uptake via **SLCO1B3**, with minimal cytochrome P450 involvement. A comprehensive pharmacogenomic study in 188 healthy volunteers receiving single-dose 40 mg telmisartan confirmed that `UGT1A3*2` and sex drive plasma exposure differences of 57–72% reduced AUC0–∞ (`PMID 32498119`).
- **Vitamin D3 (cholecalciferol) metabolism:** Undergoes sequential hepatic 25-hydroxylation and renal 1α-hydroxylation; it is not a recognized substrate, inhibitor, or inducer of UGT1A3 or SLCO1B3.
- **Conclusion (PK):** No clinically relevant absorption, transport, or metabolic interaction is expected or documented on regulatory labeling or standard drug-interaction compendia.

### 2. Pharmacodynamic Interplay & Clinical Outcomes
- **Mechanistic rationale:** Active 1,25-(OH)2D signaling via the vitamin D receptor (VDR) can act as a negative regulator of renin gene transcription, while telmisartan blocks the angiotensin II type 1 (AT1) receptor and exhibits partial PPAR-γ agonism. Because AT1 blockade can trigger a reactive rise in plasma renin, co-administration has been hypothesized to blunt RAAS escape.
- **Direct pair evidence (preclinical only):** Both PubMed records directly combining vitamin D3 and telmisartan are **rat models of metabolic syndrome** (6-week induction, then 6 weeks of telmisartan 5 mg/kg/day ± vitamin D3 10 µg/kg/day). In soleus muscle (`PMID 40516847`) and kidney (`PMID 38653362`), vitamin D3 exhibited complementary antifibrotic effects alongside telmisartan via PPAR-γ/AT1/GLUT4 and Hippo/TGF-β/MMP-9 pathways. These findings are strictly hypothesis-generating and cannot establish human clinical synergy.
- **Human neurohormonal & biomarker RCTs (mixed/null):**
  - *VitD-CHF (`PMID 23895820`, open-label RCT, n=101, 2,000 IU/day D3 × 6 weeks):* Plasma renin activity fell from 6.5 to 5.2 ng/mL/h vs rose from 4.9 to 7.3 ng/mL/h in controls (p=0.002), without changes in NT-proBNP or fibrosis markers.
  - *Styrian Vitamin D Hypertension Trial (`PMID 27098193`, post-hoc analysis, n=188, 2,800 IU/day D3):* Attenuated plasma aldosterone concentration increase (+0.9 vs +3.3 ng/dL, p=0.04).
  - *DAYLIGHT secondary analysis (`PMID 33960201`, double-blind RCT, n=289, 400 vs 4,000 IU/day D3 × 6 months):* Despite raising 25(OH)D (+15.5 vs +4.6 ng/mL, p<0.001), **no differences** were observed in renin, aldosterone, NT-proBNP, HOMA-IR, or hs-CRP (triglycerides increased modestly with high-dose D3: +11.3 vs −6.2 mg/dL, p<0.001).
- **Hard blood pressure endpoints (null):** An individual-patient-data meta-analysis of 46 placebo-controlled RCTs (n=4,541; IPD n=3,092, `PMID 25775274`) found **no blood pressure lowering effect** (trial-level SBP 0.0 mm Hg [95% CI −0.8 to 0.8], p=0.97; DBP −0.1 mm Hg [95% CI −0.6 to 0.5], p=0.84; IPD SBP −0.5 mm Hg [95% CI −1.3 to 0.4], p=0.27).
- **Add-on albuminuria (analog, not OTC D3):** In the *VITAL* trial (`PMID 21055801`, n=281 randomized, type 2 diabetes on background ACEi/ARB), **paricalcitol** (a prescription selective VDR activator, distinct from OTC cholecalciferol) produced a borderline primary endpoint reduction in UACR (−15% vs placebo, 95% CI −28 to 1, p=0.071; −18% at 2 µg/day, p=0.053), with hypercalcemia rates similar to placebo.

### 3. Safety & Monitoring Considerations (Clinician Discussion Only)
- **Electrolytes & renal risk:** Telmisartan independently carries RAAS-blockade risks (notably **hyperkalemia** and renal function changes in susceptible patients), whereas cholecalciferol does **not** cause hyperkalemia. Only **excessive** vitamin D3 intake causes **hypercalcemia/hypercalciuria**, which could indirectly stress kidney function.
- **Combination product caveat:** Patients prescribed fixed-dose **telmisartan/hydrochlorothiazide** (HCTZ) should flag vitamin D3 supplements to their clinician or pharmacist, as thiazide diuretics reduce urinary calcium excretion and can amplify hypercalcemia risk with high-dose vitamin D or calcium.
- **Bottom line:** Calling this combination `SYNERGY` would overstate preclinical rodent studies and inconsistent human surrogates. `NEUTRAL` (severity 1/4) best reflects the absence of documented PK/safety antagonism at standard doses while avoiding unproven antihypertensive claims. All supplementation and monitoring choices (25(OH)D, calcium, potassium, creatinine) remain strictly for physician/pharmacist discussion.

```json
{
  "id": "vitamin_d3_plus_telmisartan_arb",
  "pair_a": "Vitamin D3",
  "pair_b": "Telmisartan (ARB)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Telmisartan (ARA-II)",
  "name_en": "Vitamin D3 + Telmisartan (ARB)",
  "subtitle_fr": "Aucune interaction pharmacocinétique établie ; complémentarité rénine-angiotensine non démontrée chez l'humain.",
  "subtitle_en": "No established pharmacokinetic interaction; renin-angiotensin complementarity remains unproven clinically.",
  "verdict_fr": "Interaction classée neutre (sévérité 1/4). À doses usuelles, la vitamine D3 (cholécalciférol) n'interagit pas de façon cliniquement significative avec le telmisartan, ni sur le plan pharmacocinétique ni en termes d'effets indésirables croisés. Bien que des modèles animaux évoquent une complémentarité métabolique et antifibrotique, aucun essai clinique humain ne démontre de synergie directe de cette association sur la tension artérielle ou les événements cardiovasculaires.",
  "verdict_en": "Classified as neutral (severity 1/4). At standard supplementation doses, vitamin D3 (cholecalciferol) has no clinically meaningful pharmacokinetic or adverse pharmacodynamic interaction with telmisartan. Although rodent studies suggest complementary metabolic and antifibrotic effects, no human clinical trial demonstrates direct synergy of this pairing on blood pressure or cardiovascular outcomes.",
  "mechanism_fr": "Le telmisartan est majoritairement éliminé sous forme inchangée par voie biliaire après une glucuronidation via UGT1A3 et un captage hépatique impliquant SLCO1B3, sans métabolisme CYP majeur (PMID 32498119). Le cholécalciférol n'est ni inhibiteur ni inducteur connu d'UGT1A3 ou de SLCO1B3, ce qui rend une interaction pharmacocinétique peu plausible. Sur le plan pharmacodynamique, le récepteur de la vitamine D (VDR) peut freiner la transcription de la rénine, tandis que le telmisartan bloque le récepteur AT1 et active partiellement PPAR-γ. Toutefois, la vitamine D3 n'induit pas d'hyperkaliémie ; seul un excès de vitamine D3 expose à une hypercalcémie susceptible de solliciter la fonction rénale.",
  "mechanism_en": "Telmisartan is predominantly cleared unchanged via biliary excretion after glucuronidation by UGT1A3 and hepatic uptake involving SLCO1B3, with minimal CYP involvement (PMID 32498119). Cholecalciferol is not a known inhibitor or inducer of UGT1A3 or SLCO1B3, making pharmacokinetic interference unlikely. Pharmacodynamically, vitamin D receptor (VDR) signaling can downregulate renin transcription while telmisartan blocks the AT1 receptor and partially activates PPAR-γ. Vitamin D3 does not cause hyperkalemia; only excessive vitamin D3 intake causes hypercalcemia/hypercalciuria that could indirectly stress kidney function.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a testé directement l'association vitamine D3 + telmisartan. Les deux études directes (PMID 40516847, 38653362) portent sur des rats avec syndrome métabolique, où la vitamine D3 renforce l'effet antifibrotique musculaire et rénal du telmisartan. Chez l'humain, les essais sur la vitamine D3 donnent des signaux hormonaux modestes et divergents : baisse de l'activité rénine dans l'insuffisance cardiaque (VitD-CHF, PMID 23895820) et moindre hausse d'aldostérone dans l'hypertension en analyse post-hoc (PMID 27098193), mais aucun effet sur la rénine ou l'aldostérone dans DAYLIGHT (n=289, PMID 33960201). La méta-analyse sur données individuelles (46 ECR, PMID 25775274) exclut tout effet antihypertenseur de la vitamine D. L'étude VITAL (PMID 21055801) utilisait le paricalcitol (analogue prescrit), avec une baisse limite de l'albuminurie (−15 %, p=0,071).",
  "clinical_evidence_en": "No human clinical trial has directly evaluated vitamin D3 plus telmisartan. Both direct pair studies (PMID 40516847, 38653362) are metabolic syndrome rat models showing enhanced antifibrotic muscle and renal markers. In humans, vitamin D3 data on neurohormonal markers are modest and inconsistent: lower plasma renin activity in heart failure (VitD-CHF, PMID 23895820) and attenuated aldosterone rise in hypertension post-hoc (PMID 27098193), yet no difference in renin or aldosterone in DAYLIGHT (n=289, PMID 33960201). An individual-patient-data meta-analysis of 46 RCTs (PMID 25775274) found no blood pressure reduction (SBP 0.0 mm Hg). In VITAL (PMID 21055801), prescription paricalcitol (not OTC D3) added to ACEi/ARB yielded a borderline UACR drop (−15%, p=0.071).",
  "guidance_fr": "Avant d'initier ou de modifier une supplémentation en vitamine D3 sous telmisartan, parlez-en à votre médecin ou à votre pharmacien. Ne modifiez jamais la dose de telmisartan sans avis médical et n'utilisez pas la vitamine D3 pour remplacer un antihypertenseur. Évitez les fortes doses non supervisées de vitamine D3 en raison du risque d'hypercalcémie/hypercalciurie, en particulier en cas d'insuffisance rénale ou si le telmisartan est associé à un diurétique thiazidique (spécialité combinée telmisartan/HCTZ). Le médecin pourra juger utile de suivre la 25(OH)D, la calcémie, la kaliémie et la créatinine selon votre profil clinique.",
  "guidance_en": "Before starting or changing vitamin D3 supplementation while taking telmisartan, discuss it with your physician or pharmacist. Never adjust telmisartan therapy without medical supervision, and do not rely on vitamin D3 to replace antihypertensive treatment. Avoid unsupervised high-dose vitamin D3 due to hypercalcemia/hypercalciuria risk, especially with chronic kidney disease or if telmisartan is prescribed as a fixed-dose combination with a thiazide diuretic (which reduces urinary calcium excretion). Your clinician can decide whether monitoring 25(OH)D, serum calcium, potassium, or creatinine is appropriate for you.",
  "pmids": [
    "40516847",
    "38653362",
    "32498119",
    "25775274",
    "33960201",
    "27098193",
    "23895820",
    "21055801"
  ],
  "refs": [
    {
      "label": "Beveridge et al. (2015) JAMA Intern Med — Vitamin D & BP IPD Meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "DAYLIGHT RCT (2021) J Am Heart Assoc — Vitamin D3 & RAAS Biomarkers",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33960201/"
    },
    {
      "label": "de Zeeuw et al. (2010) Lancet — VITAL Trial (Paricalcitol + ACEi/ARB)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21055801/"
    },
    {
      "label": "Clin Pharmacol Ther (2020) — Telmisartan UGT1A3 & Sex PK Study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32498119/"
    },
    {
      "label": "Eur J Pharmacol (2025) — Telmisartan + Vitamin D3 Rat MetS Model",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40516847/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```