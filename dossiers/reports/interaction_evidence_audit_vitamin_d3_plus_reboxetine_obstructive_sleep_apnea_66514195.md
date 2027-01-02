<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_reboxetine_obstructive_sleep_apnea | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**NEUTRAL (Severity 1/4)** — No documented direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction exists between **vitamin D3 (cholecalciferol)** and **reboxetine**, and no human trial demonstrates therapeutic synergy in obstructive sleep apnea (OSA). Reboxetine is a prescription selective norepinephrine reuptake inhibitor used investigationally/off-label in OSA; any co-use should be discussed with a physician or pharmacist.

### 1. Pharmacokinetic Axis (CYP3A4 / VDR)
- **Reboxetine disposition (PMID 11192474):** Reboxetine shows high oral bioavailability (**94.5%**), Tmax 2–4 h, mean half-life ~12 h, **>97%** plasma protein binding, and hepatic oxidative clearance predominantly via **CYP3A4** (<10% renal excretion; CYP2D6 not involved). Strong CYP3A4 inhibitors (e.g., ketoconazole) reduce reboxetine clearance, and exposure rises in older adults or hepatic/renal impairment. At therapeutic concentrations, reboxetine does not inhibit CYP1A2, 2C9, 2D6, 2E1, or 3A4 in vitro, confirmed in vivo with dextromethorphan and alprazolam.
- **Vitamin D / VDR and CYP3A4 (PMID 19712670, PMID 23307906):** Ligand-activated VDR transactivates *CYP3A4* primarily in **intestinal** cells via DR3(XREM) and prER6 elements shared with PXR, whereas hepatic *CYP3A4* induction is predominantly PXR-driven. A systematic review of 109 human reports (mostly class C/D quality) noted lower atorvastatin concentrations with concurrent vitamin D supplementation and called for stronger trials on CYP3A4-metabolized drugs (PMID 23307906).
- **Net PK assessment:** Any theoretical VDR-mediated CYP3A4 induction would lower rather than raise reboxetine concentrations (no toxicity elevation), and **94.5% oral bioavailability** indicates minimal intestinal first-pass extraction, sharply limiting the plausible effect size. Because reboxetine does not inhibit CYP3A4, it is not expected to impair CYP3A4-mediated vitamin D hydroxylation.

### 2. Pharmacodynamic & OSA Disease-Context Evidence
- **Reboxetine in OSA (short crossover RCTs):**
  - Single-dose **4 mg reboxetine** (n=16) lowered AHI by **5.4 events/h** (95% CI -10.4 to -0.3, p=0.03), ODI4% by 5.2 ± 7.2 events/h (p=0.02), and increased nadir oxygen saturation by 7 ± 11% (p=0.01) by improving pharyngeal collapsibility and loop gain (PMID 36004739).
  - One week of **6 mg reboxetine + 5 mg oxybutynin** (n=15; NCT04394143) showed no significant AHI change vs placebo (34.5 vs 37.9 events/h, p=0.652), improved average desaturation (p=0.016) and hypoxic burden (p=0.011), yet worsened sleep efficiency (p=0.019), REM sleep (p=0.002), and subjective sleep quality (4.7 vs 6.5/10, p=0.001; PMID 36861433).
  - One week of **4 mg reboxetine + 5 mg oxybutynin** (n=16) raised median nocturnal heart rate (69 vs 66 bpm placebo, p=0.02) without altering 24 h mean HR, HRV, or BP, and increased baroreflex sensitivity without orthostatic hypotension (PMID 36823241).
- **Vitamin D3 in OSA:** A meta-analysis of 18 observational studies (**n=5,592**) linked moderate and severe OSA to lower 25(OH)D (pooled d = -0.74, p<0.01) and higher deficiency prevalence (pooled log OR 0.98, p<0.01) independently of age, BMI, or latitude; CPAP did not significantly alter 25(OH)D (PMID 37704922). In a 15-week pilot RCT (n=19), **4,000 IU/day vitamin D3** raised 25(OH)D (p=0.00001) and reduced LDL (p=0.04) and Lp-PLA2 (p=0.037), with no improvement in sleepiness (Epworth Sleepiness Scale), quality of life, fatigue, or neuropsychological outcomes (PMID 27707440).
- **Net PD assessment:** No additive noradrenergic, antimuscarinic, serotonergic, or hemodynamic toxicity is expected with physiological vitamin D3. No clinical data show vitamin D3 augments reboxetine's airway effects.

