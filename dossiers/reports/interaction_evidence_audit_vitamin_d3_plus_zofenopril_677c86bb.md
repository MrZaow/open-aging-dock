<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_zofenopril | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Pharmacological Classification: NEUTRAL (Severity 1/4)

No direct human clinical studies evaluating **vitamin D3 (cholecalciferol)** combined specifically with **zofenopril** were identified in PubMed (`0` direct hits). Based on zofenopril pharmacology, ACE inhibitor class evidence, randomized trials of vitamin D repletion on the renin–angiotensin–aldosterone system (RAAS), and regulatory safety data, the combination of cholecalciferol and **zofenopril monotherapy** is classified as **NEUTRAL (severity 1/4)**.

### 1. Pharmacokinetic Profile (CYP, Esterases & Clearance)
- **Zofenopril** is an ester prodrug hydrolyzed almost completely in vivo to its active ACE-inhibiting moiety, **zofenoprilat**. In healthy male volunteers (`n = 6`), oral bioavailability of the active metabolite averaged ~70%, elimination half-life after IV dosing averaged 5.5 h, and excretion showed **dual renal (~70%) and hepatobiliary/fecal (~26%) clearance** (`PMID: 2292772`). Zofenopril bypasses major hepatic CYP450-dependent metabolism and exhibits low potential for CYP-mediated drug interactions.
- **Cholecalciferol (vitamin D3)** is sequentially hydroxylated via hepatic (25-hydroxylation) and renal (1α-hydroxylation) pathways and cleared via CYP24A1. Neither compound is known to meaningfully alter the absorption, protein binding, metabolic activation, or clearance of the other.

### 2. Pharmacodynamic Assessment (RAAS & Blood Pressure)
- **Preclinical hypothesis:** Rodent studies in vitamin D receptor (VDR)-knockout models established that 1,25(OH)₂D suppresses renin gene transcription independently of calcium homeostasis (`PMID: 15225806`), prompting hypotheses of additive blood pressure lowering with ACE inhibitors.
- **Human clinical evidence contradicts clinically relevant synergy on blood pressure:**
  - **Beveridge et al., *JAMA Intern Med* 2015 (`PMID: 25775274`):** Systematic review and meta-analysis of 46 placebo-controlled RCTs (`n = 4,541`) with individual patient data (IPD) from 27 trials (`n = 3,092`). Trial-level effect on SBP was **0.0 mmHg** (95% CI −0.8 to 0.8; `P = .97`; `I² = 21%`) and DBP **−0.1 mmHg** (−0.6 to 0.5; `P = .84`; `I² = 20%`). IPD results were similarly null (SBP −0.5 mmHg [−1.3 to 0.4]; DBP 0.2 mmHg [−0.3 to 0.7]).
  - **McMullan et al., *J Hypertens* 2017 (`PMID: 28033130`):** Double-blind 8-week RCT in vitamin D-deficient (≤20 ng/mL), overweight, non-hypertensive adults (`n = 84`) using ergocalciferol (vitamin D2) vs placebo. Mean 25(OH)D rose from 14.7 to 30.3 ng/mL actively vs 14.3 to 17.4 ng/mL on placebo, with **no change** in kidney-specific RAS activity (captopril-stimulated renal plasma flow: 33.9 ± 56.1 vs 35.7 ± 47.7 mL/min/1.73 m², `P = 0.83`), plasma renin activity, angiotensin II, or 24-h ambulatory blood pressure. *(Note: ergocalciferol rather than cholecalciferol was tested.)*
  - **Krummel et al., *Int Urol Nephrol* 2022 (`PMID: 34286472`):** One-month randomized pilot study in stable CKD patients on maximal tolerated RAS blockade (`n = 31`) comparing cholecalciferol (100,000 IU every 10 days) vs ergocalciferol (400 IU/day). **Blood pressure, 24-h urinary aldosterone, and captopril-stimulated active renin were unaffected**, and native vitamin D was well tolerated. An exploratory −15% decline in geometric mean UACR (99.8 to 84.7 mg/mmol, `p = 0.046`) occurred in the high-dose arm; this warrants larger trials before inferring cardiorenal synergy.
  - **Meng et al., *Clin Ther* 2023 (`PMID: 37612170`):** Umbrella meta-analysis of 21 meta-analyses showed statistically significant but clinically negligible WMD reductions (SBP −0.69 mmHg [−1.35 to −0.04], DBP −0.66 mmHg [−1.05 to −0.27]), with **null SMD results** (SBP −0.05, `P = 0.615`; DBP −0.04, `P = 0.328`).

