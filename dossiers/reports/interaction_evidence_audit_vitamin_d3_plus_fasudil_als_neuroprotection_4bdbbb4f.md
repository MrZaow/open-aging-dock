<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_fasudil_als_neuroprotection | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Fasudil (ALS Neuroprotection)

**Classification:** `CAUTION` — **Severity:** `2 / 4` (Moderate / monitoring & physician review)  
**Scope:** OTC × Rx (investigational / repurposed Rx agent)

### 1. Direct Evidence & Regulatory Context
No randomized clinical trial, observational cohort, or formal pharmacokinetic drug–drug interaction (DDI) study has evaluated the combination of **vitamin D3 (cholecalciferol)** and **fasudil** in amyotrophic lateral sclerosis (ALS) or any other human population. Pre-fetched PubMed direct pair hits returned zero results, and targeted live searches confirmed the absence of human co-administration evidence.

Fasudil is a small-molecule Rho-associated protein kinase (ROCK) inhibitor approved in Japan (intravenous formulation, ERIL®) for cerebral vasospasm after subarachnoid hemorrhage since 1995 (PMID 38416402), but it remains **investigational** for ALS in Europe and North America.

### 2. Pharmacokinetic (PK) Assessment
- **Fasudil clearance:** Human and rat liver cytosol/S9 kinetics demonstrate that hepatic conversion of fasudil to its primary active metabolite, **hydroxyfasudil**, is selectively mediated by cytosolic **aldehyde oxidase (AO)**—not xanthine oxidase (PMID 28166443).
- **Vitamin D3 metabolism:** Cholecalciferol undergoes hepatic 25-hydroxylation (`CYP2R1`), renal 1α-hydroxylation, and catabolism involving `CYP24A1` and `CYP3A4` (PMID 39893280).
- **PK interaction likelihood:** No published evidence links vitamin D3 to modulation of human hepatic AO (zero PubMed hits). Consequently, a clinically significant CYP3A4- or AO-driven PK interaction between vitamin D3 and fasudil is **theoretically unlikely**, although dedicated human DDI studies have not been performed. Note that oral fasudil yields very low parent drug concentrations, with active hydroxyfasudil achieving ~69% of IV AUC exposure (SAFE-ROCK, n = 14 healthy adults, PMID 38416402).

### 3. Pharmacodynamic (PD) Assessment & Why This Is Not `SYNERGY`
- **Fasudil monotherapy in ALS:**
  - *ROCK-ALS* phase 2 double-blind RCT (NCT03792490; IV 30 or 60 mg/day for 20 days over 4 weeks, n = 118 ITT) met safety and tolerability endpoints with zero drug-related serious adverse events, but did not establish definitive efficacy (PMID 39424560).
  - An open-label phase 2a oral study (180 or 300 mg/day × 24 weeks, n = 31 per cohort) showed mostly mild drug-related adverse events, CNS target engagement (pAKT/tAKT in extracellular vesicles), and an exploratory 15.4% serum NfL reduction at 180 mg/day (p = 0.001) only—not confirmatory efficacy (PMID 42372734).
- **Vitamin D3 monotherapy in ALS:**
  - A systematic review and meta-analysis (13 studies: 12 observational, 1 trial; PMID 32849187) found slightly lower 25(OH)D in ALS patients (−6 ng/mL, 95% CI −10.8 to −1.3) with major unaddressed confounders, no consistent link to ALSFRS-R, and discordant supplementation results.
  - A cohort study including 24 ALS patients receiving high-dose cholecalciferol found no differences in ALSFRS-R, MRC, or FVC versus untreated ALS controls (PMID 28380322).
- **Mechanistic overlap caveat:** A preclinical monocrotaline rat pulmonary arterial hypertension model (non-ALS; separate treatment arms) reported that vitamin D suppressed RhoA/TGF-β/SMAD2/3 and activated ACE2/Ang-(1-7)/Mas-R while ACE2/Mas blockade abolished vitamin D protection without altering fasudil effects (PMID 43215068). This cross-indication preclinical finding **does not establish clinical neuroprotective synergy** in human ALS.

