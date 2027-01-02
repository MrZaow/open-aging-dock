<!-- task_key=generics_evidence_audit:low_dose_mirtazapine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Low-Dose Mirtazapine — Evidence Audit (Rx-Only, Doctor-Discussion Summary)

> **Scope:** Prescription-only (`rx: true`), off-patent tetracyclic antidepressant. Summary of published human trials for physician-patient discussion only — **never** personal dosing or self-medication advice.

## Verdict: **TIER_3** (Short-Term Symptomatic Only; No Longevity Evidence)

**Low-dose mirtazapine** has **zero human clinical trials** evaluating lifespan, biological age, frailty, cardiometabolic prevention, or neurodegeneration. Exploratory longevity interest stems from disputed *C. elegans* lifespan screens of serotonin/adrenergic antagonists (e.g., mianserin/mirtazapine), never translated to humans. Clinical relevance in older adults is confined to **short-term, off-label symptomatic use** (notably refractory insomnia), while loss of efficacy beyond 6–12 weeks and metabolic/CNS harms oppose chronic preventive use.

## Landmark Human Trials & Observed Regimens

*(Published trial protocols only — not personal prescriptions.)*

- **DREAMING (PMID 39814428, *Br J Gen Pract* 2025):** Pragmatic double-blind RCT in Dutch primary care (*N* = 80, ages 18–85) with insomnia disorder and sleep-maintenance problems. Trial arms: mirtazapine **7.5–15 mg/day**, amitriptyline 10–20 mg/day, or placebo for 16 weeks. At **6 weeks** (ITT), mirtazapine lowered ISI vs placebo by **−6.0 pts** (95% CI −9.0 to −3.0); improvement **52%** and recovery **56%** vs **14%** each for placebo. **From week 12 onward, no significant difference remained.** Authors advise against multi-month prescribing for insomnia.
- **MIRAGE (PMID 40135470, *Age Ageing* 2025; NCT05247697):** Double-blind geriatric RCT (*N* = 60, age ≥65) testing **7.5 mg/night vs placebo for 28 days**. ISI change: **−6.5** (−8.3 to −4.8) vs **−2.9** (−4.4 to −1.4), *p* = 0.003, improving subjective WASO, total sleep time, and sleep efficiency. No severe AEs, but **6/30 (20%)** vs **1/30 (3.3%)** discontinued early due to AEs.
- **SYMBAD (PMID 34688369, *Lancet* 2021; NCT03031184):** Multicenter double-blind RCT (*N* = 204) in Alzheimer disease with agitation (CMAI ≥45), testing titration **up to 45 mg/day** (higher than low-dose). No CMAI benefit at 12 weeks (−1.74; 95% CI −7.17 to 3.69; *p* = 0.53); similar AEs (66% vs 64%), but **more deaths by week 16: 7 vs 1** (post-hoc *p* = 0.065).
- **Akathisia RCTs (PMID 16497273, *Biol Psychiatry* 2006; PMID 12826992, 2003):** At **15 mg/day** (5–7 days), low-dose mirtazapine beat placebo (2006: *N* = 90, BAS −34% vs −11%, *p* = 0.012; responders 43.3% vs 6.7%, OR 10.7; 2003 pilot: *N* = 26, 53.8% vs 7.7%, *p* = 0.004) without propranolol-associated hypotension/bradycardia dropouts (0% vs 16.7%, *p* = 0.0195).
- **Negative / Low-Quality Data:** Chronic tension-type headache RCT (PMID 17250728, *Eur J Neurol* 2007; *N* = 93, **4.5 mg/day** ± ibuprofen 400 mg, 8 weeks) was negative (*p* = 0.85). A 2026 retrospective veteran cohort (PMID 41861363; *N* = 53, **3.75 mg**) lacked randomization or control.

## Off-Label Status, PK & Safety

- **Status:** FDA-approved solely for MDD (15–45 mg/day). Insomnia, akathisia, and headache uses are **off-label**; longevity use is unapproved and unsupported.
- **PK (FDA DailyMed):** Hepatic metabolism via **CYP3A4 and CYP2D6** (minor **CYP1A2**); half-life **~20–40 h** (~37 h females vs ~26 h males); **~75% renal excretion**. Clearance falls **~30%** in moderate renal impairment (CrCl 11–39 mL/min/1.73 m²) or hepatic impairment, and **~50%** in severe renal impairment (CrCl <10). Strong CYP3A4 inducers (carbamazepine, phenytoin) cut levels ~50%; CYP inhibitors (e.g., cimetidine) raise AUC >50%.
- **Contraindications:** Concomitant **MAOIs (or within 14 days)** and known hypersensitivity. Caution with serotonergic agents, QTc-prolonging drugs/CVD, and frail older adults.
- **Low-Dose Risks & Labs to Discuss:** Case reports document **coma at age 84** (PMID 40539283), **serotonin syndrome** (PMID 32400384), and **asymptomatic DILI** (PMID 42267230). FDA controlled trials report nonfasting cholesterol ≥20% above ULN (15% vs 7% placebo) and triglycerides ≥500 mg/dL (6% vs 3%). Discuss monitoring: **eGFR/CrCl, LFTs, lipids/TG, HbA1c/glucose & weight, Na+ (SIADH), CBC if fever/infection (agranulocytosis), and ECG/K+ if QTc risk factors**.

