<!-- task_key=generics_evidence_audit:zafirlukast | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Translational Evidence Audit: Zafirlukast (Off-Patent Rx LTRA)

**Doctor-discussion summary ONLY (`rx: true`).** Not personal dosing or self-medication advice. Off-label longevity use lacks human clinical evidence.

## Verdict: TIER_4 (Unfavorable Risk-Benefit for Longevity)

Zafirlukast (off-patent CysLT1R antagonist, FDA-approved for chronic asthma) has **zero human RCTs** in longevity, healthspan, senescence, fibrosis, or Alzheimer disease. Even in asthma it is inferior to inhaled corticosteroids (ICS), while liver failure risk and elevated geriatric exposure make repurposing unfavorable.

## 1. Human Clinical Trial & Observational Evidence

- **Longevity / Aging / Cognition:** Zero human RCTs for mortality, frailty, senescence, organ fibrosis, or dementia (unlike montelukast cognitive trials).
- **Asthma Meta-Analysis (Chen 2014, PMID 24936302):** 12 adult RCTs. First-line vs placebo modestly cut exacerbations (OR 0.68, 95% CI 0.45-1.00), not steroid-requiring ones (OR 0.76, 0.45-1.29). It was **inferior to ICS** on exacerbations (OR 2.11, 1.35-3.30) and steroid-requiring ones (OR 3.71, 1.82-7.59). Add-on vs placebo was null (OR 0.99, 0.54-1.81; ED visits OR 0.72, 0.18-2.99).
- **Pooled 13-Week RCTs (Kemp 1999, PMID 10027429; Tashkin 1999, PMID 9949315):** Four trials (20 mg BID) improved lung function and symptoms in mild-moderate asthma (n=879 vs 605; lower treatment failure, p<0.003) and a steroid-naive severe subset (n=261; p<0.05). Duration was too brief to detect rare liver failure.
- **Switch RCT (Kim 2000, PMID 11101185):** Over 6 weeks, switching low-dose ICS patients to zafirlukast 20 mg BID (n=216) worsened control vs fluticasone 88 mcg BID (n=221): FEV1 +0.03 vs +0.22 L (p<0.001), exacerbations 14 vs 5 (p=0.035), more lack-of-efficacy withdrawals (p<0.001).
- **Perioperative Renal Cohort (Zapata-Pena 2026, PMID 42777276):** Retrospective cohort of 45,751 oncologic surgery adults (555 [1.2%] pooled LTRAs, overlap-weighted). LTRA exposure did not significantly cut 7-day KDIGO AKI (RR 0.79, 95% CI 0.60-1.06, p=0.12) and correlated with longer stay (+1.55 d, p<0.001) and higher 7-day reintervention (38.37% vs 33.92%, p=0.035); residual confounding possible.

## 2. Observed Label / Trial Regimens (Context Only)

Adult asthma RCTs and FDA Accolate labeling studied **20 mg PO BID** fasting (≥1 h pre- or ≥2 h post-meal; food cuts bioavailability ~40%; ages 5-11 y: 10 mg BID). Off-label capsular contracture use lacks decisive RCT proof. **No longevity regimen exists.**

## 3. Pharmacokinetics & Aging Vulnerability

Tmax ~3 h; albumin binding >99%; linear PK 5-80 mg; terminal half-life ~10 h (8-16 h); CL/f ~20 L/h. Extensive hepatic **CYP2C9** (minor CYP3A4) metabolism; biliary/fecal excretion (~10% urinary, unchanged undetectable). Adults **>65 y show ~2-3x higher Cmax/AUC**; hepatic impairment/cirrhosis raises exposure **50-60%**.

## 4. Safety, Contraindications, Interactions & 2026 Signals

