<!-- task_key=generics_evidence_audit:cromolyn_sodium_mast_cell_stabilizer_inhaled | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Inhaled Cromolyn Sodium (`TIER_3`)

> **Scope:** Doctor-discussion summary only for an off-patent Rx drug (`rx: true`). Not personal dosing advice, not an anti-aging or senolytic therapy, and not recommended off-label for longevity.

### 1. Verdict & Regulatory Status
- **Verdict:** `TIER_3` — weak/mixed evidence for aging; favorable 72-week safety, **negative Phase III primary endpoint** in early AD, and **zero human longevity/healthspan RCTs**.
- **Category:** `inflammation` (khellin-derived mast-cell stabilizer blocking calcium influx and histamine/leukotriene release; no bronchodilator or senolytic action).
- **Status:** Introduced in 1969; FDA-approved nebulized solution (`20 mg/2 mL`) is indicated solely for **asthma prophylaxis** and **bronchospasm prevention** (exercise, cold air, pollutants, allergens). Nasal/ophthalmic/oral forms cover rhinitis, conjunctivitis, and mastocytosis. **Longevity, inflammaging, AD, ALS, and IPF cough remain unapproved/investigational.**

### 2. Landmark Human Clinical Trials
- **Early AD — COGNITE Phase III (`PMID 42920249`, NCT02547818, *J Alzheimers Dis*, Dec 2026):** 4-arm double-blind factorial RCT (`n=619` randomized; mITT `n=594`; CSF Aβ42 180–690 pg/mL; CDR-Global 0.5): inhaled cromolyn 17.1 mg, oral ibuprofen 10 mg, ALZT-OP1 combo, or placebo for **72 wk**. **Primary endpoint not met:** Week 72 CDR-SB diff vs cromolyn `0.16` (95% CI `-0.58` to `0.90`, `p=0.675`) and vs ibuprofen `0.40` (95% CI `-0.32` to `1.13`, `p=0.276`). Exploratory APOE4 non-carrier trend vs placebo (`-0.96`, 95% CI `-2.00` to `0.08`, `p=0.069`) was non-significant. Safe and well tolerated.
- **IPF Cough — PA101 Phase 2 (`PMID 28923239`, NCT02412020, *Lancet Respir Med*, 2017):** Crossover RCTs (2 wk active / 2 wk washout). In **IPF (n=24)**, PA101 (`40 mg` TID via eFlow®) reduced daytime cough by **31.1%** vs placebo (LS means ratio `0.67`, 95% CI `0.48–0.94`, `p=0.0241`). No benefit in **chronic idiopathic cough (n=27)** (`6.2%` adj. reduction, `p=0.31`). No serious AEs.
- **Asthma Cochrane Reviews:** ICS outperformed SCG across 17 pediatric (`n=1,279`; FEV1 `+0.07 L`, exacerbations `-1.18/yr`) and 8 adult RCTs (`n=321`; FEV1 `+0.21 L`, exacerbations `-3.30/yr`) (`PMID 16625584`, 2006). Versus placebo in children (`23 RCTs`, `n=1,026`), evidence was insufficient with likely publication bias (`PMID 18843630`, 2008).

### 3. Observed Label & Trial Regimens (Not Personal Advice)
- **FDA asthma label (DailyMed):** 1 sterile vial (`20 mg/2 mL`, 10 mg/mL) via power-operated nebulizer (6–8 L/min), 4×/day prophylactically or before triggers. Not for injection; do not mix with other nebulizer drugs.
- **Trial regimens:** COGNITE (`PMID 42920249`): `17.1 mg` inhaled ± `10 mg` oral ibuprofen (72 wk). Elderly PK (`PMID 28856569`): `17.1` / `34.2 mg` single/double doses. PA101 (`PMID 28923239`, `32944204`): `40 mg` TID (80 mg PK) via eFlow®.