```json
{
  "id": "low_dose_mirtazapine",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Mirtazapine à faible dose",
  "name_en": "Low-Dose Mirtazapine",
  "subtitle_fr": "Antidépresseur tétracyclique hors AMM — sommeil à court terme uniquement, zéro preuve de longévité",
  "subtitle_en": "Off-label tetracyclic antidepressant — short-term sleep only, zero longevity proof",
  "verdict_fr": "Niveau 3 — Usage symptomatique bref uniquement",
  "verdict_en": "Tier 3 — Short-term symptomatic use only",
  "profile_fr": "La mirtazapine est un antidépresseur tétracyclique générique sur ordonnance (AMM : dépression majeure uniquement), antagoniste H1, 5-HT2A/2C, 5-HT3 et alpha-2. L'intérêt « longévité » repose uniquement sur des modèles invertébrés (C. elegans) controversés et non transposés à l'humain. À faible dose, la sédation histaminergique explique son usage hors AMM dans l'insomnie réfractaire, mais aucun essai humain ne démontre d'effet sur la longévité, la fragilité ou l'âge biologique. Résumé destiné à une discussion médicale uniquement.",
  "profile_en": "Mirtazapine is an off-patent prescription tetracyclic antidepressant (FDA-approved solely for MDD) acting as an H1, 5-HT2A/2C, 5-HT3, and alpha-2 antagonist. Longevity interest stems solely from disputed invertebrate (C. elegans) lifespan screens never translated to humans. At lower exposures, dominant H1 blockade drives sedation underlying off-label refractory insomnia use, yet zero human trials test lifespan, healthspan, frailty, or biological aging. Doctor-discussion summary only.",
  "dose_form_fr": "Comprimés pelliculés ou orodispersibles (Rx uniquement ; AMM dépression majeure : 15–45 mg/j). Aucun schéma posologique personnel n'est fourni ici. Schémas observés uniquement dans les essais publiés hors AMM : 7,5–15 mg/j dans l'insomnie (DREAMING, 16 sem. ; MIRAGE, 7,5 mg/nuit, 28 j), 15 mg/j dans l'akathisie (5–7 j), 4,5 mg/j dans les céphalées de tension (essai négatif) et 3,75 mg dans une cohorte rétrospective non contrôlée. Toute éventuelle prescription relève exclusivement d'un médecin après échec des approches non médicamenteuses (TCC-i).",
  "dose_form_en": "Prescription oral or orally disintegrating tablets only (FDA MDD label: 15–45 mg/day). No personal dosing advice is provided. Strictly observed off-label clinical trial regimens: 7.5–15 mg/day for insomnia (DREAMING, 16 wk; MIRAGE, 7.5 mg nightly, 28 d), 15 mg/day for acute antipsychotic-induced akathisia (5–7 d), 4.5 mg/day for chronic tension-type headache (negative RCT), and 3.75 mg in an uncontrolled retrospective cohort. Any clinical consideration belongs solely to a prescribing physician after non-drug therapy (e.g., CBT-I).",
  "safety_fr": "Contre-indications FDA : IMAO concomitants (ou dans les 14 j) et hypersensibilité. Prudence : médicaments sérotoninergiques (syndrome sérotoninergique décrit à faible dose), risque d'allongement du QTc/Torsades, maladies cardiovasculaires, sujets âgés fragiles (chutes, sédation, coma rapporté à 84 ans, PMID 40539283). Essai SYMBAD (démence, jusqu'à 45 mg) : 7 décès vs 1 (p=0,065). Risques métaboliques opposés à la longévité : prise de poids, cholestérol ≥20% LSN (15% vs 7% placebo), triglycérides ≥500 mg/dL (6% vs 3%). Surveillance biologique à discuter : DFGe, bilan hépatique (DILI asymptomatique rapportée, PMID 42267230), lipides/TG, HbA1c/glycémie, Na+ (SIADH), NFS si infection (agranulocytose) et ECG/K+ si facteurs de risque QTc.",
  "safety_en": "FDA contraindications: concomitant MAOIs (or within 14 days) and hypersensitivity. Cautions: serotonergic drugs (low-dose serotonin syndrome reported), QTc prolongation/Torsades risk, cardiovascular disease, and frail older adults (falls, next-day sedation, coma in an 84-year-old, PMID 40539283). SYMBAD dementia trial (titrated to 45 mg) showed 7 vs 1 deaths (p=0.065). Metabolic harms run counter to longevity: weight gain, nonfasting cholesterol ≥20% above ULN (15% vs 7% placebo), triglycerides ≥500 mg/dL (6% vs 3%). Labs to discuss: eGFR/CrCl, LFTs (low-dose DILI case, PMID 42267230), fasting lipids/TG, HbA1c/glucose, Na+ (SIADH), CBC if fever/infection (agranulocytosis), and ECG/K+ if QTc risk factors.",
  "human_evidence_fr": "Zéro essai humain sur la longévité ou la mortalité préventive. DREAMING (PMID 39814428, 2025, n=80) : à 6 sem., 7,5–15 mg réduisent l'ISI vs placebo (-6,0 pts ; amélioration 52%, rémission 56% vs 14%), mais aucun écart significatif dès la semaine 12 — déconseillant un usage prolongé. MIRAGE (PMID 40135470, 2025, n=60 ≥65 ans, 7,5 mg, 28 j) : ISI -6,5 vs -2,9 (p=0,003), mais 6/30 arrêts pour effets indésirables vs 1/30. SYMBAD (PMID 34688369, 2021, n=204, démence, jusqu'à 45 mg) : aucun bénéfice (p=0,53), signal de mortalité (7 vs 1). Akathisie (PMID 16497273, 2006, n=90, 15 mg, 7 j) : positif vs placebo (43,3% vs 6,7%). Céphalées (PMID 17250728, n=93, 4,5 mg) : négatif (p=0,85). Cohorte 3,75 mg (PMID 41861363, n=53) : rétrospective non contrôlée.",
  "human_evidence_en": "Zero human trials on longevity, aging biomarkers, or preventive mortality. DREAMING (PMID 39814428, 2025, n=80): 7.5–15 mg reduced 6-week ISI vs placebo (-6.0 pts; 52% improvement, 56% recovery vs 14% each), but no difference remained from week 12 onward, opposing multi-month use. MIRAGE (PMID 40135470, 2025, n=60 age ≥65, 7.5 mg, 28 d): ISI -6.5 vs -2.9 (p=0.003), with 6/30 vs 1/30 discontinuing for AEs. SYMBAD (PMID 34688369, 2021, n=204 dementia, up to 45 mg): no benefit (p=0.53) and 7 vs 1 deaths (p=0.065). Akathisia (PMID 16497273, 2006, n=90, 15 mg, 7 d): positive vs placebo (43.3% vs 6.7%). Headache (PMID 17250728, n=93, 4.5 mg): negative (p=0.85). Ultra-low-dose 3.75 mg study (PMID 41861363, n=53) is retrospective and uncontrolled.",
  "pk_liver_fr": "Métabolisme hépatique majeur via CYP3A4 et CYP2D6 (voie mineure CYP1A2). Demi-vie d'élimination d'environ 20 à 40 h (~37 h chez la femme vs ~26 h chez l'homme), favorisant la sédation résiduelle matinale chez le sujet âgé. Élimination principalement rénale (~75%). Selon la notice FDA DailyMed, la clairance chute d'environ 30% en cas d'insuffisance rénale modérée (ClCr 11–39 mL/min) ou d'insuffisance hépatique, et de ~50% en insuffisance rénale sévère (ClCr <10 mL/min). Les inducteurs CYP3A4 (carbamazépine, phénytoïne) réduisent l'exposition d'environ 50%, tandis que les inhibiteurs (ex. cimétidine) augmentent l'ASC de plus de 50%. Atteinte hépatique asymptomatique (DILI) rapportée même à faible dose (PMID 42267230).",
  "pk_liver_en": "Extensive hepatic metabolism primarily via CYP3A4 and CYP2D6 (minor CYP1A2). Mean elimination half-life is ~20–40 h (~37 h in females vs ~26 h in males), contributing to next-day sedation risk, particularly in older adults. Excretion is predominantly renal (~75%). Per FDA DailyMed labeling, clearance decreases by ~30% in moderate renal impairment (CrCl 11–39 mL/min) or hepatic impairment, and by ~50% in severe renal impairment (CrCl <10 mL/min). Strong CYP3A4 inducers (carbamazepine, phenytoin) cut plasma levels ~50%, while CYP inhibitors (e.g., cimetidine) increase AUC >50%. Asymptomatic DILI has been reported even at low doses (PMID 42267230).",
  "pmids": [
    "39814428",
    "40135470",
    "34688369",
    "16497273",
    "17250728",
    "41861363",
    "42267230",
    "40539283"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Remeron (Mirtazapine) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=31f48378-27db-424f-a4c5-82584a553c35"
    },
    {
      "label": "PubMed 39814428 — DREAMING RCT (Br J Gen Pract, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39814428/"
    },
    {
      "label": "PubMed 40135470 — MIRAGE RCT (Age Ageing, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40135470/"
    },
    {
      "label": "PubMed 34688369 — SYMBAD RCT (Lancet, 2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34688369/"
    },
    {
      "label": "PubMed 16497273 — Akathisia RCT (Biol Psychiatry, 2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16497273/"
    },
    {
      "label": "PubMed 42267230 — Low-Dose Mirtazapine DILI (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42267230/"
    }
  ]
}
```