### 3. Clinical Guidance (Physician/Pharmacist Discussion Only)
- Review all prescription agents, supplements, and renal/hepatic/cardiovascular status with the **prescribing physician or pharmacist**.
- Never self-initiate or adjust reboxetine or high-dose vitamin D3; monitor for concomitant strong CYP3A4 inhibitors (e.g., ketoconazole) and hypercalcemia risk when vitamin D plus calcium is paired with thiazide diuretics in older adults or renal impairment (PMID 23307906).

### Limitations
No human trial has co-administered vitamin D3 and reboxetine directly; CYP3A4–VDR data derive from intestinal mechanistic work and non-reboxetine substrates, and OSA trials remain small and short-term.

```json
{
  "id": "vitamin_d3_plus_reboxetine_obstructive_sleep_apnea",
  "pair_a": "Vitamin D3",
  "pair_b": "Reboxetine (Obstructive Sleep Apnea)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Réboxétine (SAOS)",
  "name_en": "Vitamin D3 + Reboxetine (Obstructive Sleep Apnea)",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; axe théorique VDR–CYP3A4 limité et usage expérimental hors AMM de la réboxétine dans le SAOS.",
  "subtitle_en": "No documented direct clinical interaction; limited theoretical VDR–CYP3A4 axis and investigational off-label reboxetine use in OSA.",
  "verdict_fr": "Interaction jugée neutre (sévérité 1/4) faute de preuve clinique d'interaction pharmacocinétique ou pharmacodynamique directe entre le cholécalciférol et la réboxétine, et sans démonstration de synergie thérapeutique dans l'apnée obstructive du sommeil (SAOS). Aucune étude humaine n'a évalué leur co-administration. La très forte biodisponibilité orale de la réboxétine (94,5 %) limite le risque théorique d'une induction intestinale du CYP3A4 via le récepteur VDR. La réboxétine restant un médicament de prescription évalué de façon expérimentale dans le SAOS, l'association doit toujours être discutée avec un médecin ou un pharmacien.",
  "verdict_en": "Classified as neutral (severity 1/4) due to the absence of documented direct pharmacokinetic or pharmacodynamic interactions between cholecalciferol and reboxetine, and no clinical proof of therapeutic synergy in obstructive sleep apnea (OSA). No human trial has evaluated their co-administration. Reboxetine's very high oral bioavailability (94.5%) limits the theoretical impact of intestinal VDR-mediated CYP3A4 induction. Because reboxetine is a prescription drug studied investigationally for OSA, combining it with vitamin D3 should still be reviewed with a physician or pharmacist.",
  "mechanism_fr": "La réboxétine est un inhibiteur sélectif de la recapture de la noradrénaline fortement lié aux protéines plasmatiques (>97 %), de biodisponibilité orale de 94,5 %, demi-vie d'environ 12 h, éliminé principalement par oxydation hépatique CYP3A4 (<10 % sous forme rénale) et sans inhibition des CYP1A2, 2C9, 2D6, 2E1 ou 3A4 aux concentrations thérapeutiques (PMID 11192474). Le récepteur de la vitamine D (VDR) transactive le CYP3A4 surtout au niveau intestinal, tandis que le CYP3A4 hépatique dépend majoritairement du PXR (PMID 19712670). Ainsi, même si des données humaines suggèrent une baisse des concentrations d'atorvastatine avec la vitamine D (PMID 23307906), le très faible effet de premier passage intestinal de la réboxétine atténue fortement ce risque théorique. Aucun chevauchement pharmacodynamique (noradrénergique, antimuscarinique ou tensionnel) n'est attendu.",
  "mechanism_en": "Reboxetine is a selective norepinephrine reuptake inhibitor with >97% plasma protein binding, 94.5% oral bioavailability, ~12 h half-life, predominant hepatic CYP3A4 oxidation (<10% renal clearance), and no therapeutic-level inhibition of CYP1A2, 2C9, 2D6, 2E1, or 3A4 (PMID 11192474). The vitamin D receptor (VDR) mainly transactivates CYP3A4 in the intestine, whereas hepatic CYP3A4 induction is predominantly governed by PXR (PMID 19712670). Although low-quality human data suggest vitamin D supplementation may lower atorvastatin exposure (PMID 23307906), reboxetine's minimal intestinal first-pass extraction substantially buffers this theoretical pathway. No additive pharmacodynamic risk (noradrenergic, antimuscarinic, or blood-pressure effects) is expected.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'a testé vitamine D3 + réboxétine. Une revue systématique (109 rapports, preuves faibles C/D) note le manque d'essais solides sur vitamine D–CYP3A4 et le risque d'hypercalcémie sous thiazidiques avec calcium/vitamine D (PMID 23307906). Dans le SAOS, les essais croisés randomisés sur la réboxétine restent courts et mixtes : 4 mg en dose unique ont réduit l'IAH de 5,4/h (p=0,03 ; PMID 36004739), mais 1 sem. à 6 mg + oxybutynine n'a pas réduit l'IAH et a dégradé qualité du sommeil et REM (PMID 36861433) ; à 4 mg + oxybutynine, la FC nocturne a augmenté (69 vs 66 bpm, p=0,02) sans modifier la PA (PMID 36823241). Une méta-analyse (n=5 592) lie SAOS modéré/sévère et déficit en 25(OH)D (PMID 37704922), mais l'essai pilote (4 000 UI/j, 15 sem., n=19) n'a amélioré que LDL et Lp-PLA2, sans effet sur la somnolence (PMID 27707440).",
  "clinical_evidence_en": "No direct clinical study has evaluated co-administered vitamin D3 and reboxetine. A systematic review (109 reports, largely class C/D quality) emphasized limited evidence for vitamin D–CYP3A4 drug interactions and hypercalcemia risk with thiazide diuretics plus calcium/vitamin D (PMID 23307906). In OSA, short crossover RCTs of reboxetine show mixed results: single-dose 4 mg lowered AHI by 5.4 events/h (p=0.03; PMID 36004739), whereas 1 week of 6 mg plus oxybutynin did not lower AHI and worsened sleep quality, efficiency, and REM sleep (PMID 36861433); 1 week of 4 mg plus oxybutynin mildly raised nocturnal heart rate (69 vs 66 bpm, p=0.02) without altering BP (PMID 36823241). A meta-analysis (n=5,592) links moderate-to-severe OSA to lower 25(OH)D (PMID 37704922), but a 15-week pilot RCT (4,000 IU/day, n=19) improved only LDL and Lp-PLA2, with no benefit on sleepiness or quality of life (PMID 27707440).",
  "guidance_fr": "Ne jamais instaurer, arrêter ni ajuster la réboxétine ou une supplémentation en vitamine D3 sans avis médical : toute association relève exclusivement d'un échange avec le médecin prescripteur ou le pharmacien. La réboxétine est un médicament de prescription dont l'usage dans le SAOS demeure expérimental/hors AMM, avec des précautions chez les sujets âgés ou en cas d'insuffisance hépatique ou rénale et un suivi cardiovasculaire possible (fréquence cardiaque nocturne). Si une carence en 25(OH)D est suspectée chez un patient atteint de SAOS, en discuter le dépistage biologique et l'adaptation éventuelle avec le médecin, surtout en cas de prise concomitante de calcium, de diurétiques thiazidiques ou d'inhibiteurs puissants du CYP3A4.",
  "guidance_en": "Never start, stop, or adjust reboxetine or vitamin D3 supplementation without medical supervision: any co-use is strictly a matter for discussion with the prescribing physician or pharmacist. Reboxetine is a prescription medication whose use in OSA remains investigational/off-label, carrying precautions in older adults and hepatic or renal impairment alongside possible cardiovascular monitoring (nocturnal heart rate). If vitamin D deficiency is suspected in OSA, discuss laboratory 25(OH)D testing and whether supplementation is appropriate with a clinician—especially if calcium, thiazide diuretics, or strong CYP3A4 inhibitors are co-prescribed.",
  "pmids": [
    "11192474",
    "19712670",
    "23307906",
    "36004739",
    "36861433",
    "36823241",
    "27707440",
    "37704922"
  ],
  "refs": [
    {
      "label": "Fleishaker JC (2000) - Clinical pharmacokinetics of reboxetine (PMID 11192474)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11192474/"
    },
    {
      "label": "Pavek P et al. (2010) - Intestinal VDR regulation of CYP3A4 (PMID 19712670)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19712670/"
    },
    {
      "label": "Robien K et al. (2013) - Drug-vitamin D interactions review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Altree TJ et al. (2023) - Reboxetine alone RCT in OSA (PMID 36004739)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36004739/"
    },
    {
      "label": "Berger M et al. (2023) - Oxybutynin + reboxetine RCT in OSA (PMID 36861433)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36861433/"
    },
    {
      "label": "Kerley CP et al. (2017) - Vitamin D3 pilot RCT in OSA (PMID 27707440)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27707440/"
    }
  ]
}
```