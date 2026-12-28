<!-- task_key=generics_evidence_audit:testosterone_trt | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Clinical Evidence Audit: Testosterone Replacement Therapy (TRT)

> **Physician-discussion summary only.** Off-patent Rx androgen (`rx = true`). Never self-medicate or adjust regimens outside medical supervision; TRT is **off-label** for longevity, anti-aging, frailty, or diabetes prevention in eugonadal men.

### 1. Verdict & Tier Assignment — **TIER 2**

TRT merits **TIER 2** (*moderate/mixed or indication-specific RCT evidence with well-characterized risks and monitoring*). Large placebo-controlled outcome trials (TRAVERSE `n=5,246`, T4DM `n=1,007`, TTrials `n=790`) plus 2026 systematic reviews clearly exceed early pilot evidence (Tier 3). Yet TRT misses Tier 1 because no RCT proves reduced all-cause mortality, fewer major adverse cardiovascular events (MACE), or fracture prevention in aging men.

### 2. Hard Clinical Endpoints vs. Surrogate Biomarkers

| Domain | Verified Human Evidence (PMID) | Result |
| :--- | :--- | :--- |
| **MACE (CV safety)** | TRAVERSE (`37326322`, `n=5,246`, 33 mo) | **Noninferior**: 7.0% vs 7.3% (HR 0.96, 95% CI 0.78–1.17; P<0.001) |
| **Arrhythmia / AFib** | TRAVERSE (`37326322`); Qin 2026 (`42836912`, `n=9,437`); `42683359` | **Signal**: AFib 3.5% vs 2.4%; arrhythmia OR 1.58 (1.21–2.05); U-shaped T–AF curve |
| **VTE & Renal** | TRAVERSE (`37326322`) | Higher **PE** (0.9% vs 0.5%) & **AKI** (2.3% vs 1.5%) |
| **Fractures** | TRAVERSE (`38231621`, `n=5,204`, 3.19 yr) | **Higher risk**: 3.50% vs 2.46% (HR 1.43, 95% CI 1.04–1.97) despite BMD gains |
| **Type 2 Diabetes** | T4DM (`33338415`, `n=1,007`) vs TRAVERSE (`38315466`) | **Mixed**: T4DM RR 0.59 (12% vs 21% OGTT) but 22% vs 1% Hct >54%; TRAVERSE P=0.49, no HbA1c gain |
| **Prostate Safety** | TRAVERSE (`38150256`, `n=5,204`, PSA ≤3.0) | High-grade PCa 0.19% vs 0.12% (HR 1.62, 0.39–6.77; P=0.51); higher PSA rise |
| **Sexual / Mood / Function** | TTrials (`26886521`, `n=790`, 1 yr) | Sexual (P<0.001) & mild mood gains; **no** vitality or Physical cohort 6-MWD gain |
| **Sarcopenia / Obesity FH** | Khan 2026 (`42877884`); Yang 2026 (`42704281`); `43120994` | Lean mass ↑, waist ↓; mobility & HbA1c inconsistent; TCS fat mass P=0.653 |

### 3. Trial Regimens Observed (Context Only)

- **TRAVERSE (`37326322`):** Daily transdermal 1.62% gel titrated to 350–750 ng/dL (mean 21.7 mo) in men aged 45–80 with two fasting levels <300 ng/dL, symptoms, and CVD/high CV risk.
- **TTrials (`26886521`):** Daily 1% gel for 1 year (men ≥65 yr, T <275 ng/dL) targeting young-adult mid-normal range.
- **T4DM (`33338415`):** IM testosterone undecanoate 1,000 mg at baseline, 6 wk, and every 3 mo for 2 yr plus lifestyle program.

### 4. Regulatory Status, Contraindications & Monitoring

On **Feb 28, 2025**, the **FDA** removed the cardiovascular boxed warning following TRAVERSE, added **blood pressure warnings** from ABPM studies, and **retained the Limitation of Use** for age-related hypogonadism without an associated medical condition (consistent with Endocrine Society 2018, PMID `29562364`).

