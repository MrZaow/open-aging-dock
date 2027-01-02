<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_droxidopa_neurogenic_orthostatic_hypotension | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Droxidopa (nOH)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (no established direct interaction)  
**Scope:** OTC×Rx evidence audit for physician/pharmacist discussion only (no personal dosing advice).

### 1. Direct Evidence Availability
A live PubMed search combining `(droxidopa OR L-threo-DOPS OR L-DOPS OR Northera)` with `(vitamin D OR cholecalciferol OR calcitriol OR ergocalciferol)` returned **0 human studies or case reports**. Searching droxidopa with CYP2R1, CYP27B1, CYP24A1, CYP3A4, P-glycoprotein, or UGT also returned **0 hits**. The FDA/DailyMed label (`setid=049f997b-1649-467e-bbb9-bdb991b0bc6e`) states **no dedicated drug–drug interaction studies** were conducted and lists only blood-pressure-raising agents, DOPA decarboxylase (DDC) inhibitors (e.g., carbidopa), and non-selective MAOIs/linezolid.

### 2. Pharmacokinetic Profile
- **Droxidopa:** Synthetic amino acid norepinephrine prodrug metabolized via catecholamine pathways—**DDC** (to norepinephrine), **COMT** (to 3-OM-DOPS), and **DOPS aldolase**—and explicitly **not** by cytochrome P450 (FDA label). Half-life ~2.5 h; mainly renally excreted (~75% within 24 h in radiolabeled animal studies; no dose adjustment required in mild–moderate renal impairment).
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid hydroxylated by hepatic CYP2R1/CYP27A1 and renal CYP27B1, then inactivated by CYP24A1. No documented inhibition/induction of DDC, COMT, or DOPS aldolase, and no known transporter or chelation overlap.
- **Food-Matrix Nuance (Indirect):** In a crossover study of 24 healthy elderly adults (Chen & Hewitt 2018, PMID 29392574, NCT01149629), a high-fat meal reduced droxidopa Cmax (2,057 vs 3,160 ng/mL; GMR 66%, 90% CI 60.7–71.7%) and AUC (10,927 vs 13,857 h·ng/mL; GMR 80%, 90% CI 72.6–88.1%), and doubled median tmax (4.00 vs 2.00 h), leaving t½ unchanged (2.58 vs 2.68 h). Because vitamin D3 is often taken with fatty meals, consistent meal composition around droxidopa dosing—not separating D3 itself—is the practical PK consideration.

