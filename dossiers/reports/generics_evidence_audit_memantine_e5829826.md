<!-- task_key=generics_evidence_audit:memantine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Memantine — Translational Clinical Evidence Audit (Rx-Only)

> **Scope:** Doctor-discussion summary only. Prescription-only (Rx) generic. No personal dosing, self-medication, or prescribing advice.

## 1. Verdict & Off-Label Status: **TIER_3** (`brain`, `rx: true`)

Uncompetitive, low-to-moderate-affinity NMDA antagonist approved by FDA/EMA **only for moderate-to-severe Alzheimer's disease (AD)** (US: MMSE <15; EU: moderate-to-severe <20). Use for **healthy aging, MCI prevention, mild AD, or longevity is off-label and unsupported by human outcomes**.

- **Established use:** Modest, high-certainty symptomatic benefit in moderate-to-severe AD.
- **Longevity / healthy aging:** Zero human lifespan, healthspan, or healthy-adult cognitive RCTs. Lifespan extension is reported only in *C. elegans* (Juozaityte 2026, *Aging Cell*, PMID 41315771) via caloric-restriction-like (`eat-2`) overlap, lower oxidative stress, and higher beta-oxidation—not established in mammalian longevity studies.

## 2. Landmark Human Clinical Evidence

- **Cochrane (McShane 2019, PMID 30891742):** 44 double-blind RCTs (~10,000 participants; 29 AD, n=7,885) at 6–7 months:
  - *Moderate-to-severe AD* (~14 RCTs, ~3,700 patients, high-certainty): CIBIC+ 0.21 (95% CI 0.14–0.30), SIB 3.11 (2.42–3.92), ADL19 1.09 (0.62–1.64), NPI 1.84 (1.05–2.76); discontinuations RR 0.93 (0.83–1.04).
  - *Mild AD (MMSE 20–23)* (~4 post-hoc subgroups, ~600 patients): No benefit on ADAS-Cog (0.21, -0.95 to 1.38), ADL23 (-0.07, -1.80 to 1.66), NPI (-0.29, -2.16 to 1.58), or CIBIC+ (0.09, -0.12 to 0.30); AE discontinuations possibly higher (RR 2.12, 1.03–4.39).
  - *Vascular dementia* (2 RCTs, ~750 patients): small ADAS-Cog gain (2.15 pts), no global/ADL benefit.
- **Reisberg 2003 (*NEJM*, PMID 12672860):** n=252, 28 wk, moderate-to-severe AD, 20 mg/d vs placebo. Better ADCS-ADLsev (P=0.02 LOCF; P=0.003 OC) and SIB (P<0.001 LOCF); CIBIC-Plus P=0.06 LOCF / P=0.03 OC.
- **Tariot 2004 (*JAMA*, PMID 14734594):** n=404, 24 wk, donepezil + memantine (5→20 mg/d) vs placebo. SIB +0.9 vs -2.5 (P<0.001), ADCS-ADL19 -2.0 vs -3.4 (P=0.03), CIBIC-Plus 4.41 vs 4.66 (P=0.03); AE discontinuations 7.4% vs 12.4%.
- **Howard 2012 (*NEJM*, DOMINO-AD, PMID 22397651):** n=295, 52 wk (SMMSE 5–13). Memantine vs placebo: SMMSE +1.2 (0.6–1.8, P<0.001; MCID 1.4), BADLS 1.5 pts lower (0.3–2.8, P=0.02; MCID 3.5); no significant benefit of combination over donepezil alone.
- **Schneider 2011 (*Arch Neurol*, PMID 21482915):** 3 RCTs (n=431 mild, n=697 moderate AD). Mild AD null across ADAS-cog (-0.17, -1.60 to 1.26), CIBIC-plus (-0.09, -0.30 to 0.12), ADCS-ADL (0.62, -1.64 to 2.71), NPI (0.09, -2.11 to 2.29).
- **Kishi 2017 (*J Alzheimers Dis*, PMID 28922160):** 30 RCTs (n=7,567). Monotherapy improved cognition (SMD -0.24) and behavior (SMD -0.16); add-on + ChEI reduced behavior (SMD -0.20; -0.11 double-blind).

## 3. Observed Trial & Label Regimens (Reference Only)

FDA-labeled AD regimens evaluated in trials: IR tablets/solution (5/10 mg; 2 mg/mL) titrated weekly by 5 mg to **20 mg/d** (10 mg BID), or ER capsules to **28 mg/d**; reduced ceilings (10 mg/d IR or 14 mg/d ER) apply at CrCl 5–29 mL/min. **AD schedules only—not longevity regimens.**

## 4. Pharmacokinetics, Safety & Monitoring

