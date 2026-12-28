<!-- task_key=generics_evidence_audit:tirzepatide | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## 1. Executive Verdict — TIER_2 (Rx-Only, On-Patent)

Tirzepatide is a once-weekly dual GIP/GLP-1 receptor agonist (Mounjaro for type 2 diabetes [T2D]; Zepbound for chronic weight management). **Regulatory note:** unlike classic off-patent longevity generics, tirzepatide remains **on-patent** (primary US compound patent through May 2036; EU through 2037) and strictly **prescription-only**. This audit is a **physician-discussion evidence summary only**—never personal dosing or self-medication advice.

It merits **TIER_2** rather than TIER_1 for general longevity because:
- It delivers robust, replicated morbidity and metabolic efficacy in **indication-specific** populations (T2D, obesity/prediabetes, HFpEF, OSA, MASH).
- In **SURPASS-CVOT** (NCT04255433), it proved **noninferior—not superior—**to dulaglutide 1.5 mg for primary 3-point MACE (*P*=0.09 for superiority).
- Unlike semaglutide or SGLT2 inhibitors, it lacks a placebo-controlled MACE superiority CVOT, a dedicated CKD hard-endpoint trial, or any trial in healthy normometabolic adults for aging or lifespan.

## 2. Hard Clinical Endpoints vs. Surrogate Biomarkers

| Trial / Meta-Analysis | PMID | Population & Design | Verified Outcome |
| :--- | :--- | :--- | :--- |
| **SURPASS-CVOT** (*NEJM* 2025) | `41406444` | 13,165 mITT, T2D+ASCVD vs dulaglutide 1.5 mg | MACE-3: 12.2% vs 13.1% (HR 0.92, 95.3% CI 0.83–1.01; *P*=0.003 NI, *P*=0.09 sup). Secondary all-cause death: 8.6% vs 10.2% (HR 0.84, 0.75–0.94; exploratory, mainly non-CV). |
| **SUMMIT** (*NEJM* 2025) | `39555826` | 731, HFpEF (LVEF ≥50%)+BMI ≥30, 104 wk | CV death/worsening HF: 9.9% vs 15.3% (HR 0.62, 0.41–0.95; *P*=0.026). Driven by worsening HF (HR 0.54); CV death 8 vs 5 (HR 1.58). KCCQ-CSS +6.9 pts (*P*<0.001). |
| **SURMOUNT-1 3-yr** (*NEJM* 2025) | `39536238` | 1,032, obesity+prediabetes, 176 wk + 17 wk off | Weight −12.3/−18.7/−19.7% vs −1.3%. T2D onset: 1.3% vs 13.3% (HR 0.07; *P*<0.001); off-tx: 2.4% vs 13.7% (HR 0.12). |
| **Spiazzi et al.** (*DRCP* 2026) | `42442557` | 22 RCTs, n=29,023 (≥24 wk, fixed-effects) | MACE OR 0.87 (0.79–0.94; −2.8%/mg). All-cause death OR 0.84 (0.75–0.93). Individual MACE/HF components NS. |
| **SURMOUNT-1 72-wk** (*NEJM* 2022) | `35658024` | 2,539, obesity w/o T2D, 72 wk | Weight −15.0/−19.5/−20.9% vs −3.1%; ≥20% loss in 50%/57% (10/15 mg) vs 3%. |
| **SURPASS-2** (*NEJM* 2021) | `34170647` | 1,879, T2D, 40 wk vs semaglutide 1 mg | HbA1c −2.01/−2.24/−2.30 vs −1.86 pp; weight diff −1.9/−3.6/−5.5 kg (*P*<0.001). |
| **SURMOUNT-OSA** (*NEJM* 2024) | `38912654` | 2 RCTs, mod–severe OSA+obesity, 52 wk | AHI diff −20.0 (no PAP) and −23.8/h (w/ PAP), *P*<0.001; hsCRP & SBP improved. |
| **SYNERGY-NASH** (*NEJM* 2024) | `38856224` | Phase 2b, MASH F2–F3, 52 wk (157 biopsies) | MASH resolution 44/56/62% vs 10% (*P*<0.001); ≥1-stage fibrosis improvement 55/51/51% vs 30%. |

