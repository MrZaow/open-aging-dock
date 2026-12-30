<!-- task_key=generics_evidence_audit:toremifene_citrate | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit — Toremifene Citrate (`toremifene_citrate`)

**Status**: Prescription-only (`rx: true`) — **doctor-discussion summary ONLY**; never personal dosing or self-medication advice.
**Verdict**: **TIER_4** (unfavorable risk-benefit for longevity repurposing in healthy adults).
**Category**: `cells` (chlorinated triphenylethylene SERM).

## 1. Regulatory & Off-Label Status
Per FDA labeling (DailyMed, *Fareston* SPL, Nov 2024; approved 1997), toremifene citrate is indicated solely for **metastatic ER-positive or ER-unknown breast cancer in postmenopausal women**. All longevity, healthy-aging, fracture-prevention, lipid, and prostate-prevention uses are **off-label**.

## 2. Landmark Human Evidence (No Longevity RCTs)
No human RCTs assess lifespan, mortality, healthspan, or senescence in healthy adults.

- **Prostate cancer prevention — Negative Phase III (`PMID:23295793`, *J Clin Oncol* 2013)**: Double-blind RCT; 1,590 men with HGPIN received **20 mg/day** vs placebo for 3 years (1,467 evaluable). Cancer detection was **32.3% vs 34.7%** (**p = 0.39**; 3-yr KM PCa-free survival 59.5% vs 54.9%), with no subgroup benefit.
- **ADT fracture & lipid Phase III (`PMID:20723926`, *J Urol* 2010; lipids `PMID:18398147`, *J Clin Oncol* 2008)**: Men on prostate cancer ADT received **80 mg/day** (n=646) vs placebo (n=638) for 2 years. New vertebral fractures dropped **4.9% to 2.5%** (50% RRR, 95% CI −1.5% to 75.0%, p=0.05); BMD increased at spine, hip, and femoral neck (p<0.0001). Month-12 lipids (n=188): TC **−8.1% vs −1.0%** (p=0.001), LDL **−8.2% vs +0.8%** (p=0.003), HDL **+0.5% vs −4.9%** (p=0.018). **Key limits**: hypogonadal oncology cohort, **VTE rose to 2.6% (17/646) vs 1.1% (7/638)**, and 80 mg/day prolongs QTc.
- **Breast cancer meta-analyses vs tamoxifen (`PMID:23266963`, 2013; `PMID:24390230`, 2014; review `PMID:24439786`, 2014)**: Across 23 RCTs (n=7,242) and 9 RCTs (n=4,768), efficacy matched tamoxifen (ORR 26.2% vs 25.2%, OS HR 1.02), with lower TG (SMD −1.01), higher HDL (SMD +0.43), early-stage 5-yr survival OR 1.25 (95% CI 1.04–1.50), and lower VTE than tamoxifen (4.7% vs 7.0%, p=0.04).

## 3. Observed Trial & Label Regimens (Descriptive Only)
- **FDA oncology label**: 60 mg PO daily until progression.
- **HGPIN prevention RCT (`PMID:23295793`)**: 20 mg/day PO for 3 years.
- **ADT bone/lipid RCT (`PMID:20723926`)**: 80 mg/day PO for 2 years.

## 4. Safety, Contraindications & Pharmacokinetics
- **FDA Boxed Warning (QTc)**: Dose-dependent QTc prolongation risking fatal Torsade de pointes. Healthy-male Day 5 study (DailyMed): mean ΔΔQTc **+7 ms** (20 mg; 0% >60 ms), **+26 ms** (80 mg; 4.3% >60 ms), **+65 ms** (300 mg; 89.6% >60 ms, 10.4% QTc >500 ms).
- **Contraindications**: Hypersensitivity, congenital/acquired long QT, **uncorrected hypokalemia or hypomagnesemia**. Avoid QT-prolonging drugs, **strong CYP3A4 inhibitors** (ketoconazole: AUC 2.9×, Cmax 1.4×), and grapefruit juice. Generally avoid with VTE history.
- **Other risks**: Hepatotoxicity (grade 3–4 transaminitis, jaundice, hepatitis, NAFLD), endometrial cancer/hyperplasia, hypercalcemia/tumor flare (thiazide caution), embryo-fetal toxicity, rare leukopenia/thrombocytopenia, and rare bilateral crystalline maculopathy (`PMID:42564483`, 2026).
- **PK (`PMID:11108432`, DailyMed)**: ~100% oral bioavailability (food-independent, Tmax ~3 h), >99.5% protein bound (Vd 580 L), hepatic CYP3A4 metabolism (N-demethyltoremifene 2–4× parent; likely auto-induction), t½ **~5 days** (metabolite 6 d), steady state 4–6 wks, mostly fecal excretion (~10% urinary). Renal impairment: PK unchanged. Hepatic impairment: t½ increased <2-fold.

