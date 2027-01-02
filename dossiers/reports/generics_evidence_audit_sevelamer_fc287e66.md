<!-- task_key=generics_evidence_audit:sevelamer | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit: Sevelamer (TIER_3, Rx-Only)

> **Scope:** Doctor-discussion summary only. Sevelamer is a prescription-only, off-patent phosphate binder; longevity use is **off-label**. No personal dosing or self-medication advice.

## 1. Class, Status & Rationale
Cross-linked, non-absorbed poly(allylamine) polymer (off-patent generics: **sevelamer carbonate**, ref. *Renvela*; legacy HCl salt, *Renagel*). FDA-approved for hyperphosphatemia in CKD on dialysis (≥6 yr); EMA (*Renvela*) covers dialysis and hyperphosphatemic non-dialysis CKD. Intraluminal binding of **bile acids** and dietary **AGEs** lowers LDL-C (~20–30 mg/dL) and shifts glycemic/inflammatory markers with negligible systemic absorption.

## 2. Landmark Human Clinical Evidence
| Study (PMID) | Design / n | Key Findings |
| :--- | :--- | :--- |
| **Cochrane 2025** (40576086) | 134 studies (n=20,913) | **Dialysis vs Ca:** mortality RR 0.54 (0.32–0.93), hypercalcemia RR 0.30 (0.20–0.43), *low certainty*. **CKD vs placebo:** mortality RR 0.45 (0.13–1.53), CAC MD −70.2 (−362.4 to 222.1), constipation RR 3.27 (1.38–7.74). |
| **DCOR 2008** (18089452) | RCT, n=2,103 HD, ≤45 mo | **Primary mortality NULL** (adj. RR 0.92; 0.78–1.09; P=0.40); ≥65 yr subgroup RR 0.77 (0.62–0.97; P=0.02). |
| **Treat-to-Goal 2002** (12081584) | RCT, n=200 HD | Slower coronary (+6% vs +25%, P=0.02) and aortic (+5% vs +28%, P=0.02) calcification vs Ca binders. |
| **Patel 2016** (26668024) | 25 RCTs (n=4,770) | Vs Ca: mortality RR 0.54 (0.32–0.93), LDL-C −21.6 mg/dL, TC −20.2 mg/dL; CV death NS (RR 0.33; 0.07–1.64). |
| **Chue 2013** (23599381) | DB RCT, n=109 CKD3, 40 wk | **NULL** on LV mass, cardiac function, and PWV; adherence ≥80% was 56%. |
| **ANSWER 2019** (31027883) | Crossover, n=49 CKD, 3 mo | **NULL** on proteinuria, mGFR, FGF-23, klotho, BP; reduced urinary phosphate, CRP, HbA1c, and LDL-C. |
| **DKD AGEs 2015** (25710801) | RCT, n=117 T2DM+CKD 2–4 | Lowered methylglyoxal, CML, TNF-R1; raised Nrf2, AGER1, SIRT1, ERα. Overall HbA1c/GFR/albuminuria null. |
| **Obesity 2026** (42141362) | DB RCT, n=28 obese+22 lean, 4 wk | Obese: clamp **M +2.18 mg/kg·min (P=0.022)**, **LDL-C −29.7 mg/dL (P=0.016)**; no LPS shift; bile acids, citrulline, betaine, trigonelline ↑. |
| **T2DM RCTs** (29493868, 38151760) | n=30 (7 d); n=15 (17 d) | Lower glucose, FGF-19 ↓, improved HOMA-IR and beta-cell sensitivity. |
| **Kidney Med 2026** (42959526) | RCT, n=124 HD, 24 wk | **NULL** on p-cresyl sulfate vs CaCO3 (P=0.07). |
| **JASN 2026** (42837171) | Emulation, n=10,518 HD | Lanthanum vs sevelamer: lower MACE (HR 0.79; 0.68–0.92), all-cause (0.83), and CV death (0.72) — observational. |

## 3. Observed Trial Regimens & PK
- **Descriptive regimens only:** 0.8–1.6 g PO TID with meals (CKD titration by 0.8 g/meal q2wk); **1.6 g TID** in DKD AGEs (25710801) and ANSWER (31027883). Pill burden reduces adherence (56% in 23599381).
- **PK:** Negligible systemic absorption, no CYP/hepatic metabolism, fecal excretion. Carbonate salt avoids HCl-related acidosis.

## 4. Safety, Contraindications & Monitoring
- **Contraindications:** Bowel obstruction; hypersensitivity.
- **GI safety:** Constipation (RR 3.27 vs placebo) and rare crystal-induced GI mucosal injury/bleeding/perforation (39839182: 28 case-report papers; 75% resolved on withdrawal, 22% colectomy; 42928655: PD post-arrest bleed). USRDS emulation (38555633, n=21,354): **no excess GI bleeding hospitalization** vs other binders (HR 0.98; 0.91–1.06).
- **Non-CKD risks & interactions:** **Hypophosphatemia**; depletion of vitamins **D, E, K**, and **folate**. Binds **ciprofloxacin** (~50% lower AUC; separate ≥2 h before/6 h after), **mycophenolate** (≥2 h before), **levothyroxine**, and tacrolimus/cyclosporine.
- **Lab monitoring:** Serum **phosphate**, **calcium**, **iPTH**, **25-OH-D**, **bicarbonate/K+**, **eGFR**, **lipids**, **HbA1c**, **CBC/INR**.