### 4. Pharmacokinetics & Organ Clearance
- **Bioavailability:** ~8–10% conventional nebulizer (~1% oral Nalcrom®), vs ~25% PA101/eFlow® (~8× AUC vs Intal™, `PMID 32944204`).
- **Elderly PK (`PMID 28856569`, n=26, 55–75 y):** Inhaled `17.1` / `34.2 mg` gave plasma Cmax `46.69 ± 32.97` / `96.75 ± 46.22 ng/mL` (tmax ~22 min, t½ ~1.8 h) and minimal CSF Cmax `0.24 ± 0.08` / `0.34 ± 0.17 ng/mL` (tmax 3.45–3.72 h).
- **Elimination:** Negligible hepatic metabolism; rapid unchanged excretion (~equal urine/bile).

### 5. Safety, Contraindications & Lab Monitoring
- **Contraindications:** Hypersensitivity to cromolyn sodium. Ineffective in acute status asthmaticus.
- **Adverse events:** Transient cough, mild wheezing, nasal congestion, nausea, sneezing; rarely severe bronchospasm, anaphylaxis, angioedema, eosinophilic pulmonary infiltrates, pericarditis, or vasculitis (causality sometimes unclear). Historical Pregnancy Category B; sparse >65 y label data.
- **Lab monitoring:** No routine blood panel (`eGFR`, lipids, `HbA1c`, `K+`) is mandated by inhaled FDA labeling. Physicians may follow **spirometry/peak flow** and symptom diaries, **CBC/eosinophils** for suspected hypersensitivity, and **baseline eGFR/LFTs** if eFlow® exposure, severe renal/hepatic impairment (Intal-class caution), or co-prescribed NSAIDs apply.

### 6. Verified References
`PMID 42920249` (COGNITE 2026) · `PMID 28923239` (PA101 2017) · `PMID 28856569` (Elderly PK 2017) · `PMID 32944204` (PA101 PK 2020) · `PMID 16625584` & `18843630` (Cochrane 2006/2008) · `PMID 32491405` (StatPearls `NBK557473`)

