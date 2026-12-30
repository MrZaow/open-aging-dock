<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_tadalafil_2_5_5_mg | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Low-Dose Tadalafil (2.5–5 mg)

**Verdict: NEUTRAL (Severity 1/4 — benign co-use; no proven PK hazard; no RCT-proven add-on synergy).**

### 1. Pharmacokinetic Assessment (CYP3A4 / VDR Axis)
- **Tadalafil PK (PMID 16487221; DailyMed/FDA label):** Integrated analysis of 13 studies (n=237 healthy adults, single 2.5–20 mg doses) reported mean half-life 17.5 h (5th–95th percentiles 11.5–29.6 h), oral clearance CL/F 2.48 L/h, and no clinically meaningful BMI, age, sex, or dosing-time effects. Per FDA labeling, tadalafil is cleared mainly via **CYP3A4**; potent inhibitors cap once-daily dosing at 2.5 mg, while strong inducers lower exposure.
- **Vitamin D3 ↔ CYP3A4 interplay (PMID 22985909):** Active 1,25(OH)2D3 activates VDR and can transcriptionally upregulate intestinal and hepatic CYP3A4, while CYP3A4 also catabolizes vitamin D metabolites.
- **Indirect human PK signals (PMID 18754003, 35678297):** In atorvastatin-treated adults (n=16), 800 IU/day vitamin D for 6 weeks reduced atorvastatin and active metabolite concentrations (P<0.001) yet lowered LDL-C and total cholesterol (P<0.005). In an oral midazolam (2 mg) probe study in adults with 25(OH)D <30 ng/mL, cholecalciferol repletion raised median midazolam clearance by 10.5 L/h (IQR 0.62–16.7 L/h) in controls (n=5), with no change in CKD (n=14).
- **Key gap:** No human DDI trial has tested whether vitamin D3 alters tadalafil AUC or Cmax. Clinically, standard intakes show no signal of reduced tadalafil efficacy.

### 2. Direct Clinical Evidence (Pharmacodynamics)
All three direct studies tested **tadalafil 5 mg daily**; **none tested 2.5 mg daily**, and **none was a double-blind add-on RCT**:
- **Demirci et al., 2021 (PMID 33789318) — Retrospective comparative (n=111):** Men with ED and vitamin D deficiency received tadalafil 5 mg/day alone (n=58) or plus 4,000 IU vitamin D3 (n=53). Both improved on IIEF-15 (p<0.001); median erectile function (p=0.01) and desire (p<0.001) rose more with added D3. *Limits:* retrospective, non-randomized.
- **Ermec et al., 2022 (PMID 35593536) — Uncontrolled pilot (n=84):** LUTS/ED non-responders to 1 month of tadalafil 5 mg/day with 25(OH)D <20 ng/mL received **100,000 IU/week** oral D3 for 1 month plus tadalafil. IIEF-EF rose (10.73±6.12 to 24.18±4.87, p=0.001) and IPSS fell (9.12±7.16 to 3.11±1.08, p=0.003). *Limits:* single-arm pre-post design and high loading dose.
- **Yang et al., 2026 (PMID 41699327) — Prospective cohort (n=172):** At 1 month on tadalafil 5 mg/day (88.4% improved), baseline 25(OH)D predicted response (aHR 1.60 per ng/mL, 95% CI 1.31–1.95), inflection at **≤19.6 ng/mL**; patients ≥20 ng/mL responded faster. *Limits:* observational, single center, short follow-up.
- **Counterweight — D-Health RCT (PMID 38479897):** Exploratory analysis (n=8,920 men aged 60–84 y, 60,000 IU/month vs placebo for 3 years; mean 25(OH)D 106 vs 76 nmol/L) found **no ED benefit** (58.8% vs 59.0%; PR 1.00, 95% CI 0.97–1.03).

### 3. Why NEUTRAL (Severity 1/4)
- **Not CAUTION:** No hypotension, bleeding, renal, hepatic, electrolyte, or cardiac interaction is established, and theoretical VDR–CYP3A4 induction is unconfirmed for tadalafil.
- **Not SYNERGY:** Positive signals are limited to **deficiency correction (<20 ng/mL)** in non-randomized/uncontrolled studies, while D-Health is null in mostly replete men. Without an add-on RCT, `SYNERGY` would overstate certainty.