- **Warnings:** **No FDA boxed warning** (unlike montelukast), yet major Warnings & Precautions for **severe hepatotoxicity** (fulminant hepatitis, liver failure, transplant, death; LiverTox **C**, probable cause), neuropsychiatric events, and EGPA/Churg-Strauss vasculitis during steroid taper.
- **WHO VigiAccess (Dong 2026, PMID 42745939):** Across 37,621 LTRA ICSRs (1,897 zafirlukast, 1997-Aug 2025), zafirlukast had **disproportionate hepatobiliary reporting** vs montelukast/pranlukast (ROR 5.87, 95% CI 4.88-7.06; PRR 5.72, 4.78-6.85), while shared neuropsychiatric PTs were lower (ROR 0.06-0.32 vs montelukast 1.22-19.41). Signal only, not incidence.
- **Contraindications:** Hypersensitivity, **hepatic impairment/cirrhosis**, and prior zafirlukast liver injury without other cause (re-exposure risks faster, severer recurrence).
- **Interactions:** CYP2C9 inhibition raises **warfarin** AUC ~35% (higher PT/INR). **Luo 2026 (PMID 42716456):** LTRAs inhibit folate transporters **SLC19A1** (IC50 2.34-31.8 uM) and **SLC46A1** (IC50 2.79-45.4 uM) in vitro and alter mouse folic acid PK (theoretical methotrexate/pemetrexed interaction).
- **Preclinical CNS (Gorgulu 2026, PMID 42557520):** In PTZ mice (10 mg/kg BID), zafirlukast **worsened seizures** (kindling 80% vs 27%) and BBB permeability despite modestly lower microglial markers.

## 5. Lab Monitoring (Physician-Supervised Context)

Check **serum ALT** immediately for right upper quadrant pain, nausea, vomiting, fatigue, lethargy, flu-like symptoms, pruritus, anorexia, or jaundice; stop permanently if liver injury is confirmed (periodic LFTs are unproven to prevent rare idiosyncratic failure). Monitor **PT/INR** with warfarin and eosinophils/vasculitis signs during steroid taper. Routine eGFR, HbA1c, lipids, and K+ have no established drug-specific alert.