```json
{
  "id": "cromolyn_sodium_mast_cell_stabilizer_inhaled",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Cromoglycate de sodium (inhalé)",
  "name_en": "Cromolyn sodium (inhaled)",
  "subtitle_fr": "Stabilisateur mastocytaire inhalé (Rx) — inflammation & neuro-inflammation",
  "subtitle_en": "Inhaled mast-cell stabilizer (Rx) — inflammation & neuroinflammation",
  "verdict_fr": "Preuve longévité faible / mitigée — Phase III Alzheimer négative (non indiqué hors AMM)",
  "verdict_en": "Weak / mixed longevity evidence — negative Phase III AD trial (not indicated off-label)",
  "profile_fr": "Dérivé de la khelline introduit en 1969, le cromoglycate de sodium est un médicament d'ordonnance (Rx) stabilisateur des mastocytes qui inhibe indirectement l'influx calcique et la libération d'histamine et de leucotriènes, sans effet bronchodilatateur ni antihistaminique intrinsèque. En géroscience, son intérêt repose sur la modulation de l'inflammaging et de la neuro-inflammation microgliale (données précliniques), et non sur une action sénolytique : il ne détruit pas sélectivement les cellules sénescentes. Son usage clinique reste prophylactique dans l'asthme et la prévention du bronchospasme, après échec en Phase III dans la maladie d'Alzheimer précoce (ALZT-OP1).",
  "profile_en": "A khellin derivative introduced in 1969, cromolyn sodium is a prescription (Rx) mast-cell stabilizer that indirectly blocks calcium entry to inhibit release of histamine and leukotrienes, with no intrinsic bronchodilator or antihistamine activity. In geroscience, interest centers on dampening inflammaging and microglial neuroinflammation (largely preclinical); it is not a true senolytic and does not selectively clear senescent cells. Clinical utility remains prophylactic (asthma and bronchospasm prevention), following a failed Phase III primary endpoint in early Alzheimer's disease (ALZT-OP1).",
  "dose_form_fr": "Synthèse de discussion médicale uniquement (aucun conseil posologique personnel). Forme approuvée FDA (solution pour inhalation nébulisée) : ampoules stériles 20 mg/2 mL (10 mg/mL) via nébuliseur motorisé (6-8 L/min ; non injectable, ne pas mélanger à d'autres médicaments dans le nébuliseur), schéma de référence notice 4×/jour en prophylaxie de l'asthme ou avant un facteur déclenchant. Schémas observés dans les essais cliniques : 17,1 mg inhalé (avec ibuprofène oral 10 mg, ALZT-OP1) dans COGNITE (72 sem.), 17,1 ou 34,2 mg en dose unique (PK sujet âgé), et 40 mg 3×/jour via eFlow® (PA101, 2 sem.).",
  "dose_form_en": "Doctor-discussion summary only (no personal dosing advice). FDA-approved nebulized inhalation solution: sterile 20 mg/2 mL (10 mg/mL) unit-dose vials via power-operated nebulizer (6-8 L/min; not for injection; do not mix with other nebulizer drugs), label reference regimen four times daily for asthma prophylaxis or shortly before triggers. Observed clinical trial regimens: 17.1 mg inhaled (with oral ibuprofen 10 mg, ALZT-OP1) in COGNITE (72 wk), single/double 17.1 or 34.2 mg doses (elderly PK), and 40 mg three times daily via eFlow® nebulizer (PA101, 2 wk).",
  "safety_fr": "Contre-indication : hypersensibilité au cromoglycate de sodium. Sans rôle dans l'état de mal asthmatique aigu (bronchodilatation requise). Effets fréquents/locaux : toux transitoire, sifflements, congestion nasale, nausées, éternuements ; rarement bronchospasme sévère, anaphylaxie, œdème de Quincke, infiltrats pulmonaires avec éosinophilie, péricardite ou vascularite (imputabilité parfois incertaine). Aucun bilan biologique systémique standard (DFGe, lipides, HbA1c, K+) n'est imposé par la notice inhalée ; le médecin peut suivre spirométrie/DEP, NFS/éosinophiles si symptômes d'hypersensibilité, et DFGe/bilan hépatique de référence en cas d'exposition systémique accrue (eFlow®, insuffisance rénale/hépatique sévère ou co-prescription d'AINS).",
  "safety_en": "Contraindication: hypersensitivity to cromolyn sodium. No role in acute status asthmaticus. Common/local adverse events: transient cough, mild wheezing, nasal congestion, nausea, sneezing; rarely severe bronchospasm, anaphylaxis, angioedema, pulmonary infiltrates with eosinophilia, pericarditis, or vasculitis (causality sometimes unclear). No routine systemic blood monitoring (eGFR, lipids, HbA1c, K+) is mandated by inhaled FDA labeling; clinicians may track spirometry/peak flow, CBC/eosinophils for hypersensitivity, and baseline eGFR/liver enzymes if higher systemic exposure (eFlow®), severe renal/hepatic impairment, or concomitant NSAIDs are involved.",
  "human_evidence_fr": "Aucun ECR humain sur la longévité, la mortalité ou la durée de vie en bonne santé. 1) COGNITE Phase III (NCT02547818, n=619, mITT n=594, 72 sem., PMID 42920249) : ALZT-OP1 (cromoglycate inhalé + ibuprofène) n'a pas atteint son critère principal CDR-SB vs cromoglycate (diff. 0,16 ; IC95% -0,58 à 0,90 ; p=0,675) ni vs ibuprofène (0,40 ; p=0,276). Signal exploratoire non significatif chez les non-porteurs APOE4 vs placebo (-0,96 ; p=0,069) ; bonne tolérance. 2) PA101 Phase 2 (NCT02412020, PMID 28923239) : -31,1 % de toux diurne dans la FPI (n=24, p=0,0241), aucun effet dans la toux chronique idiopathique (n=27, p=0,31). 3) Méta-analyses Cochrane asthme : corticoïdes inhalés supérieurs (PMID 16625584) et preuves insuffisantes vs placebo chez l'enfant avec biais de publication (PMID 18843630).",
  "human_evidence_en": "Zero human longevity, mortality, or healthspan RCTs. 1) COGNITE Phase III (NCT02547818, n=619, mITT n=594, 72 wk, PMID 42920249): ALZT-OP1 (inhaled cromolyn + oral ibuprofen) missed its primary CDR-SB endpoint vs cromolyn (diff 0.16, 95% CI -0.58 to 0.90, p=0.675) and vs ibuprofen (0.40, p=0.276). Exploratory APOE4 non-carrier trend vs placebo (-0.96, p=0.069); safe and well tolerated. 2) PA101 Phase 2 crossover (NCT02412020, PMID 28923239): 31.1% daytime cough reduction in IPF (n=24, p=0.0241), no benefit in chronic idiopathic cough (n=27, p=0.31). 3) Cochrane asthma reviews: inferior to inhaled corticosteroids (PMID 16625584) and insufficient vs placebo in children with likely publication bias (PMID 18843630).",
  "pk_liver_fr": "Biodisponibilité systémique faible et dépendante du dispositif : ~8-10 % avec nébuliseur classique (vs ~1 % par voie orale Nalcrom®), mais ~25 % avec la formulation concentrée PA101 via eFlow® (ASC ×8 vs Intal™, PMID 32944204). Chez le sujet âgé sain (55-75 ans, n=26, PMID 28856569), 17,1 et 34,2 mg inhalés donnent une Cmax plasmatique de 46,69 et 96,75 ng/mL (Tmax ~22 min, t½ ~1,8 h) et une pénétration LCR minime (Cmax 0,24 et 0,34 ng/mL à 3,5-3,7 h). Aucun métabolisme hépatique CYP significatif : élimination inchangée rapide à parts égales dans l'urine et la bile. Sans toxicité hépatique connue, mais prudence en cas d'insuffisance rénale ou hépatique sévère (notice Intal).",
  "pk_liver_en": "Systemic bioavailability is low and device-dependent: ~8-10% with conventional nebulizers (vs ~1% oral Nalcrom®), rising to ~25% with concentrated PA101 via eFlow® (~8-fold AUC vs Intal™, PMID 32944204). In healthy older adults (55-75 y, n=26, PMID 28856569), 17.1 and 34.2 mg inhaled doses yielded plasma Cmax 46.69 and 96.75 ng/mL (tmax ~22 min, t½ ~1.8 h) with minimal CSF exposure (Cmax 0.24 and 0.34 ng/mL at 3.5-3.7 h). No significant CYP hepatic metabolism; excreted rapidly unchanged roughly equally in urine and bile. No known hepatotoxicity, though historical Intal-class labeling advises caution/dose reduction in severe renal or hepatic impairment.",
  "pmids": [
    "42920249",
    "28923239",
    "28856569",
    "32944204",
    "16625584",
    "18843630",
    "32491405"
  ],
  "refs": [
    {
      "label": "COGNITE Phase III (ALZT-OP1) — PubMed PMID 42920249",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42920249/"
    },
    {
      "label": "PA101 Phase 2 IPF Cough (Lancet Respir Med) — PMID 28923239",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28923239/"
    },
    {
      "label": "Elderly PK (Cromolyn + Ibuprofen) — PMID 28856569",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28856569/"
    },
    {
      "label": "Cochrane Review: ICS vs SCG in Asthma — PMID 16625584",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16625584/"
    },
    {
      "label": "DailyMed FDA Label: Cromolyn Sodium Inhalation Solution",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0209cd6c-5c43-0b93-e063-6294a90ac964"
    },
    {
      "label": "NCBI StatPearls: Cromolyn Sodium (NBK557473)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK557473/"
    }
  ]
}
```