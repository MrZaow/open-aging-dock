<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_moxonidine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**NEUTRAL (Severity 1/4)** — No direct human clinical trial, case report, or mechanistic pharmacokinetic pathway indicates a clinically significant drug–supplement interaction between **cholecalciferol (vitamin D3)** and **moxonidine**. The only meaningful safety caveat is **indirect**: excessive vitamin D intake can precipitate hypercalciuria, hypercalcemia, and nephrocalcinosis, which could secondarily impair renal function—the primary clearance route for moxonidine.

### 1. Direct Evidence Audit
- **Direct pair search (PubMed):** `0` published human studies or interaction reports directly examining `moxonidine + vitamin D3 / cholecalciferol / calcitriol`.
- **Interaction class status:** Moxonidine carries a low overall drug-interaction liability (*Drugs*, 2006; PMID 16597164), and major interaction resources list no documented direct interaction with cholecalciferol.

### 2. Pharmacokinetic (PK) Assessment
- **Moxonidine clearance (PMID 12584161):** Following oral `[14C]moxonidine` (1 mg) in healthy subjects, absorption is rapid (peak 0.5–2 h) and elimination is almost exclusively renal: **92.3–103.3%** of radioactivity is recovered in urine over 120 h (parent moxonidine most abundant, dehydrogenated moxonidine major metabolite), with only **1.9–7.3%** in feces. Because major hepatic CYP450 pathways play a minimal role, metabolic competition with vitamin D3 activation/catabolism is clinically unlikely.
- **No known absorption/chelation/protein-binding conflict:** Cholecalciferol is fat-soluble and activated via hepatic 25-hydroxylation and renal CYP27B1, then degraded via CYP24A1 (PMID 27588937), with no shared binding or chelation mechanism affecting oral moxonidine.
- **Renal vulnerability (PMID 3191647):** In 24 hypertensive patients receiving moxonidine 0.3 mg/day for 7 days, severe renal impairment (`GFR < 30 mL/min`) vs normal renal function (`GFR > 90 mL/min`) prolonged plasma elimination half-life from **2.6 ± 0.9 h to 6.9 ± 3.7 h** (`p = 0.012`), increased `AUC0-24h` from **5.4 ± 2.7 to 17.2 ± 7.9 µg/L·h** (`p = 0.001`), and lowered apparent total clearance from **1150 ± 602.1 to 369 ± 227.6 mL/min** (`p = 0.001`).

### 3. Pharmacodynamic (PD) Assessment
- **Blood pressure meta-analysis (Beveridge et al., *JAMA Intern Med* 2015; PMID 25775274):** Across **46 RCTs (n = 4,541)**, vitamin D supplementation had no significant effect on SBP (**0.0 mm Hg**, 95% CI −0.8 to 0.8, `P = .97`) or DBP (**−0.1 mm Hg**, 95% CI −0.6 to 0.5, `P = .84`), confirmed in individual patient data (**27 trials, n = 3,092**: SBP −0.5 mm Hg, `P = .27`; DBP +0.2 mm Hg, `P = .38`).
- **Clinical review (*Curr Hypertens Rep* 2020; PMID 32671631):** Confirms that despite preclinical RAAS suppression and vasorelaxation hypotheses, human interventional trials do not show reliable antihypertensive efficacy.
- **Elderly subgroup nuance (*F1000Res* 2020; PMID 32968483):** No overall BP effect in adults >60 years, though subgroup analyses noted modest reductions in hypertensive (**SBP −4.01 mm Hg**, `P = 0.02`; **DBP −2.22 mm Hg**, `P = 0.02`) and vitamin D-deficient (**SBP −1.91 mm Hg**, `P = 0.02`) participants—insufficient to establish a general additive-hypotension interaction, though home BP awareness is prudent when correcting deficiency in older adults.
- **Hypercalcemia threshold (EFSA, PMID 37560437; *Endocr Rev*, PMID 27588937):** EFSA sets the adult tolerable upper intake level (UL) at **100 µg VDE/day (4,000 IU/day)** based on persistent hypercalciuria (LOAEL 250 µg/day). Chronic supraphysiologic dosing, granulomatous disease (ectopic CYP27B1), or *CYP24A1* loss-of-function variants can induce hypercalcemia, hypercalciuria, and nephrocalcinosis.