*Cognition, frailty & cancer:* No definitive human RCT proves neuroprotection, dementia prevention, or lower cancer risk. Weight loss comprises ~25% lean mass (~75% fat mass in the SURMOUNT-1 DXA substudy), warranting sarcopenia vigilance and resistance-exercise counseling in older adults.

## 3. Trial Regimens, Off-Label Status & Monitoring

Phase 3 trials initiated low once-weekly subcutaneous doses and titrated every 4 weeks up to 5, 10, or 15 mg weekly as tolerated (observed protocols only—not dosing advice). Use for aging/longevity in healthy adults is **off-label**.

- **Boxed warning / contraindications:** Rodent thyroid C-cell tumors; contraindicated in personal/family history of MTC or MEN 2; severe hypersensitivity.
- **Key risks:** GI events during escalation (dehydration/AKI risk), acute pancreatitis, gallbladder disease, hypoglycemia with insulin/sulfonylureas, diabetic retinopathy vigilance, lean-mass loss.
- **Monitoring:** HbA1c, fasting glucose, lipids, eGFR/creatinine, electrolytes/K+ (if GI losses), ALT/AST, BP/HR, lean mass/strength, thyroid symptoms, retinopathy checks in T2D; amylase/lipase if abdominal pain occurs.

## 4. Pharmacokinetics & Interactions

Bioavailability ~80%, Tmax 8–72 h, 99% albumin-bound, terminal half-life ~5 days (~116–120 h). Cleared by proteolytic cleavage, C20 fatty diacid beta-oxidation, and amide hydrolysis. Renal (incl. ESRD) and hepatic (Child-Pugh A–C) impairment do not alter PK (no dose adjustment; monitor eGFR if severe GI losses). Low CYP/transporter interaction potential, but **delayed gastric emptying** slows oral drug absorption (strongest after dose 1): use non-oral or backup contraception for 4 weeks after initiation and each escalation, and monitor narrow-therapeutic-index oral drugs (e.g., warfarin).

