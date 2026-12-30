<!-- task_key=generics_evidence_audit:torsemide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Torsemide — Translational Evidence Audit (Rx-Only)

> **Scope:** Prescription-only (`rx: true`) doctor-discussion summary; **not** personal dosing or self-medication advice. Torsemide has **no approved longevity indication**; off-label healthy-aging use lacks outcome support.

## 1. Verdict: TIER_3 — Neutral Survival & Zero Longevity Trials
Torsemide (INN: torasemide) is an off-patent loop diuretic FDA-approved for **edema** (HF, CKD, cirrhosis) and **essential hypertension** (DailyMed notes no controlled trials show CV risk reduction in hypertension). PubMed queries combining `torsemide` with `longevity`, `lifespan`, `senescence`, or `healthspan` return **zero hits**. Higher oral bioavailability (~80%) and hypothesized antifibrotic effects have **not** improved mortality in definitive RCT data.

## 2. Landmark Human RCTs & Meta-Analyses
- **TRANSFORM-HF (*JAMA* 2023; NCT03296813; PMID 36648467):** Open-label pragmatic RCT (60 US hospitals) randomizing **2,859** adults hospitalized with HF (median age 65 y; all EF strata) to torsemide (n=1,431) vs furosemide (n=1,428), investigator-selected dosing. Median follow-up 17.4 mo: all-cause mortality **26.1% vs 26.2%** (373 vs 374 deaths; **HR 1.02, 95% CI 0.89–1.18**); 12-mo death/hospitalization HR 0.92 (0.83–1.02); total hospitalizations RR 0.94 (0.84–1.07). Caveats: crossover, nonadherence, 113 withdrawals.
- **Gudushauri et al. (*Acta Cardiol* 2025; PMID 39910952):** 12-RCT meta-analysis: neutral mortality (RR 0.98, 0.87–1.10; I²=0%), all-cause rehospitalization (RR 0.95, 0.88–1.02), and HF rehospitalization (RR 0.85, 0.52–1.38; I²=55%).
- **Teixeira et al. (*Arq Bras Cardiol* 2024; PMID 39046046):** 12 RCTs (n=4,115): neutral mortality (RR 0.98, 0.87–1.10, p=0.73); lower pooled HF hospitalization (RR 0.60, 0.43–0.83), CV hospitalization (RR 0.72, 0.60–0.88), and LVEF (+4.51%, 2.94–6.07).
- **Earlier Signals:** Murray et al. (*Am J Med* 2001; PMID 11705426; n=234, open-label, 1 y) showed fewer HF readmissions (17% vs 32%, p<0.01) and HF hospital days (106 vs 296, p=0.02), neutral all-cause admissions (71% vs 76%). TORIC (*Eur J Heart Fail* 2002; PMID 12167392; n=1,377, **non-randomized**) reported lower mortality (2.2% vs 4.5%, p<0.05) and hypokalemia (12.9% vs 17.9%, p=0.013)—confounded by selection bias and unconfirmed in TRANSFORM-HF.

## 3. Myocardial Fibrosis (Conflicting / Negative)
- **López et al. (*JACC* 2007; PMID 17719472; n=22, 8 mo):** Biopsied chronic HF; torsemide (10–20 mg/d) vs furosemide (20–40 mg/d) lowered PCP activation, collagen volume fraction, and serum PICP (p<0.01).
- **DROP-PIP (*Eur J Heart Fail* 2018; PMID 28891228; n=35, 9 mo):** Double-blind RCT in diabetic HFpEF. Serum PIP change **+2.63% vs +2.74% (p=0.9898)**; no diastolic, functional, QOL, or neuroendocrine benefit.

## 4. Observed Trial & Labeled Regimens (Context Only)
Tablets (DailyMed): 5, 10, 20, 100 mg. **No longevity dosing exists.**
- **TORIC (PMID 12167392):** 10 mg/d vs furosemide 40 mg/d (12 mo).
- **López (PMID 17719472):** 10–20 mg/d (8 mo).
- **TRANSFORM-HF (PMID 36648467):** Investigator-selected strategy.
- **FDA label:** HTN 5 mg/d (max 10 mg/d after 4–6 wk); HF edema 10–20 mg/d; CKD edema 20 mg/d; cirrhosis 5–10 mg/d (often with aldosterone antagonist).

