<!-- task_key=generics_evidence_audit:opipramol_generalized_anxiety_disorder | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Opipramol (Generalized Anxiety Disorder) — OpenAgingLab Evidence Audit

> **Doctor-discussion summary only (`rx: true`).** Off-patent prescription medicine. Not personal dosing, prescribing, or self-medication advice. Opipramol is **not FDA-approved** in the United States (`PMID:38913819`), though approved in Germany for generalized anxiety disorder (GAD) and somatoform disorders (`PMID:28320023`). **Zero human longevity, lifespan, healthspan, or mortality trials exist.**

## Verdict: `TIER_3` (Disease-Specific Only; Insufficient Longevity Evidence)

Opipramol is a 1960s dibenzazepine/tricyclic-structured anxiolytic that **lacks serotonin/norepinephrine reuptake inhibition**, acting instead as a high-affinity **non-selective sigma-1/sigma-2 ligand** (`Ki ≈ 50 nM` in rat assay; `PMID:1963476`) with **H1, 5-HT2A, and D2 antagonism** (`PMID:11199949`, `PMID:28320023`). It holds **no geroprotective indication or human aging outcome data** (0 PubMed hits for longevity/lifespan/healthspan/mortality).

## Landmark Human Clinical Trials (GAD & Related)

1. **Möller et al., *J Clin Psychopharmacol* 2001 (`PMID:11199949`)** — Multicenter, double-blind, 3-arm outpatient GAD RCT (`n = 307`; 7-day single-blind placebo washout, 28-day active phase). **Observed trial regimen:** opipramol (final dose **200 mg/day**) vs alprazolam (**2 mg/day**) vs placebo. Primary ITT ANCOVA endpoint (HAM-A total score) showed statistically significant superiority of both actives over placebo (`p < 0.05`). Global improvement: **63%** opipramol, **64%** alprazolam, **47%** placebo. Overall adverse event counts were similar; sedation appeared more pronounced with alprazolam.
2. **Boerner et al., *Phytomedicine* 2003 (`PMID:12807341`)** — 8-week multicenter, double-blind, reference-controlled GAD (ICD-10 F41.1) RCT (`n = 129`; ITT `n = 127`). **Observed trial regimen:** opipramol **100 mg/day** vs buspirone **10 mg/day** vs kava extract LI 150 **400 mg/day**, plus week-9 relapse/withdrawal check. No significant between-group differences (~75% responders, ~60% remission). **Major limitation:** no placebo control.
3. **Bandelow et al., *Int Clin Psychopharmacol* 2015 (`PMID:25932596`)** — Meta-analysis of 234 RCTs (`n = 37,333`) across panic disorder, GAD, and social phobia. **Critical null finding:** in direct comparisons against control groups, *all investigated drugs except citalopram, opipramol, and moclobemide were significantly more effective than placebo*, underscoring the narrow and dated placebo-controlled evidence base.
4. **Adjacent indication (`PMID:10793324`, `PMID:26983569`)** — A 6-week multicenter placebo-controlled RCT in somatoform disorders (ICD-10 F45, `n = 200`) reported superiority of opipramol **200 mg/day** on the HAM-A somatic subscore.
5. **Preclinical mechanistic note (`PMID:32151075`)** — In human subcutaneous adipocytes in vitro (µM–mM concentrations), opipramol inhibited lipolysis without impairing insulin-stimulated glucose uptake and inhibited MAO activity. Translational or longevity relevance in vivo is unestablished.

## Pharmacokinetics & Metabolism

- Human crossover PK studies (`PMID:12642963`; `n = 20` at 50 mg, `n = 18` at 100 mg): **Tmax ~3 h**, **Cmax 13–15 ng/mL (50 mg)** and **28 ng/mL (100 mg)**, **AUC ~170 and ~320 ng·h/mL**, terminal half-life **~11 h**, with bioequivalence across aqueous, sugar-coated, and film-coated tablets.
- **Extensive hepatic metabolism primarily via CYP2D6** (`PMID:28320023`). Major metabolites include opipramol N-oxide, deshydroxyethyl opipramol, and an acetic acid metabolite that shows **64–66% cross-reactivity** in commercial TCA immunoassays (`EMIT`/`ADx`), producing false-high toxic TCA readings (`PMID:9602938`).

