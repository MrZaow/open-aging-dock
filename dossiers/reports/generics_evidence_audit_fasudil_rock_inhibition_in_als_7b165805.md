<!-- task_key=generics_evidence_audit:fasudil_rock_inhibition_in_als | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Fasudil (ROCK Inhibition in ALS)

> **Doctor-Discussion Summary Only (`rx: true`)**: Synthesis of published human data for the off-patent Rho-kinase (ROCK) inhibitor fasudil. **Not** personal dosing advice, prescribing guidance, or endorsement of off-label or longevity use.

## Verdict: `TIER_3` (Preliminary Phase 2 Signals; Unproven Efficacy)

Fasudil shows Phase 2 safety/tolerability and exploratory CNS target-engagement signals in amyotrophic lateral sclerosis (ALS). However, **no Phase 3 RCT proves ALS slowing**, **neither FDA nor EMA approves it for ALS**, and **zero human RCTs test fasudil for longevity or healthspan**. Grade: **Tier 3** (specialist/clinical-trial monitoring only).

## 1. Landmark Human Clinical Evidence

- **ROCK-ALS Phase 2 RCT** (`NCT03792490`, EudraCT `2017-003676-31`; *Lancet Neurol* 2024, PMID `39424560`): 120 patients randomized at 19 sites in Germany, France, and Switzerland (ITT n=118: 35 fasudil 30 mg, 39 fasudil 60 mg, 44 placebo). Co-primary endpoints: safety to day 180 (SAE-free proportion: 1.00 all arms, p>0.99) and tolerability (0.93 placebo, 1.00 low-dose [p=0.25], 0.90 high-dose [p=0.70]). Eight deaths (2/4/2), none drug-attributed. Short 20-day IV course; **not powered for efficacy**.
- **ROCK-ALS MUNIX Post-Hoc** (*Neurotherapeutics* 2026, PMID `42235092`): Among 78 baseline and 67 follow-up MUNIX-10 datasets, day 90 showed dose-dependent fewer newly affected muscles vs placebo (≥10%, ≥20%, ≥30% thresholds). Post-hoc exploratory finding.
- **Open-Label Oral Phase 2a ALS** (*Amyotroph Lateral Scler Frontotemporal Degener* 2026, PMID `42372734`): Two sequential 31-patient cohorts took oral fasudil 180 mg/day or 300 mg/day for 24 weeks (completion: 25/31 [81%], 22/31 [71%]). Predominantly mild drug-related AEs. Secondary clinical endpoints (ALSFRS-R, SVC, strength) were **not statistically significant**. Exploratory serum NfL dropped 15.4% at 180 mg/day (p=0.001; r=-0.45 vs ALSFRS-R decline, p=0.028) but not at 300 mg/day (-0.4%, p=0.990); plasma neuron-derived and CSF EV pAKT/tAKT rose. Uncontrolled design and non-monotonic NfL signal require a double-blind RCT.
- **SAFE-ROCK Phase I Oral PK** (*CNS Drugs* 2024, PMID `38416402`): Crossover trial in 14 healthy adults (30–70 y). Oral fasudil gave very low parent levels; active hydroxyfasudil reached Cmax 111.6 µg/L (oral) vs 108.4 µg/L (IV) and AUC0-tz 309 vs 449 µg·h/L (~69% absolute oral bioavailability).
- **Compassionate Use & Non-ALS Data**: Three ALS cases tolerated IV 30 mg BID × 20 working days (*Front Neurol* 2020, PMID `32231638`). In SAH, an 8-study meta-analysis (PMID `21837395`) cut symptomatic vasospasm (OR 0.48, 95% CI 0.32–0.72) and infarction (OR 0.50, 95% CI 0.34–0.76); Japanese PMS (n=1,462, PMID `17586012`) confirmed acute IV safety. Stroke (`16005902`, n=160), angina (`16286163`, n=84), and retrospective SAH data favoring clazosentan (`40378483`, n=466) do not address aging.

## 2. Observed Trial Regimens (NOT Personal Dosing Advice)

