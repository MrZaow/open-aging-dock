<!-- task_key=generics_evidence_audit:carbenoxolone | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Translational Audit: Carbenoxolone (`carbenoxolone`) — Rx-Only, Doctor-Discussion Summary

> **Scope:** Legacy/off-patent prescription summary for physician discussion only — NOT personal dosing or self-medication advice. **Verdict: `TIER_4` (unfavorable longevity risk-benefit; avoid systemic off-label repurposing).**

## 1. Regulatory & Off-Label Status
- **FDA (US):** Never approved for general systemic marketing.
- **EMA (EU) & MHRA (UK):** No active central EMA or UK systemic authorization. Legacy oral ulcer brands (*Biogastrone*, *Duogastrone*) were withdrawn decades ago due to mineralocorticoid toxicity and safer H2-blockers/PPIs.
- **Availability:** Systemic oral carbenoxolone is obsolete; only niche regional topical oral gels persist. Any systemic longevity use is unapproved/off-label.

## 2. Mechanism & Translational Rationale
Carbenoxolone (glycyrrhetinic acid hemisuccinate) non-selectively inhibits **11β-HSD1** (regenerates cortisol in brain, liver, adipose, bone) and **11β-HSD2** (inactivates cortisol in kidney, colon, placenta; IC50 10–20 nM, PMID 8611140). It also blocks gap junctions/Pannexin-1/LRRC8-VRAC channels and uncouples mitochondria (PMID 43080860), yielding dual neuroprotective/neurotoxic risks (PMID 39961487).

## 3. Landmark Human Clinical Trials
- **Cognition / Aging RCTs (Sandeep et al., *PNAS* 2004, PMID 15071189):** Two double-blind placebo-controlled crossover RCTs of oral carbenoxolone 100 mg TID (+ amiloride 10 mg/day; 8-week washout). Improved verbal fluency at 4 wk in 10 healthy elderly men (55–75 y; P<0.01) and verbal memory at 6 wk in 12 T2D patients (52–70 y; P<0.01). Glycemia, lipids, and plasma cortisol were unchanged.
- **Hepatic Insulin Sensitivity (Walker et al., *JCEM* 1995, PMID 7593419):** Double-blind crossover in 7 healthy men (100 mg q8h × 7 d). Clamp M-value rose modestly (41.1 ± 2.4 vs 44.6 ± 2.3 μmol/kg/min; P<0.03); forearm glucose uptake was unchanged.
- **T2D Glucose Kinetics (Andrews et al., *JCEM* 2003, PMID 12519867):** Double-blind crossover in 6 lean diet-controlled T2D men (HbA1c <8%) + 6 controls (100 mg q8h × 7 d). BP rose and K+ fell. Total cholesterol fell in controls only (5.25 vs 4.78 mmol/L; P<0.01). Hyperglucagonemic glucose output declined in T2D via lower glycogenolysis (1.31 vs 1.01 mg/kg/min; P<0.005); disposal and FFA suppression were unchanged.
- **Tissue PD & Bone:** Adipose microdialysis in 7 men (100 mg single + 300 mg/d × 72 h) reduced interstitial cortisol and lipolysis (PMID 17200165). Seven days at 300 mg/d in 8 men lowered urinary Pyr/Cr and DPyr/Cr (P<0.05) with unchanged formation markers (PMID 10962348).
- **Observational & Successor Data:** A 2026 Taiwan NHIRD retrospective cohort linked anti-PUD drugs including carbenoxolone to lower hyperlipidemia incidence (PMID 42027967; non-causal). Selective brain-penetrant 11β-HSD1 inhibitors (ABT-384, UE2343/Xanamem; PMIDs 23982627, 28012176) gave mixed/null primary cognitive outcomes in Alzheimer's trials (PMID 39941125).

## 4. Observed Trial Regimens (No Personal Dosing Advice)
Trials studied oral **100 mg TID (300 mg/day)** for 5 d–6 wk (or legacy 200 mg/d duodenal capsules). Amiloride 5 mg TID reduced edema, hypertension, and hypokalemia in a double-blind ulcer RCT (n=52 enrolled, 40 analyzed; PMID 7010528) without altering serum levels, but impaired ulcer healing (14/23 vs 16/17).

## 5. Safety, PK, Contraindications & Monitoring
- **Toxicity:** Acquired pseudohyperaldosteronism (PMID 27251484) causes Na+/water retention, edema, hypertension, and hypokalemia (46% [11/24] at 300 mg/d × 4 wk; PMID 4557308), hitting older adults hardest (PMID 4851128).
- **PK & Interactions:** >99% albumin-bound (distinct from warfarin/tolbutamide; chlorpropamide delayed absorption; PMID 6937939), human t1/2 ~13–16 h, hepatic glucuronidation, biliary/fecal excretion with enterohepatic circulation. Log-distributed levels correlate with age and K+ fall (PMID 648939). In CKD (n=7 vs 6 controls), 300 mg/d × 5 d raised SBP/MAP/DBP and lowered K+ (PMID 7920454).
- **Contraindications:** Uncontrolled hypertension, heart failure, CKD/low eGFR, hypokalemia, hepatic impairment, pregnancy (placental 11β-HSD2 blockade).
- **Monitoring:** K+, Na+, bicarbonate, creatinine/eGFR, BP, weight/edema, renin/aldosterone, ECG if low K+, LFTs, lipids, HbA1c.