## Safety, Contraindications & Physician-Led Monitoring

- **Tolerability & aging cohort:** Predominantly mild vigilance impairment and anticholinergic effects (`PMID:28320023`). In a German cohort of 701,309 new antidepressant users aged ≥65 (median 80 yr; `PMID:30858730`), opipramol carried a lower, borderline non-significant TBI signal (`aOR 1.11`, 95% CI `0.99–1.25`) than amitriptyline (`1.45`) or SSRIs/SNRIs (`1.57–1.87`).
- **Key risks:** Overdose retains TCA-like cardiotoxicity/neurotoxicity (sinus tachycardia, QRS/QTc prolongation, seizures, intubation, rare fatalities; `PMID:17165627`, `PMID:7467869`). FAERS disproportionality analysis flagged elevated cataract reporting odds with TCAs/opipramol (ROR `1.31–12.81` across flagged agents; causality unproven; `PMID:39757482`). Case reports document severe acute hepatitis with co-administered maprotiline (`PMID:9754852`) and manic switch (`PMID:26417811`, `PMID:25722522`, `PMID:25900970`). Preclinical PTZ-kindled mouse data noted higher seizure scores (`PMID:31078073`).
- **Contraindications / precautions:** Acute alcohol/sedative/opioid intoxication, acute delirium, untreated narrow-angle glaucoma, urinary retention/BPH with residual urine, paralytic ileus, severe hepatic failure, AV block/recent MI, concomitant MAO inhibitors, and caution in epilepsy, bipolar disorder, CYP2D6 inhibitors, and lactation (`PMID:38913819`).
- **Lab & clinical monitoring (for physician discussion):** Liver panel (ALT/AST/bilirubin), eGFR/creatinine and electrolytes (`K+`, `Mg2+`), ECG (HR, QRS, QTc) in cardiac/elderly/polypharmacy settings, CBC if clinically prompted (fever/infection), metabolic tracking (weight, fasting glucose/HbA1c, lipids) for prolonged use, plus glaucoma/urinary/mood surveillance.

