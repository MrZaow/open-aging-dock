<!-- task_key=generics_evidence_audit:calcium_dobesilate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Calcium Dobesilate (`calcium_dobesilate`) — Translational Clinical Audit

**Verdict: TIER 3 (`tier: 3`) — Insufficient longevity evidence; disease-specific Rx vasoprotector only.**
*Doctor-discussion summary ONLY (`rx: true`). NO personal dosing or self-medication advice.*

## 1. Regulatory & Off-Label Status
- **Class**: Off-patent synthetic vasoprotector (calcium 2,5-dihydroxybenzenesulfonate; ATC `C05BX01`).
- **US FDA**: Not approved or commercially marketed.
- **EU / Global**: No centralized EMA approval; nationally authorized in select markets (Spain, Poland, Switzerland, Latin America, China) for chronic venous disease (CVD) and/or diabetic retinopathy (DR).
- **France (ANSM / BDPM)**: *Doxium* discontinued (effective Oct 15, 2026); historical HAS *SMR insuffisant*.
- **Longevity**: Off-label/unapproved globally for healthy aging or geroprotection.

## 2. Human Clinical Trials & Meta-Analyses
**Longevity / Hard Endpoints**: None. Zero human RCTs tested lifespan, mortality, MACE, frailty, or aging clocks.

- **DR — CALDIRET RCT (PMID 19376452, *Lancet* 2009)**: 40 centers, 11 countries; n=635 T2D patients with mild-to-moderate NPDR (1,500 mg/day vs placebo, 5 yr). **NEGATIVE primary endpoint**: CSME 86/324 vs 69/311 (5-yr probability 35% vs 28%; HR 1.32, 95% CI 0.96–1.81; p=0.0844). AEs (24% vs 29%) and deaths (3% vs 3%) were similar.
- **DR Surrogates / Add-On**: Zhang 2015 (PMID 25528255) reported pooled improvements in microaneurysms (RR 0.62), hemorrhages (RR 0.39), exudates (RR 0.31), and blood/plasma viscosity. Small 2025 studies noted OCT-A vessel-density gains (retrospective, 81 eyes, 1 g/day; PMID 40493602) and fewer ranibizumab injections in DME (4.73 vs 6.02 over 12 mo, n=90; PMID 40381058), without overturning CALDIRET.
- **CVD**: Ciapponi 2004 (PMID 15026869; 10 RCTs, n=778; 3 high-quality, n=608) found night-cramp NNT 8 (4–50), discomfort NNT 4 (3–7), and severe-CVD leg volume −7.2% vs −1.6%, with no difference between 1,000 vs 1,500 mg/day. A 2026 NMA (PMID 42529868; 51 RCTs, n=6,800) showed lower pain (RR 0.30, 0.14–0.64) and heaviness (RR 0.22, 0.08–0.63), but no ulcer-healing gain (unlike pentoxifylline, MPFF, or sulodexide). A 2026 appraisal (PMID 42066876) noted inconsistent evidence vs MPFF.
- **DKD**: Du 2022 (PMID 36160448; 42 RCTs, n=3,671) reported lower albuminuria, hs-CRP, cystatin C, Scr, and BUN. In a 3-mo RCT (n=100, 500 mg TID; PMID 30476916), albumin/protein and PTX3/MCP-1/hs-CRP/VEGF/ET-1 fell, while **cystatin C-based GFR stayed unchanged**—highlighting creatinine-assay confounding.

## 3. Observed Trial Regimens & PK (Informational Only)
Studied oral regimens: **1,000–1,500 mg/day** (typically 500 mg BID/TID) and single 0.5 g PK doses (PMIDs 37083730, 38226890). Food slows/reduces absorption (fasting vs fed Cmax ~12.6–13.6 vs ~6.7–7.3 µg/mL; AUC ~101.6 vs ~87.9 h·µg/mL). Plasma t1/2 ~5 h; ~50% excreted unchanged renally in 24 h and ~50% via feces; minimal hepatic metabolism.

## 4. Safety, Contraindications & Lab Monitoring Traps
- **Contraindications / Restrictions**: Hypersensitivity; caution in severe renal impairment/dialysis, pediatrics, 1st-trimester pregnancy, and lactation.
- **Agranulocytosis (Rare, Severe)**: Barcelona case-control (Ibáñez 2005, PMID 15851637; 78.73M person-years): **OR 77.84 (95% CI 4.50–1,346.20)**, fatality 7.0%, attributable incidence <1/million/yr (under-reporting, >30 d duration, age >60 discussed in PMID 12634984). **Urgent CBC/ANC and permanent stop** if fever, sore throat, chills, or oral/anogenital ulcers occur.
- **Lab Assay Interferences**:
  - *Enzymatic Creatinine (Sarcosine Oxidase)*: Strong **negative interference** (PMID 32653871; CuO correction PMID 39008715), falsely lowering creatinine and masking AKI/CKD. Use **cystatin C** or Jaffé method.
  - *Enzymatic Triglycerides*: Spiked-serum bias on Roche cobas c701 (PMID 41912417): **−8.96% at 16 µg/mL** and **−29.79% at 64 µg/mL** (TG 1.76 mmol/L).
