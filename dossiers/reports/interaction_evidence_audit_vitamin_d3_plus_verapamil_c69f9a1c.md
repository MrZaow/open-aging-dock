<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_verapamil | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Verapamil (OTC×Rx)

### Verdict & Classification
- **Classification:** `CAUTION` | **Severity:** `2 / 4` (Moderate, dose- and context-dependent)
- **Clinical framing:** Physician/pharmacist discussion only; no self-adjustment of verapamil or high-dose supplementation.

### 1. Pharmacodynamic Pathway (Primary Clinical Risk)
- Verapamil is a non-dihydropyridine L-type calcium-channel blocker (CCB) that slows AV-nodal conduction and dilates vascular smooth muscle by restricting extracellular Ca2+ influx.
- Vitamin D3 enhances intestinal calcium absorption. Standard nutritional intakes usually maintain normocalcemia, and DailyMed FDA verapamil prescribing information reports no baseline serum calcium change and lists no direct vitamin D3 contraindication.
- However, **excess vitamin D3 or hypercalcemia** raises extracellular Ca2+ and can functionally oppose L-type blockade (mirroring IV calcium use to reverse excessive CCB blockade in overdose).
- **Direct human reports:**
  - **Bar-Or & Gasiel (1981), *Br Med J (Clin Res Ed)* 282(6276):1585–6 (PMID 6786574):** Classic report documenting calcium and calciferol antagonizing verapamil in atrial fibrillation.
  - **Santo, Aderka & Pinkhas (1982), *Am Heart J* 104(2 Pt 1):320 (PMID 7102522):** Rapid atrial fibrillation during hypercalcemia despite verapamil therapy.
  - **Zaloga et al. (1987), *Ann Emerg Med* 16(6):637–9 (PMID 3578966):** Reverse confirmation (verapamil reversing calcium cardiotoxicity).

### 2. Pharmacokinetic Pathway (Secondary / Theoretical)
- **No dedicated human PK trial** has tested cholecalciferol directly with verapamil.
- Active 1,25(OH)2D3 activates VDR and modestly induces intestinal/hepatic **CYP3A4**. Because verapamil is both a CYP3A4 substrate and a mechanism-based CYP3A4 inhibitor, bidirectional interplay is biologically plausible:
  - **Tuey et al. (2022), *J Clin Pharmacol* 62(12):1528–1538 (PMID 35678297):** 2-phase human PK study (baseline 25(OH)D <30 ng/mL); up to 16 weeks of daily cholecalciferol increased oral midazolam (CYP3A4 probe, 2 mg) clearance in all 5 controls (median +10.5 L/h, IQR 0.62–16.7 L/h), with no PK shift in 14 CKD patients.
  - **Schwartz (2009), *Clin Pharmacol Ther* 85(2):198–203 (PMID 18754003):** In 16 patients on atorvastatin (CYP3A4 substrate), 800 IU/day vitamin D for 6 weeks lowered parent and active metabolite levels (*P* < 0.001), consistent with modest CYP3A4 induction.
  - **Robien et al. (2013), *Nutr Clin Pract* 28(2):194–208 (PMID 23307906):** Systematic review (109 human reports, mostly class C/D) noting scarce RCT evidence for CYP3A4 drugs and hypercalcemia risk when vitamin D + calcium meet predisposing factors (e.g., thiazides, older age, renal impairment).
  - **Wakeman (2021), *Risk Manag Healthc Policy* 14:3357–3381 (PMID 34421316):** Review listing CCBs among CYP3A4-linked drugs studied for potential effects on vitamin D status, stressing heterogeneous data quality.

### 3. Safety Thresholds & Evidence Gaps
- **Population UL context:** **EFSA (2023, *EFSA Journal* 21(8):e08145)** and **NIH ODS** set the adult Tolerable Upper Intake Level (UL) at **100 µg/day (4,000 IU/day)** from all sources combined (EFSA critical endpoint: persistent hypercalciuria). The UL is a ceiling, not a target.
- **Pre-fetched PubMed hits:** Predominantly preclinical/in vitro (e.g., rat iron-overload study PMID 25092628; Caco-2 transport PMID 22387228) and do not establish clinical synergy or toxicity.
- **Key gap:** Controlled crossover PK/PD trials evaluating cholecalciferol repletion on verapamil/norverapamil exposure, blood pressure, and AV conduction are lacking.

