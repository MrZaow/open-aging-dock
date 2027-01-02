<!-- task_key=generics_evidence_audit:niclosamide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Niclosamide — Translational Clinical Audit (Doctor-Discussion Summary Only)

> **Scope**: Educational summary for physician-patient discussion ONLY. Niclosamide is **not approved for aging, frailty, metabolic disease, or longevity** and must not be self-prescribed or used outside clinical supervision or trials.

## 1. Verdict: `TIER_3` (Exploratory, Major PK Barrier)

Niclosamide is an off-patent salicylanilide anthelmintic on the WHO Essential Medicines List (tapeworm infections). Preclinical geroscience data are compelling: mild mitochondrial uncoupling improving T2D and hepatic steatosis in mice (PMID 25282357), mTORC1 suppression with enhanced autophagy reducing frailty in *C. elegans* and aged mice (PMID 40274225), and endothelial senescence/thrombosis attenuation via the H3K18la/ANO6 axis (PMID 43078769). However, **no human longevity, frailty, or metabolic trials exist**, and marketed chewable tablets have poor, non-linear, and erratic oral bioavailability.

## 2. Landmark Human Clinical Evidence

- **CRPC Phase I — Standard Tablet (NCT02532114, PMID 29856824)**: Five men received oral niclosamide + enzalutamide (500 or 1000 mg TID). Both patients at 1000 mg TID had DLTs (prolonged grade 3 nausea, vomiting, diarrhea, colitis). At 500 mg TID, Cmax ranged 35.7–182 ng/mL with zero PSA declines; the DSMB halted the trial for futility.
- **CRPC Phase Ib — Reformulated PDMX1001 (PMID 33737681)**: Nine men received PDMX1001 + abiraterone/prednisone. No DLTs occurred; RP2D was 1200 mg PO TID, maintaining plasma levels >0.2 µM. Diarrhea was commonest; 5/8 evaluable patients achieved PSA responses (2 undetectable PSA and radiographic responses).
- **Healthy Volunteer PK RCT — PEG-400 Solution (NCT04644705, PMID 39999124)**: Three-part randomized, double-blind, placebo-controlled trial (single 200–1600 mg; crossover vs 2000 mg tablet; 7-day 1200–1600 mg/day). No SAEs; mild-to-moderate GI AEs predominated. Mean AUClast was ~2-fold higher fed vs fasted, absorption was highly variable (some Cmax >2 µg/mL), PK was non-linear across 200–1600 mg, with no relevant 7-day accumulation.
- **COVID-19 Phase 2 RCT — Generic Tablet (NCT04399356, PMID 35138402)**: 73 outpatients received 2 g/day × 7 days vs placebo. Day 3 oropharyngeal clearance was non-significant (66.7% vs 55.9%; P=0.37), as was symptom duration (12.01 vs 14.61 days; difference −2.6, 95% CI −7.23 to 2.03). Well tolerated.
- **COVID-19 RCT — Nanohybrid CP-COV03 (KCT0007307, PMID 40750596)**: 300-patient double-blind, placebo-controlled RCT. No SAEs; CP-COV03 significantly improved all 12 FDA-recommended symptoms sustained >48 h and reduced SARS-CoV-2 viral load 56.7% within 16 h.
- **Localized Delivery Trials**: Open-label Phase 1 enema (150 mg/60 mL BID × 6 wk) in distal ulcerative colitis (n=17, PMID 37478412: 59% clinical remission, no SAEs); Phase 1 inhaled/intranasal UNI91104 (n=44, PMID 33842908: mild upper-airway irritation, reversible FEV1 drops in 4/34 active); PROTECT-V AAV subanalysis (n=32, PMID 41656183: ENT symptoms 7% vs 39%, P=0.04).

## 3. Observed Trial Regimens (Informational Only — Not Dosing Advice)

Investigational protocols—none validated for longevity—studied standard oral tablets at **500 mg TID** (MTD; 1000 mg TID toxic) and **2 g/day × 7 d**, **PDMX1001 1200 mg TID**, PEG-400 solution **200–1600 mg**, and enema **150 mg/60 mL BID × 6 wk**.

## 4. PK, Interactions, Lab Monitoring & Regulatory Status

