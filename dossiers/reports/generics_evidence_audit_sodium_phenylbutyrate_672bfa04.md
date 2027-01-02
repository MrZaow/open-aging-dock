<!-- task_key=generics_evidence_audit:sodium_phenylbutyrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Translational Clinical Audit: Sodium Phenylbutyrate (Rx-Only)

**Scope:** Physician-discussion summary **only** (`rx: true`) — **no** personal dosing or self-medication advice.

## Verdict: TIER_3 — Exploratory / Inconsistent Clinical Evidence

Sodium phenylbutyrate (NaPB; FDA/EMA orphan Rx approved as Buphenyl, Pheburane, and Olpruva for chronic urea cycle disorders [UCDs]) is a nitrogen-scavenging prodrug, ER-stress chemical chaperone, and weak HDAC inhibitor. Despite mechanistic relevance to proteostasis and metabolic aging, pivotal late-stage neurodegeneration trials of the NaPB/taurursodiol coformulation failed, and high elemental sodium (~124 mg Na+/g) plus poor GI tolerability limit off-label longevity value.

## Landmark Human Trials & Meta-Analyses

- **Lipid-Induced Insulin Resistance (PMID 21270237, *Diabetes* 2011):** Randomized crossover clamp study (n=8 overweight/obese nondiabetic men). Observed regimen: 2 wks oral NaPB 7.5 g/day vs placebo before 48-h IV intralipid/heparin or saline. NaPB attenuated declines in insulin sensitivity (S_I) and disposition index (partial beta-cell protection). *Limit:* very small acute model; no long-term HbA1c outcomes.
- **ALS Phase 2 — CENTAUR (PMID 32877582, *NEJM* 2020; PMID 33063909, *Muscle Nerve* 2021):** Multicenter RCT (n=137, 2:1) of NaPB 3 g + taurursodiol 1 g (QD × 3 wks, then BID) vs placebo for 24 wks. ALSFRS-R decline slowed (-1.24 vs -1.66 pts/mo; diff 0.42, 95% CI 0.03–0.81, P=0.03); secondary outcomes were NS. Long-term survival follow-up (135/137 vital status, 35-mo max) reported median OS 25.0 vs 18.5 mo (HR 0.56, 95% CI 0.34–0.92, P=0.023).
- **ALS Phase 3 Reversal — PHOENIX (NCT05021536; PMID 38909349, *Clin Drug Investig* 2024; PMID 40968767, *Can J Neurol Sci* 2026 NMA):** The 48-wk Phase 3 trial missed primary (ALSFRS-R) and secondary endpoints (Mar 2024). EMA refused Albrioza (2023); FDA withdrew Relyvrio (NDA 216660) effective Aug 29, 2025. A 2026 NMA (n=1,601 ALS) showed no mortality difference vs placebo for NaPB/taurursodiol or comparators.
- **Alzheimer's — PEGASUS Phase 2a (PMID 39131742, *Alzheimers Dement (N Y)* 2024):** RCT (n=95 ITT: 51 active vs 44 placebo; 24 wks). **No clinical efficacy difference** (active arm had worse baseline cognition). Exploratory CSF p-tau181, total tau, neurogranin, FABP3, YKL-40, and IL-15 (vs placebo rise) shifted favorably, **but oxidative stress marker 8-OHdG increased**.
- **PSP — ORION (NCT06122662):** Phase 2b/3 NaPB/taurursodiol trial halted Aug 2025 for futility (no difference vs placebo at Wk 24).
- **Wolfram Syndrome Phase II (PMID 42138079, *J Clin Invest* 2026):** NaPB/taurursodiol was associated with improved or stabilized pancreatic function, vision, and symptom burden in this rare monogenic ER-stress disorder (not general aging).
- **Monotherapy Neuro Escalation:** ALS open-label study (PMID 18688762, 2009; n=40, 26 completed 20 wks, 9–21 g/day) showed tolerability and restored depressed blood histone acetylation. HD dose-finding (PMID 17702032, 2007) found MTD 15 g/day (vomiting, confusion, gait instability above MTD).