```json
{
  "id": "opipramol_generalized_anxiety_disorder",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Opipramol (Trouble Anxieux Généralisé)",
  "name_en": "Opipramol (Generalized Anxiety Disorder)",
  "subtitle_fr": "Ligand sigma-1/2 et antagoniste H1/5-HT2A/D2 · Sur ordonnance · Hors FDA, sans donnée longévité",
  "subtitle_en": "Sigma-1/2 ligand & H1/5-HT2A/D2 antagonist · Rx-only · No US FDA approval or longevity data",
  "verdict_fr": "TIER 3 — Données limitées au TAG uniquement ; aucune preuve humaine en longévité. Un ECR de 28 jours positif, mais non significatif en méta-analyse directe. Discussion médicale uniquement.",
  "verdict_en": "TIER 3 — Disease-specific GAD evidence only; zero human longevity data. One 28-day RCT positive vs placebo, but null in broader meta-analysis direct comparisons. Rx-only physician discussion.",
  "profile_fr": "Molécule génériquée sur ordonnance (dérivé dibenzazépine des années 1960), proche structurellement des antidépresseurs tricycliques mais dépourvue d’inhibition de recapture de la sérotonine ou de la noradrénaline (PMID:28320023). Elle agit comme agoniste non sélectif sigma-1/sigma-2 avec antagonisme H1, 5-HT2A et D2 marqué (PMID:11199949). Autorisée en Allemagne dans le trouble anxieux généralisé (TAG) et les troubles somatoformes (PMID:28320023), mais NON approuvée par la FDA américaine (PMID:38913819). Aucune donnée humaine en longévité ni géroprotection : indication purement symptomatique psychiatrique à discuter avec un médecin.",
  "profile_en": "Off-patent, Rx-only dibenzazepine derivative developed in the 1960s and structurally similar to tricyclic antidepressants, yet lacking serotonin or norepinephrine reuptake inhibition (PMID:28320023). Instead, it acts as a high-affinity non-selective sigma-1/sigma-2 agonist with pronounced H1, 5-HT2A, and D2 antagonism (PMID:11199949). Approved in Germany for generalized anxiety disorder (GAD) and somatoform disorders (PMID:28320023), but NOT FDA-approved in the United States (PMID:38913819). Zero evidence for human longevity or biological-age modulation; strictly a symptomatic psychiatric molecule for physician discussion.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement (aucune posologie personnelle ni automédication). Comprimés oraux génériqués (dragéifiés, pelliculés ; dosages 50 mg et 100 mg évalués en bioéquivalence PK, PMID:12642963). Schémas observés en essais UNIQUEMENT : dose finale 200 mg/jour pendant 28 jours dans l’ECR TAG contre placebo/alprazolam (PMID:11199949) ; 100 mg/jour pendant 8 semaines en essai contrôlé actif (PMID:12807341) ; 200 mg/jour sur 6 semaines dans les troubles somatoformes (PMID:10793324). Aucun schéma longévité n’existe.",
  "dose_form_en": "Doctor-discussion summary only (no personal dosing or self-medication advice). Off-patent oral tablets (sugar-coated, film-coated; 50 mg and 100 mg formulations studied in PK bioequivalence trials, PMID:12642963). Observed trial regimens ONLY: 200 mg/day final dose over 28 days in a placebo- and alprazolam-controlled GAD RCT (PMID:11199949); 100 mg/day over 8 weeks in a reference-controlled GAD trial (PMID:12807341); 200 mg/day over 6 weeks in a somatoform-disorder trial (PMID:10793324). No longevity regimen exists.",
  "safety_fr": "Tolérance thérapeutique souvent modérée (somnolence, effets anticholinergiques ; PMID:28320023), mais risque toxique de type tricyclique en surdosage (tachycardie, QRS/QTc, convulsions, intubation ; PMID:17165627). Un signal FAERS rapporte un risque accru de cataracte sous TCA/opipramol (ROR 1,31–12,81 ; causalité non établie ; PMID:39757482). Cas isolés de virage maniaque et d’hépatite aiguë (avec maprotiline). Contre-indications/précautions : intoxication alcool/sédatifs, délire, glaucome à angle fermé non traité, rétention urinaire, iléus paralytique, insuffisance hépatique sévère, BAV/IDM récent, IMAO ; prudence en épilepsie, trouble bipolaire et allaitement (PMID:38913819). Suivi médical : bilan hépatique, DFGe, K+/Mg2+, ECG, poids/HbA1c/lipides, NFS si fièvre, suivi oculaire/humeur.",
  "safety_en": "Therapeutic tolerability is generally mild (vigilance impairment, anticholinergic effects; PMID:28320023), yet overdose retains tricyclic-class risks (tachycardia, QRS/QTc prolongation, seizures, intubation; PMID:17165627). FAERS pharmacovigilance reported increased cataract odds with TCAs/opipramol (ROR 1.31-12.81; non-causal; PMID:39757482). Case reports cite manic switch and rare acute hepatitis (with maprotiline). Avoid/contraindicated in acute sedative/alcohol intoxication, delirium, untreated narrow-angle glaucoma, urinary retention, paralytic ileus, severe hepatic failure, AV block/recent MI, and MAOIs; caution in epilepsy, bipolar disorder, and lactation (PMID:38913819). Physician monitoring: LFTs, eGFR, K+/Mg2+, ECG, metabolic panel (weight/HbA1c/lipids), CBC if febrile, ocular/mood review.",
  "human_evidence_fr": "Aucun essai humain de longévité, survie ou santé biologique. Dans le TAG, un ECR double aveugle de 28 jours (n=307 ; opipramol 200 mg/j vs alprazolam 2 mg/j vs placebo) montre une supériorité sur le score HAM-A vs placebo (p<0,05 ; amélioration globale 63 % vs 64 % vs 47 % ; PMID:11199949). Un ECR multicentrique de 8 semaines (n=129 ; 100 mg/j vs buspirone 10 mg/j vs kava LI 150) rapporte des taux proches (~75 % réponse, ~60 % rémission), mais sans bras placebo (PMID:12807341). Point clé : Bandelow et al. 2015 (234 ECR, n=37 333) ne retrouvent pas de supériorité significative de l’opipramol vs placebo en comparaison directe (PMID:25932596). Cohorte ≥65 ans (n=701 309) : ORa traumatisme crânien 1,11 (0,99–1,25 ; PMID:30858730).",
  "human_evidence_en": "Zero human longevity, lifespan, healthspan, or mortality trials. In GAD, a 28-day double-blind outpatient RCT (n=307; opipramol 200 mg/day vs alprazolam 2 mg/day vs placebo) showed superior HAM-A reduction vs placebo (p<0.05; global improvement 63% vs 64% vs 47%; PMID:11199949). An 8-week multicenter RCT (n=129; opipramol 100 mg/day vs buspirone 10 mg/day vs kava LI 150) found similar response (~75%) and remission (~60%), but lacked a placebo arm (PMID:12807341). Crucially, Bandelow et al. 2015 (234 RCTs, n=37,333) found opipramol was NOT significantly superior to placebo in direct comparisons (PMID:25932596). German cohort ≥65 yr (n=701,309) showed TBI aOR 1.11 (0.99-1.25; PMID:30858730).",
  "pk_liver_fr": "Des études PK croisées chez l’humain (n=20 à 50 mg ; n=18 à 100 mg ; PMID:12642963) indiquent un Tmax ~3 h, Cmax 13–15 ng/mL (50 mg) et 28 ng/mL (100 mg), ASC ~170 et ~320 ng·h/mL, et demi-vie terminale ~11 h (bioéquivalence comprimés/solution). Métabolisme hépatique intense principalement via CYP2D6 : prudence en cas d’insuffisance hépatique, polymorphisme CYP2D6 ou polymédication (PMID:28320023). Métabolites majeurs : N-oxyde, déshydroxyéthyl et un dérivé acide acétique générant 64–66 % de réactivité croisée sur dosages immuno-enzymatiques TCA (PMID:9602938). Hépatite aiguë rare rapportée avec maprotiline (PMID:9754852).",
  "pk_liver_en": "Human crossover PK studies (n=20 at 50 mg; n=18 at 100 mg; PMID:12642963) report Tmax ~3 h, Cmax 13-15 ng/mL (50 mg) and 28 ng/mL (100 mg), AUC ~170 and ~320 ng·h/mL, and terminal plasma half-life ~11 h across bioequivalent tablet/solution forms. Extensive hepatic metabolism primarily via CYP2D6 requires caution in hepatic impairment, CYP2D6 poor metabolizers, and polypharmacy (PMID:28320023). Major metabolites include N-oxide, deshydroxyethyl, and an acetic acid metabolite causing 64-66% false-high cross-reactivity on EMIT/ADx TCA immunoassays (PMID:9602938). Rare acute hepatitis reported with co-administered maprotiline (PMID:9754852).",
  "pmids": [
    "11199949",
    "12807341",
    "25932596",
    "28320023",
    "12642963",
    "30858730",
    "39757482",
    "38913819"
  ],
  "refs": [
    {
      "label": "Möller et al., J Clin Psychopharmacol 2001 (GAD RCT, PMID 11199949)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11199949/"
    },
    {
      "label": "Boerner et al., Phytomedicine 2003 (8-wk GAD RCT, PMID 12807341)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12807341/"
    },
    {
      "label": "Bandelow et al., Int Clin Psychopharmacol 2015 (Meta-analysis, PMID 25932596)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25932596/"
    },
    {
      "label": "Gahr et al., Fortschr Neurol Psychiatr 2017 (Update/PK, PMID 28320023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28320023/"
    },
    {
      "label": "Le et al., CNS Spectr 2024 (FAERS Ocular Safety, PMID 39757482)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39757482/"
    },
    {
      "label": "NCBI LactMed — Opipramol (Regulatory/Lactation, PMID 38913819)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38913819/"
    }
  ]
}
```