## 5. Reference Lab & Clinical Monitoring (Rx Context)
- **Electrolytes/ECG**: Correct and periodically check **K+ and Mg2+**; baseline/risk-guided **ECG (QTc)**.
- **Standard Labs**: Periodic **LFTs**, **CBC**, **calcium**, and **fasting lipids**. Routine **eGFR** supports safety (no PK adjustment); **HbA1c** not FDA-mandated.
- **Clinical**: Baseline/annual **gynecologic exam**; ophthalmology evaluation if visual symptoms occur.

```json
{
  "id": "toremifene_citrate",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "Citrate de torémifène",
  "name_en": "Toremifene Citrate",
  "subtitle_fr": "SERM oncologique (Rx) — sans preuve longévité, alerte FDA QTc",
  "subtitle_en": "Oncologic SERM (Rx) — no longevity evidence, FDA QT warning",
  "verdict_fr": "TIER 4 — Non recommandé pour le repurposing longévité : aucun ECR humain de longévité, essai Phase III de prévention prostatique négatif et avertissement encadré FDA (QTc/Torsades).",
  "verdict_en": "TIER 4 — Not recommended for longevity repurposing: zero human longevity RCTs, negative Phase III prostate prevention trial, and FDA boxed warning (QTc/Torsade de pointes).",
  "profile_fr": "Le citrate de torémifène est un modulateur sélectif des récepteurs aux œstrogènes (SERM) chloré de la famille des triphényléthylènes, structurellement proche du tamoxifène. Approuvé sur ordonnance uniquement pour le cancer du sein métastatique ER+ ou inconnu chez la femme ménopausée, il agit comme antagoniste mammaire et agoniste partiel osseux, hépatique et endométrial. Malgré des effets secondaires favorables sur certains lipides et la densité osseuse dans des cohortes cancéreuses, il ne cible pas directement les voies canoniques de sénescence ou de longévité. Synthèse réservée à la discussion médicale, hors toute recommandation personnelle.",
  "profile_en": "Toremifene citrate is a chlorinated triphenylethylene selective estrogen receptor modulator (SERM) structurally similar to tamoxifen. Approved strictly by prescription for metastatic ER-positive or ER-unknown breast cancer in postmenopausal women, it acts as a breast antagonist and partial agonist in bone, liver, and endometrium. Despite secondary lipid and bone density effects observed in oncology cohorts, it does not target validated human aging or longevity pathways. Doctor-discussion summary only; not personal dosing or self-medication guidance.",
  "dose_form_fr": "Forme commerciale : comprimés oraux sur ordonnance uniquement (Fareston / génériques). Schémas observés dans la réglementation et les essais (information descriptive exclusivement, jamais une posologie individuelle) : 60 mg/j PO dans l'indication FDA oncologique (cancer du sein métastatique) ; 20 mg/j PO pendant 3 ans dans l'ECR Phase III de prévention prostatique HGPIN (négatif) ; 80 mg/j PO pendant 2 ans dans l'ECR Phase III de prévention fracturaire sous suppression androgénique (hors AMM). Tout usage hors cancérologie reste off-label.",
  "dose_form_en": "Commercial form: prescription-only oral tablets (Fareston / generics). Observed label and trial regimens (descriptive only, never personal dosing advice): 60 mg/day PO for the FDA-approved metastatic breast cancer indication; 20 mg/day PO for 3 years in the negative Phase III HGPIN prostate cancer prevention RCT; 80 mg/day PO for 2 years in the off-label Phase III androgen-deprivation fracture-prevention RCT. All non-oncologic or longevity-oriented uses are off-label.",
  "safety_fr": "Avertissement encadré FDA : allongement dose-dépendant du QTc exposant aux torsades de pointes fatales (étude volontaires sains J5 : +7 ms à 20 mg, +26 ms à 80 mg avec 4,3 % >60 ms, +65 ms à 300 mg). Contre-indications : hypersensibilité, QT long congénital/acquis, hypokaliémie ou hypomagnésémie non corrigées. Éviter les drogues allongeant le QT, les inhibiteurs puissants du CYP3A4 et le pamplemousse. Autres risques : thromboembolie veineuse (2,6 % vs 1,1 % sous 80 mg), cancer/hyperplasie de l'endomètre, hépatotoxicité, hypercalcémie, toxicité embryofœtale et rétinopathie cristalline bilatérale rare (2026). Surveillance médicale : K+, Mg2+, ECG, bilan hépatique, NFS, calcémie, lipides, examen gynécologique annuel (eGFR en routine ; HbA1c non requis FDA).",
  "safety_en": "FDA boxed warning: dose-dependent QTc prolongation risking fatal Torsade de pointes (healthy-male Day 5 study: +7 ms at 20 mg, +26 ms at 80 mg with 4.3% >60 ms, +65 ms at 300 mg). Contraindications: hypersensitivity, congenital/acquired long QT, uncorrected hypokalemia or hypomagnesemia. Avoid QT-prolonging drugs, strong CYP3A4 inhibitors, and grapefruit juice. Other risks: venous thromboembolism (2.6% vs 1.1% at 80 mg), endometrial malignancy/hyperplasia, hepatotoxicity, hypercalcemia, embryo-fetal toxicity, and rare bilateral crystalline maculopathy (2026). Monitoring: K+, Mg2+, ECG, LFTs, CBC, calcium, lipids, annual gynecologic exam (routine eGFR; HbA1c not FDA-mandated).",
  "human_evidence_fr": "Aucun ECR humain de longévité, de mortalité globale ou de healthspan chez l'adulte sain. Dans la prévention du cancer de la prostate (Phase III, n=1 590, 20 mg/j sur 3 ans, PMID:23295793), échec du critère principal (32,3 % vs 34,7 %, p=0,39). Sous ADT pour cancer de la prostate (Phase III, n=1 284, 80 mg/j sur 2 ans, PMID:20723926), réduction des fractures vertébrales (2,5 % vs 4,9 %, RRR 50 %, p=0,05), hausse de DMO (p<0,0001) et amélioration lipidique à 12 mois (n=188 : LDL −8,2 % vs +0,8 %, p=0,003 ; PMID:18398147), mais excès de MTEV (2,6 % vs 1,1 %) et non transposable au sujet sain. Méta-analyses sein (23 ECR n=7 242, PMID:23266963 ; 9 ECR n=4 768, PMID:24390230) : efficacité similaire au tamoxifène.",
  "human_evidence_en": "No human RCTs evaluate longevity, all-cause mortality, or healthspan in healthy adults. In prostate cancer prevention (Phase III, n=1,590 HGPIN men, 20 mg/day for 3 yrs, PMID:23295793), the primary endpoint failed (32.3% vs 34.7%, p=0.39). In prostate cancer ADT (Phase III, n=1,284, 80 mg/day for 2 yrs, PMID:20723926), new vertebral fractures fell (2.5% vs 4.9%, RRR 50%, p=0.05), BMD rose (p<0.0001), and 12-month lipids improved (n=188: LDL −8.2% vs +0.8%, p=0.003; PMID:18398147), but VTE increased (2.6% vs 1.1%) in a hypogonadal cancer cohort. Breast cancer meta-analyses (23 RCTs n=7,242, PMID:23266963; 9 RCTs n=4,768, PMID:24390230) confirm efficacy comparable to tamoxifen.",
  "pk_liver_fr": "Absorption orale complète (~100 %, indépendante des repas ; Tmax ~3 h), pharmacocinétique linéaire (10–680 mg dose unique ; 10–400 mg multiple) et forte liaison aux protéines plasmatiques (>99,5 %, albumine ; Vd 580 L). Métabolisme hépatique majeur via le CYP3A4 (auto-induction probable) en N-déméthyltorémifène (2–4× supérieur à l'équilibre). Demi-vie terminale ~5 jours (6 jours pour le métabolite principal), équilibre atteint en 4–6 semaines. Élimination surtout fécale par cycle entérohépatique (~10 % urinaire en 1 semaine). Interactions majeures : kétoconazole (AUC ×2,9, Cmax ×1,4) ; inducteurs CYP3A4 réduisant l'exposition. Insuffisance rénale : PK inchangée. Insuffisance hépatique (cirrhose/fibrose) : demi-vie augmentée <2×, prudence clinique et suivi hépatique requis.",
  "pk_liver_en": "Oral absorption is near-complete (~100%, food-independent; Tmax ~3 h), with linear PK (10–680 mg single dose; 10–400 mg multiple doses) and extensive protein binding (>99.5%, mainly albumin; Vd 580 L). Extensively metabolized hepatically via CYP3A4 (likely auto-induction) to N-demethyltoremifene (2–4× parent steady-state levels). Terminal elimination half-life is ~5 days (6 days for N-demethyltoremifene); steady state takes 4–6 weeks. Eliminated mainly in feces via enterohepatic circulation (~10% urinary over 1 week). Strong CYP3A4 inhibition markedly raises exposure (ketoconazole AUC 2.9-fold, Cmax 1.4-fold), while inducers lower it. Renal impairment leaves PK unchanged; hepatic impairment increases half-life <2-fold, warranting caution and LFT monitoring.",
  "pmids": [
    "23295793",
    "20723926",
    "18398147",
    "23266963",
    "24390230",
    "24439786",
    "11108432",
    "42564483"
  ],
  "refs": [
    {
      "label": "DailyMed FDA SPL — Fareston (Toremifene Citrate, 2024)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2cab8dd1-3a10-48e6-86ce-0e5275ed49e5"
    },
    {
      "label": "FDA Label PDF — Fareston NDA 020497 (2011)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2011/020497s006lbl.pdf"
    },
    {
      "label": "PubMed 23295793 — Phase III HGPIN Prevention (J Clin Oncol 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23295793/"
    },
    {
      "label": "PubMed 20723926 — Phase III ADT Fracture Trial (J Urol 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20723926/"
    },
    {
      "label": "PubMed 23266963 — 23-RCT Meta-Analysis vs Tamoxifen (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23266963/"
    },
    {
      "label": "PubMed 24439786 — 20-Year Breast Cancer Review (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24439786/"
    }
  ]
}
```