### 4. Clinical Discussion Framing (Rx Safety)
- Review any vitamin D3 supplementation—especially high-dose protocols, calcium co-supplements, or thiazide use—with the prescribing physician or pharmacist. Never self-adjust or stop verapamil.
- Clinicians may monitor serum calcium, 25(OH)D, blood pressure, or heart rate in higher-risk patients (older age, CKD, atrial fibrillation), with prompt reporting of palpitations, rapid heart rate, nausea, excessive thirst, polyuria, or confusion.

```json
{
  "id": "vitamin_d3_plus_verapamil",
  "pair_a": "Vitamin D3",
  "pair_b": "Verapamil",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Vérapamil",
  "name_en": "Vitamin D3 + Verapamil",
  "subtitle_fr": "Risque dose-dépendant d'antagonisme via la calcémie et induction potentielle du CYP3A4 (à discuter avec le médecin ou le pharmacien)",
  "subtitle_en": "Dose-dependent risk of calcium-mediated antagonism and potential CYP3A4 induction (physician or pharmacist review advised)",
  "verdict_fr": "Prudence modérée (niveau 2/4). L'association entre la vitamine D3 (cholécalciférol) et le vérapamil n'est pas contre-indiquée et aucun essai clinique ne démontre de perte d'efficacité aux apports nutritionnels standards. Toutefois, des doses élevées de vitamine D3 — surtout avec du calcium ou une insuffisance rénale — peuvent élever la calcémie et antagoniser fonctionnellement l'effet antiarythmique ou antihypertenseur du vérapamil. Une interaction pharmacocinétique théorique via le CYP3A4 est également évoquée à partir d'études sur substrats sondes. Tout ajout ou changement doit être discuté avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). Standard vitamin D3 (cholecalciferol) intake is not contraindicated with verapamil, and no clinical trial demonstrates loss of efficacy at typical nutritional doses. However, excessive vitamin D3 intake—especially alongside calcium supplements or impaired renal function—can raise serum calcium and functionally antagonize verapamil's antiarrhythmic or blood-pressure-lowering effects. A theoretical CYP3A4-mediated pharmacokinetic interaction has also been inferred from probe-drug studies. Any initiation, high-dose regimen, or dose change should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Deux mécanismes distincts sont impliqués. Sur le plan pharmacodynamique, la vitamine D3 augmente l'absorption intestinale du calcium ; en cas d'excès ou d'hypercalcémie, la hausse des ions Ca2+ extracellulaires peut s'opposer au blocage des canaux calciques de type L par le vérapamil, atténuant son effet sur le nœud auriculo-ventriculaire et la vasodilatation (à l'inverse, le calcium IV peut contrer un surdosage en vérapamil). Sur le plan pharmacocinétique, le 1,25(OH)2D3 active le récepteur VDR et induit modestement le CYP3A4 intestinal et hépatique ; le vérapamil étant substrat et inhibiteur dépendant du mécanisme du CYP3A4, une baisse théorique de son exposition ou une interaction bidirectionnelle est plausible, bien que non prouvée cliniquement.",
  "mechanism_en": "Two distinct mechanisms apply. Pharmacodynamically, vitamin D3 increases intestinal calcium absorption; in excess or hypercalcemic states, elevated extracellular Ca2+ ions can functionally oppose L-type calcium-channel blockade by verapamil, blunting AV-nodal rate control and vasodilation (conversely, intravenous calcium is used to reverse excessive calcium-channel blockade in verapamil toxicity). Pharmacokinetically, active 1,25(OH)2D3 activates the vitamin D receptor (VDR), modestly inducing intestinal and hepatic CYP3A4 expression; because verapamil is both a CYP3A4 substrate and a mechanism-based CYP3A4 inhibitor, reduced verapamil exposure or bidirectional effects on vitamin D catabolism are biologically plausible, though unproven directly in human verapamil trials.",
  "clinical_evidence_fr": "Aucune étude pharmacocinétique humaine dédiée n'a testé directement vitamine D3 + vérapamil. Les données directes reposent sur des rapports de cas anciens montrant un antagonisme du vérapamil dans la fibrillation auriculaire par le calcium et le calciférol (Bar-Or & Gasiel, 1981 ; PMID 6786574), une fibrillation auriculaire rapide malgré le vérapamil lors d'hypercalcémie (Santo et al., 1982 ; PMID 7102522) et l'effet inverse en intoxication calcique (Zaloga et al., 1987 ; PMID 3578966). Par analogie CYP3A4, le cholécalciférol (jusqu'à 16 semaines) a accru la clairance du midazolam oral chez 5 témoins sains (+10,5 L/h) mais pas dans l'insuffisance rénale chronique (n=14 ; PMID 35678297), et 800 UI/j ont réduit l'atorvastatine (n=16, p<0,001 ; PMID 18754003). Les revues soulignent l'absence d'essais randomisés dédiés (PMID 23307906, 34421316).",
  "clinical_evidence_en": "No dedicated human pharmacokinetic or randomized trial has directly evaluated cholecalciferol plus verapamil. Direct clinical evidence comes from classic case reports showing antagonism of verapamil in atrial fibrillation by calcium and calciferol (Bar-Or & Gasiel, 1981; PMID 6786574) and rapid atrial fibrillation during hypercalcemia despite verapamil therapy (Santo et al., 1982; PMID 7102522), mirrored by verapamil reversing calcium cardiotoxicity (Zaloga et al., 1987; PMID 3578966). Indirect CYP3A4 human data show cholecalciferol repletion (up to 16 weeks) increased oral midazolam clearance in all 5 healthy controls (median +10.5 L/h, IQR 0.62–16.7 L/h) but not in 14 CKD patients (PMID 35678297), while 800 IU/day vitamin D lowered atorvastatin concentrations (n=16, p<0.001; PMID 18754003). Systematic reviews stress the lack of large controlled trials for CYP3A4-linked drugs (PMID 23307906, 34421316).",
  "guidance_fr": "Discuter de toute supplémentation en vitamine D3 — surtout à forte dose ou associée à du calcium ou un diurétique thiazidique — avec le médecin prescripteur ou le pharmacien avant de la débuter ou la modifier. Ne jamais arrêter ni ajuster soi-même le vérapamil. À titre de repère général de sécurité, la limite supérieure tolérable (UL) de l'EFSA (2023) et du NIH ODS chez l'adulte est de 100 µg/j (4 000 UI/j) toutes sources confondues (un plafond, non une cible). Un médecin peut décider de suivre la calcémie, la 25(OH)D, la pression artérielle ou la fréquence cardiaque chez les patients âgés, insuffisants rénaux ou traités pour fibrillation auriculaire. Signaler rapidement palpitations, rythme rapide, nausées, soif excessive, urines abondantes ou confusion.",
  "guidance_en": "Review any vitamin D3 supplementation—especially high-dose regimens or co-use with calcium supplements or thiazide diuretics—with the prescribing physician or pharmacist before starting or changing it. Never stop or self-adjust verapamil. As general population safety context, both EFSA (2023) and NIH ODS set the adult Tolerable Upper Intake Level (UL) at 100 mcg/day (4,000 IU/day) from all sources combined (a ceiling, not a target). Clinicians may choose to monitor serum calcium, 25(OH)D, blood pressure, or heart rate, particularly in older adults, patients with renal impairment, or those treated for atrial fibrillation. Promptly report palpitations, rapid heart rate, nausea, excessive thirst, polyuria, or confusion to a healthcare professional.",
  "pmids": [
    "6786574",
    "7102522",
    "35678297",
    "18754003",
    "23307906",
    "34421316",
    "3578966"
  ],
  "refs": [
    {
      "label": "Bar-Or & Gasiel (1981) BMJ — Calcium and calciferol antagonise verapamil in AF (PMID 6786574)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6786574/"
    },
    {
      "label": "Santo et al. (1982) Am Heart J — Rapid AF during hypercalcemia despite verapamil (PMID 7102522)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7102522/"
    },
    {
      "label": "Tuey et al. (2022) J Clin Pharmacol — Cholecalciferol and oral midazolam PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Schwartz (2009) Clin Pharmacol Ther — Vitamin D and atorvastatin CYP3A4 study (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Robien et al. (2013) Nutr Clin Pract — Drug-vitamin D systematic review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "DailyMed (NLM/FDA) — Verapamil Hydrochloride Tablets Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=90841684-4f00-450f-b366-6fc914ca8c54"
    }
  ]
}
```