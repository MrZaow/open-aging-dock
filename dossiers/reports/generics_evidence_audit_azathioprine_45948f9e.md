<!-- task_key=generics_evidence_audit:azathioprine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Azathioprine (`azathioprine`) — Verdict: `TIER_4`

> **Clinical Scope:** Prescription-only (`rx: true`) **doctor-discussion summary ONLY** — **no** personal dosing or self-medication advice. Regimens below are strictly **observed clinical trial regimens** from peer-reviewed studies.

### 1. Verdict Rationale (`TIER_4` — Negative Risk–Benefit for Healthy Aging)
Azathioprine is an off-patent purine antimetabolite prodrug cleaved to 6-mercaptopurine (6-MP) and activated via HGPRT into cytotoxic 6-thioguanine nucleotides (6-TGNs) incorporated into DNA. Indispensable in severe autoimmune disease and renal transplantation, it is **contraindicated for longevity or healthy-aging prevention**:

- **No longevity evidence:** Zero human RCTs or cohorts show lifespan extension, epigenetic-clock benefit, or all-cause mortality reduction in healthy adults.
- **Negative neurodegeneration RCT (AZA-PD):** Double-blind phase 2 trial (`PMID: 41389828`, *Lancet Neurol* 2026; n=66, ages 50–80, early Parkinson's disease) used an **observed trial regimen of 2 mg/kg/day orally for 12 months**. Primary off-state MDS-UPDRS gait-axial endpoint was **negative** (change 0.54 vs 0.13; effect size 0.438, 95% CI −0.694 to 1.57; p=0.78). Serious adverse events: **24% vs 12%** (placebo). Exploratory biomarker/sex-stratified signals remain hypothesis-generating only.
- **Confirming meta-analysis:** Review and meta-analysis (`PMID: 42992461`, *Immunotherapy* 2026; k=4, n=960) adding azathioprine and venglustat to passive α-synuclein immunotherapy was **null** (SMD 0.038, 95% CI −0.123 to 0.198; I²=30%).
- **Mortality/hospitalization harm in lung fibrosis (PANTHER-IPF):** RCT (`PMID: 22607134`, *N Engl J Med* 2012; n=77 vs 78 at interim) stopped early at mean 32 weeks: **triple therapy (prednisone + azathioprine + NAC)** increased **death (8 vs 1; p=0.01)** and **hospitalization (23 vs 7; p<0.001)** vs placebo. *Caveat:* triple regimen, not monotherapy.
- **Autoimmune benchmark (SONIC):** Moderate-to-severe Crohn's disease RCT (`PMID: 20393175`, *N Engl J Med* 2010; n=508), **observed trial regimen 2.5 mg/kg/day orally**: 30.0% steroid-free remission at week 26 vs 44.4% infliximab and 56.8% combo—disease-specific efficacy, not geroprotection.

### 2. Carcinogenicity, Genotoxicity & Safety
- **FDA Boxed Warning & IARC Group 1:** Classified **IARC Group 1 human carcinogen** (Vol. 100A, 2012). FDA boxed warning cites **malignancy** (post-transplant lymphomas, skin cancers, rare fatal hepatosplenic T-cell lymphoma [HSTCL] in IBD) and **mutagenic potential in both sexes**.
- **Lymphoma:** French cohort (`PMID: 29114832`, *JAMA* 2017; n=189,289 IBD adults, median 6.7 yr): **aHR 2.60** (95% CI 1.96–3.44; p<0.001) monotherapy vs unexposed; **aHR 6.11** (3.46–10.8) with anti-TNF.
- **Skin cancer & UVA DNA damage:** Meta-analysis (`PMID: 30393891`, *J Gastroenterol Hepatol* 2019; 13 studies, n=149,198): non-melanoma skin cancer **RR 1.88** (95% CI 1.48–2.38; p<0.001; melanoma RR 1.22, 95% CI 0.90–1.65, NS). DNA 6-TG + UVA generates ROS and mutagenic guanine sulfonate photoproducts bypassed by error-prone Y-family polymerases (`PMID: 16166520`, *Science* 2005).
- **Other risks:** Severe myelosuppression, opportunistic infections, hepatotoxicity (mainly post-transplant; <1% in RA), idiosyncratic pancreatitis, GI intolerance, and fetal harm / intrahepatic cholestasis of pregnancy.

### 3. Pharmacogenetics, Interactions & Off-Label Status
- **Regulatory status:** US FDA-approved ONLY as adjunct for renal homotransplantation and active rheumatoid arthritis. **Longevity, healthy aging, PD, and IBD** are **off-label**.
- **CPIC (`PMID: 30447069`, *Clin Pharmacol Ther* 2019):** *TPMT* (~0.3% homozygous, ~10% heterozygous in European/African ancestry) and *NUDT15* loss-of-function variants drive severe 6-TGN myelosuppression.
- **Interactions:** **Allopurinol** inhibits xanthine oxidase (FDA label: reduce to **~1/3–1/4 usual dose**); **febuxostat** is **not recommended**. Avoid live vaccines.
- **FDA contraindications:** Hypersensitivity; **pregnancy in RA**; RA patients previously treated with **alkylating agents**.

### 4. Lab Monitoring (Per Prescribing Label)
- **Baseline:** *TPMT* and *NUDT15* genotype/phenotype.
- **CBC + platelets:** Weekly (month 1), twice monthly (months 2–3), then monthly (more often after dose changes).
- **Organ & safety:** LFTs (ALT, AST, ALP, bilirubin), **eGFR/creatinine** (dose reduction in severe renal impairment), amylase/lipase if abdominal pain occurs, and skin-cancer exams with UVA photoprotection. (**Lipids, HbA1c, K+** are not drug-mandated targets.)

```json
{
  "id": "azathioprine",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Azathioprine",
  "name_en": "Azathioprine",
  "subtitle_fr": "Antimétabolite purique immunosuppresseur (sur ordonnance) — cancérogène IARC groupe 1",
  "subtitle_en": "Prescription purine antimetabolite immunosuppressant — IARC Group 1 carcinogen",
  "verdict_fr": "Niveau 4 — Contre-indiqué en longévité / prévention chez l'adulte sain (balance bénéfice-risque négative)",
  "verdict_en": "Tier 4 — Contraindicated for longevity / healthy aging prevention (negative risk-benefit balance)",
  "profile_fr": "L'azathioprine est un promédicament immunosuppresseur (dérivé purique) converti en 6-mercaptopurine puis en nucléotides 6-thioguanine (6-TGN) cytotoxiques qui s'incorporent à l'ADN. Ce document est une synthèse pour discussion médicale uniquement, jamais un conseil d'automédication. Indication FDA : prévention du rejet de greffe rénale et polyarthrite rhumatoïde active. L'usage en longévité, vieillissement sain ou neuroprotection est strictement hors AMM/off-label. Son profil génotoxique, myélosuppresseur et cancérogène (avertissement encadré FDA ; IARC groupe 1) exclut tout emploi préventif chez l'adulte sain.",
  "profile_en": "Azathioprine is a prescription purine antimetabolite prodrug converted to 6-mercaptopurine and cytotoxic 6-thioguanine nucleotides (6-TGNs) that incorporate into DNA. This summary is strictly for physician discussion, never personal dosing or self-medication advice. FDA-approved indications are renal homotransplant rejection prophylaxis and active rheumatoid arthritis; longevity, healthy-aging, or neuroprotective use is strictly off-label. Its genotoxic, myelosuppressive, and carcinogenic profile (FDA boxed warning; IARC Group 1) precludes preventive use in healthy adults.",
  "dose_form_fr": "Comprimés oraux sécables de 50 mg (Rx uniquement). Schémas observés uniquement en essais cliniques encadrés (aucune posologie personnelle recommandée) : 2 mg/kg/j PO pendant 12 mois dans AZA-PD (Parkinson précoce, PMID 41389828) ; 2,5 mg/kg/j PO en monothérapie ou bithérapie dans SONIC (Crohn, PMID 20393175). Une réduction drastique (env. 1/3 à 1/4 de la dose habituelle) est exigée par l'étiquette FDA en cas d'inhibiteur de la xanthine oxydase tel que l'allopurinol ; le fébuxostat est déconseillé. Génotypage TPMT/NUDT15 recommandé avant toute instauration (CPIC, PMID 30447069).",
  "dose_form_en": "Oral scored 50 mg tablets (Rx only). Observed clinical trial regimens only (never personal dosing guidance): 2 mg/kg/day orally for 12 months in AZA-PD (early Parkinson's disease, PMID 41389828); 2.5 mg/kg/day orally in SONIC (Crohn's disease, PMID 20393175). FDA labeling mandates reducing azathioprine to roughly 1/3–1/4 of the usual dose with allopurinol and advises against concomitant febuxostat due to xanthine oxidase inhibition. TPMT and NUDT15 genotyping/phenotyping is recommended prior to initiation per CPIC guidelines (PMID 30447069).",
  "safety_fr": "Avertissement encadré FDA : risque accru de cancers (lymphomes post-greffe, lymphome T hépatosplénique rare et fatal dans les MICI, cancers cutanés) et potentiel mutagène chez l'homme et la femme. L'incorporation d'ADN 6-TG sensibilise aux UVA avec lésions oxydatives mutagènes (PMID 16166520). Risques majeurs : myélosuppression sévère (aggravée par déficits TPMT/NUDT15), infections opportunistes, hépatotoxicité, pancréatite idiosyncrasique et toxicité fœtale (cholestase gravidique). Contre-indications FDA : hypersensibilité, grossesse dans la polyarthrite rhumatoïde, antécédent d'alkylants (risque tumoral prohibitif). Surveillance obligatoire : NFS/plaquettes (hebdo mois 1, bimensuelle mois 2–3, puis mensuelle), bilan hépatique (ASAT, ALAT, PAL, bilirubine), fonction rénale/eGFR et examen dermatologique ; K+/lipides/HbA1c ne sont pas spécifiques au médicament.",
  "safety_en": "FDA boxed warning highlights malignancy risk (post-transplant lymphomas, skin cancers, rare fatal hepatosplenic T-cell lymphoma in IBD) and mutagenic potential in men and women. DNA 6-TG incorporation plus UVA induces mutagenic oxidative DNA damage (PMID 16166520). Major risks include severe myelosuppression (amplified by TPMT/NUDT15 deficiency), opportunistic infections, hepatotoxicity, idiosyncratic pancreatitis, and fetal harm/intrahepatic cholestasis of pregnancy. FDA contraindications: hypersensitivity, pregnancy for rheumatoid arthritis, and prior alkylating agents in RA. Required monitoring: CBC/platelets (weekly month 1, twice monthly months 2–3, then monthly), LFTs (AST, ALT, ALP, bilirubin), eGFR/renal function, and routine skin-cancer screening with UVA photoprotection; K+, lipids, and HbA1c are not drug-mandated targets.",
  "human_evidence_fr": "Aucune étude humaine ne démontre un bénéfice sur la longévité, la mortalité toutes causes ou le vieillissement sain. Dans AZA-PD (essai randomisé phase 2, n=66, Parkinson précoce, PMID 41389828), le critère principal MDS-UPDRS axial à 12 mois est négatif (taille d'effet 0,438 ; IC95 % −0,694 à 1,57 ; p=0,78) avec plus d'événements indésirables graves (24 % vs 12 %). La méta-analyse 2026 (k=4, n=960, PMID 42992461) confirme l'absence de bénéfice clinique (SMD 0,038). Dans PANTHER-IPF (trithérapie prednisone+AZA+NAC, PMID 22607134), l'arrêt prématuré à 32 semaines a révélé plus de décès (8 vs 1, p=0,01) et d'hospitalisations (23 vs 7). Côté oncologie : lymphome aHR 2,60 en monothérapie (n=189 289, PMID 29114832) et cancers cutanés non mélanomes RR 1,88 (n=149 198, PMID 30393891). Efficacité prouvée uniquement dans des maladies auto-immunes (ex. SONIC, PMID 20393175).",
  "human_evidence_en": "No human trial demonstrates healthy-aging, epigenetic, or all-cause mortality benefit. In AZA-PD (phase 2 RCT, n=66, early Parkinson's disease, PMID 41389828), the 12-month primary MDS-UPDRS gait-axial endpoint was negative (effect size 0.438, 95% CI −0.694 to 1.57; p=0.78), with serious adverse events in 24% vs 12%. A 2026 meta-analysis including azathioprine (k=4, n=960, PMID 42992461) remained null (SMD 0.038, 95% CI −0.123 to 0.198). In PANTHER-IPF (prednisone+AZA+NAC triple therapy, PMID 22607134), DSMB halted the arm at mean 32 weeks for excess death (8 vs 1, p=0.01) and hospitalization (23 vs 7, p<0.001). Observational cancer signals are robust: lymphoma aHR 2.60 in monotherapy (n=189,289, PMID 29114832) and NMSC RR 1.88 (n=149,198, PMID 30393891). Efficacy is confined to autoimmune/transplant disease (e.g., SONIC, PMID 20393175).",
  "pk_liver_fr": "Bonne absorption orale ; pic de radioactivité plasmatique à 1–2 h (demi-vie des métabolites soufrés ~5 h, non représentative de l'azathioprine parente dont les taux sanguins restent <1 µg/mL). Liaison modérée aux protéines plasmatiques (~30 %) ; partiellement dialysable. Clivage rapide en 6-mercaptopurine, puis métabolisme hépatique et érythrocytaire par trois voies concurrentes : activation via HGPRT en nucléotides 6-TGN actifs, inactivation par TPMT (et déphosphorylation des 6-TGN par NUDT15) et oxydation par la xanthine oxydase (XO). Aucune trace urinaire inchangée après 8 h ; clairance rénale peu prédictive mais prudence/réduction en insuffisance rénale. L'hépatotoxicité (PAL, bilirubine, transaminases) survient surtout après greffe rénale (<1 % dans la polyarthrite rhumatoïde) et régresse généralement à l'arrêt.",
  "pk_liver_en": "Well absorbed orally; peak plasma radioactivity occurs at 1–2 hours, with sulfur-labeled metabolite decay half-life of ~5 hours (parent drug blood levels <1 mcg/mL; plasma protein binding ~30%, partially dialyzable). Rapidly cleaved to 6-mercaptopurine and cleared hepatically and in erythrocytes via three competing pathways: activation via HGPRT to 6-thioguanine nucleotides (6-TGNs), inactivation by TPMT (with NUDT15 hydrolyzing active 6-TGN triphosphates), and oxidation by xanthine oxidase (XO). No unchanged azathioprine or 6-MP is detectable in urine after 8 hours; renal clearance poorly predicts effect, though dose reduction is practiced in renal impairment. Hepatotoxicity (ALP, bilirubin, transaminases) occurs mainly post-transplant (<1% in RA) and usually reverses upon withdrawal.",
  "pmids": [
    "41389828",
    "42992461",
    "22607134",
    "20393175",
    "29114832",
    "30393891",
    "16166520",
    "30447069"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Azathioprine Tablets Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8429e025-b79d-dae7-e053-2a91aa0a7fe5"
    },
    {
      "label": "CPIC Guideline — Thiopurines (TPMT & NUDT15)",
      "url": "https://cpicpgx.org/guidelines/guideline-for-thiopurines-and-tpmt/"
    },
    {
      "label": "IARC Monographs Vol. 100A — Pharmaceuticals (2012)",
      "url": "https://publications.iarc.who.int/Book-And-Report-Series/Iarc-Monographs-On-The-Identification-Of-Carcinogenic-Hazards-To-Humans/Pharmaceuticals-2012"
    },
    {
      "label": "AZA-PD Phase 2 RCT — Lancet Neurol 2026 (PMID 41389828)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41389828/"
    },
    {
      "label": "PANTHER-IPF RCT — N Engl J Med 2012 (PMID 22607134)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22607134/"
    },
    {
      "label": "French IBD Lymphoma Cohort — JAMA 2017 (PMID 29114832)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29114832/"
    }
  ]
}
```