- **Contraindications:** Prostate or male breast cancer, baseline Hct >50–54%, severe untreated OSA, severe LUTS/BPH, recent MI/stroke or uncontrolled HF, and pregnancy transfer risk.
- **Required Monitoring (with physician):** Hct/Hb (hold/adjust if >54%), PSA & prostate exam, BP, morning serum T, lipids, HbA1c, eGFR/creatinine (AKI signal), LFTs (ALT/AST), and K+ where comorbidities warrant.

### 5. Pharmacokinetics, Elimination & Drug Interactions

- **PK / Clearance:** Native oral T undergoes heavy intestinal/hepatic first-pass extraction; transdermal gels, IM esters, and lymphatic oral undecanoate bypass it. Bound to SHBG/albumin; Phase I hepatic metabolism via **CYP3A4** (plus 5α-reductase to DHT, aromatase to estradiol) and Phase II **UGT2B17** glucuronidation (common deletion lowers urinary clearance); excreted renally as polar glucuronide/sulfate conjugates.
- **Major DDIs:** **Warfarin/oral anticoagulants** (↑INR, bleeding), **insulin/sulfonylureas** (↑hypoglycemia risk), and **corticosteroids** (edema, hypertension, fluid overload, CYP3A4 competition).

### 6. Longevity Bottom Line

TRT is a well-characterized medical therapy for **confirmed pathological hypogonadism**, not a proven anti-aging intervention in eugonadal men. Resistance training and protein intake remain first-line for sarcopenia (`42877884`).

