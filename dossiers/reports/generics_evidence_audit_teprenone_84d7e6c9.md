<!-- task_key=generics_evidence_audit:teprenone | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Teprenone (Geranylgeranylacetone, GGA) — Translational Evidence Audit

**Verdict:** TIER_3 (Exploratory / Mechanistic — physician-discussion summary ONLY; no personal dosing or self-medication advice).

## 1. Regulatory & Off-Label Status
- **Classification:** Off-patent gastric mucosal protectant (KEGG D01827, ATC A02BX15, C23H38O, MW 330.55 Da; brand Selbex in Japan).
- **Approval:** Approved in Japan (JP19 Rx and 2nd-class OTC stomachic) and prescribed in East Asia for gastritis and peptic ulcer protection. **Not approved by the US FDA (absent from Drugs@FDA) or EMA.** Any geroscience or non-GI use in Western jurisdictions is off-label/investigational.

## 2. Human Clinical Trials Summary
No RCT has tested teprenone for lifespan, healthspan, frailty, or aging clocks. Evidence comprises human chaperone target engagement, null non-GI Phase 2 RCTs, and Asian gastroprotection trials:

- **GLADIATOR-HFpEF (PMID 40719441, NCT05672134, Eur J Heart Fail 2025):** Multicenter double-blind crossover Phase 2 RCT (n = 43 randomized, 39 per-protocol; 72% women, mean LVEF 59%). Observed regimen: GGA 300 mg/day (menthol-flavored oil-based oral solution) vs placebo for 13 weeks, 6-week washout. **Null dual primary endpoints:** E/e' (−0.24, 95% CI −0.90 to 0.41, p = 0.46) and RHI (−0.02, 95% CI −0.36 to 0.33, p = 0.92). **Secondary renal finding:** BSA-adjusted ERPF fell (−29.62 mL/min/1.73 m², p = 0.038) and RBF fell (−50.20 mL/min, p = 0.032), while mGFR/BSA was unchanged (−2.07, p = 0.661).
- **Alzheimer's Disease (PMID 31498121, J Alzheimers Dis 2019):** 12-month double-blind RCT in mild-to-moderate AD (donepezil + teprenone n = 42 vs placebo n = 37; exact dose not reported in abstract). **Null primary endpoint:** ADAS-J cog (placebo 0.6 ± 0.8 vs teprenone 0.4 ± 0.8, p = 0.861). **Secondary signal:** MMSE (+0.2 ± 0.5 vs −1.2 ± 0.5, p = 0.044), significant in mild (p = 0.013) but not severe (p = 0.611) medial temporal atrophy. AEs: 10.4% vs 17.8%.
- **Atrial HSP Target Engagement (PMID 31302249, Heart Rhythm 2020):** Pre-CABG RCT (n = 26; 400 mg/day × 3 days). Increased HSPB1 and HSPA1 in right/left atrial appendages and myofilament HSPB1 vs placebo — direct human target engagement, no clinical outcome readout.
- **Endothelial Function (PMID 21998134, ATVB 2012):** 40 healthy young men; single 600 mg oral dose boosted acetylcholine-mediated forearm blood flow (abolished by L-NMMA, confirming NO dependence) and PBMC HSP90.
- **COVID-19 Pilot (PMID 37883347, PLoS One 2023):** Open-label RCT (n = 100; 50 mg orally TID × 10 days). **Null:** intubation 9.8% vs 2.0% (SHR 4.99, p = 0.140); mortality 3.9% vs 4.1% (p = 0.809).
- **Acute GVHD (PMID 39994018, Ann Hematol 2025):** Open-label allo-HSCT RCT (n = 40; 50 mg orally TID × 21 days). **Null:** day-100 severe aGVHD 16.1% vs 27.9% (p = 0.25); no clear Trx-1 induction (authors noted dose may be suboptimal for systemic antioxidant effects).
- **Gastroprotection (PMID 31591940, PMID 30681185, PMID 33898483):** In H. pylori-negative aspirin starters (n = 130, 150 mg/day × 12 weeks; PMID 31591940), mucosal injury fell (13.38% vs 40.0%, p = 0.039) with zero ulcers in both arms; PMID 30681185 (n = 150 analyzed, 150 mg/day × 12 weeks) also lowered Lanza/dyspepsia scores (p < 0.05). A 7-RCT meta-analysis (PMID 33898483) showed reduced NSAID GI ulcers (RR 0.37, I² = 0%, p = 0.01; abstract contains an apparent CI print typo) at **low GRADE certainty**. Bayesian NMA (PMID 38252210) favored pantoprazole and vonoprazan over teprenone for aspirin ulcer recurrence/bleeding. Post-ESD NMA (PMID 41442424) ranked teprenone + PPI favorably for bleeding prevention (abstract reports an atypical negative RR figure).