### 3. Safety Nuances & Conditional Risks (Physician/Pharmacist Discussion)
- **Upper intake limit:** EFSA (2023) established a tolerable upper intake level (UL) of **100 µg VDE/day (4,000 IU/day)** for adults (including pregnant and lactating women) and adolescents 11–17 years, based on persistent hypercalciuria (LOAEL 250 µg/day; `PMID: 37560437`).
- **Fixed-dose combination trap (critical check):** Zofenopril is frequently dispensed as a fixed-dose tablet with **hydrochlorothiazide**. Thiazide diuretics increase renal proximal calcium reabsorption and can trigger **hypercalcemia** when combined with vitamin D supplements (`PMID: 34774245`).
- **Indirect renal/electrolyte risk:** At excessive doses causing vitamin D toxicity and hypercalcemia/dehydration, renal hemodynamics under ACE inhibition may deteriorate; patients with CKD, hyperparathyroidism, granulomatous disease, or baseline hyperkalemia should review all supplements with their physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_zofenopril",
  "pair_a": "Vitamin D3",
  "pair_b": "Zofenopril",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Zofénopril",
  "name_en": "Vitamin D3 + Zofenopril",
  "subtitle_fr": "Aucune interaction directe établie avec le zofénopril seul ; vérifier l’absence d’hydrochlorothiazide associé",
  "subtitle_en": "No established direct interaction with zofenopril alone; verify absence of co-formulated hydrochlorothiazide",
  "verdict_fr": "Association jugée neutre (sévérité 1/4) entre la vitamine D3 (cholécalciférol) et le zofénopril en monothérapie. Aucune étude clinique directe ne porte spécifiquement sur ce duo, et les données pharmacologiques ne montrent pas d'interaction pharmacocinétique établie. Malgré des pistes précliniques sur le système rénine-angiotensine, les essais randomisés et méta-analyses chez l'humain ne confirment pas de synergie tensionnelle cliniquement significative. La principale vigilance pratique concerne les comprimés combinant zofénopril et hydrochlorothiazide, ainsi que les apports excessifs en vitamine D au-delà des limites de sécurité.",
  "verdict_en": "Assessed as neutral (severity 1/4) for vitamin D3 (cholecalciferol) combined with zofenopril monotherapy. No direct clinical trials evaluate this exact pair, and available pharmacological data show no established pharmacokinetic interaction. Despite preclinical signals linking vitamin D to renin suppression, human randomized trials and meta-analyses do not confirm clinically meaningful additive blood pressure lowering. The main practical caveats are fixed-dose tablets combining zofenopril with hydrochlorothiazide and chronic supraphysiologic vitamin D intakes exceeding established upper safety limits.",
  "mechanism_fr": "Le zofénopril est un promédicament estérifié converti en zofénoprilate actif (IEC), avec une biodisponibilité orale d'environ 70 %, une demi-vie de 5,5 h et une double élimination rénale (~70 %) et biliaire/fécale (~26 %). Il ne dépend pas principalement du cytochrome P450, ce qui limite fortement le risque d'interaction métabolique avec le cholécalciférol (activé par hydroxylations hépatique et rénale). Sur le plan pharmacodynamique, le récepteur VDR freine la transcription de la rénine chez la souris, mais cet effet ne se traduit pas par un blocage supplémentaire mesurable du système rénine-angiotensine chez l'adulte. En revanche, l'hydrochlorothiazide éventuellement associé diminue l'excrétion urinaire de calcium et peut majorer une hypercalcémie sous vitamine D.",
  "mechanism_en": "Zofenopril is an ester prodrug hydrolyzed to active zofenoprilat (an ACE inhibitor), with ~70% oral bioavailability, a 5.5 h half-life, and dual renal (~70%) and hepatobiliary/fecal (~26%) clearance. Because it bypasses major cytochrome P450 metabolism, clinically relevant metabolic interaction with cholecalciferol (activated via hepatic and renal hydroxylation) is unlikely. Pharmacodynamically, VDR activation suppresses renin gene expression in rodent models, but this does not translate into measurable incremental renin-angiotensin blockade in humans. However, co-formulated hydrochlorothiazide reduces urinary calcium excretion and can elevate hypercalcemia risk with vitamin D.",
  "clinical_evidence_fr": "Aucun essai direct zofénopril + vitamine D3 n'a été identifié sur PubMed. Chez l'humain, une méta-analyse sur données individuelles (46 essais, n = 4 541 ; IPD : 27 essais, n = 3 092) n'a trouvé aucun effet sur la pression systolique (0,0 mmHg ; IC 95 % −0,8 à 0,8) ni diastolique (−0,1 mmHg). Un essai randomisé sur 8 semaines (n = 84) par ergocalciférol n'a modifié ni l'activité rénale du système rénine-angiotensine sous captopril ni la pression ambulatoire sur 24 h. Une étude pilote chez des patients insuffisants rénaux sous blocage maximal du SRAA (n = 31) a observé une bonne tolérance et une baisse exploratoire de l'albuminurie (−15 %, p = 0,046) sans effet sur la tension ni la rénine active. Une revue parapluie de 2023 confirme des écarts inférieurs à 1 mmHg (nuls en SMD).",
  "clinical_evidence_en": "No direct clinical trial of zofenopril plus vitamin D3 was found on PubMed. In humans, an individual-patient-data meta-analysis (46 RCTs, n = 4,541; IPD: 27 RCTs, n = 3,092) found no effect on systolic (0.0 mmHg; 95% CI −0.8 to 0.8) or diastolic (−0.1 mmHg) blood pressure. An 8-week RCT of ergocalciferol (n = 84) did not alter renal RAS response to captopril, plasma renin activity, angiotensin II, or 24-h ambulatory blood pressure. A pilot RCT in CKD patients on maximal RAS blockade (n = 31) showed good tolerance and an exploratory 15% UACR reduction (p = 0.046) without changing blood pressure or active renin. A 2023 umbrella meta-analysis of 21 reviews reported sub-1 mmHg WMD shifts and null SMD estimates.",
  "guidance_fr": "Le zofénopril étant un médicament sur ordonnance, toute introduction ou modification d'une supplémentation en vitamine D3 doit être discutée avec le médecin ou le pharmacien (aucun conseil posologique individuel ici). Vérifier sur l'ordonnance ou la boîte que le traitement ne contient pas de diurétique thiazidique associé (hydrochlorothiazide), qui expose à un risque d'hypercalcémie sous vitamine D. Respecter les limites supérieures d'apport fixées par l'EFSA (100 µg/jour, soit 4 000 UI/j chez l'adulte, toutes sources confondues) afin d'éviter hypercalciurie, hypercalcémie et atteinte rénale secondaire. Une surveillance de la fonction rénale, de la calcémie et de la kaliémie relève du suivi médical habituel, surtout en cas de maladie rénale chronique ou d'hyperparathyroïdie.",
  "guidance_en": "Because zofenopril is a prescription medication, starting or adjusting vitamin D3 supplementation should be discussed with a physician or pharmacist (this summary provides no personal dosing advice). Confirm whether the prescription is a fixed-dose combination containing a thiazide diuretic (hydrochlorothiazide), which increases hypercalcemia risk with vitamin D. Avoid exceeding established adult tolerable upper intake limits (EFSA: 100 µg/day or 4,000 IU/day from all sources) to prevent hypercalciuria, hypercalcemia, and secondary renal strain. Routine monitoring of renal function, serum calcium, and potassium remains a physician-guided decision, particularly in chronic kidney disease, hyperparathyroidism, or granulomatous disorders.",
  "pmids": [
    "2292772",
    "15225806",
    "25775274",
    "28033130",
    "34286472",
    "37612170",
    "34774245",
    "37560437"
  ],
  "refs": [
    {
      "label": "Singhvi et al. (1990) — Disposition of zofenopril calcium in healthy subjects (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2292772/"
    },
    {
      "label": "Beveridge et al. (2015) — Vitamin D supplementation and blood pressure IPD meta-analysis (JAMA Intern Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "McMullan et al. (2017) — Vitamin D, renin-angiotensin system, and 24-h blood pressure RCT (J Hypertens)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28033130/"
    },
    {
      "label": "Krummel et al. (2022) — High- vs low-dose vitamin D on albuminuria and RAAS in CKD (Int Urol Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34286472/"
    },
    {
      "label": "Meng et al. (2023) — Vitamin D and blood pressure umbrella meta-analysis (Clin Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37612170/"
    },
    {
      "label": "EFSA NDA Panel (2023) — Tolerable upper intake level for vitamin D (EFSA Journal)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```