<!-- task_key=generics_evidence_audit:doxercalciferol | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Generics Evidence Audit — Doxercalciferol (1α-hydroxyvitamin D₂)

**Verdict: `TIER_4` (Rx-only; NOT recommended off-label for longevity)**
*Doctor-discussion summary ONLY — never personal dosing or self-medication advice.*

## 1. Pharmacology & Regulatory Status
Doxercalciferol (`1α-(OH)D₂`, ex-Hectorol) is a synthetic vitamin D₂ prodrug activated hepatically by **CYP27** into `1α,25-(OH)₂D₂` (major VDR agonist) and `1α,24-(OH)₂D₂`, bypassing renal 1α-hydroxylation. Per the FDA DailyMed label (SPL `356fb38a-791c-48f0-9312-6203ae57d80c`), oral peak active metabolite occurs at 11–12 h (IV: 8 h); mean half-life is **32–37 h** (up to 96 h), not cleared by hemodialysis. Relative oral bioavailability is ~42% (PMID `12637645`).

- **US FDA**: Rx-only for SHPT in adult CKD stage 3–4 (oral) and dialysis (oral/IV).
- **EU (EMA) / France (ANSM)**: No centralized EMA authorization and no ANSM AMM (unmarketed in France).
- **Supplement limits**: Rx drug, not a supplement; EFSA/NIH upper limits do not apply.
- **Off-label**: Osteopenia, longevity, photoaging, Alzheimer's, and oncology.

## 2. Landmark Human RCTs & Meta-Analyses
Zero human RCTs show lifespan, mortality, or CVD benefit.

- **CKD 3–4 (PMID `15112179`, AJKD 2004)**: Double-blind RCT (n=55, 24 wk). iPTH fell **−46%** (p<0.001) vs placebo; bone markers fell (p<0.01) without excess hypercalcemia or GFR shift.
- **vs Cholecalciferol (PMID `20056760`, CJASN 2010)**: 3-mo RCT (n=47). Within-group PTH −27% ± 34% (p=0.002) vs −10% ± 31% (p=0.16); **intergroup NS (p=0.11)**.
- **Hemodialysis (PMID `10977787`, AJKD 2000; `40290446`, Front Pharmacol 2025)**: Oral intermittent therapy (n=138) lowered iPTH −55% at wk 16 (Ca >11.2 mg/dL: 3.26% vs 0.46%, p<0.01). 2025 IV phase II (n=45, 12 wk): iPTH −55.45%, **hypercalcemia 33.3% (15/45)**, severe (>2.8 mmol/L) 8.9%.
- **ND-CKD Adjunctive AVD (PMID `39987904`, Am J Nephrol 2025)**: RCT (n=78) adding calcitriol (0.25 µg), doxercalciferol (0.5 µg), or paricalcitol (1.0 µg) to extended-release calcifediol (ERC). Pooled adjunctive AVD cut iPTH 35.4% further (p<0.001) but **raised Ca +0.40 mg/dL, P +0.27 mg/dL, FGF23 +155%, and 4× eGFR drop (−11.8% vs −3.0%)**.
- **Osteopenia Pilot (PMID `42564695`, Front Endocrinol 2026)**: n=55 (41 completed yr 2). **Primary 12-mo ITT BMD null.** At 24 mo, femoral neck BMD +1.70% (p<0.047 ITT; spine +1.1% NS ITT). Adverse events: **5 mild hypercalcemia (>10.2 mg/dL)** and **16 hypercalciuria (>400 mg/24 h) in 12 patients**.
- **mAIPC Phase II (PMID `18413835`, Clin Cancer Res 2008)**: Docetaxel ± doxercalciferol (n=70). **Null**: PSA response 46.7% vs 39.4% (p=0.560), PFS 6.17 vs 6.20 mo (p=0.764), OS 17.8 vs 16.4 mo (p=0.383).
- **Meta-Analyses (PMID `26812502`, PLoS One 2016; Cochrane `19821446`)**: 31 VDRA RCTs (n=2,621): **mortality RR 1.41 (NS)**, **CVD RR 0.84 (NS)**, **hypercalcemia RR 3.29 (95% CI 2.02–5.38)**, SCr +7.03 µmol/L, eGFR −1.29 mL/min/1.73 m². Photoaging (`38104366`) is preclinical only.