### 3. Pharmacodynamic & Clinical Evidence
Interventional trials do not confirm pressor synergy or antihypertensive antagonism between vitamin D3 and orthostatic BP regulation:
- **Observational data (mixed):** Zuin et al. 2022 (PMID 34628636; 8 studies, n=16,326 older adults, mean age 75.5 y) linked vitamin D deficiency to OH (OR 1.36, 95% CI 1.14–1.63, p=0.0001, I²=43.6%). Jang et al. 2015 (PMID 25708272; n=55 Parkinson's patients) found lower 25(OH)D and calcitriol in PD with OH. Conversely, the TILDA cohort (Laird et al. 2019, PMID 31327261; n=4,209 adults >50 y) found no association between deficient (<30 nmol/L) status and impaired BP stabilization (OR 1.18, p=0.303) or sustained OH110 (OR 0.85, p=0.528).
- **Randomized trials (null):** In **STURDY** (Juraschek et al. 2022, PMID 34537827, NCT02166333; n=688 adults ≥70 y, 2,136 OH assessments over ≤2 y), vitamin D3 1,000–4,000 IU/day vs 200 IU/day did **not** affect seated, standing, or orthostatic BP, OH risk, or orthostatic symptoms (baseline OH was only 2.8%, not primary nOH). In **Witham et al. 2014** (PMID 24879494; OH subgroup n=75/159 older adults with isolated systolic hypertension, baseline BP 162/76 mmHg), 100,000 IU oral vitamin D3 q3 mo × 1 y vs placebo showed no significant repeated-measures effect on orthostatic SBP fall (3 mmHg, 95% CI −1 to 8) or DBP fall (1 mmHg, 95% CI −1 to 3).
- **Droxidopa safety context:** Pooled pivotal RCTs (Biaggioni et al. 2017, PMID 28494751; n=460) showed standing SBP gain (+11.5 ± 20.5 vs +4.8 ± 21.0 mmHg, p<0.001) and supine hypertension (≤7.9% vs ≤4.6% placebo). White et al. 2017 (PMID 28159196) noted ~2.5% BP-related discontinuation and modest increases in minor atrial arrhythmias in patients with preexisting cardiac disorders.

### 4. Clinical Bottom Line (Physician / Pharmacist Discussion)
Standard-dose vitamin D3 co-administered with droxidopa merits a **NEUTRAL (1/4)** classification—no established PK interaction, no RCT-proven synergy, and no label warning. Review supplementation with the prescriber or pharmacist: confirm clinical need for vitamin D3, avoid unmonitored megadoses risking hypercalcemia or renal strain (relevant given droxidopa's renal clearance), keep meal fat content consistent relative to droxidopa dosing, and continue routine supine and standing BP monitoring per droxidopa's boxed warning.

```json
{
  "id": "vitamin_d3_plus_droxidopa_neurogenic_orthostatic_hypotension",
  "pair_a": "Vitamin D3",
  "pair_b": "Droxidopa (Neurogenic Orthostatic Hypotension)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Droxidopa (hypotension orthostatique neurogène)",
  "name_en": "Vitamin D3 + Droxidopa (Neurogenic Orthostatic Hypotension)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique établie ; constance des repas gras et suivi médical de la pression en décubitus",
  "subtitle_en": "No established pharmacokinetic or clinical interaction; keep meal fat timing consistent and maintain medical supine BP monitoring",
  "verdict_fr": "Association jugée neutre (sévérité 1/4). Aucune étude clinique directe ni aucun signal de pharmacovigilance n'identifie d'interaction pharmacocinétique ou pharmacodynamique entre la vitamine D3 (cholécalciférol) aux doses nutritionnelles usuelles et la droxidopa. Il n'existe pas non plus de synergie démontrée par essais randomisés pour corriger l'hypotension orthostatique neurogène (HOn). Deux nuances pratiques relèvent du suivi médical : maintenir une composition alimentaire constante autour des prises de droxidopa (les repas gras ralentissent son absorption) et éviter tout excès prolongé en vitamine D3 exposant à une hypercalcémie.",
  "verdict_en": "Classified as neutral (severity 1/4). No direct clinical study or pharmacovigilance signal establishes a pharmacokinetic or pharmacodynamic interaction between standard-dose vitamin D3 (cholecalciferol) and droxidopa. Likewise, randomized trials do not confirm an additive pressor synergy for neurogenic orthostatic hypotension (nOH). Two practical nuances merit routine clinician discussion rather than avoidance: keep meal fat content consistent relative to droxidopa dosing (high-fat meals attenuate its peak absorption), and avoid unmonitored high-dose vitamin D3 excess that could cause hypercalcemia or renal strain.",
  "mechanism_fr": "Absence de chevauchement métabolique connu. Selon la notice FDA/DailyMed, la droxidopa (prodrogue de la noradrénaline, demi-vie ~2,5 h, élimination principalement rénale) n'est pas métabolisée par le cytochrome P450, mais par la catéchol-O-méthyltransférase (COMT), la DOPA décarboxylase (DDC) et la DOPS aldolase. À l'inverse, la vitamine D3 suit une hydroxylation CYP hépatique et rénale (non documentée comme inhibitrice de la DDC ou de la COMT). Les interactions documentées de la droxidopa concernent les vasoconstricteurs, les inhibiteurs de la DDC et les IMAO non sélectifs. En revanche, un repas riche en graisses (souvent choisi pour la vitamine D3) réduit la Cmax (~35 %) et l'ASC (~20 %) de la droxidopa en doublant son tmax (2 h à 4 h).",
  "mechanism_en": "No known metabolic pathway overlap. Per the FDA/DailyMed prescribing information, droxidopa (a norepinephrine prodrug, half-life ~2.5 h, mainly renally eliminated) is not metabolized by cytochrome P450 enzymes; instead, it undergoes conversion via catechol-O-methyltransferase (COMT), DOPA decarboxylase (DDC), and DOPS aldolase. Vitamin D3 undergoes CYP-mediated hepatic and renal hydroxylations and is not documented to inhibit DDC or COMT. Labeled droxidopa interactions involve pressor agents, DDC inhibitors, and non-selective MAO inhibitors. Indirectly, high-fat meals (often used to aid vitamin D3 absorption) lower droxidopa Cmax (~35%) and AUC (~20%) while doubling median tmax from 2 h to 4 h.",
  "clinical_evidence_fr": "La recherche PubMed directe « vitamine D3 + droxidopa » ne retrouve aucun essai humain ni rapport de cas (0 résultat), et aucune étude dédiée d'interaction médicamenteuse ne figure dans la notice FDA. Les données observationnelles sont contradictoires : une méta-analyse chez l'adulte âgé (n=16 326 ; OR 1,36, IC95 % 1,14-1,63) et une série dans la maladie de Parkinson (n=55) lient carence en vitamine D et hypotension orthostatique, alors que la cohorte TILDA (n=4 209) ne trouve aucune association. Deux essais randomisés (STURDY, n=688, suivi ≤2 ans ; Witham 2014, sous-groupe n=75) montrent que la supplémentation en vitamine D3 ne modifie pas la pression artérielle orthostatique ni son risque. La droxidopa seule (analyse poolée, n=460) élève la PAS debout mais expose à une hypertension en décubitus (≤7,9 % vs ≤4,6 % placebo).",
  "clinical_evidence_en": "Direct PubMed searches for vitamin D3 plus droxidopa yield zero human trials or case reports, and the FDA label reports no dedicated drug-drug interaction studies. Observational data on vitamin D and orthostatic hypotension (OH) are mixed: a meta-analysis in older adults (n=16,326; OR 1.36, 95% CI 1.14-1.63) and a Parkinson's cohort (n=55) linked low vitamin D to OH, whereas the TILDA cohort (n=4,209) found no association. Importantly, two double-blind RCTs — STURDY (n=688, up to 2 years) and Witham 2014 (OH subgroup n=75) — showed no significant vitamin D3 effect on orthostatic BP, seated/standing BP, or OH risk. Pooled droxidopa RCTs (n=460) confirm standing SBP gain alongside supine hypertension (≤7.9% vs ≤4.6% placebo), underscoring independent BP monitoring.",
  "guidance_fr": "Pour tout patient sous droxidopa, médicament de prescription soumis à un encadré d'alerte sur l'hypertension en décubitus, toute supplémentation en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel). La vitamine D3 ne doit pas être considérée comme un traitement de l'HOn ni modifier la droxidopa. En pratique, discuter : 1) de garder des repas de teneur lipidique constante autour des prises de droxidopa ; 2) d'éviter les mégadoses non suivies afin de prévenir toute hypercalcémie ou atteinte rénale (voie d'élimination majeure de la droxidopa) ; 3) de poursuivre la surveillance médicale de la pression artérielle couchée et debout (particulièrement en cas d'antécédent cardiaque).",
  "guidance_en": "Because droxidopa is a prescription drug carrying a boxed warning for supine hypertension, any decision to start or continue vitamin D3 should be discussed with the prescribing physician or pharmacist (not for self-guided dose adjustment). Vitamin D3 should not be used to treat nOH or replace prescribed therapy. Key topics for clinical review include: (1) taking droxidopa consistently with or without food, avoiding sudden shifts in meal fat content if vitamin D3 is taken with fatty meals; (2) avoiding unmonitored supraphysiologic vitamin D3 doses that risk hypercalcemia or renal impairment, given droxidopa's renal elimination; and (3) maintaining routine supine and standing BP monitoring, especially with preexisting cardiac disease.",
  "pmids": [
    "34537827",
    "24879494",
    "34628636",
    "31327261",
    "25708272",
    "29392574",
    "28494751",
    "28159196"
  ],
  "refs": [
    {
      "label": "DailyMed — Droxidopa Prescribing Information (FDA SPL)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=049f997b-1649-467e-bbb9-bdb991b0bc6e"
    },
    {
      "label": "PubMed 34537827 — STURDY Trial: Vitamin D3 & OH (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34537827/"
    },
    {
      "label": "PubMed 24879494 — Witham RCT: Vitamin D3 & OH in ISH (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24879494/"
    },
    {
      "label": "PubMed 34628636 — Zuin Meta-analysis: Vit D & OH (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34628636/"
    },
    {
      "label": "PubMed 29392574 — Droxidopa Fed vs Fasted PK (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29392574/"
    },
    {
      "label": "PubMed 28494751 — Droxidopa nOH Integrated Analysis (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28494751/"
    }
  ]
}
```