```json
{
  "id": "zafirlukast",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Zafirlukast",
  "name_en": "Zafirlukast",
  "subtitle_fr": "Antagoniste oral CysLT1R (asthme) — sans essai longévité, risque hépatotoxique majeur",
  "subtitle_en": "Oral CysLT1R antagonist (asthma) — no longevity RCTs, severe hepatotoxicity risk",
  "verdict_fr": "Non recommandé pour la longévité (Tier 4, synthèse médicale uniquement). Aucun essai humain sur le vieillissement, efficacité inférieure aux corticoïdes inhalés dans l'asthme et profil hépatotoxique dissuasif.",
  "verdict_en": "Not recommended for longevity (Tier 4, doctor-discussion only). No human aging trials, inferior to inhaled corticosteroids in asthma, and an unfavorable hepatotoxicity risk-benefit profile.",
  "profile_fr": "Antagoniste sélectif des récepteurs aux cystéinyl-leucotriènes (CysLT1R), générique sur ordonnance (ex-Accolate) autorisé uniquement dans le traitement de fond de l'asthme (retiré ou marginalisé dans plusieurs pays européens). La voie CysLT participe à l'inflammation chronique, au remodelage tissulaire et à la neuro-inflammation, mais contrairement au montélukast (essai EMERALD en cognition), le zafirlukast ne dispose d'aucun essai randomisé humain en longévité, sénescence, fibrose d'organe ou maladie d'Alzheimer. En 2026, un modèle murin PTZ d'épileptogenèse montre même une aggravation des crises et de la perméabilité de la barrière hémato-encéphalique.",
  "profile_en": "Selective cysteinyl leukotriene receptor-1 (CysLT1R) antagonist, an off-patent Rx generic (Accolate) approved solely for chronic asthma maintenance and withdrawn or sidelined in several European markets. Although CysLT signaling participates in chronic inflammation, tissue remodeling, and neuroinflammation, zafirlukast has zero human RCTs in longevity, cellular senescence, organ fibrosis, or Alzheimer disease (unlike montelukast's cognitive trials). Notably, a 2026 PTZ mouse epileptogenesis study reported worsened seizures and blood-brain barrier disruption despite modestly lower microglial markers.",
  "dose_form_fr": "Comprimés oraux hors-brevet (10 et 20 mg aux États-Unis). Contexte d'essai et d'AMM asthme uniquement — AUCUN conseil posologique personnel : les essais cliniques adultes publiés évaluaient 20 mg deux fois par jour à jeun (au moins 1 h avant ou 2 h après un repas), car l'alimentation réduit la biodisponibilité moyenne d'environ 40 % (10 mg deux fois par jour chez l'enfant de 5-11 ans). Aucun schéma de longévité n'existe ni n'est validé chez l'humain. Hors AMM, un usage historique contre les coques fibreuses mammaires reste dépourvu d'essai randomisé décisif.",
  "dose_form_en": "Oral generic tablets (10 mg and 20 mg in US labeling). Trial/label context ONLY — NOT personal dosing advice: published adult asthma RCTs and FDA labeling studied 20 mg twice daily on an empty stomach (at least 1 h before or 2 h after meals), since food reduces mean bioavailability by ~40% (10 mg twice daily in ages 5-11 y). No longevity regimen has been studied or validated in humans. Historical off-label use for breast implant capsular contracture lacks decisive RCT evidence offsetting hepatic risk.",
  "safety_fr": "Pas d'encadré noir FDA (contrairement au montélukast), mais mises en garde majeures : hépatotoxicité idiosyncrasique sévère (hépatite fulminante, insuffisance hépatique, greffe, décès ; score LiverTox C, cause probable). Dans WHO VigiAccess (1 897 fiches zafirlukast, 1997-2025), signal hépatobiliaire disproportionné (ROR 5,87, IC95 % 4,88-7,06) mais ROR neuropsychiatrique inférieur au montélukast (0,06-0,32 vs 1,22-19,41). Contre-indications : insuffisance hépatique/cirrhose, hypersensibilité, antécédent d'hépatotoxicité au zafirlukast. Surveillance médicale : dosage immédiat de l'ALAT devant tout symptôme hépatique (arrêt définitif si lésion confirmée), INR sous warfarine, vigilance EGPA/Churg-Strauss au sevrage corticoïde. Bilan standard (DFG, HbA1c, lipides, K+) sans alerte spécifique établie.",
  "safety_en": "No FDA boxed warning (unlike montelukast), yet major Warnings & Precautions apply: severe idiosyncratic hepatotoxicity (fulminant hepatitis, liver failure, transplant, death; NIH LiverTox score C, probable cause). In WHO VigiAccess (1,897 zafirlukast reports, 1997-Aug 2025), hepatobiliary reporting was disproportionate (ROR 5.87, 95% CI 4.88-7.06), while shared neuropsychiatric PTs showed lower ROR than montelukast (0.06-0.32 vs 1.22-19.41). Contraindicated in hepatic impairment/cirrhosis, hypersensitivity, or prior zafirlukast liver injury. Monitoring: urgent ALT testing for any hepatic symptom (permanent cessation if confirmed), close PT/INR with warfarin, and EGPA/Churg-Strauss vigilance during steroid taper. Routine eGFR, HbA1c, lipids, and K+ have no drug-specific alert.",
  "human_evidence_fr": "Aucun essai humain de longévité, cognition ou mortalité. Dans l'asthme adulte, la méta-analyse de 12 ECR (Chen 2014) montre en 1re ligne une baisse limite des exacerbations vs placebo (OR 0,68, IC95 % 0,45-1,00), sans effet significatif sur celles nécessitant des corticoïdes oraux (OR 0,76, IC95 % 0,45-1,29), ni en ajout au traitement (OR 0,99). Le zafirlukast est inférieur aux corticoïdes inhalés (OR 2,11 pour exacerbations ; OR 3,71 avec corticoïdes oraux), confirmé à 6 semaines face à la fluticasone (Kim 2000 : VEMS +0,03 vs +0,22 L, p<0,001). Les 4 essais de 13 semaines (Tashkin 1999 n=1 484 ; Kemp 1999 n=261) sont trop courts pour détecter l'hépatotoxicité rare. Cohorte chirurgicale 2026 (n=45 751, LTRA groupés) : pas de baisse significative d'IRA à J7 (RR 0,79, p=0,12), séjour +1,55 j (p<0,001) et réintervention +4,45 % (p=0,035).",
  "human_evidence_en": "Zero human RCTs for longevity, cognition, or mortality. In adult asthma, a 12-RCT meta-analysis (Chen 2014) found borderline first-line reduction vs placebo (OR 0.68, 95% CI 0.45-1.00), no significant effect on systemic-steroid exacerbations (OR 0.76, 95% CI 0.45-1.29), and null add-on efficacy (OR 0.99). Zafirlukast was inferior to inhaled corticosteroids (OR 2.11 exacerbations; OR 3.71 steroid-requiring), echoed in a 6-week switch RCT vs fluticasone (Kim 2000: FEV1 +0.03 vs +0.22 L, p<0.001). Pooled 13-week RCTs (Tashkin 1999 n=1,484; Kemp 1999 n=261) were too brief to capture rare liver failure. A 2026 oncology-surgery cohort (n=45,751, pooled LTRAs) showed no significant 7-day AKI reduction (RR 0.79, p=0.12), longer stay (+1.55 d, p<0.001), and higher reintervention (+4.45%, p=0.035).",
  "pk_liver_fr": "Absorption rapide (Tmax ~3 h), biodisponibilité absolue inconnue mais diminuée d'environ 40 % par les repas, liaison protéique >99 % (albumine), cinétique linéaire entre 5 et 80 mg. Demi-vie terminale moyenne ~10 h (8-16 h), clairance apparente ~20 L/h. Métabolisme hépatique intense via CYP2C9 (contribution CYP3A4) et élimination majoritairement biliaire/fécale (~10 % urinaire, inchangé indétectable). Vulnérabilité gériatrique majeure : chez les >65 ans, la Cmax et l'ASC sont 2 à 3 fois plus élevées ; l'insuffisance hépatique/cirrhose majore Cmax/ASC de 50-60 % (contre-indication). Inhibition du CYP2C9 : ASC de la warfarine +35 % (INR augmenté). Signal 2026 (in vitro/souris) : inhibition des transporteurs de folates SLC19A1/SLC46A1 (interaction théorique méthotrexate/pémétrexed).",
  "pk_liver_en": "Rapid oral absorption (Tmax ~3 h), unknown absolute bioavailability reduced ~40% by food, >99% albumin binding, linear PK across 5-80 mg. Mean terminal half-life ~10 h (range 8-16 h); apparent clearance ~20 L/h. Extensive hepatic metabolism via CYP2C9 (minor CYP3A4) with predominantly biliary/fecal elimination (~10% urinary, unchanged drug undetectable). Key aging vulnerability: adults >65 y exhibit 2-3x higher Cmax and AUC with reduced clearance; hepatic impairment/cirrhosis raises Cmax and AUC 50-60% (contraindicated). CYP2C9 inhibition increases warfarin AUC ~35% (INR elevation). A 2026 in vitro/mouse study found inhibition of folate transporters SLC19A1 and SLC46A1 (theoretical interaction with methotrexate/pemetrexed, clinically unverified).",
  "pmids": [
    "24936302",
    "10027429",
    "9949315",
    "11101185",
    "42745939",
    "42777276",
    "42716456",
    "42557520"
  ],
  "refs": [
    {
      "label": "FDA Label — Accolate (zafirlukast, 2014 PDF)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2014/020547s033lbl.pdf"
    },
    {
      "label": "NIH LiverTox — Zafirlukast (NBK547915)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547915/"
    },
    {
      "label": "DailyMed — Zafirlukast Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?labeltype=all&query=zafirlukast"
    },
    {
      "label": "PubMed — Chen et al. 2014 Meta-analysis (PMID 24936302)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24936302/"
    },
    {
      "label": "PubMed — Dong et al. 2026 VigiAccess (PMID 42745939)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42745939/"
    },
    {
      "label": "PubMed — Zapata-Pena et al. 2026 AKI Cohort (PMID 42777276)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42777276/"
    }
  ]
}
```