- **PK & DDI**: Very low aqueous solubility, erratic non-linear absorption, ~2-fold fed effect (PMID 39999124), high plasma protein binding, extensive intestinal glucuronidation, and hepatic UGT1A1 glucuronidation / CYP1A2 hydroxylation (PMIDs 26068521, 38461686). Potent in vitro **CYP1A2** and **CYP2C8** inhibition raises interaction risks with sensitive substrates.
- **Trial Monitoring**: Electrolytes (K+, Na+, Mg2+) and eGFR/creatinine if GI losses occur; liver panel (AST/ALT/bilirubin); fasting glucose/HbA1c and lipids (metabolic uncoupling tracking); CBC and DDI review.
- **Regulatory & Contraindications**: Discontinued commercially in the US (Niclocide) and France (Tredemine); available in select EU markets (e.g., Yomesan, Germany). Contraindicated in hypersensitivity. Acute labeling lists no hepatic/renal adjustment due to minimal absorption, but chronic systemic safety is unestablished. Insufficient human pregnancy data (risk-benefit required). Bacterial S9 assays reported mutagenic nitroreduction metabolites (PMID 1944396), reinforcing caution against unmonitored long-term use.

```json
{
  "id": "niclosamide",
  "tier": 3,
  "category": "cells",
  "rx": true,
  "name_fr": "Niclosamide",
  "name_en": "Niclosamide",
  "subtitle_fr": "Anthelminthique repositionné • Modulateur mTORC1 / autophagie",
  "subtitle_en": "Repurposed anthelmintic • mTORC1 / autophagy modulator",
  "verdict_fr": "Niveau 3 — Exploratoire, fort frein pharmacocinétique, sans essai longévité humain",
  "verdict_en": "Tier 3 — Exploratory, major PK barrier, no human longevity trials",
  "profile_fr": "Anthelminthique salicylanilide hors brevet inscrit sur la liste des médicaments essentiels de l'OMS (téniasis). En préclinique, il induit un découplage mitochondrial léger (diabète murin), freine l'hyperactivation mTORC1 en stimulant l'autophagie (fragilité chez la souris âgée) et bloque l'axe endothélial H3K18la/ANO6 lié à la sénescence et aux thromboses du vieillissement. Chez l'humain, aucun essai sur la longévité n'existe ; la très faible biodisponibilité orale des comprimés classiques bloque l'exposition systémique.",
  "profile_en": "Off-patent salicylanilide anthelmintic on the WHO Essential Medicines List (tapeworm infections). Preclinically, it drives mild mitochondrial uncoupling (diabetic mice), suppresses mTORC1 hyperactivation while enhancing autophagy (aged-mouse frailty), and blocks the endothelial H3K18la/ANO6 senescence/thrombosis axis. Zero human longevity trials exist; severely poor oral bioavailability of marketed tablets blocks reliable systemic exposure.",
  "dose_form_fr": "Synthèse destinée au médecin — aucun schéma personnel ni automédication. Formes commerciales classiques : comprimés à croquer 500 mg (disponibilité arrêtée aux États-Unis et en France pour Tredemine, présente dans certains pays UE comme Yomesan). Schémas observés uniquement en essais cliniques (hors AMM) : 500 mg 3×/j en phase I prostatique (1000 mg 3×/j toxique), 2 g/j × 7 j (COVID-19), solution PEG-400 (200–1600 mg) et formulation PDMX1001 à 1200 mg 3×/j. Aucune posologie longévité validée.",
  "dose_form_en": "Physician-discussion summary only — no personal dosing or self-medication advice. Marketed legacy forms: 500 mg chewable tablets (discontinued in US and France/Tredemine; available in select EU markets such as Yomesan/Germany). Regimens observed strictly in investigational trials (off-label): 500 mg TID in CRPC Phase I (1000 mg TID caused DLTs), 2 g/day × 7 d (COVID-19), PEG-400 oral solution (200–1600 mg), and PDMX1001 1200 mg TID. No validated longevity dose exists.",
  "safety_fr": "Hors AMM pour la longévité, la fragilité ou les maladies métaboliques. Tolérance aiguë favorable comme anthelminthique peu absorbé, mais toxicités digestives dose-limitantes en exposition répétée (nausées, vomissements, diarrhées grade 3 et colite à 1000 mg 3×/j). Contre-indication : hypersensibilité. Données insuffisantes en grossesse (bénéfice/risque médical). Aucune donnée de sécurité humaine chronique. En contexte d'essai : surveillance eGFR, ionogramme (K+), bilan hépatique (ASAT/ALAT), HbA1c et lipides, et revue des interactions.",
  "safety_en": "Off-label for longevity, frailty, or metabolic indications. Acute safety as a poorly absorbed anthelmintic is favorable, yet repeated systemic dosing caused GI dose-limiting toxicities (grade 3 nausea, vomiting, diarrhea, colitis at 1000 mg TID). Contraindicated in hypersensitivity. Insufficient human pregnancy data (physician risk-benefit required). Chronic human safety is unestablished. Trial monitoring includes eGFR, electrolytes (K+), LFTs (AST/ALT), HbA1c/lipids, and interaction review.",
  "human_evidence_fr": "Aucun essai humain de longévité, fragilité ou diabète. Phase I cancer de prostate (NCT02532114, n=5) arrêtée pour futilité : Cmax 35,7–182 ng/mL à 500 mg 3×/j, zéro baisse du PSA et DLT à 1000 mg 3×/j. Phase Ib PDMX1001 (n=9) : >0,2 µM sans DLT, réponse PSA 5/8. RCT COVID-19 comprimé oral (NCT04399356, n=73) négatif sur la clairance à J3 (66,7 % vs 55,9 %, P=0,37). En revanche, le nanohybride CP-COV03 (KCT0007307, n=300) a amélioré les 12 symptômes (>48 h) et réduit la charge virale de 56,7 % à 16 h sans EIG.",
  "human_evidence_en": "No human trials for longevity, frailty, or diabetes. Prostate cancer Phase I (NCT02532114, n=5) halted for futility: Cmax 35.7–182 ng/mL at 500 mg TID, zero PSA declines, DLTs at 1000 mg TID. Phase Ib PDMX1001 (n=9) achieved >0.2 µM without DLTs and 5/8 PSA responses. Generic oral COVID-19 Phase 2 RCT (NCT04399356, n=73) was negative for Day 3 clearance (66.7% vs 55.9%, P=0.37). Conversely, nanohybrid CP-COV03 RCT (KCT0007307, n=300) improved all 12 symptoms (>48 h) and cut viral load 56.7% at 16 h with no SAEs.",
  "pk_liver_fr": "Très faible solubilité aqueuse et biodisponibilité systémique médiocre. L'essai RCT NCT04644705 (solution PEG-400 vs comprimé 2000 mg) montre un effet repas ×2 sur l'AUC, une cinétique non linéaire (200–1600 mg), une forte variabilité interindividuelle (parfois Cmax >2 µg/mL) et l'absence d'accumulation à 7 jours. Forte liaison protéique, glucuronoconjugaison intestinale massive, métabolisme hépatique via UGT1A1 et CYP1A2. Forte inhibition in vitro de CYP1A2 et CYP2C8 (risque d'interactions). Pas d'ajustement hépatique décrit en usage aigu local.",
  "pk_liver_en": "Very poor aqueous solubility and low oral bioavailability. RCT NCT04644705 (PEG-400 solution vs 2000 mg tablet) showed ~2-fold higher AUClast fed vs fasted, non-linear PK (200–1600 mg), wide inter-individual variability (some Cmax >2 µg/mL), and no 7-day accumulation. High plasma protein binding, extensive intestinal glucuronidation, and hepatic metabolism via UGT1A1 and CYP1A2. Potent in vitro CYP1A2 and CYP2C8 inhibition warrants DDI caution. Legacy acute labeling lists no hepatic dose adjustment due to minimal absorption.",
  "pmids": [
    "29856824",
    "33737681",
    "39999124",
    "35138402",
    "40750596",
    "38461686",
    "40274225",
    "43078769"
  ],
  "refs": [
    {
      "label": "PubMed — Schweizer et al., Phase I CRPC (PMID 29856824)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29856824/"
    },
    {
      "label": "PubMed — Walther et al., Oral PK RCT (PMID 39999124)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39999124/"
    },
    {
      "label": "PubMed — Cairns et al., Phase 2 COVID-19 RCT (PMID 35138402)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35138402/"
    },
    {
      "label": "PubMed — Kim et al., CP-COV03 Nanohybrid RCT (PMID 40750596)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40750596/"
    },
    {
      "label": "PubMed — Choi et al., Aging & Frailty Models (PMID 40274225)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40274225/"
    },
    {
      "label": "PubChem — Niclosamide Compound Summary (CID 4477)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/4477"
    }
  ]
}
```