```json
{
  "id": "tirzepatide",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Tirzépatide",
  "name_en": "Tirzepatide",
  "subtitle_fr": "Double agoniste GIP/GLP-1 sur ordonnance (encore breveté) : preuves cardiométaboliques solides, hors AMM longévité",
  "subtitle_en": "Rx-only dual GIP/GLP-1 agonist (still on-patent): strong cardiometabolic RCT data, off-label for longevity",
  "verdict_fr": "Niveau 2 (Rx uniquement, toujours sous brevet jusqu’en 2036–2037 — pas encore générique). Efficacité randomisée majeure dans des populations ciblées (diabète de type 2, obésité/prédiabète, ICFEp avec obésité, apnée du sommeil, MASH), et non-infériorité cardiovasculaire face au dulaglutide dans SURPASS-CVOT (supériorité non atteinte, P=0,09). Aucun essai de longévité chez l’adulte sain normométabolique : à discuter exclusivement avec un médecin pour les indications validées.",
  "verdict_en": "Tier 2 (Rx-only, still on-patent through 2036–2037 — not yet a generic). Strong indication-specific RCT efficacy across type 2 diabetes, obesity/prediabetes, HFpEF with obesity, OSA, and MASH, plus cardiovascular noninferiority versus dulaglutide in SURPASS-CVOT (superiority not met, P=0.09). No healthy-adult longevity RCTs exist; discuss strictly with a physician for approved cardiometabolic indications rather than anti-aging use.",
  "profile_fr": "Double agoniste synthétique des récepteurs du GIP et du GLP-1 (Mounjaro, Zepbound) conçu pour un profil hebdomadaire sous-cutané. Améliore fortement le contrôle glycémique, l’adiposité viscérale, la pression artérielle, la hsCRP et la stéatohépatite métabolique. Contrairement aux molécules génériques hors brevet, le tirzépatide reste protégé par brevets (2036 US, 2037 UE), ce qui limite l’accès et génère des coûts élevés. Son profil gériatrique exige une vigilance particulière vis-à-vis de la perte de masse maigre.",
  "profile_en": "Synthetic once-weekly subcutaneous dual GIP and GLP-1 receptor agonist (Mounjaro, Zepbound) targeting incretin pathways to improve glycemic control, visceral adiposity, blood pressure, hsCRP, and metabolic liver inflammation. Unlike off-patent repurposed generics, tirzepatide remains patent-protected (US 2036, EU 2037), creating cost and access barriers. In older or frail adults, substantial weight loss requires careful attention to preserving skeletal muscle mass and nutritional adequacy.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucun conseil de posologie personnelle) : injection sous-cutanée hebdomadaire débutant à faible palier avec escalade progressive toutes les 4 semaines jusqu’à 5 mg, 10 mg ou 15 mg/semaine selon tolérance dans SURPASS-2, SURMOUNT-1, SUMMIT et SURPASS-CVOT (10 ou 15 mg dose maximale tolérée dans SURMOUNT-OSA). Statut sur ordonnance stricte ; ne jamais initier ni adapter en automédication.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; not personal dosing advice): once-weekly subcutaneous injection initiated at a low starting step and escalated stepwise every 4 weeks up to 5 mg, 10 mg, or 15 mg weekly as tolerated in SURPASS-2, SURMOUNT-1, SUMMIT, and SURPASS-CVOT (10 or 15 mg maximum tolerated dose in SURMOUNT-OSA). Strictly prescription-only; never self-initiate, compound, or adjust without medical supervision.",
  "safety_fr": "Usage longévité/vieillissement strictement HORS AMM chez l’adulte sain. Encadré d’alerte FDA : tumeurs thyroïdiennes à cellules C chez le rongeur ; contre-indiqué en cas d’antécédent personnel/familial de carcinome médullaire de la thyroïde (CMT) ou NEM 2. Effets fréquents : nausées, vomissements, diarrhée (risque de déshydratation/IRA), pancréatite aiguë, lithiase biliaire, hypoglycémie si associé à insuline/sulfamides, vigilance rétinopathie diabétique et perte de masse maigre (~25 % du poids perdu en DXA). Suivi biologique/clinique recommandé : HbA1c, glycémie, bilan lipidique, DFGe/créatinine, ionogramme/K+ (pertes digestives), ALAT/ASAT, pression artérielle, fréquence cardiaque, composition corporelle/force musculaire, lipase si douleur abdominale et symptômes thyroïdiens.",
  "safety_en": "Longevity/anti-aging use in healthy adults is strictly OFF-LABEL. FDA boxed warning: rodent thyroid C-cell tumors; contraindicated in personal or family history of medullary thyroid carcinoma (MTC) or MEN 2. Key risks: GI adverse events (escalation phase, dehydration/AKI risk), acute pancreatitis, gallbladder disease (cholelithiasis/cholecystitis), hypoglycemia with insulin/sulfonylureas, diabetic retinopathy vigilance, and lean mass loss (~25% of weight lost on DXA). Recommended monitoring: HbA1c, fasting glucose, lipids, eGFR/creatinine, electrolytes/K+ (if severe GI losses), ALT/AST, blood pressure, heart rate, lean mass/strength in older adults, thyroid symptoms, and amylase/lipase if abdominal pain develops.",
  "human_evidence_fr": "SURPASS-CVOT (NEJM 2025, n=13 165 DT2+MCVAS) : non-infériorité vs dulaglutide 1,5 mg sur MACE-3 (12,2 % vs 13,1 % ; HR 0,92 [0,83–1,01] ; P=0,003 NI, P=0,09 supériorité) ; mortalité toutes causes secondaire exploratoire 8,6 % vs 10,2 % (HR 0,84 [0,75–0,94]). SUMMIT (NEJM 2025, n=731 ICFEp+obésité) : décès CV/aggravation IC HR 0,62 [0,41–0,95] (porté par aggravation IC HR 0,54 ; décès CV 8 vs 5, HR 1,58) et KCCQ-CSS +6,9 pts. SURMOUNT-1 à 3 ans (NEJM 2025, n=1 032 prédiabète) : −19,7 % poids (15 mg) et incidence DT2 1,3 % vs 13,3 % (HR 0,07). Méta-analyse Spiazzi 2026 (22 ECR, n=29 023) : MACE OR 0,87 [0,79–0,94], mortalité toutes causes OR 0,84 [0,75–0,93] (composantes isolées NS). SURMOUNT-OSA (IAH −20,0/−23,8/h), SYNERGY-NASH (résolution MASH 44–62 % vs 10 %).",
  "human_evidence_en": "SURPASS-CVOT (NEJM 2025, n=13,165 T2D+ASCVD): noninferior to dulaglutide 1.5 mg for MACE-3 (12.2% vs 13.1%; HR 0.92 [95.3% CI 0.83–1.01]; P=0.003 NI, P=0.09 sup); exploratory secondary all-cause death 8.6% vs 10.2% (HR 0.84 [0.75–0.94]). SUMMIT (NEJM 2025, n=731 HFpEF+obesity): CV death/worsening HF HR 0.62 [0.41–0.95] (driven by worsening HF HR 0.54; CV death 8 vs 5, HR 1.58); KCCQ-CSS +6.9 pts. SURMOUNT-1 3-year (NEJM 2025, n=1,032 prediabetes): −19.7% weight (15 mg) and incident T2D 1.3% vs 13.3% (HR 0.07). Spiazzi 2026 meta-analysis (22 RCTs, n=29,023): MACE OR 0.87 [0.79–0.94] and all-cause mortality OR 0.84 [0.75–0.93] (individual components NS). SURMOUNT-OSA (AHI −20.0/−23.8/h); SYNERGY-NASH (MASH resolution 44–62% vs 10%).",
  "pk_liver_fr": "Biodisponibilité SC ~80 %, Tmax 8–72 h, volume de distribution ~10,3 L, liaison à l’albumine 99 %. Demi-vie terminale ~5 jours (~116–120 h) autorisant une administration hebdomadaire. Métabolisme par clivage protéolytique, bêta-oxydation de la chaîne diacide C20 et hydrolyse d’amide (pas de clairance hépatique CYP majeure). Aucun ajustement posologique ni impact PK cliniquement pertinent en cas d’insuffisance rénale (y compris terminale) ou hépatique (Child-Pugh A à C), mais surveiller la fonction rénale lors de troubles digestifs sévères. Faible potentiel d’interaction CYP/transporteurs. Attention majeure : le ralentissement de la vidange gastrique (maximal après 1re dose) réduit l’absorption de médicaments oraux (contraceptifs hormonaux : méthode barrière/non orale pendant 4 semaines après initiation et chaque palier ; prudence warfarine/marge thérapeutique étroite).",
  "pk_liver_en": "SC bioavailability ~80%, Tmax 8–72 h, steady-state volume ~10.3 L, 99% albumin-bound. Mean terminal half-life ~5 days (~116–120 h), enabling once-weekly dosing. Cleared via proteolytic cleavage, C20 fatty diacid beta-oxidation, and amide hydrolysis rather than major CYP metabolism. Renal impairment (including ESRD) and hepatic impairment (Child-Pugh A–C) do not meaningfully alter exposure, so no dose adjustment is required—though renal function must be monitored if severe GI fluid losses occur. Low in vitro CYP/transporter inhibition or induction potential. Major interaction mechanism: delayed gastric emptying (greatest after the first dose) alters oral drug absorption; use non-oral or backup contraception for 4 weeks after initiation and each escalation, and monitor narrow-therapeutic-index oral drugs (e.g., warfarin).",
  "pmids": [
    "41406444",
    "39555826",
    "39536238",
    "42442557",
    "35658024",
    "34170647",
    "38912654",
    "38856224"
  ],
  "refs": [
    {
      "label": "SURPASS-CVOT (NEJM 2025) — Tirzepatide vs dulaglutide in T2D & ASCVD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41406444/"
    },
    {
      "label": "SUMMIT (NEJM 2025) — Tirzepatide in HFpEF and obesity",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39555826/"
    },
    {
      "label": "SURMOUNT-1 3-year (NEJM 2025) — Obesity & T2D prevention",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39536238/"
    },
    {
      "label": "Spiazzi et al. (DRCP 2026) — CV outcomes & mortality meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42442557/"
    },
    {
      "label": "FDA Drugs@FDA — Mounjaro (NDA 215863) & Zepbound (NDA 215866)",
      "url": "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=basicSearch.process"
    },
    {
      "label": "EMA EPAR — Mounjaro (tirzepatide) product information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/mounjaro"
    }
  ]
}
```