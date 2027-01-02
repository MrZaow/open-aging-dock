<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_carvedilol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Vitamin D3 + Carvedilol

**Verdict:** `NEUTRAL` (Severity: `1/4`) — No direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction is documented between standard-dose cholecalciferol and carvedilol. However, human RCTs show **no proven synergy** on blood pressure or heart-failure (HF) mortality, and chronic high-dose supplementation (`4,000 IU/day`) produced an adverse secondary signal in advanced HF.

#### 1. Pharmacokinetic Evaluation (CYP / UGT / P-gp)
- **Carvedilol disposition:** Per the FDA COREG label (DailyMed) and Morgan 1994 (PMID `7914479`), carvedilol is a lipophilic, highly protein-bound racemic β/α1-blocker undergoing extensive hepatic first-pass metabolism (peak 1–2 h; elimination half-life ~4–7 h; food delays absorption; markedly increased bioavailability in liver disease). Aromatic ring oxidation proceeds primarily via **CYP2D6** (4'- and 5'-hydroxylation) and **CYP2C9**, with minor contributions from **CYP3A4**, CYP2C19, CYP1A2, and CYP2E1, followed by **glucuronidation** and sulfation and biliary excretion (<2% unchanged in urine). Carvedilol also interacts with **P-glycoprotein (P-gp)**: amiodarone (CYP2C9/P-gp inhibitor) increases S(−)-carvedilol ≥2-fold, and rifampin cuts carvedilol plasma concentrations by ~70%.
- **Vitamin D3 / VDR interface:** Active 1α,25-(OH)2D3 activates the nuclear **vitamin D receptor (VDR)**, which shares cross-talk with PXR and CAR to regulate phase 0–III drug-metabolizing enzymes and transporters (Prakash et al., 2015; PMID `27478824`). However, vitamin D3 is absent from the FDA carvedilol interaction label, no direct human PK study exists, and physiological replacement does not mimic potent CYP2D6/CYP2C9 inhibitors or rifampin-like inducers.

#### 2. Pharmacodynamic & Clinical Evidence
No clinical trial or case report directly tests vitamin D3 paired with carvedilol. Evidence in carvedilol's primary indications (hypertension, HF with background beta-blockade) informs clinical risk/benefit:
- **Blood pressure (Beveridge et al., 2015; PMID `25775274`):** Systematic review and IPD meta-analysis (46 trials, n=4,541; IPD 27 trials, n=3,092) showed no effect on BP (trial-level SBP 0.0 mm Hg [95% CI −0.8 to 0.8], P=.97; DBP −0.1 mm Hg [−0.6 to 0.5], P=.84; IPD SBP −0.5 mm Hg, P=.27; DBP 0.2 mm Hg, P=.38). No antihypertensive synergy or additive hypotension is expected.
- **Chronic HF — VINDICATE (Witte et al., 2016; PMID `27058906`):** 1-year RCT of 4,000 IU (100 mcg)/day cholecalciferol vs non-calcium placebo in 229 vitamin D–deficient (<50 nmol/L) LVSD patients on optimal medical therapy. Primary endpoint (6-min walk distance) was unchanged; secondary LVEF improved (+6.07% [3.20–8.95], P<0.0001) and LV diameters decreased (LVEDD −2.49 mm, P=0.002; LVESD −2.09 mm, P=0.043).
- **Advanced HF — EVITA (Zittermann et al., 2017; PMID `28498942`):** 3-year RCT of 4,000 IU/day vs placebo in 400 advanced HF patients (25(OH)D <75 nmol/L). All-cause mortality was unchanged (19.6% vs 17.9%; HR 1.09 [0.69–1.71], P=0.726), **MCS implants increased** (15.4% vs 9.0%; HR 1.96 [1.04–3.66], P=0.031), and hypercalcemia occurred in 6.2% vs 3.1% (P=0.192). Authors cautioned against chronic moderately high-dose vitamin D in advanced HF.
- **EVITA RAAS substudy (Zittermann et al., 2018; PMID `30057603`):** In 165 patients (nearly all on beta-blockers, RAAS inhibitors, and diuretics), 4,000 IU/day had no overall effect on renin (P=0.298), aldosterone (P=0.938), phosphate (P=0.051), or FGF-23 (P=0.134); renin rose only in severe deficiency (<30 nmol/L; P=0.010).
- **HF meta-analysis (Chen et al., 2023; PMID `39076451`):** Across 10 RCTs (n=1,099), pooled effects were null for LVEF (MD 0.74, P=0.41), LVEDD (MD −0.59, P=0.25), and BNP (MD −0.08, P=0.34).
- **Calcium co-supplementation caveat (Morvaridzadeh et al., 2020; PMID `32067744`):** Across 8 RCTs, combined calcium + vitamin D showed non-significant SBP change (SMD −0.23 [−0.52 to 0.06]) and small DBP reduction (SMD −0.29 [−0.55 to −0.02]); OTC combo tablets require separate review.