## 5. Verdict Rationale (TIER_3)
Dialysis survival gains vs Ca binders likely reflect avoiding calcium loading (low-certainty GRADE), not proven anti-aging efficacy. Placebo-controlled CKD trials and primary DCOR are null, and real-world data favor lanthanum on MACE. Replicated LDL-C, AGEs, CRP, and short-term clamp insulin-sensitivity signals warrant study, **not** off-label longevity prescribing.

```json
{
  "id": "sevelamer",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Sévélamer (carbonate / chlorhydrate)",
  "name_en": "Sevelamer (carbonate / hydrochloride)",
  "subtitle_fr": "Chélateur non absorbé du phosphate et des acides biliaires (sur ordonnance, hors AMM longévité)",
  "subtitle_en": "Non-absorbed phosphate and bile-acid binder (Rx-only, off-label for longevity)",
  "verdict_fr": "Tier 3 — Signaux pléiotropes exploratoires (LDL-C, AGEs, sensibilité à l’insuline), aucune preuve clinique de longévité hors MRC. Synthèse médicale uniquement.",
  "verdict_en": "Tier 3 — Exploratory pleiotropic signals (LDL-C, AGEs, insulin sensitivity), no clinical longevity proof outside CKD. Doctor-discussion summary only.",
  "profile_fr": "Polymère non absorbé de poly(allylamine) réticulé (générique hors brevet, sur ordonnance), autorisé pour l’hyperphosphatémie dans la maladie rénale chronique (MRC) sous dialyse (US FDA ≥6 ans ; UE EMA Renvela couvre aussi la MRC non dialysée hyperphosphatémique). En géroscience, son intérêt est hors AMM et repose sur la séquestration luminale du phosphate, des acides biliaires et des produits avancés de glycation (AGEs) alimentaires, abaissant de manière reproductible le LDL-C (−20 à −30 mg/dL dans les essais) et modulant certains marqueurs inflammatoires et glycémiques.",
  "profile_en": "Non-absorbed cross-linked poly(allylamine) polymer (off-patent Rx generic), approved for hyperphosphatemia in CKD on dialysis (US FDA ≥6 years; EU EMA Renvela also includes hyperphosphatemic non-dialysis CKD). Geroscience interest is off-label and centers on luminal binding of phosphate, bile acids, and dietary advanced glycation end products (AGEs), consistently lowering LDL-C (~20–30 mg/dL across trials) and modulating select inflammatory and glycemic biomarkers without systemic absorption.",
  "dose_form_fr": "Formes sur ordonnance : comprimés pelliculés 800 mg et poudre pour suspension orale (carbonate de sévélamer, générique de Renvela ; sel chlorhydrate historique Renagel). Schémas observés dans les essais et l’AMM MRC (et non des recommandations personnelles) : 0,8 g à 1,6 g trois fois par jour aux repas, titrés par paliers de 0,8 g selon la phosphatémie dans la MRC ; 1,6 g TID dans les essais DKD (AGEs) et ANSWER (MRC non dialysée). Tout usage hors AMM est strictement déconseillé hors cadre médical ou essai clinique.",
  "dose_form_en": "Rx formulations: 800 mg film-coated tablets and powder for oral suspension (sevelamer carbonate, generic Renvela; legacy HCl salt Renagel). Regimens observed in trials and CKD labeling (strictly descriptive, NOT personal dosing advice): 0.8–1.6 g three times daily with meals, titrated by 0.8 g increments to serum phosphate in CKD; 1.6 g TID in the DKD AGEs and ANSWER non-dialysis CKD trials. Strong pill burden limits adherence (56% ≥80% in stage 3 CKD). Discuss exclusively with a physician; no self-medication.",
  "safety_fr": "Contre-indications : occlusion intestinale et hypersensibilité au sévélamer/excipients. Effets GI : constipation accrue vs placebo (RR 3,27 ; IC 95 % 1,38–7,74), dysphagie et rares lésions muqueuses GI sévères à cristaux (ulcères, hémorragies, perforations ; colectomie dans 22 % des cas publiés, mais cohorte USRDS HR 0,98 sans surrisque global). Hors MRC : risque d’hypophosphatémie et déplétion en vitamines D, E, K et folates. Interactions par chélation : ciprofloxacine (~−50 % ; espacer ≥2 h avant/6 h après), mycophénolate, lévothyroxine, tacrolimus/ciclosporine. Suivi : phosphatémie, calcémie, PTH, 25-OH-D, bicarbonates, eGFR, lipides, HbA1c, K+ et NFS/INR.",
  "safety_en": "Contraindications: bowel obstruction and hypersensitivity to sevelamer or excipients. GI risks: increased constipation vs placebo (RR 3.27; 95% CI 1.38–7.74), dysphagia, and rare severe crystal-induced GI mucosal injury (ulceration, bleeding, perforation; colectomy in 22% of published case reports, though USRDS cohort HR 0.98 showed no excess bleeding vs other binders). Non-CKD use risks hypophosphatemia and depletion of vitamins D, E, K and folate. Drug-binding interactions: ciprofloxacin (~50% lower bioavailability; separate ≥2 h before/6 h after), mycophenolate (≥2 h before), levothyroxine, and calcineurin inhibitors. Monitor phosphate, Ca2+, PTH, 25-OH-D, bicarbonate, eGFR, lipids, HbA1c, K+, and CBC/INR.",
  "human_evidence_fr": "Cochrane 2025 (134 études, n=20 913, certitude faible) : en dialyse vs chélateurs calciques, baisse de la mortalité toutes causes (RR 0,54 ; IC 95 % 0,32–0,93) et d’hypercalcémie (RR 0,30), mais vs placebo/soins usuels en MRC, aucun effet net sur la mortalité (RR 0,45 ; 0,13–1,53) ni sur la calcification coronaire. Essai DCOR (n=2 103 HD, 45 mois) : critère principal mortalité neutre (RR ajusté 0,92 ; P=0,40 ; sous-groupe ≥65 ans RR 0,77, P=0,02). MRC stade 3 (n=109, 40 sem.) : nul sur masse VG et VOP. ANSWER (n=49) : nul sur protéinurie, mais baisse CRP/LDL-C/HbA1c. DKD (n=117) : baisse des AGEs et hausse Nrf2/SIRT1. Obésité (2026, n=28, 4 sem.) : sensibilité insuline M +2,18 mg/kg·min et LDL-C −29,7 mg/dL. Aucun ECR de longévité chez l’adulte sain.",
  "human_evidence_en": "Cochrane 2025 (134 studies, n=20,913; low certainty): vs calcium binders in dialysis, lower all-cause mortality (RR 0.54; 95% CI 0.32–0.93) and hypercalcemia (RR 0.30); vs placebo/usual care in CKD, no clear reduction in mortality (RR 0.45; 0.13–1.53) or CAC score. DCOR RCT (n=2,103 HD, ≤45 mo): primary all-cause mortality null (adj. RR 0.92; P=0.40; ≥65 yr subgroup RR 0.77, P=0.02). Stage 3 CKD double-blind RCT (n=109, 40 wk): null on LV mass and PWV. ANSWER (n=49): null on proteinuria, lowered CRP, HbA1c, and LDL-C. DKD RCT (n=117): reduced AGEs, raised Nrf2/SIRT1/AGER1. Obesity clamp RCT (2026, n=28 completers, 4 wk): M +2.18 mg/kg·min and LDL-C −29.7 mg/dL. Zero healthy-aging outcome RCTs.",
  "pk_liver_fr": "Polymère hydrogel non biodégradable et non absorbé par voie systémique ; absence d’exposition plasmatique significative, donc aucun métabolisme hépatique (ni interaction CYP) et élimination fécale intégrale sous forme liée aux phosphates, acides biliaires et composés anioniques/AGEs. Aucun ajustement posologique lié à la clairance rénale ou hépatique. À noter : le sel historique chlorhydrate (Renagel) libère de l’HCl et favorise l’acidose métabolique, contrairement au carbonate de sévélamer (Renvela), tamponné et préférentiellement étudié dans les essais récents.",
  "pk_liver_en": "Non-biodegradable hydrogel polymer with negligible systemic gastrointestinal absorption, no hepatic or CYP450 metabolism, and complete fecal excretion bound to luminal phosphate, bile acids, and select anionic solutes/AGEs. No renal or hepatic dose adjustment is required for systemic clearance; pharmacologic action is strictly intraluminal (including modest bile-acid pool remodeling and lower FGF-19 in T2DM). Unlike legacy sevelamer hydrochloride (which releases HCl and can worsen metabolic acidosis), sevelamer carbonate acts as a buffered salt and is preferred in modern trials and CKD care.",
  "pmids": [
    "40576086",
    "18089452",
    "25710801",
    "31027883",
    "23599381",
    "42141362",
    "38555633",
    "39839182"
  ],
  "refs": [
    {
      "label": "Cochrane 2025 — Phosphate binders in CKD-MBD (PMID 40576086)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40576086/"
    },
    {
      "label": "DCOR RCT — Suki et al., J Ren Nutr 2008 (PMID 18089452)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18089452/"
    },
    {
      "label": "DKD AGEs/Nrf2/SIRT1 RCT — CJASN 2015 (PMID 25710801)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25710801/"
    },
    {
      "label": "Obesity insulin sensitivity RCT — Obesity 2026 (PMID 42141362)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42141362/"
    },
    {
      "label": "GI mucosal injury systematic review — 2024 (PMID 39839182)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39839182/"
    },
    {
      "label": "FDA Label — Sevelamer carbonate (Renvela, NDA 022127)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2014/022127s015lbl.pdf"
    }
  ]
}
```