- **IV ALS (`NCT03792490`)**: 30 mg/day (15 mg BID) or 60 mg/day (30 mg BID) IV for 20 days over 4 weeks.
- **Oral Phase I (`38416402`)**: Single PK dose day 1; 90 mg/day (TID, ~8 h apart) day 2.
- **Oral ALS Phase 2a (`42372734`; separate `NCT05218668` REAL)**: 180 or 300 mg/day orally (24 weeks in `42372734`; no NCT link in PubMed XML).

## 3. PK, Metabolism & Safety Monitoring

- **PK/Clearance**: Hepatic **aldehyde oxidase (AO)**—not xanthine oxidase—converts fasudil to active hydroxyfasudil (PMID `28166443`), with species differences (active in human/rat, absent in dog). Parent t1/2 is ~0.25–0.76 h; hydroxyfasudil ~1.7–4.7 h (up to ~5–7 h in select reports). Clearance is predominantly renal. Formal human CYP/DDI and organ-impairment tables are limited.
- **Contraindications / Cautions**: Active major or intracranial bleeding (PMDA SAH warning), severe hypotension, severe hepatic/renal impairment. Preclinical note: a 2026 rat PVOD study (PMID `43180792`) showed aggravated lung injury and worse survival—not human data, but signals vascular-bed risk.
- **Lab Monitoring (Clinician Discussion)**: BP/orthostatic vitals, HR; **eGFR/creatinine**; **AST/ALT/bilirubin**; **K+**; CBC/coagulation if bleeding risk; baseline **HbA1c**/lipids (pragmatic surveillance, not validated ALS guidelines).

## 4. Regulatory & Off-Label Status

Approved **only** as hospital IV Eril in Japan (since 1995) and China for acute post-SAH vasospasm. **Unapproved by FDA/EMA** for ALS or longevity; orphan designations (FDA May 2023; EMA `EU/3/23/2789`) are not approvals. Off-label use outside clinical trials is unsupported.