#### 3. Clinical Guidance & Safety Framing
Carvedilol is a prescription drug requiring **physician or pharmacist discussion** before adding or changing any vitamin D3 supplement (no personal dosing advice). The adult tolerable upper intake level (UL) for vitamin D from all sources is **4,000 IU (100 mcg)/day** (NIH ODS / EFSA). In advanced HF, renal impairment, or concurrent diuretic therapy, supplementation and monitoring of 25(OH)D and serum calcium should be guided strictly by the treating clinician.

```json
{
  "id": "vitamin_d3_plus_carvedilol",
  "pair_a": "Vitamin D3",
  "pair_b": "Carvedilol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Carvédilol",
  "name_en": "Vitamin D3 + Carvedilol",
  "subtitle_fr": "Aucune interaction directe documentée aux doses usuelles ; prudence sur les fortes doses au long cours en insuffisance cardiaque avancée.",
  "subtitle_en": "No direct interaction documented at usual doses; caution warranted with long-term high doses in advanced heart failure.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est documentée entre le cholécalciférol à dose standard et le carvédilol (notice FDA DailyMed, littérature PubMed). L'association n'apporte toutefois aucune synergie prouvée sur la tension artérielle ou la mortalité dans l'insuffisance cardiaque, et un essai majeur (EVITA) invite à la prudence vis-à-vis de 4 000 UI/j au long cours dans l'insuffisance cardiaque avancée.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented between standard-dose cholecalciferol and carvedilol (FDA DailyMed label, PubMed literature). However, the combination offers no proven synergy on blood pressure or heart-failure mortality, and a major RCT (EVITA) warrants caution with chronic 4,000 IU/day dosing in advanced heart failure.",
  "mechanism_fr": "Le carvédilol subit un fort premier passage hépatique : oxydation aromatique principalement via CYP2D6 et CYP2C9 (contribution mineure de CYP3A4, CYP2C19, CYP1A2 et CYP2E1), puis glucuroconjugaison et sulfoconjugaison avant élimination biliaire (<2 % inchangé dans les urines) ; il interagit aussi avec la P-glycoprotéine (notice FDA). Si la forme active 1α,25-(OH)2D3 active le récepteur nucléaire VDR capable de réguler des enzymes et transporteurs de phase 0 à III (Prakash 2015), le cholécalciférol nutritionnel ne reproduit pas les interactions majeures des inhibiteurs puissants de CYP2D6/CYP2C9 ou de la rifampicine (~−70 % d'exposition au carvédilol). Sur le plan pharmacodynamique, aucun effet hypotenseur additif ni trouble électrolytique direct n'est établi hors hypercalcémie.",
  "mechanism_en": "Carvedilol undergoes extensive hepatic first-pass metabolism: aromatic ring oxidation primarily via CYP2D6 and CYP2C9 (minor contribution from CYP3A4, CYP2C19, CYP1A2, and CYP2E1), followed by glucuronidation and sulfation prior to biliary excretion (<2% unchanged in urine); it also interacts with P-glycoprotein (FDA label). Although active 1α,25-(OH)2D3 engages the nuclear receptor VDR, which can regulate phase 0–III drug-metabolizing enzyme and transporter genes (Prakash 2015), nutritional cholecalciferol does not replicate the major interactions seen with potent CYP2D6/CYP2C9 inhibitors or rifampin (~70% lower carvedilol exposure). Pharmacodynamically, no additive hypotensive effect or direct electrolyte disturbance is established in the absence of hypercalcemia.",
  "clinical_evidence_fr": "Aucun essai clinique ni rapport de cas ne teste directement la paire vitamine D3 + carvédilol. Sur la tension artérielle, la méta-analyse sur données individuelles de Beveridge 2015 (46 essais, n=4 541) conclut à l'absence d'effet de la vitamine D (PAS : 0,0 mm Hg, P=0,97 ; PAD : −0,1 mm Hg, P=0,84). Dans l'insuffisance cardiaque (majoritairement sous bêtabloquants), VINDICATE (n=229, 4 000 UI/j, 1 an) n'améliore pas le test de marche de 6 min malgré un gain secondaire de FEVG (+6,07 %, P<0,0001). EVITA (n=400, 4 000 UI/j, 3 ans) ne réduit pas la mortalité (HR 1,09, P=0,726) mais montre plus d'assistances circulatoires mécaniques (15,4 % vs 9,0 %, HR 1,96, P=0,031) et 6,2 % vs 3,1 % d'hypercalcémie (P=0,192). Une méta-analyse de 10 essais (Chen 2023, n=1 099) est neutre sur la FEVG, le DTDVG et le BNP. Calcium + vitamine D réduit modestement la PAD (SMD −0,29 ; Morvaridzadeh 2020).",
  "clinical_evidence_en": "No clinical trial or case report directly evaluates the vitamin D3 + carvedilol pair. For blood pressure, the Beveridge 2015 IPD meta-analysis (46 trials, n=4,541) found no effect of vitamin D (SBP 0.0 mm Hg, P=.97; DBP −0.1 mm Hg, P=.84). In heart failure (mostly on background beta-blockers), VINDICATE (n=229, 4,000 IU/d for 1 year) did not improve 6-minute walk distance despite a secondary LVEF increase (+6.07%, P<0.0001). EVITA (n=400, 4,000 IU/d for 3 years) showed no mortality benefit (HR 1.09, P=0.726) but increased mechanical circulatory support implants (15.4% vs 9.0%, HR 1.96, P=0.031) and hypercalcemia (6.2% vs 3.1%, P=0.192). A 10-RCT meta-analysis (Chen 2023, n=1,099) was null for LVEF, LVEDD, and BNP. Calcium + vitamin D co-supplementation modestly lowered DBP (SMD −0.29; Morvaridzadeh 2020).",
  "guidance_fr": "Avant d'associer de la vitamine D3 à un traitement sur ordonnance par carvédilol, demandez toujours l'avis de votre médecin ou pharmacien ; aucune adaptation personnelle de posologie ne doit être entreprise. Vérifiez en particulier s'il s'agit d'une formule combinée calcium + vitamine D3 (à signaler au prescripteur) et si une supplémentation au long cours approche ou dépasse la limite supérieure de sécurité adulte de 4 000 UI (100 µg)/j (NIH ODS/EFSA). En cas d'insuffisance cardiaque avancée, d'insuffisance rénale ou de traitement diurétique associé, la pertinence du dosage, le taux sanguin de 25(OH)D et la calcémie relèvent exclusivement du suivi médical. Signalez tout symptôme inhabituel (nausées, fatigue marquée, soif excessive, vertiges).",
  "guidance_en": "Always discuss taking vitamin D3 alongside prescription carvedilol with your physician or pharmacist; never adjust prescription dosing on your own. Specifically check whether an OTC product combines calcium with vitamin D3 (flag this to your prescriber) and whether chronic intake approaches or exceeds the adult tolerable upper intake level of 4,000 IU (100 mcg)/day (NIH ODS/EFSA). In advanced heart failure, renal impairment, or concurrent diuretic therapy, evaluating the need for supplementation as well as monitoring 25(OH)D and serum calcium belongs strictly under medical supervision. Report unusual symptoms such as nausea, marked fatigue, excessive thirst, or dizziness.",
  "pmids": [
    "28498942",
    "27058906",
    "25775274",
    "39076451",
    "30057603",
    "32067744",
    "27478824",
    "7914479"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — COREG (carvedilol) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39"
    },
    {
      "label": "EVITA RCT — Vitamin D 4000 IU/d in advanced HF (Eur Heart J, 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28498942/"
    },
    {
      "label": "VINDICATE RCT — Vitamin D3 in chronic HF/LVSD (JACC, 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27058906/"
    },
    {
      "label": "Beveridge et al. — Vitamin D & BP IPD meta-analysis (JAMA Intern Med, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Chen et al. — Vitamin D in HF: 10-RCT meta-analysis (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39076451/"
    },
    {
      "label": "Prakash et al. — Nuclear receptors (PXR/CAR/VDR) & DMEs (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27478824/"
    }
  ]
}
```