### 4. Safety & Clinical Management (Physician / Pharmacist Discussion Only)
`CAUTION` (severity 2/4) reflects **unstudied co-administration with an investigational Rx agent**, rather than a known toxic clash:
- Patients with ALS considering vitamin D3 alongside investigational fasudil (or any trial drug) must consult their **neurologist, clinical trial investigator, or pharmacist** and disclose all OTC supplements.
- Routine correction of documented vitamin D deficiency may be appropriate for general and bone health per physician judgment (PMID 32849187), **not** as an unproven ALS therapy.
- Avoid unsupervised **high-dose cholecalciferol**: excess vitamin D raises hypercalcemia, hypercalciuria, and renal risks—especially relevant during reduced mobility in ALS—and hemodynamic monitoring remains appropriate during exposure to vasodilatory ROCK inhibitors.

```json
{
  "id": "vitamin_d3_plus_fasudil_als_neuroprotection",
  "pair_a": "Vitamin D3",
  "pair_b": "Fasudil (ALS Neuroprotection)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Fasudil (neuroprotection SLA)",
  "name_en": "Vitamin D3 + Fasudil (ALS Neuroprotection)",
  "subtitle_fr": "Absence d'essai clinique combiné : pas de conflit CYP/AO attendu, mais statut expérimental du fasudil et vigilance sur la vitamine D3 à forte dose.",
  "subtitle_en": "No combined clinical trial: no CYP/AO clash expected, but investigational fasudil status and high-dose vitamin D3 caution require medical review.",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune interaction médicamenteuse clinique documentée ni conflit pharmacocinétique majeur attendu, mais aucune synergie neuroprotectrice humaine n'est démontrée dans la SLA. Le fasudil étant un inhibiteur de ROCK expérimental (hors AMM dans la SLA en Europe/États-Unis), toute association avec de la vitamine D3 — surtout à dose élevée — doit être validée avec le neurologue, l'investigateur d'essai clinique ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no documented clinical drug interaction and no major pharmacokinetic clash are expected, yet no human neuroprotective synergy has been shown in ALS. Because fasudil remains an investigational ROCK inhibitor for ALS (unapproved for ALS in Europe/US), any co-administration with vitamin D3—especially at high doses—should be discussed strictly with a neurologist, trial investigator, or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, les voies métaboliques principales divergent : le fasudil est converti dans le cytosol hépatique humain en son métabolite actif hydroxyfasudil par l'aldéhyde oxydase (AO), et non par la xanthine oxydase (PMID 28166443). La vitamine D3 (cholécalciférol) passe par CYP2R1 puis catabolisme via CYP24A1 et CYP3A4 (PMID 39893280) ; aucune donnée ne lie la vitamine D3 à l'AO, rendant une interaction PK directe peu probable, bien que non testée chez l'humain. Sur le plan pharmacodynamique, un modèle préclinique hors SLA (HTAP chez le rat, bras séparés) montre que la vitamine D freine l'axe RhoA/TGF-β/SMAD2/3 et active ACE2/Ang-(1-7)/Mas-R sans affecter l'effet du fasudil (PMID 43215068), sans preuve de synergie combinée dans la SLA. L'action vasodilatatrice du fasudil et le risque d'hypercalcémie sous vitamine D3 élevée justifient une vigilance clinique.",
  "mechanism_en": "Pharmacokinetically, primary metabolic pathways diverge: fasudil is selectively converted in human liver cytosol to its active metabolite hydroxyfasudil by aldehyde oxidase (AO), rather than xanthine oxidase (PMID 28166443). Vitamin D3 (cholecalciferol) involves CYP2R1 activation and CYP24A1/CYP3A4 catabolism (PMID 39893280); no evidence links vitamin D3 to AO modulation, making a direct PK clash theoretically unlikely, though unstudied in humans. Pharmacodynamically, a separate-arm preclinical rat pulmonary arterial hypertension model (non-ALS) reported vitamin D suppressed RhoA/TGF-β/SMAD2/3 and activated ACE2/Ang-(1-7)/Mas-R without altering fasudil's effects (PMID 43215068), offering no proof of combined ALS synergy. Vasodilatory effects of ROCK inhibition and hypercalcemia/hypercalciuria risks from excess vitamin D3 warrant clinical awareness.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué l'association vitamine D3 + fasudil dans la SLA. Pour le fasudil seul, l'essai randomisé de phase 2 ROCK-ALS (NCT03792490 ; IV 30 ou 60 mg/j sur 4 semaines, n = 118 ITT) a montré une bonne tolérance sans événement indésirable grave lié au traitement (PMID 39424560). L'essai de phase 1 SAFE-ROCK a mesuré une biodisponibilité orale de l'hydroxyfasudil d'environ 69 % de la voie IV chez 14 volontaires sains (PMID 38416402), et une phase 2a ouverte orale (180 ou 300 mg/j, 24 semaines) a rapporté un profil de tolérance favorable et une baisse exploratoire de 15,4 % des NfL sériques à 180 mg/j (PMID 42372734). Côté vitamine D, une méta-analyse de 13 études (PMID 32849187) et une cohorte avec cholécalciférol à forte dose (PMID 28380322) ne confirment aucun bénéfice sur le score ALSFRS-R ni sur la progression de la SLA.",
  "clinical_evidence_en": "No human clinical trial has evaluated vitamin D3 plus fasudil in ALS. For fasudil monotherapy, the phase 2 randomized ROCK-ALS trial (NCT03792490; IV 30 or 60 mg/day over 4 weeks, n = 118 ITT) confirmed favorable safety and tolerability with no drug-related serious adverse events (PMID 39424560). The phase I SAFE-ROCK crossover study found ~69% oral-to-IV bioavailability of active hydroxyfasudil in 14 healthy adults (PMID 38416402), while a 24-week open-label phase 2a oral study (180 or 300 mg/day) showed mostly mild adverse events and an exploratory 15.4% serum NfL drop at 180 mg/day (PMID 42372734). For vitamin D in ALS, a systematic review and meta-analysis of 13 studies (PMID 32849187) and an observational cohort using high-dose cholecalciferol (PMID 28380322) found discordant or null effects on ALSFRS-R progression and insufficient evidence for disease-modifying use.",
  "guidance_fr": "Ne jamais débuter ni modifier la vitamine D3 (en particulier à forte dose) ou un traitement expérimental par fasudil sans avis préalable du neurologue, de l'investigateur d'essai clinique ou du pharmacien. La correction d'une carence biologique en vitamine D peut être envisagée par le médecin pour la santé générale et osseuse (PMID 32849187), mais pas comme traitement curatif de la SLA. En cas de co-administration encadrée médicalement, discuter du suivi de la 25(OH)D, de la calcémie, de la fonction rénale (notamment en cas d'immobilisation favorisant l'hypercalcémie) et de la tension artérielle sous inhibiteur de ROCK. Déclarer impérativement tout complément OTC si le patient participe à un essai clinique.",
  "guidance_en": "Do not initiate, stop, or adjust vitamin D3 (especially high-dose supplements) or investigational fasudil without direct review by a neurologist, clinical trial investigator, or pharmacist. Clinicians may address documented vitamin D deficiency for general and bone health (PMID 32849187), not as an unproven ALS disease-modifying therapy. If supervised co-use is considered, discuss periodic monitoring of serum 25(OH)D, calcium, renal function (especially given immobilization-related hypercalcemia risks in ALS), and blood pressure during ROCK inhibitor exposure. Participants in fasudil clinical trials must disclose all OTC supplements to the study team before use.",
  "pmids": [
    "39424560",
    "42372734",
    "38416402",
    "28166443",
    "32849187",
    "28380322",
    "43215068",
    "39893280"
  ],
  "refs": [
    {
      "label": "ROCK-ALS Phase 2 RCT (Lancet Neurol, 2024) — PMID 39424560",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39424560/"
    },
    {
      "label": "Oral Fasudil Phase 2a ALS Trial (2026) — PMID 42372734",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42372734/"
    },
    {
      "label": "SAFE-ROCK Phase I Oral Fasudil PK (CNS Drugs, 2024) — PMID 38416402",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38416402/"
    },
    {
      "label": "Aldehyde Oxidase Metabolism of Fasudil (Xenobiotica, 2018) — PMID 28166443",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28166443/"
    },
    {
      "label": "Vitamin D in ALS Meta-Analysis (Front Neurol, 2020) — PMID 32849187",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32849187/"
    },
    {
      "label": "ClinicalTrials.gov NCT03792490 — ROCK-ALS Study",
      "url": "https://clinicaltrials.gov/study/NCT03792490"
    }
  ]
}
```