### 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
- Because **moxonidine is a prescription antihypertensive**, any decision to start vitamin D3, select a dose, or order laboratory checks belongs strictly to the **prescribing physician or pharmacist** (never self-adjust antihypertensive therapy).
- Review co-prescribed antihypertensives—notably **thiazide diuretics**, which decrease urinary calcium excretion and can increase hypercalcemia risk alongside high-dose vitamin D—as well as baseline renal function and any history of kidney stones or hypercalcemia.

```json
{
  "id": "vitamin_d3_plus_moxonidine",
  "pair_a": "Vitamin D3",
  "pair_b": "Moxonidine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Moxonidine",
  "name_en": "Vitamin D3 + Moxonidine",
  "subtitle_fr": "Aucune interaction directe établie ; vigilance indirecte liée à la fonction rénale en cas d'excès prolongé de vitamine D.",
  "subtitle_en": "No established direct interaction; indirect caution relates to renal function if chronic excess vitamin D causes hypercalcemia.",
  "verdict_fr": "Association classée neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement démontrée n'existe chez l'humain entre le cholécalciférol (vitamine D3) et la moxonidine. À apports nutritionnels habituels sous la limite supérieure de sécurité (UL EFSA : 100 µg/j, soit 4 000 UI/j chez l'adulte), la vitamine D3 ne modifie pas de façon cliniquement significative la pression artérielle et ne perturbe pas l'élimination de la moxonidine. La seule réserve est indirecte : un excès chronique de vitamine D exposant à une hypercalcémie/néphrocalcinose pourrait altérer la fonction rénale, principale voie d'élimination de la moxonidine.",
  "verdict_en": "Classified as neutral (severity 1/4): no direct pharmacokinetic or pharmacodynamic interaction between cholecalciferol (vitamin D3) and moxonidine has been clinically established in humans. At typical intakes below the regulatory tolerable upper intake level (EFSA UL: 100 µg/day, or 4,000 IU/day in adults), vitamin D3 does not meaningfully lower blood pressure in general populations and does not interfere with moxonidine clearance. The only relevant caveat is indirect: sustained excess vitamin D causing hypercalcemia or nephrocalcinosis could impair renal function, which is the primary elimination pathway for moxonidine.",
  "mechanism_fr": "Pharmacocinétique : la moxonidine (agoniste sélectif central des récepteurs I1-imidazoliniques) est rapidement absorbée (pic en 0,5 à 2 h), faiblement métabolisée et majoritairement éliminée par voie rénale (92,3 à 103,3 % de la radioactivité dans les urines sur 120 h, forme inchangée majoritaire ; 1,9 à 7,3 % dans les selles, PMID 12584161). Elle présente un très faible potentiel d'interaction métabolique (PMID 16597164) et ne partage pas de voie CYP450 majeure ni de chélation connue avec la vitamine D3. Pharmacodynamique : si les modèles animaux suggéraient une freination du système rénine-angiotensine-aldostérone par la vitamine D, les essais cliniques humains ne confirment pas d'effet hypotenseur additif systématique (PMID 32671631).",
  "mechanism_en": "Pharmacokinetics: moxonidine (a selective central I1-imidazoline receptor agonist) is rapidly absorbed (peak at 0.5–2 h), undergoes limited metabolism, and is eliminated predominantly via the kidneys (92.3–103.3% of radioactivity recovered in urine over 120 h, mainly as unchanged drug; 1.9–7.3% in feces; PMID 12584161). It carries a low potential for drug interactions (PMID 16597164) and shares no established major CYP450, protein-binding, or chelation pathway with cholecalciferol. Pharmacodynamics: although animal models suggested renin-angiotensin-aldosterone suppression by vitamin D, human interventional trials do not confirm a consistent additive blood pressure-lowering effect (PMID 32671631).",
  "clinical_evidence_fr": "Aucune étude clinique publiée sur PubMed n'évalue directement la co-administration vitamine D3 + moxonidine. Les données reposent sur les essais dédiés à chaque agent : (1) la méta-analyse de Beveridge et al. (46 ECR, n = 4 541 ; données individuelles : 27 essais, n = 3 092) ne retrouve aucun effet hypotenseur de la vitamine D (PAS : 0,0 mmHg [IC 95 % : −0,8 à 0,8], p = 0,97 ; PAD : −0,1 mmHg [−0,6 à 0,5], p = 0,84 ; PMID 25775274). Chez les plus de 60 ans, une méta-analyse (PMID 32968483) reste globalement neutre, avec de faibles baisses en sous-groupes hypertendus (PAS −4,01 mmHg ; PAD −2,22 mmHg). (2) L'insuffisance rénale (DFG < 30 vs > 90 mL/min) prolonge la demi-vie de la moxonidine de 2,6 à 6,9 h et triple son ASC0-24h (5,4 à 17,2 µg/L·h ; PMID 3191647).",
  "clinical_evidence_en": "No published PubMed clinical study directly investigates vitamin D3 co-administered with moxonidine. Evidence comes from agent-specific human studies: (1) Beveridge et al. (46 RCTs, n = 4,541; individual patient data: 27 trials, n = 3,092) found no blood pressure reduction with vitamin D (SBP 0.0 mm Hg [95% CI, −0.8 to 0.8], P = .97; DBP −0.1 mm Hg [−0.6 to 0.5], P = .84; PMID 25775274). An elderly (>60 y) meta-analysis (PMID 32968483) was null overall, noting modest subgroup drops in hypertensive adults (SBP −4.01 mm Hg; DBP −2.22 mm Hg). (2) Severe renal impairment (GFR <30 vs >90 mL/min) prolongs moxonidine half-life from 2.6 to 6.9 h and triples AUC0-24h (5.4 to 17.2 µg/L·h; PMID 3191647).",
  "guidance_fr": "Toute supplémentation en vitamine D3 chez une personne traitée par moxonidine doit être validée avec le médecin prescripteur ou le pharmacien, sans jamais modifier soi-même la dose d'antihypertenseur ni dépasser la limite supérieure de sécurité (UL EFSA : 100 µg/j, soit 4 000 UI/j chez l'adulte ; LOAEL 250 µg/j sur l'hypercalciurie, PMID 37560437) sans suivi médical. Signalez toute comorbidité rénale, antécédent de calculs, sarcoïdose ou mutation CYP24A1 exposant à l'hypercalcémie (PMID 27588937), ainsi que les traitements associés (notamment un diurétique thiazidique, qui accroît le risque d'hypercalcémie avec de fortes doses de vitamine D). En cas de doute ou de déficit sévère, le médecin décidera s'il faut contrôler calcémie, créatininémie et tension artérielle.",
  "guidance_en": "Discuss any vitamin D3 supplementation with the prescribing physician or pharmacist before starting, especially while taking prescription moxonidine. Never adjust moxonidine dosing independently, and avoid exceeding the adult tolerable upper intake level (EFSA UL: 100 µg/day, or 4,000 IU/day; LOAEL 250 µg/day based on persistent hypercalciuria, PMID 37560437) without medical supervision. Flag chronic kidney disease, kidney stones, granulomatous disorders, or CYP24A1 variants that predispose to hypercalcemia (PMID 27588937), as well as concomitant drugs (e.g., thiazide diuretics, which increase hypercalcemia risk with high-dose vitamin D). Your clinician will decide whether serum calcium, renal function, or blood pressure monitoring is warranted.",
  "pmids": [
    "12584161",
    "3191647",
    "16597164",
    "25775274",
    "32671631",
    "32968483",
    "27588937",
    "37560437"
  ],
  "refs": [
    {
      "label": "Metabolism and disposition of moxonidine in humans (Drug Metab Dispos, 2003; PMID 12584161)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12584161/"
    },
    {
      "label": "Influence of renal function on moxonidine pharmacokinetics (Clin Pharmacokinet, 1988; PMID 3191647)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3191647/"
    },
    {
      "label": "Moxonidine: review of its use in essential hypertension (Drugs, 2006; PMID 16597164)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16597164/"
    },
    {
      "label": "Vitamin D supplementation and blood pressure: meta-analysis (JAMA Intern Med, 2015; PMID 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Vitamin D and blood pressure in the elderly: meta-analysis (F1000Res, 2020; PMID 32968483)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32968483/"
    },
    {
      "label": "EFSA opinion on vitamin D tolerable upper intake level (EFSA J, 2023; PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```