## Observed Trial Regimens & Off-Label Status

Approved **only** for chronic UCDs — off-label for aging, metabolic disease, AD, ALS, or PSP. *Observed* trial regimens (NOT dosing advice): 6 g/day NaPB with 2 g/day taurursodiol (CENTAUR/PEGASUS), 7.5 g/day monotherapy (clamp study), and 9–21 g/day monotherapy (ALS/HD; glioma MTD 27 g/day, PMID 15831235). Per DailyMed, 500 mg tablets contain **62 mg sodium** (~124 mg Na+/g; powder ~125 mg/g), yielding ~0.74–2.60 g/day elemental sodium across those regimens.

## PK, Contraindications & Lab Monitoring

Rapid oral absorption (fasting Cmax ~1 h after 5 g: ~218 µg/mL tablets; DailyMed); hepatic β-oxidation converts PB to phenylacetate (PAA), conjugated with glutamine into renally cleared phenylacetylglutamine (PAGN). High-dose clearance is saturable, risking PAA neurotoxicity (PMID 11595694). Japanese UCD switch-over (n=15, PMID 42306244) noted high fluctuation (366%), volume, palatability, and sodium-load barriers.

- **Contraindication:** Acute hyperammonemia (medical emergency).
- **Cautions:** Heart failure, severe renal insufficiency, edema, hypertension, hepatic impairment, β-oxidation disorders, GI intolerance, and high-dose somnolence/confusion/hypokalemia.
- **Interactions:** Corticosteroids, valproic acid, haloperidol (hyperammonemia risk), probenecid (PAGN excretion), CYP450-inducing anticonvulsants (faster clearance, PMID 15831235).
- **Monitoring:** K+, Na+, uric acid, eGFR/creatinine, BP/weight (fluid status), AST/ALT/bilirubin, plasma ammonia/glutamine (UCDs), plus HbA1c/glucose/lipids in metabolic trials.

