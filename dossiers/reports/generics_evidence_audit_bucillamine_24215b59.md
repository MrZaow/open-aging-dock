<!-- task_key=generics_evidence_audit:bucillamine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Bucillamine — Translational Clinical Evidence Audit (`TIER_4`)

> **Doctor-discussion summary ONLY.** Bucillamine is a prescription-only DMARD approved in Japan (1987, PMDA) and South Korea for rheumatoid arthritis (RA), **not approved by the FDA or EMA**. Nothing here constitutes personal dosing, prescribing, or self-medication advice.

## 1. Rationale vs. Human Longevity Evidence
Bucillamine (ATC `M01CC02`, KEGG `D01809`, CAS `65002-17-7`) is a dithiol cysteine derivative related to D-penicillamine. Preclinical studies show intracellular glutathione (GSH) replenishment, Nrf2 signaling, Th1 suppression via its disulfide metabolite **SA981** (PMID:10782806), VCAM-1 inhibition in HUVECs (PMID:14975366), and reduced post-infarction cardiac remodeling in mice (PMID:18689493).

**Zero human RCTs or cohorts evaluate bucillamine for aging, healthspan, frailty, biological-age markers, or mortality.** Non-RA repurposing has stalled:
- **COVID-19 Phase 3 (`NCT04504734`, n=713):** *Terminated* (July 2023 readout: missed statistical significance on Day 28 hospitalization/death; ~5.5% conditional power).
- **Acute gout (`NCT02330796`, Phase 2):** Completed; reviews note insufficient Phase 3 data (PMID:30244605).
- **Cystinuria (`NCT02942420`, Phase 2):** Unknown status (FDA orphan designation only, no approval).

## 2. Landmark Human Clinical Trials (RA)
Human RCTs are modest, older Japanese/Korean RA studies:
- **Ichikawa et al., 2005 (PMID:17029087; DB-RCT, n=71, 96 wk):** Early RA randomized to MTX (8 mg/wk + folic acid 5 mg/wk), BUC (200 mg/d), or combo. ACR20: 79.2% (combo) vs 43.5% (MTX, p=0.008) and 45.8% (BUC, p=0.0178); Total Sharp Score rise 12.6 vs 28.0 for pooled monotherapies (p=0.0468). AE rates did not differ significantly.
- **Kurasawa et al., 2014 (PMID:24252035; open-label RCT, n=55 randomized, 2 yr):** Post-infliximab withdrawal, BUC+MTX cut flares to 31.8% vs 63.0% on MTX alone (p=0.045); 6 MTX dropouts excluded; 7 BUC interruptions (rash, proteinuria, non-compliance).
- **Kim et al., 1997 (PMID:9194208; RCT, n=46):** Comparable response vs D-penicillamine (27% vs 33%), trend to fewer AEs.
- **Yasuda et al., 1994 (PMID:8151586; DB-RCT, n=24, 3 mo):** 100 mg/d add-on to gold improved activity (p=0.0032); small clinical deltas.
- **10-year cohort (PMID:17278020; n=118):** 50% discontinued by 2.4 years; 15% retained at 10 years (~1/3 of dropouts from AEs).

## 3. Observed Trial Regimens (NOT Personal Dosing)
Historical RA trials/labeling studied oral **100–300 mg/day** (e.g., 100 mg/d add-on; 200 mg/d mono/combo; PMID:8346463, PMID:17029087). Terminated `NCT04504734` tested 100 or 200 mg TID (up to 600 mg/d). Study arms only—not dosing guidance.

