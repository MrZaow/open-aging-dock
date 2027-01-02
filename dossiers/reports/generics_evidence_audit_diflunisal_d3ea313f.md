<!-- task_key=generics_evidence_audit:diflunisal | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Diflunisal

> **Doctor-Discussion Summary Only (Rx-only).** Not personal medical or dosing advice. Diflunisal is an off-patent salicylate NSAID with FDA Boxed Warnings.

## Verdict: `TIER_3` — Disease-Specific Niche Only; Unfavorable for General Longevity
Diflunisal stabilizes transthyretin (TTR) tetramers in vitro and clinically—making it relevant to age-associated ATTR amyloidosis—but has **zero RCTs in healthy aging, frailty, or lifespan**, and **serious NSAID toxicities** that preclude routine longevity prophylaxis. Targeted non-NSAID TTR stabilizers or gene silencers are generally preferred where accessible.

## Regulatory & Off-Label Status
- **US (FDA):** Approved solely for mild-to-moderate pain, osteoarthritis, and rheumatoid arthritis (DailyMed label). All ATTR and longevity uses are **off-label**.
- **EU (EMA):** Centralized marketing authorization granted **July 17, 2025** for **Attrogy** (diflunisal 250 mg film-coated tablets; Purpose Pharma International AB) for **hereditary ATTR (hATTR/ATTRv) amyloidosis in adults with stage 1 or 2 polyneuropathy**—**not** approved for ATTR cardiomyopathy (ATTR-CM) or aging.

## Landmark Human Clinical Evidence
1. **ATTRv-PN RCT (Berk et al., *JAMA* 2013; PMID `24368466`, NCT00294671):** Double-blind, placebo-controlled, 2-year trial (n=130; 64 diflunisal, 66 placebo). Observed trial regimen: **250 mg orally twice daily**. Using multiple imputation due to attrition, NIS+7 progressed by +8.7 pts (diflunisal) vs +25.0 pts (placebo), a **16.3-pt difference** (95% CI 8.1–24.5; p<0.001). SF-36 physical (+1.5 vs −4.9; p<0.001) and mental (+3.7 vs −1.1; p=0.02) scores were preserved; stability (<2-pt rise) occurred in 29.7% vs 9.4% (p=0.007).
2. **ATTRv-PN Network Meta-Analysis (Duarte et al., *Eur J Neurol* 2026; PMID `42266139`):** Bayesian NMA (6 RCTs, n=989). Gene silencers **vutrisiran** (SMD −1.66) and **patisiran** (SMD −1.56) outperformed diflunisal indirectly on mNIS+7 (very low-to-moderate certainty; no head-to-head trials; Norfolk-QoL-DN unavailable for diflunisal).
3. **ATTR-CA Meta-Analysis (Huang et al., *Egypt Heart J* 2025; PMID `40067567`):** 12 studies (n=539, mean age 70 yr, ~12-mo follow-up; no placebo RCTs). Serum TTR rose (MD +9.34 mg/dL, p=0.02) and mortality was 77% lower vs controls (95% CI 58–87%, I²=34%, p<0.001), **but selection bias is substantial**—in Lohrmann et al. (*J Card Fail* 2020; PMID `31805416`, n=81), treated patients were younger (68 vs 77 yr) with lower BNP (249 vs 545 pg/mL) and creatinine. No significant baseline-to-follow-up change in BNP, troponin I, LVEF, GLS, IVSD, PWD, or E wave.
4. **Long-Term ATTR Cohort (Sekijima et al., *Amyloid* 2015; PMID `26017328`, n=40, 2–116 mo):** Sustained TTR stabilization and preserved wall thickness/EF past 24 mo, with discontinuations for renal decline and thrombocytopenia.
5. **Exploratory Neuro/Tau Signal (*Cell* 2021; PMID `33852912`):** Preclinical TBI/tau acetylation plus observational human data linking salsalate/diflunisal exposure to lower AD/TBI incidence—confounded and hypothesis-generating only. Notably, a PK study detected no diflunisal in CSF (<0.01 mg/L, n=28; PMID `2029803`).