```json
{
  "id": "sodium_phenylbutyrate",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Phénylbutyrate de sodium",
  "name_en": "Sodium Phenylbutyrate",
  "subtitle_fr": "Chaperon chimique du stress du RE et piégeur d'azote (Rx) — essais pivots négatifs en SLA/PSP",
  "subtitle_en": "ER-stress chemical chaperone & ammonia scavenger (Rx) — negative Phase 3 ALS/PSP trials",
  "verdict_fr": "Niveau 3 — Preuves exploratoires insuffisantes ; non recommandé hors AMM pour le vieillissement.",
  "verdict_en": "Tier 3 — Exploratory, inconsistent evidence; not supported off-label for general aging.",
  "profile_fr": "Médicament orphelin sur ordonnance (Buphenyl, Pheburane, Olpruva) autorisé pour les troubles chroniques du cycle de l'urée (TCU). Il agit comme piégeur d'azote, chaperon chimique atténuant le stress du réticulum endoplasmique (RE) et faible inhibiteur des histone-désacétylases (HDAC). Son intérêt translationnel pour la protéostasie et le vieillissement se heurte à l'échec clinique des grands essais neurodégénératifs de l'association NaPB/taurursodiol, à une lourde charge sodée et à une mauvaise tolérance digestive. Synthèse destinée uniquement au dialogue médical.",
  "profile_en": "Prescription-only orphan drug (Buphenyl, Pheburane, Olpruva) approved for chronic urea cycle disorders (UCDs). It acts as a nitrogen scavenger, a chemical chaperone mitigating endoplasmic reticulum (ER) stress, and a weak histone deacetylase (HDAC) inhibitor. Despite mechanistic interest for proteostasis and aging, translation has been undermined by failed late-stage neurodegeneration trials of the NaPB/taurursodiol coformulation, substantial sodium load, and poor GI tolerability. Strictly a doctor-discussion summary.",
  "dose_form_fr": "Aucun schéma recommandé hors AMM (discussion médicale uniquement). Formes Rx autorisées : comprimés 500 mg, poudre/granulés oraux. Régimes observés dans les essais cliniques : 6 g/j de NaPB co-formulé avec 2 g/j de taurursodiol (CENTAUR, PEGASUS) ; 7,5 g/j en monothérapie (clamp métabolique 2 semaines) ; 9 à 21 g/j en escalade neurologique (DMT 15 g/j dans la maladie de Huntington). Point critique : 62 mg de sodium par comprimé de 500 mg (~124 mg Na+/g), soit ~0,74 à 2,60 g/j de sodium élémentaire dans ces protocoles.",
  "dose_form_en": "No off-label dosing recommended (doctor discussion only). Approved Rx forms: 500 mg tablets, oral powder/pellets. Strictly observed trial regimens: 6 g/day NaPB coformulated with 2 g/day taurursodiol (CENTAUR, PEGASUS); 7.5 g/day monotherapy (2-week metabolic clamp); 9–21 g/day in neurological escalation trials (HD MTD 15 g/day). Critical burden: 62 mg sodium per 500 mg tablet (~124 mg Na+/g), delivering ~0.74–2.60 g/day elemental sodium across those studied regimens.",
  "safety_fr": "Contre-indication : hyperammoniémie aiguë (urgence médicale). Précautions majeures : insuffisance cardiaque congestive, insuffisance rénale sévère, œdèmes, rétention hydrosodée/hypertension, atteinte hépatique et troubles de la β-oxydation. Effets indésirables : troubles digestifs fréquents, goût/volume pénibles, somnolence/confusion en cas d'accumulation de phénylacétate à haute dose. Interactions : corticoïdes, acide valproïque, halopéridol (hyperammoniémie), probénécide (élimination rénale) et inducteurs CYP450. Suivi médical : ionogramme (K+, Na+), urée/uricémie, DFGe, PA/poids, bilan hépatique, ammoniémie/glutamine (et HbA1c/lipides en recherche).",
  "safety_en": "Contraindication: acute hyperammonemia (medical emergency). Major cautions: congestive heart failure, severe renal insufficiency, edema/sodium retention, hypertension, hepatic impairment, and beta-oxidation disorders. Adverse effects: GI intolerance, poor palatability/volume burden, and neuro-cortical toxicity (somnolence, confusion) from high-dose phenylacetate accumulation. Interactions: corticosteroids, valproic acid, haloperidol (hyperammonemia risk), probenecid (impaired PAGN excretion), and CYP450 inducers. Clinician monitoring: K+, Na+, uric acid, eGFR, BP/weight, liver panel, ammonia/glutamine (HbA1c/lipids in trials).",
  "human_evidence_fr": "Preuves humaines mitigées à négatives pour le vieillissement. En monothérapie, une étude croisée randomisée (n=8 hommes en surpoids, 7,5 g/j × 2 sem., PMID 21270237) a limité l'insulinorésistance induite par perfusion lipidique ; les essais SLA (PMID 18688762) et Huntington n'évaluaient que tolérance/pharmacodynamie. Pour l'association NaPB/taurursodiol : après la phase 2 CENTAUR positive sur l'ALSFRS-R (n=137, P=0,03, PMID 32877582 ; survie médiane +6,5 mois, PMID 33063909), la phase 3 PHOENIX a échoué (retrait FDA de Relyvrio en août 2025 ; refus EMA), la méta-analyse 2026 est neutre (PMID 40968767) et l'essai PSP ORION a été arrêté. Dans Alzheimer (PEGASUS, n=95, PMID 39131742) : aucun gain clinique, biomarqueurs LCR exploratoires abaissés mais hausse du 8-OHdG. Signal de phase II dans le syndrome de Wolfram (maladie rare du RE, PMID 42138079).",
  "human_evidence_en": "Mixed-to-negative human clinical evidence for aging. Monotherapy: a small randomized crossover clamp study (n=8 overweight men, 7.5 g/day × 2 wks, PMID 21270237) attenuated acute lipid-induced insulin resistance and beta-cell dysfunction; ALS/HD monotherapy trials evaluated tolerability and pharmacodynamics only. With taurursodiol: despite positive Phase 2 CENTAUR (n=137 ALS, ALSFRS-R P=0.03, PMID 32877582; +6.5 mo median OS, PMID 33063909), Phase 3 PHOENIX failed (FDA withdrew Relyvrio Aug 2025; EMA previously refused), a 2026 NMA showed no mortality benefit (PMID 40968767), and PSP trial ORION stopped for futility. Alzheimer's PEGASUS (n=95, PMID 39131742) showed no clinical benefit, reduced exploratory CSF tau/neurogranin/YKL-40, yet increased oxidative marker 8-OHdG. Phase II Wolfram syndrome data appear positive (PMID 42138079), a rare monogenic ER-stress disease.",
  "pk_liver_fr": "Prodrogue absorbée rapidement par voie orale (Cmax ≈ 1 h à jeun après 5 g : ~218 µg/mL en comprimés, ~195 µg/mL en poudre selon DailyMed). Converti par β-oxydation hépatique en phénylacétate (PAA), puis conjugué à la glutamine pour former la phénylacétylglutamine (PAGN), éliminée par voie rénale (équivalence molaire avec l'urée). Dans une étude de relais japonaise chez des patients TCU (n=15, PMID 42306244), l'AUC0-24 sous NaPB atteignait 425 (PBA), 984 (PAA) et 741 µg·h/mL (PAGN) avec une fluctuation de 366 %. À très haute dose, la clairance devient saturable (risque d'accumulation neurotoxique de PAA). Pas de signal d'hépatotoxicité directe majeur, mais l'insuffisance hépatique/rénale impose prudence et suivi.",
  "pk_liver_en": "Rapidly absorbed oral prodrug (fasting Cmax ~1 h after 5 g: ~218 μg/mL tablets, ~195 μg/mL powder per DailyMed). Hepatic beta-oxidation converts phenylbutyrate to phenylacetate (PAA), which conjugates with glutamine into phenylacetylglutamine (PAGN) for renal excretion (molar nitrogen-scavenging equivalent to urea). In a Japanese UCD switch-over study (n=15, PMID 42306244), mean plasma AUC0-24 on NaPB was 425 (PBA), 984 (PAA), and 741 μg·h/mL (PAGN), with 366% metabolite fluctuation. High-dose elimination is saturable, risking neurotoxic PAA accumulation. No major intrinsic hepatotoxicity signal is established, though hepatic or renal impairment warrants caution and monitoring.",
  "pmids": [
    "32877582",
    "33063909",
    "39131742",
    "38909349",
    "40968767",
    "42138079",
    "21270237",
    "42306244"
  ],
  "refs": [
    {
      "label": "DailyMed — Buphenyl (Sodium Phenylbutyrate) FDA Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=463a36fa-3eb2-4326-8bd0-c8c7a11bca3a"
    },
    {
      "label": "ClinicalTrials.gov — PHOENIX Phase 3 ALS (NCT05021536)",
      "url": "https://clinicaltrials.gov/study/NCT05021536"
    },
    {
      "label": "EMA — Albrioza (Refusal of Marketing Authorisation)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/albrioza"
    },
    {
      "label": "PubMed — CENTAUR Phase 2 ALS Trial (NEJM 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32877582/"
    },
    {
      "label": "PubMed — PEGASUS Phase 2a AD Trial (2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39131742/"
    },
    {
      "label": "PubMed — Lipid-Induced Insulin Resistance Study (Diabetes 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21270237/"
    }
  ]
}
```