## 4. Safety, Monitoring & Contraindications
Bucillamine carries **serious idiosyncratic organ toxicities** incompatible with preventive longevity use:
- **Membranous nephropathy (BCL-MN):** IgG1-predominant, NELL-1-positive, segmental subepithelial deposits, diffuse foot process effacement (PMID:40050703; n=29 vs 98 p-MN). Most resolve within ~1 yr post-withdrawal, yet **AKI requiring hemodialysis** occurred (PMID:41579307). A 2026 landmark cohort (PMID:43146624; n=169 initiated, 40 at 6 mo, 7 events UPCR ≥0.5 g/gCr) found higher 6-month UPCR predicted progression (age-adjusted HR 3.62, 95% CI 1.62–8.09 per 0.1 g/gCr; small-event caveat); median UPCR fell 1.06→0.15 g/gCr off-drug.
- **ILD / pneumonitis:** Claims cohort (11,430 MTX users; PMID:43077435) showed an exploratory ILD signal (Gray's p=0.0477; cHR 1.75, 95% CI 0.998–3.07; non-causal), plus hypersensitivity pneumonitis reports (PMID:29744266, PMID:1582337).
- **Yellow nail syndrome (YNS):** Thickened yellow nails, lymphedema, pleural effusion, including **chylothorax persisting post-withdrawal** (PMID:40159157).
- **Other:** Leukopenia, agranulocytosis, thrombocytopenia, hepatotoxicity, rash, oral ulcers.
- **Monitoring (RA care):** Baseline/periodic urinalysis & quantitative UPCR, creatinine/eGFR, BUN, CBC/platelets, AST/ALT/ALP, nail and lung exams.
- **Contraindications:** Thiol hypersensitivity, severe renal or hematologic disease, pregnancy/lactation restrictions.

## 5. PK Profile & Verdict
Rapid oral absorption; short plasma `t1/2` ≈1.0–1.2 h (`Tmax` ~1.0 h, `Cmax` ~313.6 ng/mL, `AUC` ~0.75 h·µg/mL after 200 mg PO, JAPIC data). Thiol-disulfide exchange yields active **SA981** (and SA679) rather than major CYP metabolism, limiting classic CYP interactions; predominantly renal clearance. **Verdict `TIER_4`:** Zero longevity RCTs, terminated Phase 3 COVID-19 trial, no FDA/EMA approval, low retention, and severe renal/pulmonary/YNS risks outweigh speculative antioxidant rationale.

```json
{
  "id": "bucillamine",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Bucillamine",
  "name_en": "Bucillamine",
  "subtitle_fr": "DMARD dithiol (PR, Japon/Corée) · non approuvé FDA/EMA",
  "subtitle_en": "Dithiol DMARD (RA, Japan/Korea) · unapproved FDA/EMA",
  "verdict_fr": "Tier 4 — Balance bénéfice-risque défavorable en longévité (zéro RCT vieillissement, toxicités rénales/pulmonaires majeures).",
  "verdict_en": "Tier 4 — Unfavorable risk-benefit for longevity (zero aging RCTs, major renal/pulmonary/YNS toxicities).",
  "profile_fr": "Dérivé dithiol de la cystéine proche de la D-pénicillamine (ATC M01CC02, KEGG D01809), approuvé sur ordonnance au Japon (1987, PMDA) et en Corée du Sud dans la polyarthrite rhumatoïde (PR), mais non autorisé par la FDA ni l'EMA. Voie anti-inflammatoire et antioxydante intracellulaire (précurseur du glutathion, activation Nrf2, inhibition Th1 et VCAM-1 via le métabolite SA981). Hors indication PR, aucun essai humain ne cible la longévité, la fragilité ou la mortalité. Son profil de toxicités idiosyncrasiques (néphropathie extramembraneuse, syndrome des ongles jaunes, pneumopathie interstitielle) rend son usage hors AMM en prévention du vieillissement défavorable. Synthèse destinée uniquement au dialogue médical.",
  "profile_en": "Synthetic dithiol cysteine derivative structurally related to D-penicillamine (ATC M01CC02, KEGG D01809), approved by prescription in Japan (1987, PMDA) and South Korea for rheumatoid arthritis (RA), but not approved by the FDA or EMA. Exhibits intracellular antioxidant and immunomodulatory activity (glutathione precursor, Nrf2 signaling, Th1 and VCAM-1 suppression via metabolite SA981). Outside RA, no human trial evaluates longevity, healthspan, frailty, or mortality. Idiosyncratic organ toxicities (membranous nephropathy, yellow nail syndrome, interstitial lung disease signal) outweigh speculative geroprotective rationale. Doctor-discussion summary only.",
  "dose_form_fr": "Forme orale (comprimés sur ordonnance au Japon/Corée uniquement). Aucune recommandation posologique personnelle : les données ci-dessous décrivent uniquement des schémas observés dans les essais historiques. Dans la PR, les essais publiés ont évalué des doses quotidiennes totales de 100 à 300 mg/j (souvent 100 mg/j en ajout au sel d'or ou 200 mg/j en monothérapie/association au méthotrexate, PMID 17029087). L'essai de phase 3 COVID-19 interrompu (NCT04504734, n=713) a testé 100 mg ou 200 mg 3×/j (jusqu'à 600 mg/j). Hors AMM en Europe et aux États-Unis (désignation orpheline FDA uniquement dans la cystinurie, sans AMM).",
  "dose_form_en": "Oral tablet formulation (prescription-only in Japan/South Korea). No personal dosing advice: figures below reflect observed historical trial regimens only. In RA, published trials studied total daily regimens of 100–300 mg/day (commonly 100 mg/day add-on to gold or 200 mg/day in monotherapy/MTX combination, PMID 17029087). The terminated COVID-19 Phase 3 trial (NCT04504734, n=713) evaluated 100 mg or 200 mg TID (up to 600 mg/day). Unapproved off-label in the US and EU (FDA orphan designation only for cystinuria, no marketing approval).",
  "safety_fr": "Toxicités idiosyncrasiques potentiellement graves, incompatibles avec un usage préventif : néphropathie extramembraneuse (IgG1/NELL-1, dépôts segmentaires ; rémission fréquente après arrêt, mais cas d'IRA nécessitant hémodialyse, PMID 40050703, 41579307) ; un UPCR élevé à 6 mois prédit une protéinurie ≥ 0,5 g/gCr (HR ajusté 3,62 par 0,1 g/gCr, PMID 43146624). Signal exploratoire de pneumopathie interstitielle (cHR 1,75, IC95% 0,998–3,07, PMID 43077435), syndrome des ongles jaunes avec chylothorax irréversible (PMID 40159157), cytopénies (leucopénie, agranulocytose, thrombopénie) et hépatotoxicité. Contre-indications : hypersensibilité aux thiols, atteinte rénale sévère, hémopathie grave, grossesse/allaitement. Suivi indispensable : BU/UPCR, créatinine/DFGe, NFS-plaquettes, AST/ALT/PAL, examen unguéal et pulmonaire.",
  "safety_en": "Potentially severe idiosyncratic toxicities incompatible with preventive use in healthy adults: membranous nephropathy (IgG1/NELL-1, segmental deposits; often reverses after withdrawal, yet AKI requiring hemodialysis is reported, PMID 40050703, 41579307); higher 6-month UPCR predicts proteinuria ≥ 0.5 g/gCr (age-adjusted HR 3.62 per 0.1 g/gCr, PMID 43146624). Exploratory ILD signal in Japanese claims data (cHR 1.75, 95% CI 0.998–3.07, PMID 43077435), yellow nail syndrome with irreversible chylothorax (PMID 40159157), cytopenias (leukopenia, agranulocytosis, thrombocytopenia), and hepatotoxicity. Contraindications: thiol/D-penicillamine hypersensitivity, severe renal disease, severe hematologic disorders, pregnancy/lactation restrictions. Required monitoring: urinalysis/UPCR, creatinine/eGFR, CBC with platelets, AST/ALT/ALP, nail and lung checks.",
  "human_evidence_fr": "Zéro essai contrôlé randomisé (RCT) ni cohorte humaine en longévité, santé métabolique, fragilité ou mortalité. Preuves humaines concentrées dans la PR (petits essais japonais/coréens) : association MTX + bucillamine supérieure aux monothérapies à 96 semaines (n=71, ACR20 79,2 % vs 43,5 % MTX et 45,8 % BUC ; progression Sharp 12,6 vs 28,0, p=0,0468, PMID 17029087) ; réduction des rechutes à 2 ans après arrêt d'infliximab (31,8 % vs 63,0 %, p=0,045, n=55 randomisés, 7 arrêts sous BUC, PMID 24252035) ; efficacité comparable à la D-pénicillamine (n=46, PMID 9194208). En repositionnement : phase 3 COVID-19 arrêtée sans significativité statistique (NCT04504734, n=713) et phase 2 goutte aiguë sans confirmation phase 3.",
  "human_evidence_en": "Zero human RCTs or cohorts evaluating longevity, aging biomarkers, frailty, or mortality. Human evidence is concentrated in small Japanese/Korean RA trials: MTX + bucillamine outperformed either monotherapy over 96 weeks (n=71, ACR20 79.2% vs 43.5% MTX and 45.8% BUC; Total Sharp Score rise 12.6 vs 28.0, p=0.0468, PMID 17029087); reduced 2-year flare rates after infliximab discontinuation (31.8% vs 63.0%, p=0.045, n=55 randomized, 7 BUC interruptions, PMID 24252035); comparable response to D-penicillamine (n=46, PMID 9194208). Repurposing stalled: Phase 3 COVID-19 trial was terminated without meeting its primary statistical endpoint (NCT04504734, n=713), and acute gout lacks Phase 3 confirmation.",
  "pk_liver_fr": "Absorption orale rapide et demi-vie plasmatique courte (t1/2 ≈ 1,0–1,2 h ; Tmax ≈ 1,0 h ; Cmax ≈ 313,6 ng/mL ; AUC ≈ 0,75 h·µg/mL après 200 mg PO selon les données JAPIC). Biotransformation rapide par échanges thiol-disulfure et liaison aux protéines plasmatiques formant le métabolite disulfure intracellulaire actif SA981 (et le dérivé méthylé SA679), plutôt que par métabolisme hépatique CYP450 majeur — limitant les interactions CYP classiques. Élimination majoritairement rénale (prudence/contre-indication en insuffisance rénale). Bien que non principalement CYP-dépendant, des atteintes hépatiques rares imposent un suivi périodique des transaminases (AST/ALT/PAL) selon la pratique PMDA.",
  "pk_liver_en": "Rapid oral absorption with short plasma elimination half-life (t1/2 ≈ 1.0–1.2 h; Tmax ≈ 1.0 h; Cmax ≈ 313.6 ng/mL; AUC ≈ 0.75 h·µg/mL after 200 mg PO per JAPIC labeling). Rapidly undergoes thiol-disulfide exchange and plasma protein binding to form the active intramolecular disulfide metabolite SA981 (and methylated SA679) rather than extensive hepatic CYP450 metabolism, minimizing classic CYP-mediated drug interactions. Predominantly renal clearance (caution/contraindication in renal impairment). Despite minimal CYP reliance, rare drug-induced hepatotoxicity warrants periodic AST/ALT/ALP surveillance per PMDA practice.",
  "pmids": [
    "17029087",
    "24252035",
    "9194208",
    "40050703",
    "43146624",
    "41579307",
    "43077435",
    "40159157"
  ],
  "refs": [
    {
      "label": "Ichikawa 2005 — MTX+Bucillamine Early RA RCT (PMID 17029087)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17029087/"
    },
    {
      "label": "Kurasawa 2014 — Post-Infliximab RCT (PMID 24252035)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24252035/"
    },
    {
      "label": "Sawa 2025 — Bucillamine-Induced Membranous Nephropathy (PMID 40050703)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40050703/"
    },
    {
      "label": "Sudo 2026 — 6-Month UPCR Landmark Cohort (PMID 43146624)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43146624/"
    },
    {
      "label": "Funaki 2026 — Add-on DMARDs & ILD Claims Cohort (PMID 43077435)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43077435/"
    },
    {
      "label": "ClinicalTrials.gov — NCT04504734 (COVID-19 Phase 3, Terminated)",
      "url": "https://clinicaltrials.gov/study/NCT04504734"
    }
  ]
}
```