## Safety, Contraindications & Lab Monitoring
- **FDA Boxed Warnings (NSAID Class):** Serious/fatal **CV thrombotic events (MI, stroke)** and **GI bleeding, ulceration, or perforation** without warning (higher risk in older adults). NSAIDs roughly **double heart failure hospitalizations** (FDA label).
- **Contraindications:** Hypersensitivity; asthma/urticaria/allergic reactions to aspirin or NSAIDs; **CABG surgery setting**. Extreme caution/avoidance in advanced CKD, active ulcer disease, bleeding disorders, or decompensated HF.
- **Discontinuations in ATTR-CA (PMID `40067567`):** Pooled rate **24%** (95% CI 15–36%, I²=72%): renal impairment (21%), GI events (13%), bleeding (6%), fluid retention (6%); significant drops in **eGFR (MD −5.55)**, **hemoglobin (MD −0.32)**, and **platelets (MD −11.61)** (p<0.01).
- **Key Interactions (FDA Label):** ACEi/ARBs (reduced antihypertensive effect, AKI risk); anticoagulants/antiplatelets (bleeding); **acetaminophen (~50% higher plasma levels)**.
- **Monitoring to Discuss With Physician:** Baseline and periodic **eGFR/creatinine, K+, CBC (Hb, platelets), AST/ALT** (borderline ≤15%, ≥3× ULN ~1%), **BP, weight/edema**, and GI vigilance (lipids/HbA1c are not primary targets).

## Pharmacokinetics & Hepatic/Renal Disposition
Oral absorption is rapid/complete (Tmax 2–3 h), **>99% protein-bound**, half-life **8–12 h**, **nonlinear saturation** above 200 µmol/L (doubles half-life). Eliminated ~90% renally as **phenolic and acyl glucuronides**; not converted to salicylic acid. Glucuronide AUC(0–96 h) **quadruples in renal failure** (PMID `2721541`); in cirrhosis, **unbound fraction rises (0.147% vs 0.089%)** while unbound glucuronidation clearance falls **~38%** (PMID `1606992`).