## 3. Observed Trial Regimens (Descriptive Only)
- **CKD 3–4 (`15112179`/FDA)**: 1 mcg/day oral, titrated 0.5 mcg q2wk (label max 3.5 mcg/day).
- **Hemodialysis (`10977787`, `40290446`)**: Intermittent oral per session or 4 mcg IV 3×/wk.
- **ND-CKD adjunctive (`39987904`)**: 0.5 mcg/day oral + ERC 60 mcg/day.
- **Osteopenia (`42564695`)**: 1–5 mcg/day oral (mean 4.1 mcg yr 1, 3.6 mcg yr 2).
- **mAIPC (`18413835`)**: 10 mcg/day oral d1–28 per 4-wk cycle.

## 4. Safety, Contraindications & Lab Monitoring
- **Contraindications (FDA)**: Hypercalcemia, vitamin D toxicity, hypersensitivity (anaphylaxis/angioedema).
- **Risks/Interactions**: Arrhythmias, seizures, digitalis toxicity, vascular calcification, hypercalciuria, hyperphosphatemia, adynamic bone disease (low iPTH). Interacts with high-dose Ca, vitamin D, thiazides, digitalis, CYP450 inhibitors (ketoconazole).
- **Monitoring**: **Ca, P, iPTH** (≥q2wk × 3 mo, monthly × 3 mo, then q3mo per FDA), **eGFR/SCr**, **24-h urine Ca** (non-CKD), and closer checks in **hepatic impairment** (label §8.6). Lipids, HbA1c, and K⁺ are baseline contextual checks only.

## 5. Takeaway
Outside nephrology-managed CKD-SHPT, doxercalciferol offers **no proven longevity benefit** with clear mineral/renal toxicity risks (`TIER_4`).