### 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Tadalafil is prescription-only; never start, stop, or adjust dosing without a physician or pharmacist. Routine nutritional vitamin D3 requires no special spacing. Patients with poor response may ask their prescriber about testing serum 25(OH)D. Respect the **NIH ODS adult UL of 4,000 IU/day (100 mcg/day)** from all sources unless a clinician supervises high-dose repletion with calcium and 25(OH)D monitoring. Always review CYP3A4 modulators, alpha-blockers, antihypertensives, and strictly contraindicated nitrates or guanylate cyclase stimulators.

```json
{
  "id": "vitamin_d3_plus_low_dose_tadalafil_2_5_5_mg",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose Tadalafil (2.5–5 mg)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Tadalafil faible dose (2,5–5 mg)",
  "name_en": "Vitamin D3 + Low-Dose Tadalafil (2.5–5 mg)",
  "subtitle_fr": "Aucune interaction pharmacocinétique avérée ; intérêt potentiel limité à la correction d’une carence (<20 ng/mL) sous avis médical.",
  "subtitle_en": "No proven pharmacokinetic hazard; preliminary benefit limited to correcting deficiency (<20 ng/mL) under medical review.",
  "verdict_fr": "Classification : NEUTRE (sévérité 1/4). Aucune interaction pharmacocinétique cliniquement démontrée ni contre-indication n’existe entre la vitamine D3 (cholécalciférol) en vente libre et le tadalafil quotidien à faible dose (2,5–5 mg, sur ordonnance). Sur le plan clinique, aucune synergie n’est établie par essai randomisé contrôlé : les trois études directes positives à 5 mg/j sont observationnelles ou pilotes et portent sur la correction d’une carence (<20 ng/mL), tandis qu’un vaste essai randomisé (D-Health) est négatif chez des hommes globalement non carencés.",
  "verdict_en": "Classification: NEUTRAL (severity 1/4). No clinically demonstrated pharmacokinetic interaction or contraindication exists between OTC vitamin D3 (cholecalciferol) and daily low-dose prescription tadalafil (2.5–5 mg). No randomized controlled trial establishes true add-on synergy: the three positive direct studies at 5 mg/day are observational or uncontrolled pilots centered on correcting deficiency (<20 ng/mL), whereas the large D-Health RCT showed no ED benefit in predominantly replete older men.",
  "mechanism_fr": "Le tadalafil (demi-vie moyenne 17,5 h, CL/F 2,48 L/h) est principalement métabolisé par le CYP3A4 ; les inhibiteurs puissants augmentent son exposition et les inducteurs forts la réduisent. Le cholécalciférol active le récepteur VDR (via le calcitriol), capable d’induire la transcription du CYP3A4 intestinal et hépatique ; le CYP3A4 catabolise aussi la 25(OH)D3 (voie bidirectionnelle). Chez l’humain, la vitamine D a abaissé les taux d’atorvastatine et accru la clairance du midazolam oral chez des témoins sains, sans effet dans la maladie rénale chronique. Aucune étude pharmacocinétique n’a toutefois testé la vitamine D3 sur l’exposition au tadalafil. En pharmacodynamie, la carence en vitamine D est liée à une dysfonction endothéliale pouvant atténuer la voie NO/cGMP ciblée par les inhibiteurs de la PDE5.",
  "mechanism_en": "Tadalafil (mean half-life 17.5 h, CL/F 2.48 L/h) is primarily cleared via CYP3A4; potent inhibitors raise exposure and strong inducers reduce it. Cholecalciferol (via calcitriol-activated VDR) can transcriptionally induce intestinal and hepatic CYP3A4, while CYP3A4 also catabolizes 25(OH)D3 (bidirectional interplay). In human studies, vitamin D lowered atorvastatin concentrations and increased oral midazolam clearance in healthy controls (though not in CKD patients). However, no human pharmacokinetic study has tested whether vitamin D3 alters tadalafil AUC or Cmax. Pharmacodynamically, vitamin D deficiency is linked to impaired endothelial nitric oxide signaling, providing a biological rationale for why normalizing deficient status could support cGMP-mediated PDE5 inhibitor responsiveness without additive toxicity.",
  "clinical_evidence_fr": "Aucun essai randomisé en double aveugle n’évalue l’ajout de vitamine D3 au tadalafil 2,5 ou 5 mg/j (et aucune étude directe n’a testé 2,5 mg). Trois études humaines portent sur 5 mg/j : une étude rétrospective (n=111, dysfonction érectile et carence) rapporte des gains supérieurs avec 4 000 UI de D3 sur la fonction érectile (p=0,01) et le désir (p<0,001) ; un pilote ouvert non contrôlé (n=84 non-répondeurs, 25(OH)D <20 ng/mL) observe après 1 mois de D3 100 000 UI/semaine une hausse de l’IIEF-EF (10,73→24,18, p=0,001) et une baisse de l’IPSS (9,12→3,11, p=0,003) ; une cohorte prospective (n=172) lie un taux basal plus élevé à une meilleure réponse (HRa 1,60/ng/mL ; IC 95 % 1,31–1,95), inflexion ≤19,6 ng/mL. À l’inverse, l’essai D-Health (n=8 920, 60 000 UI/mois, 3 ans) est nul sur la DE (PR 1,00 ; IC 95 % 0,97–1,03).",
  "clinical_evidence_en": "No double-blind randomized trial has tested vitamin D3 add-on to daily tadalafil 2.5 or 5 mg (and no direct study evaluated 2.5 mg). Three human studies examined tadalafil 5 mg/day: a retrospective comparative study (n=111, ED with deficiency) reported greater gains with 4,000 IU vitamin D3 in erectile function (p=0.01) and desire (p<0.001); an uncontrolled single-arm pilot (n=84 non-responders, 25(OH)D <20 ng/mL) found 1 month of 100,000 IU/week D3 raised IIEF-EF (10.73→24.18, p=0.001) and lowered IPSS (9.12→3.11, p=0.003); and a prospective cohort (n=172) linked higher baseline 25(OH)D to faster/better response (aHR 1.60 per ng/mL; 95% CI 1.31–1.95), inflection at ≤19.6 ng/mL. Conversely, the D-Health RCT (n=8,920, 60,000 IU/month, 3 years) found no ED benefit overall (PR 1.00; 95% CI 0.97–1.03).",
  "guidance_fr": "Le tadalafil étant un médicament sur ordonnance, toute association ou adaptation doit être discutée exclusivement avec un médecin ou un pharmacien — ne jamais modifier la dose sans avis médical. En pratique, l’absence d’interaction pharmacocinétique démontrée ne justifie pas d’arrêt ni d’espacement systématique lors d’une supplémentation nutritionnelle standard en vitamine D3. Il peut être pertinent d’aborder avec le prescripteur l’opportunité d’un dosage de la 25(OH)D sérique, surtout en cas de réponse insuffisante au tadalafil. Éviter les fortes doses sans suivi : la limite supérieure tolérable (NIH ODS) est de 4 000 UI/j (100 µg/j) chez l’adulte ; les schémas de charge élevés exigent une surveillance biologique (calcémie, 25(OH)D). Signaler tout autre traitement modulant le CYP3A4 ou la tension artérielle.",
  "guidance_en": "Because tadalafil is a prescription medication, any co-use, testing, or treatment change must be discussed solely with a physician or pharmacist—never self-adjust dosing. Given the lack of demonstrated pharmacokinetic harm, routine spacing or avoidance is generally not required with standard nutritional vitamin D3 intake. Patients may consider asking their prescriber whether checking serum 25(OH)D is appropriate, particularly when response to daily tadalafil is suboptimal. Avoid unmonitored megadoses: the NIH ODS adult tolerable upper intake level (UL) is 4,000 IU/day (100 mcg/day) from all sources, and high-dose repletion regimens require medical monitoring (e.g., serum calcium and 25(OH)D). Also review concomitant CYP3A4 modulators, nitrates, or antihypertensives with the clinician.",
  "pmids": [
    "16487221",
    "18754003",
    "22985909",
    "33789318",
    "35593536",
    "35678297",
    "38479897",
    "41699327"
  ],
  "refs": [
    {
      "label": "Demirci et al. (2021) — Vitamin D + tadalafil 5 mg in ED with deficiency (Urol Int)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33789318/"
    },
    {
      "label": "Ermec et al. (2022) — Vitamin D repletion in tadalafil 5 mg non-responders (Andrologia)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35593536/"
    },
    {
      "label": "Yang et al. (2026) — Baseline vitamin D and tadalafil 5 mg ED response (Int J Impot Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41699327/"
    },
    {
      "label": "Duarte Romero et al. (2024) — D-Health RCT: vitamin D and ED (Clin Nutr ESPEN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38479897/"
    },
    {
      "label": "Tuey et al. (2022) — Cholecalciferol repletion and midazolam CYP3A4 PK (J Clin Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "DailyMed / FDA — Tadalafil Prescribing Information (CYP3A4 & daily dosing)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?labelall=tadalafil"
    }
  ]
}
```