## 3. Pharmacokinetics, Safety & Lab Monitoring
- **PK (PMID 17482416):** Single 50 mg capsule in 20 healthy volunteers yielded Cmax 246.9 ± 85.4 ng/mL, Tmax 5.35 ± 1.39 h, and t1/2 3.38 ± 1.20 h. Specific CYP pathways, absolute bioavailability, formal food-effect ratios, and organ-impairment PK are not established in Western regulatory dossiers.
- **Safety & Contraindications:** Zero drug-related SAEs in GLADIATOR-HFpEF (7 SAEs in 2 patients, including 1 washout death from disease progression). In COVID-19 (PMID 37883347), 2 attributable CTCAE grade-2 AEs occurred (1 diarrhea, 1 liver enzyme elevation; no discontinuation). Contraindications/precautions: hypersensitivity, pregnancy/lactation (excluded from RCTs), active hepatic disease, or unstable renal hemodynamics.
- **Physician-Discussed Lab Monitoring:** Baseline/periodic AST, ALT, bilirubin/ALP; eGFR/creatinine and potassium (K+, notably given HFpEF ERPF/RBF reduction and frequent RAASi/MRA co-therapy); plus patient-specific HbA1c, lipids, hs-CRP, and NT-proBNP.

```json
{
  "id": "teprenone",
  "tier": 3,
  "category": "cells",
  "rx": true,
  "name_fr": "Téprénone (géranylgéranylacétone, GGA)",
  "name_en": "Teprenone (geranylgeranylacetone, GGA)",
  "subtitle_fr": "Inducteur de chaperons HSP • Gastroprotecteur hors-FDA/EMA • Preuves longévité exploratoires",
  "subtitle_en": "HSP chaperone inducer • Non-FDA/EMA gastroprotectant • Exploratory longevity evidence",
  "verdict_fr": "Palier 3 — Exploratoire (usage hors-AMM / discussion médicale uniquement)",
  "verdict_en": "Tier 3 — Exploratory (off-label / physician discussion only)",
  "profile_fr": "Dérivé terpénique lipophile (C23H38O, masse 330,55 Da, ATC A02BX15, KEGG D01827), la téprénone (Selbex au Japon) est un protecteur de la muqueuse gastrique hors-brevet non approuvé par la FDA ni l'EMA (statut Rx/OTC classe 2 au Japon). En géroscience, elle intéresse comme inducteur non toxique des protéines de choc thermique (HSF1/HSP70/HSPB1/HSP90) soutenant la protéostasie et le tonus NO endothélial. Toutefois, aucun essai humain de longévité n'existe et les RCT de phase 2 hors-digestif (IC-FEp, Alzheimer, COVID-19, GVHD) ont échoué sur leur critère principal.",
  "profile_en": "A lipophilic terpenoid (C23H38O, MW 330.55 Da, ATC A02BX15, KEGG D01827), teprenone (Selbex in Japan) is an off-patent gastric mucosal protectant not approved by the FDA or EMA (Rx and JP 2nd-class OTC in Japan). In geroscience, it attracts interest as a non-toxic inducer of heat shock proteins (HSF1/HSP70/HSPB1/HSP90) supporting proteostasis and endothelial NO signaling. However, no human longevity trials exist, and non-GI Phase 2 RCTs (HFpEF, Alzheimer's, COVID-19, acute GVHD) missed their primary endpoints.",
  "dose_form_fr": "Information descriptive d'essais uniquement (aucun conseil de posologie personnelle). Formes étudiées : gélules orales de 50 mg (gastroprotection et essais japonais) ou solution huileuse orale aromatisée au menthol (GLADIATOR-HFpEF). Schémas observés en essais cliniques : 50 mg 3×/j (150 mg/j) pendant 10 j (COVID-19), 21 j (allo-CSH/GVHD) ou 12 semaines (AINS/aspirine) ; 300 mg/j × 13 semaines (IC-FEp) ; 400 mg/j × 3 j avant pontage coronarien (tissu atrial) ; dose unique 600 mg (vasodilatation endothéliale). Statut : hors-AMM en Europe/USA.",
  "dose_form_en": "Descriptive trial summary only (not personal dosing advice). Formulations studied: 50 mg oral capsules (Asian gastroprotection and Japanese trials) or menthol-flavored oil-based oral solution (GLADIATOR-HFpEF). Observed clinical trial regimens: 50 mg three times daily (150 mg/day) for 10 days (COVID-19), 21 days (allo-HSCT/GVHD), or 12 weeks (NSAID/aspirin); 300 mg/day for 13 weeks (HFpEF); 400 mg/day for 3 days pre-CABG (atrial tissue); single 600 mg oral dose (endothelial study). Status: unapproved by FDA/EMA.",
  "safety_fr": "Tolérance globale favorable dans les essais courts : aucun EIG lié au produit dans GLADIATOR-HFpEF (7 EIG chez 2 patients, dont 1 décès en washout liés à la pathologie sous-jacente). Dans l'essai COVID-19 (n=51 traités), 2 effets attribuables : diarrhée grade 2 et élévation des enzymes hépatiques grade 2 (sans arrêt). Signal hémodynamique rénal à surveiller : baisse du FPR effectif (−29,62 mL/min/1,73 m², p=0,038) et du DSR (−50,20 mL/min, p=0,032) dans l'IC-FEp. Contre-indications/précautions : hypersensibilité, grossesse/allaitement (exclus des essais), hépatopathie active. Suivi biologique à discuter avec le médecin : ASAT/ALAT, bilirubine, créatinine/DFGe, K+ (si IEC/ARA2/ARM) ; HbA1c/lipides selon le terrain.",
  "safety_en": "Generally benign tolerability in short trials: zero drug-related SAEs in GLADIATOR-HFpEF (7 SAEs in 2 patients, including 1 washout death attributed to disease progression). In the COVID-19 trial (n=51 treated), 2 attributable events occurred: grade-2 diarrhea and grade-2 liver enzyme elevation (neither caused discontinuation). Renal hemodynamic signal warrants attention: reduced BSA-adjusted ERPF (−29.62 mL/min/1.73 m², p=0.038) and RBF (−50.20 mL/min, p=0.032) in HFpEF. Contraindications/precautions: hypersensitivity, pregnancy/lactation (excluded from trials), active liver disease. Discuss lab monitoring: AST/ALT, bilirubin, eGFR/creatinine, K+ (if on RAASi/MRA), plus context-driven HbA1c/lipids.",
  "human_evidence_fr": "Aucune étude de longévité humaine. Preuves mécanistiques positives : 400 mg/j × 3 j avant pontage (n=26, PMID 31302249) élèvent HSPB1/HSPA1 dans l'oreillette humaine ; 600 mg (n=40 hommes sains, PMID 21998134) augmentent la vasodilatation dépendante du NO et HSP90. Critères cliniques hors-GI négatifs : GLADIATOR-HFpEF (n=43, 2025, PMID 40719441) neutre sur E/e' (p=0,46) et RHI (p=0,92) ; Alzheimer 12 mois (n=79, 2019, PMID 31498121) neutre sur ADAS-J cog (p=0,861) avec signal secondaire MMSE (+0,2 vs −1,2, p=0,044) ; COVID-19 (n=100, p=0,140) et GVHD (n=40, p=0,25) négatifs. Gastroprotection : baisse des lésions sous aspirine (p=0,039, PMID 31591940) et ulcères sous AINS (RR 0,37, certitude GRADE faible, PMID 33898483).",
  "human_evidence_en": "No human longevity trials. Positive target-engagement data: 400 mg/day × 3 days pre-CABG (n=26, PMID 31302249) raised atrial HSPB1/HSPA1; 600 mg oral (n=40 healthy men, PMID 21998134) augmented NO-dependent vasodilation and PBMC HSP90. Non-GI primary endpoints were null: GLADIATOR-HFpEF (n=43, 2025, PMID 40719441) missed E/e' (p=0.46) and RHI (p=0.92); 12-month Alzheimer's RCT (n=79, 2019, PMID 31498121) missed ADAS-J cog (p=0.861), with secondary MMSE signal (+0.2 vs −1.2, p=0.044); COVID-19 (n=100, p=0.140) and acute GVHD (n=40, p=0.25) were null. GI: lower aspirin mucosal injury (p=0.039, PMID 31591940) and NSAID ulcers (RR 0.37, low GRADE certainty, PMID 33898483).",
  "pk_liver_fr": "Molécule très lipophile (C23H38O). Après une gélule orale unique de 50 mg chez 20 volontaires sains chinois (HPLC-APCI-MS, PMID 17482416), la pharmacocinétique rapportée est : Cmax 246,9 ± 85,4 ng/mL, Tmax 5,35 ± 1,39 h, demi-vie d'élimination t1/2 3,38 ± 1,20 h. L'absorption lente (Tmax >5 h) et la forte lipophilie expliquent la formulation huileuse utilisée dans GLADIATOR-HFpEF (300 mg/j) et les doses plus élevées testées pour l'induction de HSP systémique. Les voies CYP précises, la biodisponibilité absolue, l'effet repas formel et l'ajustement rénal/hépatique ne sont pas documentés dans les dossiers FDA/EMA (inexistants) ni les sources indexées consultées. Une élévation hépatique grade 2 a été rapportée (PMID 37883347) : surveillance ASAT/ALAT prudente.",
  "pk_liver_en": "Highly lipophilic terpenoid (C23H38O). After a single 50 mg oral capsule in 20 healthy Chinese volunteers (HPLC-APCI-MS, PMID 17482416), reported PK parameters were Cmax 246.9 ± 85.4 ng/mL, Tmax 5.35 ± 1.39 h, and elimination half-life t1/2 3.38 ± 1.20 h. Delayed absorption (Tmax >5 h) and lipophilicity underlie the oil-based solution used in GLADIATOR-HFpEF (300 mg/day) and higher doses explored for systemic HSP induction. Specific CYP metabolic pathways, absolute bioavailability, formal food-effect magnitude, and hepatic/renal dose adjustments are absent from Western FDA/EMA dossiers (none exist) and the indexed literature reviewed. A grade-2 liver enzyme elevation occurred in PMID 37883347, warranting AST/ALT monitoring.",
  "pmids": [
    "40719441",
    "31498121",
    "31302249",
    "21998134",
    "31591940",
    "33898483",
    "37883347",
    "39994018"
  ],
  "refs": [
    {
      "label": "GLADIATOR-HFpEF Phase 2 RCT (Eur J Heart Fail 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40719441/"
    },
    {
      "label": "Alzheimer's Disease 12-Month RCT (J Alzheimers Dis 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31498121/"
    },
    {
      "label": "Human Atrial HSP Expression RCT (Heart Rhythm 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31302249/"
    },
    {
      "label": "Human PK Study — 50 mg Oral (J Pharm Biomed Anal 2007)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17482416/"
    },
    {
      "label": "Aspirin Mucosal Injury RCT (Scand J Gastroenterol 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31591940/"
    },
    {
      "label": "ClinicalTrials.gov — NCT05672134",
      "url": "https://clinicaltrials.gov/study/NCT05672134"
    }
  ]
}
```