## 5. PK, CYP2C9 Genetics & Hepatic Safety
Bioavailability **~80%** (90% CI 75–89%), Tmax ≤1 h (food delays ~30 min, AUC unchanged), >99% protein-bound, Vd 12–15 L (~2× in cirrhosis), t½ ~3.5 h, non-dialyzable. Cleared **~80% hepatically** via **CYP2C9** (minor CYP2C8/2C18; inactive M5 metabolite) and **~20% renally** (active tubular secretion). In healthy volunteers (n=36; PMID 15592327), median clearance fell from **3.4 L/h** (*1/*1) to **2.2** (*1/*3) and **1.2 L/h** (*3/*3), mildly increasing natriuresis/kaliuresis. Intrinsic hepatotoxicity is not a frequent labeled event, yet aggressive diuresis in cirrhosis can precipitate **hepatic encephalopathy/coma**.

## 6. Monitoring, Contraindications & Interactions
- **Contraindications:** Hypersensitivity (torsemide/povidone), **anuria**, **hepatic coma**.
- **Monitoring:** **K+/Na+/Mg2+/Ca2+/Cl-/HCO3-**, **creatinine/eGFR, BUN**, **glucose/HbA1c**, **uric acid**, **orthostatic BP/volume**, **lipids** (CV context), and **tinnitus/hearing** (ototoxicity).
- **Interactions:** CYP2C9 inhibitors (amiodarone, fluconazole), inducers (rifampin), substrates (warfarin, phenytoin, celecoxib); **NSAIDs/salicylates**; **lithium**; **aminoglycosides**; **ACEi/ARBs**; **radiocontrast**; **corticosteroids**; **probenecid**; **cholestyramine**.

```json
{
  "id": "torsemide",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Torasémide (Torsémide)",
  "name_en": "Torsemide",
  "subtitle_fr": "Diurétique de l'anse générique • Preuve longévité neutre",
  "subtitle_en": "Generic loop diuretic • Neutral longevity evidence",
  "verdict_fr": "Tier 3 — Outil cardiovasculaire sur ordonnance, sans preuve de longévité",
  "verdict_en": "Tier 3 — Rx cardiovascular symptom tool, no longevity proof",
  "profile_fr": "Diurétique de l'anse sur ordonnance (générique hors brevet), approuvé pour les œdèmes (insuffisance cardiaque, IRC, cirrhose) et l'hypertension. Aucun essai humain de longévité, sénescence ou healthspan n'existe. Son intérêt théorique reposait sur une biodisponibilité orale plus stable (~80 %) que le furosémide et une hypothèse antifibrotique myocardique, non confirmée en essai randomisé définitif sur la mortalité.",
  "profile_en": "Off-patent prescription loop diuretic approved for edema (heart failure, CKD, cirrhosis) and hypertension. No human trials test longevity, lifespan, senescence, or healthspan. Translational interest stemmed from more predictable oral bioavailability (~80%) versus furosemide and a hypothesized cardiac antifibrotic effect, neither of which yielded a mortality advantage in definitive randomized testing.",
  "dose_form_fr": "Aucun schéma de longévité validé (discussion médicale uniquement, jamais d'automédication). Comprimés oraux de référence FDA : 5, 10, 20 et 100 mg. Schémas observés en essais cliniques : 10 mg/j (TORIC, PMID 12167392), 10–20 mg/j (étude biopsique, PMID 17719472), posologie choisie par l'investigateur (TRANSFORM-HF, PMID 36648467). Repères AMM/FDA : HTA 5–10 mg/j ; œdème IC 10–20 mg/j, IRC 20 mg/j, cirrhose 5–10 mg/j.",
  "dose_form_en": "No validated longevity regimen (doctor-discussion reference only, not personal dosing advice). Oral tablet strengths on FDA/DailyMed label: 5, 10, 20, and 100 mg. Observed trial regimens: 10 mg/day (TORIC, PMID 12167392), 10–20 mg/day (biopsy trial, PMID 17719472), and investigator-selected dosing (TRANSFORM-HF, PMID 36648467). FDA label starting ranges: HTN 5–10 mg/d; HF edema 10–20 mg/d; CKD 20 mg/d; cirrhosis 5–10 mg/d.",
  "safety_fr": "Contre-indications (DailyMed) : hypersensibilité (torasémide/povidone), anurie, coma hépatique. Risques : déplétion volémique, hypotension, IRA, hypokaliémie/hyponatrémie/hypomagnésémie/hypocalcémie, alcalose hypochlorémique, hyperglycémie, hyperuricémie/goutte, ototoxicité. Suivi biologique : ionogramme (K+, Na+, Mg2+, Ca2+), créatinine/DFGe, urée, glycémie/HbA1c, acide urique, bilan lipidique (risque CV global) et tension. Interactions majeures : AINS/salicylates, lithium, aminosides, IEC/ARA2, produits de contraste, corticoïdes, probénécide, cholestyramine, inhibiteurs/inducteurs et substrats CYP2C9 (warfarine, phénytoïne).",
  "safety_en": "Contraindications (DailyMed): hypersensitivity to torsemide or povidone, anuria, hepatic coma. Key risks: hypovolemia, hypotension, AKI, hypokalemia/hyponatremia/hypomagnesemia/hypocalcemia, hypochloremic alkalosis, hyperglycemia, hyperuricemia/gout, ototoxicity. Monitoring: periodic K+/Na+/Mg2+/Ca2+, creatinine/eGFR, BUN, blood glucose/HbA1c, uric acid, BP/volume status, tinnitus/hearing, and lipids (CV risk context). Interactions: NSAIDs/salicylates, lithium, aminoglycosides, ACEi/ARBs, radiocontrast, corticosteroids, probenecid, cholestyramine, CYP2C9 inhibitors/inducers, and warfarin/phenytoin.",
  "human_evidence_fr": "TRANSFORM-HF (JAMA 2023, PMID 36648467, n=2 859, suivi médian 17,4 mois) : mortalité toutes causes neutre vs furosémide (26,1 % vs 26,2 %, HR 1,02 [0,89–1,18]) et hospitalisations neutres (RR 0,94 [0,84–1,07]). Méta-analyse 2025 de 12 ECR (PMID 39910952) : mortalité RR 0,98 [0,87–1,10], réhospitalisations IC RR 0,85 [0,52–1,38]. Méta-analyse 2024 (PMID 39046046, n=4 115) : mortalité neutre (RR 0,98), mais moins d'hospitalisations IC (RR 0,60). Fibrose : petit signal biopsique (n=22, PMID 17719472), mais essai en double aveugle DROP-PIP négatif dans l'IC à FEVG préservée diabétique (n=35, PIP +2,63 % vs +2,74 %, p=0,99, PMID 28891228). TORIC (n=1 377, non randomisé, PMID 12167392) et Murray 2001 (n=234, ouvert, PMID 11705426) suggéraient un avantage non confirmé sur la survie.",
  "human_evidence_en": "TRANSFORM-HF (JAMA 2023, PMID 36648467, n=2,859, median 17.4 mo): neutral all-cause mortality vs furosemide (26.1% vs 26.2%; HR 1.02 [0.89–1.18]) and neutral total hospitalizations (RR 0.94 [0.84–1.07]). A 2025 meta-analysis of 12 RCTs (PMID 39910952) confirmed neutral mortality (RR 0.98 [0.87–1.10]), all-cause rehospitalization (RR 0.95 [0.88–1.02]), and HF rehospitalization (RR 0.85 [0.52–1.38]). A 2024 RCT meta-analysis (n=4,115, PMID 39046046) showed neutral mortality (RR 0.98) alongside lower pooled HF admissions (RR 0.60). Antifibrotic data conflicted: small biopsy benefit (n=22, PMID 17719472) vs negative double-blind DROP-PIP RCT in diabetic HFpEF (n=35, PIP +2.63% vs +2.74%, p=0.9898, PMID 28891228). Earlier non-randomized TORIC (PMID 12167392) and open-label Murray 2001 (PMID 11705426) were not replicated on mortality.",
  "pk_liver_fr": "Biodisponibilité orale ~80 % (IC 90 % : 75–89 %), Tmax ≤1 h (retard ~30 min avec repas, ASC inchangée), liaison protéique >99 %, Vd 12–15 L (doublé dans la cirrhose), t½ ~3,5 h. Non dialysable. Élimination à ~80 % hépatique via CYP2C9 (mineur : CYP2C8/2C18 ; métabolite majeur M5 inactif) et ~20 % rénale par sécrétion tubulaire proximale active. Les allèles CYP2C9*3 abaissent la clairance orale médiane de 3,4 L/h (*1/*1) à 2,2 L/h (*1/*3) et 1,2 L/h (*3/*3) avec diurèse légèrement majorée (n=36, PMID 15592327). Pas d'hépatotoxicité intrinsèque fréquente décrite sur l'étiquette FDA, mais risque d'encéphalopathie/coma hépatique en cas de déplétion hydro-électrolytique brutale chez le cirrhotique.",
  "pk_liver_en": "Oral bioavailability ~80% (90% CI 75–89%), Tmax ≤1 h (~30 min delay with food, AUC unchanged), >99% plasma protein binding, Vd 12–15 L (~2× in cirrhosis), t½ ~3.5 h, and non-dialyzable. Clearance is ~80% hepatic primarily via CYP2C9 (minor CYP2C8/2C18; inactive M5 carboxylic acid is the major metabolite) and ~20% renal via active proximal tubular secretion. In healthy volunteers (n=36, PMID 15592327), CYP2C9*3 alleles cut median oral clearance from 3.4 L/h (*1/*1) to 2.2 L/h (*1/*3) and 1.2 L/h (*3/*3), mildly enhancing diuretic response. Intrinsic hepatotoxicity is not listed as a frequent FDA-label event, yet aggressive diuresis in cirrhosis can precipitate hepatic encephalopathy or coma.",
  "pmids": [
    "36648467",
    "39910952",
    "39046046",
    "28891228",
    "17719472",
    "11705426",
    "12167392",
    "15592327"
  ],
  "refs": [
    {
      "label": "TRANSFORM-HF — JAMA 2023 (PMID 36648467)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36648467/"
    },
    {
      "label": "Gudushauri et al. Meta-Analysis — Acta Cardiol 2025 (PMID 39910952)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39910952/"
    },
    {
      "label": "DROP-PIP Antifibrotic RCT — Eur J Heart Fail 2018 (PMID 28891228)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28891228/"
    },
    {
      "label": "CYP2C9 PK/PD Study — Clin Pharmacol Ther 2004 (PMID 15592327)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15592327/"
    },
    {
      "label": "FDA/DailyMed Torsemide Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a3d68763-95e0-4ad6-89c2-c4b1c0b43948"
    },
    {
      "label": "ClinicalTrials.gov — TRANSFORM-HF (NCT03296813)",
      "url": "https://clinicaltrials.gov/study/NCT03296813"
    }
  ]
}
```