```json
{
  "id": "fasudil_rock_inhibition_in_als",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Fasudil (inhibition de ROCK dans la SLA)",
  "name_en": "Fasudil (ROCK Inhibition in ALS)",
  "subtitle_fr": "Inhibiteur de Rho-kinase (Rx) — essais de phase 2 dans la SLA, aucune preuve longévité",
  "subtitle_en": "Rho-kinase inhibitor (Rx) — Phase 2 ALS trials, zero human longevity efficacy",
  "verdict_fr": "Rang 3 — Données préliminaires prometteuses en sécurité/biomarqueurs SLA, mais efficacité clinique phase 3 et longévité non démontrées. Discussion spécialisée ou essai clinique uniquement.",
  "verdict_en": "Tier 3 — Encouraging Phase 2 safety and exploratory ALS biomarker signals, but unproven Phase 3 efficacy and zero longevity RCT data. Specialist/clinical-trial discussion only.",
  "profile_fr": "Le fasudil est une petite molécule inhibitrice de la Rho-kinase (ROCK), convertie dans le foie en hydroxyfasudil actif. Initialement développé pour le vasospasme cérébral post-hémorragie sous-arachnoïdienne (autorisé par voie IV au Japon sous Eril depuis 1995 et en Chine), il est étudié hors indication pour ses effets neuroprotecteurs, anti-inflammatoires et vasculaires dans la SLA. Aux États-Unis et dans l'UE, aucune autorisation de mise sur le marché n'existe dans la SLA : les désignations orphelines FDA (mai 2023) et EMA (ex. EU/3/23/2789) ne constituent pas une approbation. Cette fiche est un résumé destiné à la discussion médicale uniquement.",
  "profile_en": "Fasudil is a small-molecule Rho-kinase (ROCK) inhibitor converted hepatically into active hydroxyfasudil. Approved IV in Japan (Eril, since 1995) and China for cerebral vasospasm after aneurysmal subarachnoid hemorrhage (SAH), it is being repurposed investigatively in amyotrophic lateral sclerosis (ALS) for neuroprotective, anti-neuroinflammatory, and vascular-modulating mechanisms. It holds no FDA or EMA marketing approval for ALS or aging; FDA (May 2023) and EMA (e.g., EU/3/23/2789) orphan drug designations are regulatory incentives, not approvals. This profile is a doctor-discussion summary only.",
  "dose_form_fr": "Formes et schémas observés exclusivement dans les essais cliniques (aucune recommandation posologique personnelle). Voie IV (ROCK-ALS, NCT03792490) : 30 mg/j (15 mg ×2) ou 60 mg/j (30 mg ×2) pendant 20 jours sur 4 semaines. Voie orale (étude phase 1 SAFE-ROCK) : 90 mg/j sur la tolérance à J2 avec biodisponibilité d'hydroxyfasudil d'environ 69 % vs IV. Étude ouverte phase 2a SLA (2026) : 180 mg/j ou 300 mg/j par voie orale sur 24 semaines. L'essai REAL (NCT05218668) évalue également le fasudil oral jusqu'à 180 ou 300 mg/j. En aigu (SAH au Japon), seule la forme IV hospitalière est autorisée.",
  "dose_form_en": "Forms and observed trial regimens only (strictly NOT personal dosing advice). IV formulation in ROCK-ALS (NCT03792490): 30 mg/day (15 mg twice daily) or 60 mg/day (30 mg twice daily) IV for 20 days over 4 weeks. Oral administration in SAFE-ROCK Phase I: 90 mg/day (divided TID, ~8 h intervals on day 2), with ~69% absolute bioavailability of active hydroxyfasudil vs IV. Open-label Phase 2a ALS study (2026): 180 mg/day or 300 mg/day orally for 24 weeks. Separate Phase 2 trial REAL (NCT05218668) also investigates oral fasudil up to 180 or 300 mg/day. Only hospital IV Eril is approved for acute SAH in Japan.",
  "safety_fr": "Les essais SLA (ROCK-ALS, phase 2a 2026) et la pharmacovigilance japonaise post-SAH (n=1 462) rapportent une tolérance globalement favorable à court/moyen terme, sans événement indésirable grave attribué au fasudil dans ROCK-ALS. Effets et risques principaux : hypotension artérielle vasodilatatrice, risque hémorragique intracrânien (mises en garde PMDA dans l'aigu post-SAH), troubles digestifs légers à modérés sous forme orale. Contre-indications/précautions majeures : hémorragie active ou intracrânienne non contrôlée, hypotension sévère, insuffisance hépatique ou rénale sévère. Suivi clinique/biologique à discuter : TA/FC, DFGe/créatinine, transaminases/bilirubine, K+, NFS/coagulation si risque hémorragique ; HbA1c/lipides si suivi métabolique.",
  "safety_en": "ALS trials (ROCK-ALS; 2026 oral Phase 2a) and Japanese postmarketing SAH surveillance (n=1,462) report acceptable short-to-medium-term tolerability, with zero treatment-attributed SAEs in ROCK-ALS. Key risks and PMDA label warnings include systemic hypotension from vasodilation, intracranial hemorrhage/re-bleeding in acute neurovascular settings, and mild-to-moderate GI or drug-related AEs. Key contraindications/cautions: active major or uncontrolled intracranial bleeding, severe hypotension, and severe hepatic or renal impairment. Monitoring for clinician discussion: BP/orthostatic vitals, eGFR/creatinine, AST/ALT/bilirubin, electrolytes (K+), CBC/coagulation where bleeding risk exists, plus baseline HbA1c/lipids.",
  "human_evidence_fr": "Dans la SLA, l'essai pivot phase 2 randomisé en double aveugle ROCK-ALS (NCT03792490, Lancet Neurol 2024, n=118 ITT) a atteint ses co-critères principaux de sécurité (0 EIG lié au traitement dans chaque bras) et tolérance, mais n'avait pas la puissance pour prouver l'efficacité clinique. Une analyse post-hoc MUNIX (2026, n=67 suivis) suggère une moindre propagation des muscles atteints à J90 (dose-dépendante). Une étude ouverte phase 2a (2026, n=62) rapporte sous 180 mg/j une baisse de la NfL sérique (-15,4 %, p=0,001) et une hausse du ratio pAKT/tAKT, mais aucun effet NfL sous 300 mg/j (-0,4 %, p=0,990) ni gain clinique significatif (ALSFRS-R/CVL). Hors SLA, méta-analyse SAH (8 études, 2012) : baisse du vasospasme (OR 0,48). Zéro essai sur la longévité humaine.",
  "human_evidence_en": "In ALS, the landmark double-blind Phase 2 RCT ROCK-ALS (NCT03792490, Lancet Neurol 2024, n=118 ITT) met co-primary safety (100% free of drug-related SAEs) and tolerability endpoints, but was not powered for clinical efficacy. A post-hoc MUNIX analysis (2026, n=67 with follow-up) showed fewer newly affected muscles at day 90 vs placebo. An open-label Phase 2a oral study (2026, n=62) found non-significant clinical endpoints, increased EV pAKT/tAKT, and a non-monotonic serum NfL drop (-15.4%, p=0.001 at 180 mg/day vs -0.4%, p=0.990 at 300 mg/day). Outside ALS, SAH meta-analysis (8 studies, 2012) reduced symptomatic vasospasm (OR 0.48). Zero human longevity or healthy-aging RCTs exist.",
  "pk_liver_fr": "Le fasudil est rapidement métabolisé au niveau hépatique par l'aldéhyde oxydase (AO, et non la xanthine oxydase) en hydroxyfasudil, son métabolite actif inhibiteur de ROCK (Mao et al., 2018). Cette voie dépendante de l'AO présente d'importantes différences inter-espèces (présente chez l'humain et le rat, absente chez le chien), limitant l'extrapolation préclinique. Dans SAFE-ROCK (n=14), la biodisponibilité orale absolue de l'hydroxyfasudil est d'environ 69 % vs IV (AUC0-tz 309 vs 449 µg·h/L ; Cmax 111,6 vs 108,4 µg/L). Demi-vie courte du fasudil (~0,25–0,76 h) et prolongée pour l'hydroxyfasudil (~1,7–4,7 h, parfois plus selon les études). Élimination principalement rénale : prudence en cas d'insuffisance hépatique ou rénale ; données humaines CYP et insuffisance d'organes limitées.",
  "pk_liver_en": "Fasudil undergoes rapid hepatic metabolism predominantly via aldehyde oxidase (AO, rather than xanthine oxidase) to its active ROCK-inhibiting metabolite hydroxyfasudil (Mao et al., 2018). Marked species differences in AO activity (active in human/rat liver S9, absent in dog) constrain preclinical-to-human PK translation. In SAFE-ROCK (n=14 healthy adults), oral hydroxyfasudil absolute bioavailability averaged ~69% vs IV (AUC0-tz 309 vs 449 µg·h/L; Cmax 111.6 vs 108.4 µg/L). Parent fasudil has a short half-life (~0.25–0.76 h), whereas hydroxyfasudil persists longer (~1.7–4.7 h, up to ~5–7 h in select reports). Clearance is predominantly renal, warranting caution in hepatic or renal impairment; human organ-impairment/DDI tables remain limited.",
  "pmids": [
    "39424560",
    "42372734",
    "42235092",
    "38416402",
    "32231638",
    "17586012",
    "21837395",
    "28166443"
  ],
  "refs": [
    {
      "label": "ROCK-ALS Phase 2 RCT (Lancet Neurol 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39424560/"
    },
    {
      "label": "Oral Fasudil Phase 2a ALS (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42372734/"
    },
    {
      "label": "ROCK-ALS MUNIX Post-Hoc (Neurotherapeutics 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42235092/"
    },
    {
      "label": "SAFE-ROCK Oral PK Phase I (CNS Drugs 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38416402/"
    },
    {
      "label": "ClinicalTrials.gov — ROCK-ALS (NCT03792490)",
      "url": "https://clinicaltrials.gov/study/NCT03792490"
    },
    {
      "label": "ClinicalTrials.gov — REAL Oral Fasudil (NCT05218668)",
      "url": "https://clinicaltrials.gov/study/NCT05218668"
    }
  ]
}
```