- **Monitoring**: Baseline/symptom-triggered CBC; cystatin C eGFR, K+, albuminuria if diabetic/CKD; lipids (noting TG artifact); HbA1c if diabetic; review co-medications (finerenone cohort PMID 43109050 excluded CaD).

## 5. Bottom Line
Zero longevity evidence, negative 5-yr CALDIRET RCT, French discontinuation, rare agranulocytosis, and major negative creatinine/TG assay interference confine calcium dobesilate to physician-supervised symptomatic CVD (or niche microvascular) use where approved.

```json
{
  "id": "calcium_dobesilate",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Dobésilate de calcium",
  "name_en": "Calcium Dobesilate",
  "subtitle_fr": "Vasoprotecteur microvasculaire — aucune preuve de longévité ; CALDIRET négatif, risque d'agranulocytose et interférences analytiques",
  "subtitle_en": "Microvascular vasoprotector — no longevity evidence; negative CALDIRET trial, agranulocytosis signal & lab assay interference",
  "verdict_fr": "Niveau 3 (Preuve longévité insuffisante / usage ciblé uniquement)",
  "verdict_en": "Tier 3 (Insufficient longevity evidence / disease-specific Rx only)",
  "profile_fr": "Synthétique sur ordonnance (2,5-dihydroxybenzènesulfonate de calcium, ATC C05BX01), prescrit dans certains pays (Espagne, Suisse, Chine, Amérique latine) comme vasoprotecteur pour l'insuffisance veineuse chronique (IVC) et la rétinopathie diabétique (RD). Mécanismes proposés : baisse de la perméabilité capillaire, de la viscosité sanguine/plasmatique et des marqueurs inflammatoires/endothéliaux (PTX3, MCP-1, hs-CRP, VEGF). Non approuvé par la FDA ; Doxium arrêté en France (15 oct. 2026 ; SMR historique insuffisant). Hors AMM partout pour la longévité.",
  "profile_en": "Off-patent Rx synthetic vasoprotector (calcium 2,5-dihydroxybenzenesulfonate, ATC C05BX01) authorized nationally in select countries (e.g., Spain, Switzerland, China, Latin America) for chronic venous disease (CVD) and diabetic retinopathy (DR). Proposed actions include lowering capillary permeability, blood/plasma viscosity, and endothelial/inflammatory mediators (PTX3, MCP-1, hs-CRP, VEGF). Not FDA-approved; Doxium discontinued in France (Oct 15, 2026; historical SMR insufficient). Off-label/unapproved everywhere for healthy longevity.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement (aucun conseil de posologie personnelle ni d'automédication). Formes orales (gélules/comprimés 250 mg ou 500 mg) selon les pays. Schémas observés dans les essais : 1 500 mg/j (500 mg 3×/j) dans l'essai CALDIRET (5 ans) et l'ECR néphropathie diabétique de Zhou 2018 (3 mois) ; 1 000 ou 1 500 mg/j dans la méta-analyse IVC (Ciapponi 2004, sans différence d'effet entre les deux paliers) ; 1 000 mg/j dans une étude rétrospective OCT-A (2025) ; dose unique 0,5 g en PK. Toute prescription exige l'avis d'un médecin.",
  "dose_form_en": "Doctor-discussion summary ONLY (NOT personal dosing or self-medication advice). Marketed orally as 250 mg or 500 mg capsules/tablets in approving countries. Regimens observed in clinical trials: 1,500 mg/day (500 mg TID) in the 5-year CALDIRET RCT and Zhou 2018 DKD trial (3 months); 1,000 or 1,500 mg/day in the CVI meta-analysis (Ciapponi 2004, no efficacy difference between doses); 1,000 mg/day in a 2025 retrospective OCT-A cohort; single 0.5 g capsule in PK studies. Any use requires physician evaluation.",
  "safety_fr": "Contre-indication absolue : hypersensibilité au dobésilate de calcium ou excipients. Précautions/restrictions : insuffisance rénale sévère/dialyse, population pédiatrique, 1er trimestre de grossesse et allaitement (données insuffisantes). Signal hématologique majeur mais rare : agranulocytose (étude cas-témoins Barcelone : OR 77,84, IC95 % 4,50–1 346,20 ; mortalité communautaire 7,0 % ; risque attribuable <1/million/an). NFS urgente et arrêt immédiat en cas de fièvre, angine, frissons ou ulcérations buccales/anogénitales. Surveillance clinique : créatinine Jaffé ou cystatine C (PAS enzymatique seule), triglycérides, HbA1c, K+ et albumine urinaire selon le contexte.",
  "safety_en": "Contraindicated in hypersensitivity to calcium dobesilate or excipients. Restricted/cautioned in severe renal impairment/dialysis, pediatrics, 1st-trimester pregnancy, and lactation (insufficient data). Rare severe hematologic signal: agranulocytosis (Barcelona case-control OR 77.84, 95% CI 4.50–1,346.20; community case fatality 7.0%; attributable incidence <1/million/yr). Urgent CBC and permanent discontinuation if fever, sore throat, chills, or oral/anogenital ulcers develop. Monitor cystatin C (preferred) or Jaffé creatinine rather than enzymatic creatinine alone, plus TG, HbA1c, K+, and albuminuria when indicated.",
  "human_evidence_fr": "Zéro essai humain de longévité, mortalité globale ou fragilité. Essai pivot CALDIRET (Lancet 2009, n=635, 5 ans, 1 500 mg/j) : NÉGATIF sur l'œdème maculaire cliniquement significatif (35 % vs 28 % ; HR 1,32, IC95 % 0,96–1,81, p=0,084). Une méta-analyse RD antérieure (Zhang 2015) et un essai DME add-on ranibizumab (2025, n=90) suggèrent des gains microvasculaires. En IVC : Ciapponi 2004 (10 ECR, n=778 ; 3 de bonne qualité) rapporte NNT 8 (crampes) et 4 (inconfort) ; la NMA 2026 (51 ECR, n=6 800) trouve moins de douleur (RR 0,30) et lourdeur (RR 0,22), sans gain de cicatrisation d'ulcère. En néphropathie diabétique (Du 2022, 42 ECR, n=3 671) : baisses d'albuminurie/Scr/BUN mais fort biais potentiel d'interférence sur la créatinine.",
  "human_evidence_en": "Zero human trials on lifespan, all-cause mortality, or frailty. Landmark CALDIRET RCT (Lancet 2009, n=635, 5 yr, 1,500 mg/day): NEGATIVE for clinically significant macular edema (35% vs 28%; HR 1.32, 95% CI 0.96–1.81, p=0.084). Older DR meta-analysis (Zhang 2015) and a 2025 ranibizumab add-on DME study (n=90) report surrogate microvascular gains. In CVD, Ciapponi 2004 (10 RCTs, n=778; 3 high-quality) noted NNT 8 (cramps) and 4 (discomfort); a 2026 NMA (51 RCTs, n=6,800) found reduced pain (RR 0.30) and heaviness (RR 0.22) without ulcer-healing benefit. DKD meta-analysis (Du 2022, 42 RCTs, n=3,671) showed lower albuminuria/Scr/BUN, though enzymatic creatinine interference is a major confounder.",
  "pk_liver_fr": "Absorption orale rapide ; les aliments ralentissent et réduisent l'exposition (étude PK 0,5 g : Cmax à jeun ~12,6–13,6 µg/mL vs ~6,7–7,3 µg/mL postprandial ; AUC ~101,6 vs ~87,9 h·µg/mL). Demi-vie plasmatique ~5 h ; élimination surtout rénale (~50 % inchangé dans les urines en 24 h) et fécale. Métabolisme hépatique minimal (aucun signal notable d'hépatotoxicité documenté dans les données revues, vigilance si insuffisance rénale). Piège biologique critique : interférence négative majeure sur la créatinine enzymatique (sarcosine oxydase → eGFR faussement rassurant) et les triglycérides enzymatiques (biais jusqu'à -29,79 % à 64 µg/mL in vitro ; -8,96 % à 16 µg/mL).",
  "pk_liver_en": "Rapid oral absorption; food slows and reduces exposure (0.5 g PK crossover: fasting Cmax ~12.6–13.6 vs fed ~6.7–7.3 µg/mL; AUC ~101.6 vs ~87.9 h·µg/mL). Plasma half-life ~5 h; primarily excreted unchanged in urine (~50% within 24 h) and feces. Minimal hepatic metabolism (no prominent DILI signal identified in reviewed literature; accumulation risk requires caution in renal impairment). Critical lab-interference trap: strong negative interference in sarcosine oxidase enzymatic creatinine assays (causing falsely low creatinine/elevated eGFR) and enzymatic triglyceride assays (up to -29.79% bias spiked at 64 µg/mL; -8.96% at 16 µg/mL).",
  "pmids": [
    "19376452",
    "15026869",
    "42529868",
    "25528255",
    "36160448",
    "15851637",
    "32653871",
    "41912417"
  ],
  "refs": [
    {
      "label": "CALDIRET RCT — Haritoglou et al., Lancet 2009 (PMID 19376452)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19376452/"
    },
    {
      "label": "CVI Meta-Analysis — Ciapponi et al., Angiology 2004 (PMID 15026869)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15026869/"
    },
    {
      "label": "CVD Network Meta-Analysis — Phlebology 2026 (PMID 42529868)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42529868/"
    },
    {
      "label": "DKD Meta-Analysis — Du et al., Front Pharmacol 2022 (PMID 36160448)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36160448/"
    },
    {
      "label": "Agranulocytosis Surveillance — Ibáñez et al., Arch Intern Med 2005 (PMID 15851637)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15851637/"
    },
    {
      "label": "Creatinine Assay Interference — Zhang et al., Clin Chem Lab Med 2020 (PMID 32653871)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32653871/"
    }
  ]
}
```