- **PK & Liver:** Minimal CYP450 metabolism (low CYP interaction risk). ~**48% excreted unchanged in urine** (active tubular secretion, pH-dependent reabsorption); t½ **~60–80 h**. Moritoyo 2012 (single 10 mg, PMID 22863669): AUC rose **1.62×, 1.97×, 2.33×** and t½ prolonged from **61.15 h** (CrCl >80 mL/min) to **83.00 h** (mild), **100.13 h** (moderate), and **124.31 h** (severe, 5–<30 mL/min).
- **Contraindications & Interactions:** Sole FDA absolute contraindication: hypersensitivity. Unstudied if CrCl <5 mL/min or dialysis; caution in Child-Pugh C liver disease or seizure risk. Avoid unmonitored co-use with NMDA antagonists (amantadine, ketamine, dextromethorphan). Urine alkalinizers (carbonic anhydrase inhibitors, sodium bicarbonate, *Proteus* UTI, renal tubular acidosis, drastic diet shifts) slow clearance and elevate plasma levels.
- **Adverse Events:** Overall AE RR 1.03 (1.00–1.06); dizziness 6.1% vs 3.9% (~1.6×), headache 5.5% vs 4.3% (~1.3×), no excess falls; occasional confusion, constipation; rare myoclonus or hyperkalemia in renal impairment.
- **Labs to Discuss:** Baseline/periodic **serum creatinine and Cockcroft-Gault CrCl** (plus eGFR), **electrolytes (K+)**, baseline **LFTs**, and **urine pH** if indicated. HbA1c and lipids are not drug-specific markers.