```json
{
  "id": "doxercalciferol",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "Doxercalciférol",
  "name_en": "Doxercalciferol",
  "subtitle_fr": "Prodrogue synthétique de vitamine D2 (1α-hydroxyvitamine D2) — Rx uniquement",
  "subtitle_en": "Synthetic vitamin D2 prodrug (1α-hydroxyvitamin D2) — Rx only",
  "verdict_fr": "Palier 4 — Non recommandé hors AMM pour la longévité : aucun bénéfice démontré sur la mortalité ni le vieillissement humain, index thérapeutique étroit (hypercalcémie, hypercalciurie, calcification vasculaire, hausse FGF23/baisse DFGe).",
  "verdict_en": "Tier 4 — Not recommended off-label for longevity: no proven human mortality or aging benefit, narrow therapeutic index (hypercalcemia, hypercalciuria, vascular calcification, FGF23 rise, eGFR decline).",
  "profile_fr": "Le doxercalciférol (1α-hydroxyvitamine D2, ancien nom Hectorol) est un analogue synthétique de la vitamine D2 activé dans le foie par CYP27 en 1α,25-(OH)2D2, agoniste du récepteur VDR qui freine la synthèse et la sécrétion de PTH. Aux États-Unis, la FDA l'autorise sur ordonnance uniquement pour l'hyperparathyroïdie secondaire (SHPT) liée à l'insuffisance rénale chronique (IRC stades 3-4 par voie orale ; dialyse orale ou IV). Il ne dispose d'aucune AMM centralisée EMA ni nationale ANSM en France. Toute utilisation en longévité, ostéopénie, photo-vieillissement cutané ou oncologie est strictement hors AMM et non soutenue par des preuves cliniques de longévité. Ce document est une synthèse pour discussion médicale uniquement, jamais un avis d'automédication.",
  "profile_en": "Doxercalciferol (1α-hydroxyvitamin D2, formerly Hectorol) is a synthetic vitamin D2 prodrug activated hepatically by CYP27 to 1α,25-(OH)2D2, a VDR agonist that suppresses PTH synthesis and secretion. In the US, the FDA approves it strictly by prescription for secondary hyperparathyroidism (SHPT) in adult CKD stage 3-4 (oral capsules) and CKD on dialysis (oral/IV). It holds no centralized EMA authorization and no ANSM marketing authorization in France. Any use for longevity, osteopenia, skin photoaging, or oncology is strictly off-label and unsupported by clinical longevity outcomes. This entry is a doctor-discussion summary only — never personal dosing or self-medication guidance.",
  "dose_form_fr": "Formes Rx (États-Unis, génériques) : capsules molles orales et solution injectable IV. Aucun statut complément alimentaire ni limite EFSA/NIH applicable (médicament à prescription). Schémas observés en essais et AMM FDA (à titre purement descriptif, non prescriptif) : dans l'IRC 3-4 (AMM FDA / PMID 15112179), départ 1 µg/j oral titré par paliers de 0,5 µg toutes les 2 semaines selon PTHi (plafond AMM 3,5 µg/j) ; en hémodialyse (PMID 10977787, 40290446), 4 µg IV ou schéma oral intermittent 3×/semaine ; en essai pilote ostéopénie (PMID 42564695), 1 à 5 µg/j oral (moyenne 4,1 µg à 12 mois, 3,6 µg à 24 mois) ; en essai cancer prostate (PMID 18413835), 10 µg/j oral jours 1-28. Tout ajustement relève exclusivement du médecin.",
  "dose_form_en": "Rx forms (US generics): oral softgel capsules and IV injection solution. Not a dietary supplement; EFSA/NIH supplement upper limits do not apply. Observed clinical trial and FDA-labeled regimens (descriptive only — never personal dosing advice): in stage 3-4 CKD (FDA label / PMID 15112179), 1 mcg/day oral starting regimen titrated by 0.5 mcg every 2 weeks to target iPTH (label ceiling 3.5 mcg/day); in hemodialysis (PMID 10977787, 40290446), intermittent oral dosing per dialysis or 4 mcg IV three times weekly; in postmenopausal osteopenia pilot RCT (PMID 42564695), 1-5 mcg/day oral (mean 4.1 mcg at 12 mo, 3.6 mcg at 24 mo); in mAIPC phase II RCT (PMID 18413835), 10 mcg/day oral days 1-28. All decisions require physician supervision.",
  "safety_fr": "Contre-indications FDA : hypercalcémie, toxicité à la vitamine D et hypersensibilité connue (réactions anaphylactiques/angio-œdème rapportées). Risques majeurs : hypercalcémie aiguë (arythmies, convulsions, majoration de la toxicité digitalique) et chronique (calcifications vasculaires et tissulaires), hypercalciurie, hyperphosphatémie et ostéopathie adynamique (risque fracturaire si PTHi trop abaissée). Interactions : calcium forte dose, autres dérivés vitamine D, thiazidiques, digitaliques, inhibiteurs CYP450 (ex. kétoconazole). Bilan biologique indispensable avant et pendant traitement : calcémie, phosphorémie, PTHi (toutes les 2 semaines x 3 mois puis mensuel/trimestriel selon FDA), DFGe/créatinine, calciurie 24 h (hors IRC) ; lipides, HbA1c et K+ restent des marqueurs généraux contextuels sans cible spécifique du label.",
  "safety_en": "FDA contraindications: hypercalcemia, vitamin D toxicity, and known hypersensitivity (anaphylaxis, angioedema, and cardiopulmonary arrest reported). Major risks: acute hypercalcemia (arrhythmias, seizures, potentiated digitalis toxicity) and chronic hypercalcemia (vascular/soft-tissue calcification), hypercalciuria, hyperphosphatemia, and adynamic bone disease (fracture risk if iPTH is oversuppressed). Key interactions: high-dose calcium, other vitamin D products, thiazide diuretics, digitalis compounds, and CYP450 inhibitors (e.g., ketoconazole). Required monitoring: serum calcium, phosphorus, intact PTH (at least biweekly x 3 mo, then monthly/quarterly per FDA label), eGFR/creatinine, and 24-h urine calcium (non-CKD); lipids, HbA1c, and K+ are contextual baseline labs, not drug-specific targets.",
  "human_evidence_fr": "Aucune RCT humaine ne démontre de gain de longévité, de mortalité ou cardiovasculaire. IRC 3-4 : vs placebo (n=55, 24 sem., PMID 15112179), PTHi −46 % (p<0,001) ; vs cholécalciférol (n=47, 3 mois, PMID 20056760), écart NS (p=0,11). Hémodialyse : PTHi −55 % à 16 sem. (n=138, PMID 10977787) et −55,45 % IV à 12 sem. avec 33,3 % d'hypercalcémies (n=45, PMID 40290446). Méta-analyse VDRA (31 RCT, n=2 621, PMID 26812502) : mortalité RR 1,41 (NS), MCV RR 0,84 (NS), hypercalcémie RR 3,29 (IC 95 % 2,02-5,38), DFGe −1,29 mL/min/1,73 m². Essai IRC 2025 (n=78, PMID 39987904) : vitamine D active poolée ajoutée au calcifédiol LP = FGF23 +155 % et baisse DFGe −11,8 % vs −3,0 %. Ostéopénie 2026 (n=55, PMID 42564695) : DMO nulle à 12 mois, +1,70 % col fémoral à 24 mois mais 16 hypercalciuries chez 12 patientes. Cancer prostate phase II (n=70, PMID 18413835) : négatif (survie p=0,383).",
  "human_evidence_en": "No human RCT shows longevity, mortality, or CVD benefit. CKD 3-4: vs placebo (n=55, 24 wk, PMID 15112179), iPTH −46% (p<0.001); vs cholecalciferol (n=47, 3 mo, PMID 20056760), intergroup NS (p=0.11). Hemodialysis: iPTH −55% at wk 16 (n=138, PMID 10977787) and −55.45% IV at wk 12 with 33.3% hypercalcemia (n=45, PMID 40290446). VDRA meta-analysis (31 RCTs, n=2,621, PMID 26812502): mortality RR 1.41 (NS), CVD RR 0.84 (NS), hypercalcemia RR 3.29 (95% CI 2.02-5.38), eGFR −1.29 mL/min/1.73 m2. 2025 ND-CKD RCT (n=78, PMID 39987904): pooled adjunctive active vitamin D + ERC raised FGF23 +155% and eGFR decline −11.8% vs −3.0%. 2026 osteopenia pilot (n=55, PMID 42564695): null 12-mo ITT BMD, +1.70% 24-mo femoral neck BMD, 16 hypercalciuria events (>400 mg/24 h) in 12 patients. mAIPC phase II RCT (n=70, PMID 18413835): negative (OS p=0.383).",
  "pk_liver_fr": "Bioactivation exclusivement hépatique par la 25-hydroxylase CYP27 en 1α,25-(OH)2D2 (métabolite actif majeur) et 1α,24-(OH)2D2 (mineur) ; étape rénale 1α-hydroxylase non requise. Selon la notice FDA (DailyMed), le pic sanguin de 1α,25-(OH)2D2 survient en 8 h après injection IV et en 11-12 h après capsule orale ; sa demi-vie d'élimination moyenne après prise orale est de 32 à 37 h (plage jusqu'à 96 h), imposant une grande prudence en cas de surdosage car la dialyse n'élimine pas le métabolite actif. La demi-vie est comparable entre insuffisance rénale terminale et sujets sains. En cas d'insuffisance hépatique, la métabolisation peut être altérée (notice FDA, section 8.6) : une surveillance plus fréquente de la PTHi, de la calcémie et de la phosphorémie est exigée. Les inhibiteurs du CYP450 peuvent diminuer la formation du métabolite actif.",
  "pk_liver_en": "Activation occurs hepatically via CYP27 25-hydroxylase to form 1α,25-(OH)2D2 (major active metabolite) and 1α,24-(OH)2D2 (minor metabolite); renal 1α-hydroxylation is bypassed. Per the FDA DailyMed label, peak 1α,25-(OH)2D2 blood levels occur at 8 hours after IV dosing and 11-12 hours after oral capsule dosing; mean elimination half-life after oral dosing is approximately 32-37 hours (range up to 96 hours). Active metabolite is not cleared by hemodialysis, prolonging overdose risk. Elimination half-life is similar in ESRD and healthy volunteers. In hepatic impairment, doxercalciferol may not be metabolized appropriately (FDA label section 8.6), requiring more frequent monitoring of intact PTH, calcium, and phosphorus. CYP450 inhibitors can blunt hepatic activation and reduce active metabolite levels.",
  "pmids": [
    "42564695",
    "39987904",
    "40290446",
    "15112179",
    "10977787",
    "20056760",
    "18413835",
    "26812502"
  ],
  "refs": [
    {
      "label": "FDA Label — Doxercalciferol Capsules (DailyMed SPL)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=356fb38a-791c-48f0-9312-6203ae57d80c"
    },
    {
      "label": "Osteopenia Pilot RCT — Front Endocrinol 2026 (PMID 42564695)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42564695/"
    },
    {
      "label": "ND-CKD Adjunctive AVD RCT — Am J Nephrol 2025 (PMID 39987904)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39987904/"
    },
    {
      "label": "VDRA eGFR & Safety Meta-Analysis — PLoS One 2016 (PMID 26812502)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26812502/"
    },
    {
      "label": "CKD 3-4 Placebo RCT — Am J Kidney Dis 2004 (PMID 15112179)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15112179/"
    },
    {
      "label": "mAIPC Phase II RCT — Clin Cancer Res 2008 (PMID 18413835)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18413835/"
    }
  ]
}
```