## 6. Verdict (`TIER_4`)
Withdrawn/unapproved systemic status, steep renal 11β-HSD2 toxicity, off-target liabilities, tiny ≤6-week RCTs without hard endpoints, and mixed/null selective 11β-HSD1 AD trials place **carbenoxolone in `TIER_4`**.

```json
{
  "id": "carbenoxolone",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Carbénoxolone",
  "name_en": "Carbenoxolone",
  "subtitle_fr": "Inhibiteur non sélectif de la 11β-HSD1/2 (dérivé de l'acide glycyrrhétinique)",
  "subtitle_en": "Non-selective 11β-HSD1/2 inhibitor (glycyrrhetinic acid derivative)",
  "verdict_fr": "Niveau 4 — Balance bénéfice/risque défavorable pour la longévité (hors AMM / retiré par voie orale)",
  "verdict_en": "Tier 4 — Unfavorable longevity risk-benefit (unapproved/withdrawn systemically)",
  "profile_fr": "Hémisuccinate synthétique de l'acide glycyrrhétinique (réglisse), historiquement utilisé dans l'ulcère gastroduodénal (Biogastrone, Duogastrone). Son intérêt en géroscience découle de l'inhibition de la 11β-HSD1 intracellulaire, qui régénère le cortisol actif dans le cerveau, le foie et le tissu adipeux. Cependant, il inhibe aussi puissamment la 11β-HSD2 rénale (CI50 10–20 nM), les jonctions communicantes/Pannexine-1 et peut découpler les mitochondries. Aucune autorisation systémique FDA, EMA ou MHRA n'est active pour la longévité ni pour l'ulcère.",
  "profile_en": "Synthetic hemisuccinate derivative of glycyrrhetinic acid (licorice), historically prescribed for peptic ulcers (Biogastrone, Duogastrone). Geroscience interest stems from inhibiting intracellular 11β-HSD1, which regenerates active cortisol in brain, liver, and adipose tissue. However, it potently cross-inhibits renal 11β-HSD2 (IC50 10–20 nM), blocks gap junctions/Pannexin-1, and exhibits mitochondrial uncoupling. No FDA, EMA, or MHRA systemic approval remains active for ulcers or longevity.",
  "dose_form_fr": "Résumé d'essais uniquement — aucun conseil posologique personnel ni automédication. Formulations orales historiques (comprimés/gélules de sel disodique) retirées dans la plupart des pays ; seuls des gels topiques locaux subsistent ponctuellement à l'étranger. Schémas observés dans les essais cliniques publiés : 100 mg trois fois par jour (300 mg/j) par voie orale pendant 5 jours à 6 semaines (parfois 200 mg/j en gélule duodénale historique). Dans les essais cognitifs de 2004, un diurétique épargneur potassique (amiloride 10 mg/j) était co-administré pour limiter la toxicité minéralocorticoïde.",
  "dose_form_en": "Doctor-discussion summary only — NO personal dosing or self-medication advice. Legacy systemic oral forms (disodium salt tablets/capsules) are withdrawn/discontinued in major markets; only niche regional topical oral gels persist. Published clinical trial regimens observed strictly in research settings: 100 mg three times daily (300 mg/day) orally for 5 days to 6 weeks (or legacy 200 mg/day duodenal capsules). In the 2004 cognition crossover RCTs, potassium-sparing amiloride 10 mg/day was co-administered to mitigate renal mineralocorticoid toxicity.",
  "safety_fr": "Risque majeur de pseudohyperaldostéronisme acquis (inhibition de la 11β-HSD2 rénale) : rétention hydrosodée, prise de poids, œdèmes, hypertension et hypokaliémie sévère (jusqu'à 46 % d'événements hydro-électrolytiques à 4 semaines). Risque d'arythmie ou de myopathie hypokaliémique, surtout chez les sujets âgés et insuffisants rénaux. Contre-indications : HTA non contrôlée, insuffisance cardiaque, MRC/eGFR abaissé, hypokaliémie, cirrhose, grossesse (inhibition de la barrière placentaire 11β-HSD2). Suivi biologique en essai/clinique : K+, Na+, créatinine/eGFR, PA, poids, rénine/aldostérone, ECG si hypokaliémie, bilan hépatique, lipides et HbA1c. Interactions : diurétiques thiazidiques/de l'anse, digoxine, corticoïdes, chlorpropamide (absorption retardée).",
  "safety_en": "Major hazard of acquired pseudohyperaldosteronism (renal 11β-HSD2 inhibition): sodium/water retention, weight gain, edema, hypertension, and severe hypokalemia (up to 46% fluid/electrolyte adverse events over 4 weeks). Arrhythmia and hypokalemic myopathy risks rise sharply in elderly or CKD patients. Contraindications: uncontrolled hypertension, heart failure, CKD/reduced eGFR, hypokalemia, hepatic impairment, pregnancy (disrupts placental 11β-HSD2 barrier). Monitoring if discussed medically: K+, Na+, creatinine/eGFR, BP, weight, renin/aldosterone, ECG if low K+, LFTs, lipids, HbA1c. Key interactions: loop/thiazide diuretics, digoxin, corticosteroids, chlorpropamide (delayed absorption).",
  "human_evidence_fr": "Preuves humaines limitées à de très petits essais croisés randomisés en double aveugle (n=6 à 12, ≤6 semaines) : chez 10 hommes âgés sains (55–75 ans), 4 semaines ont amélioré la fluence verbale (P<0,01), et chez 12 diabétiques de type 2 (52–70 ans), 6 semaines ont amélioré la mémoire verbale (P<0,01), sans changement glycémique, lipidique ni du cortisol plasmatique (PMID 15071189). À 7 jours, il a légèrement augmenté la sensibilité hépatique à l'insuline (PMID 7593419) et réduit la glycogénolyse sous hyperglucagonémie (PMID 12519867), ainsi que la lipolyse adipeuse (PMID 17200165). Aucun essai de mortalité ou de fragilité n'existe, et les inhibiteurs sélectifs de 11β-HSD1 (ABT-384, Xanamem) ont donné des résultats cognitifs mixtes ou négatifs (PMID 39941125).",
  "human_evidence_en": "Human efficacy rests on tiny double-blind placebo-controlled crossover RCTs (n=6–12, ≤6 weeks): verbal fluency improved after 4 weeks in 10 healthy elderly men (55–75 y, P<0.01) and verbal memory improved after 6 weeks in 12 T2D patients (52–70 y, P<0.01), with unchanged glycemia, lipids, and plasma cortisol (PMID 15071189). Seven-day crossover clamps showed modest hepatic insulin sensitivity gains (PMID 7593419), lower hyperglucagonemic glycogenolysis in lean T2D (PMID 12519867), and lower adipose lipolysis (PMID 17200165). Zero mortality, frailty, or long-term safety trials exist; subsequent selective 11β-HSD1 inhibitors (ABT-384, Xanamem) yielded mixed/null primary cognitive outcomes in AD (PMID 39941125).",
  "pk_liver_fr": "Forte liaison aux protéines plasmatiques (>99 % à l'albumine sérique, sur un site distinct de la warfarine ou du tolbutamide ; PMID 6937939), ce qui fausse aussi de nombreux essais cellulaires (PMID 43080860). Demi-vie d'élimination humaine prolongée (~13–16 h), glucuronoconjugaison hépatique et excrétion majoritairement biliaire/fécale avec cycle entérohépatique. Les concentrations sériques sont très variables, corrélées à l'âge et à la baisse de kaliémie. Chez les patients insuffisants rénaux, 300 mg/j pendant 5 jours augmentent déjà la PA et abaissent la kaliémie (PMID 7920454). Une revue neurologique 2025 souligne sa toxicité dans les modèles d'AVC hémorragique (PMID 39961487).",
  "pk_liver_en": "Extremely high plasma protein binding (>99% to human serum albumin at a site distinct from warfarin/tolbutamide; PMID 6937939), which also confounds in vitro assays (PMID 43080860). Prolonged human elimination half-life (~13–16 h), hepatic glucuronidation, and predominantly biliary/fecal excretion with enterohepatic recirculation. Serum concentrations vary widely (log-distributed) and correlate with age and falling plasma potassium. In renal impairment, just 5 days at 300 mg/day raises SBP/DBP and lowers K+ (PMID 7920454). A 2025 systematic review flags neurotoxic risks, including worsened hemorrhagic stroke across preclinical models (PMID 39961487).",
  "pmids": [
    "15071189",
    "12519867",
    "7593419",
    "17200165",
    "7920454",
    "7010528",
    "39961487",
    "39941125"
  ],
  "refs": [
    {
      "label": "PubMed — Sandeep et al., PNAS 2004 (PMID 15071189)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15071189/"
    },
    {
      "label": "PubMed — Andrews et al., JCEM 2003 (PMID 12519867)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12519867/"
    },
    {
      "label": "PubMed — Walker et al., JCEM 1995 (PMID 7593419)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7593419/"
    },
    {
      "label": "PubMed — Whitworth et al., Clin Exp Hypertens 1994 (PMID 7920454)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7920454/"
    },
    {
      "label": "PubMed — Ikeuchi et al., Eur J Pharmacol 2025 (PMID 39961487)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39961487/"
    },
    {
      "label": "PubChem — Carbenoxolone (CID 636403)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/636403"
    }
  ]
}
```