```json
{
  "id": "memantine",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Mémantine",
  "name_en": "Memantine",
  "subtitle_fr": "Antagoniste NMDA générique — symptomatique dans la MA modérée à sévère, non étayé en longévité",
  "subtitle_en": "Generic NMDA antagonist — symptomatic in moderate-to-severe AD, unsupported for longevity",
  "verdict_fr": "Tier 3 (Rx) : bénéfice symptomatique modeste et prouvé dans la MA modérée à sévère uniquement ; aucun essai humain en longévité ni efficacité dans la MA légère.",
  "verdict_en": "Tier 3 (Rx): modest, high-certainty symptomatic benefit in moderate-to-severe AD only; no human longevity trials and no benefit in mild AD.",
  "profile_fr": "La mémantine est un antagoniste non compétitif de faible à modérée affinité des récepteurs glutamatergiques NMDA, hors brevet (médicament de prescription uniquement). Elle est approuvée par la FDA et l'EMA uniquement pour la maladie d'Alzheimer (MA) modérée à sévère afin d'atténuer l'excitotoxicité glutamatergique. Tout usage en vieillissement en bonne santé, prévention du déclin cognitif léger (MCI) ou longévité est strictement hors AMM (off-label). Ce résumé vise uniquement la discussion avec un médecin.",
  "profile_en": "Memantine is an off-patent, prescription-only (Rx) low-to-moderate-affinity uncompetitive NMDA glutamate receptor antagonist. FDA and EMA approval covers only moderate-to-severe Alzheimer's disease (AD), targeting pathological glutamatergic excitotoxicity. Any use for healthy aging, mild cognitive impairment (MCI) prevention, or lifespan extension is strictly off-label. This card is a doctor-discussion evidence summary only, not personal treatment advice.",
  "dose_form_fr": "Formes pharmaceutiques Rx étudiées : comprimés ou solution orale à libération immédiate (IR, 5 mg et 10 mg ; solution 2 mg/mL) et gélules à libération prolongée (ER, 7 à 28 mg). Schémas observés dans les essais pivots et notices MA : titration hebdomadaire par paliers de 5 mg jusqu'à 20 mg/j IR (10 mg × 2/j) ou 28 mg/j ER, plafonnés à 10 mg/j IR (ou 14 mg/j ER) si clairance de créatinine (ClCr) de 5 à 29 mL/min. Aucun schéma validé pour la longévité ; ne jamais initier ni adapter sans médecin.",
  "dose_form_en": "Rx dosage forms evaluated in trials: immediate-release (IR) oral tablets/solution (5 mg, 10 mg; 2 mg/mL) and extended-release (ER) capsules (7 to 28 mg). Regimens observed in pivotal AD trials and FDA labeling titrated weekly in 5 mg steps to 20 mg/day IR (10 mg twice daily) or 28 mg/day ER, with reduced label ceilings (10 mg/day IR or 14 mg/day ER) when CrCl is 5–29 mL/min. No validated longevity regimen exists; this is reference data only, not personal dosing advice.",
  "safety_fr": "Contre-indication absolue FDA : hypersensibilité à la mémantine ou à un excipient. Prudence/non étudiée si ClCr < 5 mL/min (dialyse) ou insuffisance hépatique sévère (Child-Pugh C). Effets indésirables (Cochrane) : vertiges (6,1 % vs 3,9 %), céphalées (5,5 % vs 4,3 %), confusion, constipation ; taux global d'EI proche du placebo (RR 1,03). Éviter l'association non encadrée avec d'autres antagonistes NMDA (amantadine, kétamine, dextrométhorphane) et surveiller tout facteur alcalinisant les urines (acétazolamide, bicarbonate). Suivi biologique à discuter : créatinine / ClCr Cockcroft-Gault (et DFGe), ionogramme (K+), bilan hépatique de base, pH urinaire si indiqué (HbA1c/lipides non spécifiques).",
  "safety_en": "Sole absolute FDA contraindication: hypersensitivity to memantine or excipients. Unstudied/caution if CrCl <5 mL/min (dialysis) or severe hepatic impairment (Child-Pugh C). Adverse events (Cochrane): dizziness (6.1% vs 3.9%), headache (5.5% vs 4.3%), confusion, constipation; overall AE rate near placebo (RR 1.03). Avoid unmonitored co-use with other NMDA antagonists (amantadine, ketamine, dextromethorphan) and monitor urine-alkalinizing drugs/states (carbonic anhydrase inhibitors, sodium bicarbonate). Labs to discuss with a clinician: baseline/periodic serum creatinine & Cockcroft-Gault CrCl (plus eGFR), electrolytes (K+), baseline LFTs, and urine pH if indicated (HbA1c/lipids are not drug-specific markers).",
  "human_evidence_fr": "Revue Cochrane (McShane 2019, 44 ECR, ~10 000 patients ; 29 MA n=7 885) : bénéfice modeste mais certain dans la MA modérée à sévère à 6–7 mois (+3,11 SIB ; +0,21 CIBIC+ ; +1,09 ADL19 ; +1,84 NPI ; arrêts RR 0,93), concordant avec Reisberg 2003 (NEJM, n=252), Tariot 2004 (JAMA, n=404 + donépézil), Howard 2012 (DOMINO-AD, n=295) et Kishi 2017 (30 ECR, n=7 567). À l'inverse, aucun bénéfice dans la MA légère (MMSE 20–23 ; Schneider 2011, n=431 ; Cochrane : +0,21 ADAS-Cog, IC -0,95 à 1,38) avec arrêts pour EI possiblement majorés (RR 2,12). Aucun ECR humain en longévité, prévention MCI ou vieillissement sain ; signal préclinique uniquement chez C. elegans (Aging Cell 2026).",
  "human_evidence_en": "Cochrane review (McShane 2019, 44 RCTs, ~10,000 participants; 29 AD n=7,885): small, high-certainty benefit in moderate-to-severe AD at 6–7 months (+3.11 SIB; +0.21 CIBIC+; +1.09 ADL19; +1.84 NPI; discontinuations RR 0.93), consistent with Reisberg 2003 (NEJM, n=252), Tariot 2004 (JAMA, n=404 + donepezil), Howard 2012 (DOMINO-AD, n=295), and Kishi 2017 (30 RCTs, n=7,567). Conversely, no benefit in mild AD (MMSE 20–23; Schneider 2011, n=431; Cochrane +0.21 ADAS-Cog, 95% CI -0.95 to 1.38) and possibly higher AE discontinuations (RR 2.12). Zero human longevity, MCI-prevention, or healthy-aging RCTs; lifespan signal is preclinical in C. elegans only (Aging Cell 2026).",
  "pk_liver_fr": "Métabolisme hépatique par le cytochrome P450 (CYP450) minimal : faible risque d'interactions enzymatiques hépatiques, mais données limitées en insuffisance hépatique sévère. Environ 48 % de la dose sont éliminés sous forme inchangée dans les urines par sécrétion tubulaire active et réabsorption pH-dépendante (un pH urinaire alcalin ralentit l'élimination et augmente l'exposition). Demi-vie terminale longue (~60–80 h). Selon Moritoyo 2012 (dose unique 10 mg), l'ASC est multipliée par 1,62×, 1,97× et 2,33× et la t½ passe de 61,15 h (normale) à 83,00 h (légère), 100,13 h (modérée) et 124,31 h (sévère, ClCr 5–<30 mL/min).",
  "pk_liver_en": "Minimal hepatic CYP450 metabolism, yielding low likelihood of CYP-mediated drug interactions, though data in severe hepatic impairment are limited. Roughly 48% of an administered dose is excreted unchanged in urine via active tubular secretion moderated by pH-dependent reabsorption (elevated urine pH reduces clearance and raises plasma exposure). Terminal half-life is long (~60–80 h). In Moritoyo 2012 (single 10 mg oral dose), AUC rose 1.62×, 1.97×, and 2.33× and mean t½ increased from 61.15 h (normal CrCl >80 mL/min) to 83.00 h (mild), 100.13 h (moderate), and 124.31 h (severe, 5–<30 mL/min).",
  "pmids": [
    "30891742",
    "12672860",
    "14734594",
    "22397651",
    "21482915",
    "28922160",
    "22863669",
    "41315771"
  ],
  "refs": [
    {
      "label": "Cochrane Review: Memantine for dementia (McShane et al., 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30891742/"
    },
    {
      "label": "FDA Prescribing Information — Namenda (memantine HCl)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2013/021487s010s012s014,021627s008lbl.pdf"
    },
    {
      "label": "NEJM 2003: Reisberg et al. (Moderate-to-Severe AD RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12672860/"
    },
    {
      "label": "JAMA 2004: Tariot et al. (Memantine + Donepezil RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14734594/"
    },
    {
      "label": "Arch Neurol 2011: Schneider et al. (Mild AD Analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21482915/"
    },
    {
      "label": "Aging Cell 2026: Juozaityte et al. (C. elegans Preclinical)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41315771/"
    }
  ]
}
```