```json
{
  "id": "diflunisal",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Diflunisal",
  "name_en": "Diflunisal",
  "subtitle_fr": "AINS salicylé stabilisateur de la transthyrétine (ATTR) — Hors AMM longévité",
  "subtitle_en": "Salicylate NSAID transthyretin (TTR) stabilizer — Off-label for longevity",
  "verdict_fr": "Tier 3 — Preuve solide dans l'ATTRv-PN uniquement ; balance défavorable en longévité générale (risques AINS).",
  "verdict_en": "Tier 3 — Strong RCT evidence in ATTRv-PN only; unfavorable risk-benefit for general longevity (NSAID toxicity).",
  "profile_fr": "Dérivé difluorophényl de l'acide salicylique (AINS, inhibiteur de la synthèse des prostaglandines), générique hors brevet indiqué par la FDA dans la douleur légère à modérée, l'arthrose et la polyarthrite rhumatoïde. En gérontoscience, il suscite l'intérêt comme stabilisateur cinétique des tétramères de la transthyrétine (TTR), ciblant l'amylose ATTR liée à l'âge (forme sauvage cardiaque ou héréditaire). Une activité inhibitrice de CBP/p300 (acétylation de tau) reste exploratoire et préclinique. Aucune preuve de prolongation de la vie en bonne santé chez l'humain sain. Document destiné uniquement à la discussion médicale (Rx).",
  "profile_en": "Off-patent difluorophenyl derivative of salicylic acid (NSAID, prostaglandin synthetase inhibitor), FDA-approved for mild-to-moderate pain, osteoarthritis, and rheumatoid arthritis. In geroscience, it draws attention as a kinetic stabilizer of transthyretin (TTR) tetramers targeting age-associated ATTR amyloidosis (wild-type cardiac or hereditary). Preclinical CBP/p300 inhibition (tau acetylation) remains exploratory. There is no evidence of healthspan or lifespan extension in healthy humans. Strictly for physician-patient discussion (Rx only).",
  "dose_form_fr": "Résumé strictement observationnel (aucun conseil posologique personnel). Dans l'essai pivot ATTRv-PN (Berk et al., JAMA 2013 ; NCT00294671) et la majorité des cohortes ATTR cardiaques, le schéma étudié était 250 mg par voie orale deux fois par jour (500 mg/j) sous surveillance spécialisée. Des réductions de dose ont été rapportées en cas d'altération rénale (clairance créatinine réduite). Aux États-Unis, l'usage ATTR est hors AMM (non approuvé par la FDA). Dans l'UE, Attrogy (comprimés pelliculés 250 mg) dispose d'une AMM centralisée depuis le 17 juillet 2025 uniquement pour l'amylose ATTRh avec polyneuropathie de stade 1 ou 2 (pas pour l'ATTR cardiaque ni le vieillissement). Toute prescription relève exclusivement d'un médecin spécialiste.",
  "dose_form_en": "Strictly observational trial summary (not personal dosing advice). In the landmark ATTRv-PN RCT (Berk et al., JAMA 2013; NCT00294671) and most ATTR cardiac cohorts, the studied regimen was 250 mg orally twice daily (500 mg/day) under specialist supervision, with dose reductions reported when renal clearance declined. In the US, all ATTR use is off-label (FDA-approved only for pain/arthritis). In the EU, Attrogy (diflunisal 250 mg film-coated tablets) received centralized marketing authorization on July 17, 2025 solely for hereditary ATTR amyloidosis with stage 1 or 2 polyneuropathy—not for ATTR cardiomyopathy or aging. Any prescribing decision requires a physician.",
  "safety_fr": "Avertissements encadrés FDA (AINS) : événements thrombotiques CV graves (infarctus, AVC, fatals) et ulcère, saignement ou perforation GI sans signe annonciateur, accrus chez le sujet âgé ; hospitalisations pour insuffisance cardiaque ~2× plus fréquentes (méta-analyse citée sur la notice FDA). Contre-indications : hypersensibilité, asthme/urticaire/allergie à l'aspirine ou aux AINS, pontage coronarien (CABG). Méta-analyse ATTR-CA 2025 (PMID 40067567) : 24 % d'arrêts (IC 95 % 15-36 %) pour atteinte rénale (21 %), GI (13 %), saignement (6 %) ou rétention hydrique (6 %) ; baisse de DFGe (-5,55), Hb (-0,32) et plaquettes (-11,61 ; p<0,01). Suivi médical : créatinine/DFGe, K+, NFS (Hb, plaquettes), ASAT/ALAT, PA, poids/œdèmes, signes GI (lipides/HbA1c non ciblés). Interactions : IEC/ARA2 (IRA), anticoagulants/antiagrégants, paracétamol (+50 % des taux plasmatiques).",
  "safety_en": "FDA Boxed Warnings (NSAID class): fatal CV thrombotic events (MI, stroke) and serious GI bleeding, ulceration, or perforation without warning, heightened in older adults; heart failure hospitalizations ~2x in meta-analyses cited on the FDA label. Contraindications: hypersensitivity, aspirin/NSAID-induced asthma/urticaria/allergic reactions, and CABG surgery setting. 2025 ATTR-CA meta-analysis (PMID 40067567): 24% pooled discontinuation (95% CI 15-36%) from renal impairment (21%), GI events (13%), bleeding (6%), and fluid retention (6%), with drops in eGFR (-5.55), Hb (-0.32), and platelets (-11.61; p<0.01). Monitoring: eGFR/creatinine, K+, CBC (Hb, platelets), AST/ALT, BP, weight/edema, GI symptoms (lipids/HbA1c not primary targets). Interactions: ACEi/ARB (AKI risk), anticoagulants/antiplatelets, acetaminophen (~50% higher plasma levels).",
  "human_evidence_fr": "Aucun ECR en vieillissement sain ou longévité. Dans l'ATTRv-PN, Berk et al. (JAMA 2013, PMID 24368466, n=130, 2 ans, 250 mg×2/j vs placebo) ont freiné NIS+7 (+8,7 vs +25,0 pts ; diff. 16,3, IC 95 % 8,1-24,5, p<0,001), préservé SF-36 physique (p<0,001) et mental (p=0,02) et stabilisé 29,7 % vs 9,4 % des patients (p=0,007). La NMA 2026 (PMID 42266139, 6 ECR, n=989) suggère une efficacité supérieure du vutrisiran et du patisiran en comparaison indirecte (certitude très faible à modérée). Dans l'ATTR cardiaque (sans ECR placebo), la méta-analyse 2025 (PMID 40067567, 12 études, n=539, ~12 mois) note +9,34 mg/dL de TTR (p=0,02) et -77 % de mortalité (p<0,001 ; biais de sélection probable, cohortes PMID 31805416 et 26017328), sans amélioration significative de BNP, troponine I, FEVG ou GLS. Le signal Alzheimer/TC (PMID 33852912) reste observationnel.",
  "human_evidence_en": "No RCTs in healthy aging or longevity. In ATTRv-PN, Berk et al. (JAMA 2013, PMID 24368466; n=130, 2 yr, 250 mg BID vs placebo) slowed NIS+7 (+8.7 vs +25.0 pts; diff. 16.3, 95% CI 8.1-24.5, p<0.001), preserved SF-36 physical (p<0.001) and mental (p=0.02) scores, and stabilized 29.7% vs 9.4% (p=0.007). The 2026 NMA (PMID 42266139; 6 RCTs, n=989) suggests vutrisiran and patisiran outperform diflunisal indirectly (very low-to-moderate certainty). In ATTR-CA (no placebo RCT), the 2025 meta-analysis (PMID 40067567; 12 studies, n=539, ~12 mo) reported +9.34 mg/dL serum TTR (p=0.02) and 77% lower mortality (p<0.001; confounded by selection bias, cohorts PMID 31805416, 26017328), with no significant changes in BNP, troponin I, LVEF, or GLS. AD/TBI signals (PMID 33852912) are observational only.",
  "pk_liver_fr": "Absorption orale rapide et complète (Tmax 2-3 h), sans conversion en acide salicylique. Liaison protéique >99 %. Demi-vie 8-12 h (3-4× le salicylate). Cinétique non linéaire : au-delà de 200 µmol/L, la saturation partielle de la conjugaison double la demi-vie (équilibre en plusieurs jours). Élimination urinaire ~90 % sous forme de deux glucuroconjugués solubles (phénolique et acyl) ; excrétion fécale minime. En insuffisance rénale, la clairance baisse et l'ASC (0-96 h) des glucuronides quadruple (PMID 2721541). Dans la cirrhose (PMID 1606992), la fraction libre augmente (0,147 % vs 0,089 %) et les clairances libres par glucuroconjugaison phénolique et acyl chutent de ~38 %. Hépatique : ASAT/ALAT limites ≤15 %, ≥3×LSN chez ~1 % des utilisateurs d'AINS, rares atteintes graves.",
  "pk_liver_en": "Rapid, complete oral absorption (Tmax 2-3 h); not metabolized to salicylic acid. Plasma protein binding exceeds 99%. Terminal half-life is 8-12 h (3-4× longer than salicylic acid). Nonlinear pharmacokinetics: above 200 µmol/L, partial saturation of conjugation doubles half-life, requiring several days to reach steady state. Eliminated ~90% in urine as two soluble glucuronide conjugates (phenolic and acyl); minimal fecal excretion. In renal impairment, total clearance drops and glucuronide AUC quadruples (PMID 2721541). In cirrhosis (PMID 1606992), unbound fraction rises (0.147% vs 0.089%) while unbound clearance via both phenolic and acyl glucuronidation falls by ~38%. Hepatic safety: borderline AST/ALT elevations occur in up to 15% of NSAID users (~1% ≥3× ULN); rare severe hepatotoxicity occurs.",
  "pmids": [
    "24368466",
    "40067567",
    "42266139",
    "26017328",
    "31805416",
    "2721541",
    "1606992",
    "33852912"
  ],
  "refs": [
    {
      "label": "Berk et al., JAMA 2013 — Diflunisal FAP RCT (PMID 24368466)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24368466/"
    },
    {
      "label": "Huang et al., Egypt Heart J 2025 — ATTR-CA Meta-Analysis (PMID 40067567)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40067567/"
    },
    {
      "label": "Duarte et al., Eur J Neurol 2026 — ATTRv-PN NMA (PMID 42266139)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42266139/"
    },
    {
      "label": "FDA DailyMed — Diflunisal Tablets Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2043bab8-87c9-45ce-88c7-383f0d4c4b64"
    },
    {
      "label": "EMA EPAR — Attrogy (diflunisal, EU approval 2025)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/attrogy"
    },
    {
      "label": "ClinicalTrials.gov — NCT00294671 (Diflunisal FAP Trial)",
      "url": "https://clinicaltrials.gov/study/NCT00294671"
    }
  ]
}
```