```json
{
  "id": "testosterone_trt",
  "tier": 2,
  "category": "muscle",
  "rx": true,
  "name_fr": "Testostérone (TRT)",
  "name_en": "Testosterone (TRT)",
  "subtitle_fr": "Androgène Rx hors AMM en longévité : sécurité MACE établie (TRAVERSE), bénéfices ciblés en hypogonadisme confirmé, mais absence d'effet prouvé sur la survie ou les fractures.",
  "subtitle_en": "Rx androgen off-label for longevity: MACE noninferiority shown (TRAVERSE), targeted hypogonadism benefits, yet no proven survival or fracture benefit.",
  "verdict_fr": "Preuves de niveau 2 (Rx uniquement). Chez l'homme présentant un hypogonadisme symptomatique confirmé, la TRT améliore la fonction sexuelle, légèrement l'humeur et la masse maigre, et l'essai TRAVERSE (n=5 246) a confirmé la non-infériorité cardiovasculaire (MACE). En revanche, elle ne réduit ni la mortalité ni les fractures (hausse observée, HR 1,43), n'améliore pas de façon constante le contrôle glycémique et reste associée à des signaux d'érythrocytose, de fibrillation auriculaire, d'embolie pulmonaire et de hausse tensionnelle. Elle n'est pas validée comme traitement anti-âge chez l'homme eugonadique.",
  "verdict_en": "Tier 2 evidence (Rx-only). In men with confirmed symptomatic hypogonadism, TRT improves sexual function, modestly lifts mood, and increases lean mass; the TRAVERSE trial (n=5,246) demonstrated noninferiority for MACE. Conversely, TRT does not reduce mortality or clinical fractures (higher incidence observed, HR 1.43), shows inconsistent glycemic benefit, and carries erythrocytosis, atrial fibrillation, pulmonary embolism, and blood pressure signals. It is not validated as an anti-aging therapy in eugonadal healthy men.",
  "profile_fr": "Hormone stéroïdienne androgène endogène agissant via le récepteur aux androgènes (AR) sur le muscle squelettique, l'os, l'érythropoïèse (stimulation de l'EPO / baisse de l'hepcidine), la fonction sexuelle et le tissu adipeux. Elle est aussi convertie localement en dihydrotestostérone (DHT) par la 5α-réductase et en œstradiol par l'aromatase. En pratique médicale, le traitement substitutif par testostérone (TRT) est un générique hors brevet indiqué uniquement dans l'hypogonadisme masculin organique ou pathologique documenté. Son intérêt en géroscience repose sur la sarcopénie et la composition corporelle, sans preuve d'allongement de la durée de vie.",
  "profile_en": "Endogenous androgenic steroid hormone acting via the androgen receptor (AR) in skeletal muscle, bone, erythropoiesis (EPO stimulation / hepcidin suppression), sexual function, and adipose tissue. It also undergoes local conversion to dihydrotestosterone (DHT) via 5α-reductase and estradiol via aromatase. Clinically, testosterone replacement therapy (TRT) is an off-patent prescription therapy indicated solely for documented organic/pathological male hypogonadism. Longevity interest centers on sarcopenia and body composition, though lifespan extension in humans remains unproven.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucune posologie personnelle) : dans TRAVERSE (PMID 37326322), gel transdermique de testostérone à 1,62 % appliqué chaque jour et ajusté pour cibler une testostéronémie entre 350 et 750 ng/dL (durée moyenne 21,7 mois). Dans les TTrials (PMID 26886521), gel transdermique à 1 % titré vers la moyenne jeune adulte sur 1 an. Dans T4DM (PMID 33338415), injection intramusculaire d'undécanoate de testostérone 1 000 mg à l'inclusion, à 6 semaines puis tous les 3 mois pendant 2 ans. Ces schémas supposent une titration biologique stricte.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; not personal dosing advice): in TRAVERSE (PMID 37326322), daily transdermal 1.62% testosterone gel titrated to maintain serum testosterone at 350–750 ng/dL (mean treatment 21.7 months). In TTrials (PMID 26886521), daily 1% transdermal gel adjusted to the young-adult mid-normal range for 1 year. In T4DM (PMID 33338415), intramuscular testosterone undecanoate 1,000 mg at baseline, 6 weeks, and every 3 months thereafter for 2 years. All clinical protocols require physician-guided laboratory titration.",
  "safety_fr": "Statut hors AMM pour la longévité, l'anti-âge, la prévention du diabète ou l'hypogonadisme lié à l'âge sans pathologie associée (restriction FDA maintenue en février 2025, malgré le retrait de l'encadré CV et l'ajout d'un avertissement sur la pression artérielle). Contre-indications : cancer de la prostate ou du sein, hématocrite initial >50–54 %, exposition d'une femme enceinte, apnée du sommeil sévère non traitée, symptômes urinaires sévères (HBP), événement CV récent ou insuffisance cardiaque non contrôlée. Surveillance obligatoire : hématocrite/hémoglobine, PSA et toucher rectal, pression artérielle, testostéronémie, bilan lipidique, HbA1c, eGFR/créatinine, transaminases (ALT/AST) et ionogramme (K+) selon comorbidités.",
  "safety_en": "Off-label for longevity, anti-aging, diabetes prevention, or age-related hypogonadism without an associated medical condition (FDA retained this Limitation of Use in Feb 2025 while removing the CV boxed warning and adding class-wide blood pressure warnings). Contraindications: prostate or male breast cancer, baseline hematocrit >50–54%, pregnancy transfer risk, severe untreated sleep apnea, severe LUTS/BPH, recent MI/stroke, or uncontrolled heart failure. Mandatory monitoring: hematocrit/hemoglobin, PSA and prostate exam, blood pressure, serum testosterone, lipids, HbA1c, eGFR/creatinine, LFTs (ALT/AST), and electrolytes (K+) when clinically indicated.",
  "human_evidence_fr": "TRAVERSE (PMID 37326322, n=5 246, 33 mois) : MACE non inférieur au placebo (7,0 % vs 7,3 %, HR 0,96 ; IC 95 % 0,78–1,17), mais hausse de la FA (3,5 % vs 2,4 %), de l'embolie pulmonaire (0,9 % vs 0,5 %) et de l'insuffisance rénale aiguë (2,3 % vs 1,5 %). Sous-études TRAVERSE : pas de réduction des fractures (3,50 % vs 2,46 %, HR 1,43 ; PMID 38231621), pas d'effet sur la progression prédiabète→diabète (P=0,49 ; PMID 38315466), pas d'excès de cancer prostatique de haut grade (HR 1,62 ; P=0,51 ; PMID 38150256). T4DM (n=1 007 ; PMID 33338415) : -41 % de diabète à 2 ans (RR 0,59) mais 22 % d'hématocrite >54 % vs 1 %. TTrials (n=790 ; PMID 26886521) : gain sexuel/humeur, sans gain net de vitalité. Méta-analyse 2026 (n=9 437 ; PMID 42836912) : baisse lipidique modeste mais signal d'arythmie (OR 1,58). Revue sarcopénie 2026 (PMID 42877884) : masse maigre accrue, mobilité inconstante.",
  "human_evidence_en": "TRAVERSE (PMID 37326322, n=5,246, 33 mo): noninferior MACE vs placebo (7.0% vs 7.3%; HR 0.96, 95% CI 0.78–1.17), with higher AFib (3.5% vs 2.4%), pulmonary embolism (0.9% vs 0.5%), and acute kidney injury (2.3% vs 1.5%). Substudies: no fracture protection—higher clinical fracture risk (3.50% vs 2.46%; HR 1.43; PMID 38231621), no prediabetes-to-diabetes prevention (P=0.49; PMID 38315466), no excess high-grade prostate cancer in screened men (HR 1.62; P=0.51; PMID 38150256). T4DM (n=1,007; PMID 33338415): lower 2-yr T2DM (RR 0.59) but 22% vs 1% Hct >54%. TTrials (n=790; PMID 26886521): sexual/mood gains, no vitality benefit. 2026 meta-analysis (n=9,437; PMID 42836912): modest lipid improvements yet arrhythmia signal (OR 1.58). 2026 sarcopenia review (PMID 42877884): lean mass rises, mobility inconsistent.",
  "pk_liver_fr": "Absorption dépendante de la voie : la testostérone orale native subit un fort effet de premier passage intestinal et hépatique (faible biodisponibilité), contourné par les gels transdermiques, injections esters (énanthate, cypionate, undécanoate) ou l'undécanoate oral lymphatique. Dans le plasma, elle se lie fortement à la SHBG et à l'albumine. Métabolisme hépatique de phase I via CYP3A4 (hydroxylation 6β), puis conversions en DHT (5α-réductase) et androstènedione. Conjugaison de phase II principalement par glucuronidation via UGT2B17 (polymorphisme de délétion fréquent modifiant l'excrétion urinaire). Élimination rénale sous forme de glucuronides et sulfates hydrosolubles. Interactions majeures : potentialisation des anticoagulants oraux (warfarine, hausse de l'INR), risque d'hypoglycémie avec l'insuline ou les sulfamides, et rétention hydrosodée/HTA avec les corticoïdes (compétition CYP3A4).",
  "pk_liver_en": "Route-dependent absorption: native oral testosterone undergoes extensive intestinal/hepatic first-pass extraction (poor bioavailability), bypassed by transdermal gels, ester injections, or lymphatic oral undecanoate. Circulating testosterone binds tightly to SHBG and albumin. Phase I hepatic metabolism relies primarily on CYP3A4 (6β-hydroxylation), alongside 5α-reductase (DHT) and dehydrogenase pathways. Phase II conjugation occurs mainly via UGT2B17 glucuronidation (common copy-number deletion polymorphism lowers urinary testosterone-glucuronide clearance). Polar glucuronide and sulfate conjugates undergo renal excretion. Major drug interactions: potentiation of oral anticoagulants (warfarin; monitor INR closely), increased hypoglycemia risk with insulin or sulfonylureas, and additive edema/hypertension plus CYP3A4 competition with corticosteroids.",
  "pmids": [
    "37326322",
    "38231621",
    "38315466",
    "38150256",
    "33338415",
    "26886521",
    "42836912",
    "42877884"
  ],
  "refs": [
    {
      "label": "TRAVERSE Primary CV Trial — NEJM 2023 (PMID 37326322)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37326322/"
    },
    {
      "label": "TRAVERSE Fracture Substudy — NEJM 2024 (PMID 38231621)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38231621/"
    },
    {
      "label": "TRAVERSE Glycemic Substudy — JAMA Intern Med 2024 (PMID 38315466)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38315466/"
    },
    {
      "label": "T4DM Type 2 Diabetes Trial — Lancet Diabetes Endocrinol 2021 (PMID 33338415)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33338415/"
    },
    {
      "label": "Endocrine Society Hypogonadism Guideline 2018 (PMID 29562364)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29562364/"
    },
    {
      "label": "FDA Feb 2025 Class-Wide Testosterone Labeling Changes",
      "url": "https://www.fda.gov/drugs/drug-alerts-and-statements/fda-issues-class-wide-labeling-changes-testosterone-products"
    }
  ]
}
```