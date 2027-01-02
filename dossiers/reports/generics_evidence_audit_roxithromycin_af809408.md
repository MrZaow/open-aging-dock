<!-- task_key=generics_evidence_audit:roxithromycin | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Roxithromycin — Translational Clinical Evidence Audit (TIER_4)

> **Doctor-Discussion Summary Only (`rx: true`).** No personal dosing, prescribing, or self-medication advice is provided. Roxithromycin (ATC `J01FA06`) is a prescription-only macrolide antibiotic marketed in Europe, Australia, and Asia, and **not FDA-approved in the United States**.

## 1. Verdict: TIER_4 — Not Recommended for Longevity
- **Zero human longevity or senolytic trials** exist; senolysis rests on a single *in vitro* fibroblast screen.
- **Negative cardiovascular outcome evidence** across large RCTs and a 19,217-patient meta-analysis refutes anti-atherosclerotic benefit.
- **Unfavorable chronic risk-benefit**: long-term systemic antibiotic exposure drives antimicrobial resistance (AMR), gut dysbiosis/*Clostridioides difficile* colitis, hepatic stress, and class-level QT/arrhythmia hazards.

## 2. Preclinical Longevity Rationale
In *Aging (Albany NY)* 2018 (PMID 30428454), Ozsvari et al. screened approved antibiotics in BrdU-induced senescent human fibroblasts (MRC-5/BJ) and identified azithromycin and roxithromycin—unlike parent erythromycin—as senolytic candidates. Crucially, the headline ~97% senescent-cell clearance and metabolic/autophagy follow-up assays in that paper used **azithromycin**, not roxithromycin. No animal lifespan or human senescence trial has been published for roxithromycin.

## 3. Human Clinical Trials & Meta-Analyses
| Study (PMID) | Design / Population | Observed Trial Regimen | Key Outcome |
| :--- | :--- | :--- | :--- |
| ROXIS (9259655, 10099908) | Double-blind RCT, n=202, unstable angina/NSTEMI (64% completed) | 150 mg PO BID x 30 d vs placebo | Day 30-31 triple endpoint lower (2% vs 9%, unadjusted p=0.032); non-significant by day 180 (8.69% vs 14.6%, p=0.259) |
| ISAR-3 (11445102) | Double-blind RCT, n=1,010, post-coronary stent | 300 mg PO QD x 28 d vs placebo | **Null primary**: restenosis 31% vs 29% (RR 1.08, 95% CI 0.92-1.26, p=0.43); TVR 19% vs 17% (p=0.30); 1-yr death/MI 7% vs 6% (p=0.45) |
| Andraws et al., *JAMA* (15928286) | Meta-analysis, 11 RCTs, n=19,217 CAD | Antichlamydial antibiotics vs control | **Null**: mortality 4.7% vs 4.6% (OR 1.02, p=0.83); MI OR 0.92 (p=0.19); MI/UA OR 0.91 (p=0.25) |
| Wallwork et al. (16467702) | Double-blind RCT, n=64, chronic rhinosinusitis | 150 mg PO QD x 3 mo vs placebo | Improved SNOT-20, endoscopy, saccharine transit, lavage IL-8 (p<0.05), mainly in low-IgE phenotype |
| Koh et al. (9163637) | Double-blind RCT, n=25, pediatric bronchiectasis | 4 mg/kg BID x 12 wk vs placebo | Improved sputum and airway responsiveness (p<0.01); no FEV1 change |

## 4. Cardiovascular Safety & Pharmacovigilance
- **BMJ Danish cohort (25139799)**: 7-day courses (roxithromycin n=588,988 vs penicillin V n=4,355,309). Clarithromycin increased cardiac death (adjusted RR 1.76, 95% CI 1.08-2.85), whereas roxithromycin did not (RR 1.04, 95% CI 0.72-1.51; +2 deaths/million courses).
- **COPD 3-yr cohort (42351625)**: Danish DNHSP registry (n=45,869 LAMA users >40 y). No excess MACE vs amoxicillin (HR 1.04, 95% CI 0.91-1.18, p=0.60; IPTW/IPCW HR 1.05, p=0.48), all-cause mortality, or CV death.
- **VigiBase 1968-2023 (39971867)**: Across 36,129,107 reports, macrolides showed disproportionality signals including QT prolongation, shock, and cardiac valve disorders (spontaneous reports cannot establish causal incidence).

## 5. PK, Contraindications & Lab Monitoring
- **Nonlinear PK (28039274; 3323163)**: Saturable oral absorption and ~96% saturable alpha-1-acid glycoprotein binding; predominant hepatic/biliary clearance (~7-10% renal). Simulations (n=63) show 300 mg QD yields **37% lower total AUC** and **53% lower free AUC** vs 150 mg BID (fAUC/MIC >20 at MIC 0.5 mg/L: 51% vs 82%). Half-life (~10-13 h) prolongs markedly in cirrhosis and rises in renal impairment.
- **Contraindications (EU/ANSM SmPC)**: Macrolide hypersensitivity, severe hepatic failure, myasthenia gravis, and vasoconstrictive ergot alkaloids (ergotism), colchicine, cisapride, pimozide/QT-prolonging drugs. CYP3A4 inhibition is weaker than erythromycin/clarithromycin; monitor theophylline if baseline >15 mg/L (3323163).
- **Monitoring (>2 wk physician-directed use)**: LFTs (AST/ALT, bilirubin), eGFR/creatinine, CBC, K+/Mg2+, and baseline QTc ECG; evaluate severe/persistent diarrhea (*C. difficile*).

## 6. Off-Label Status
Licensed only for susceptible acute bacterial infections outside the US; **strictly off-label** for chronic airway inflammation and unsupported for aging or senolysis. Not recommended as a longevity intervention outside formal clinical trials.

```json
{
  "id": "roxithromycin",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "Roxithromycine",
  "name_en": "Roxithromycin",
  "subtitle_fr": "Antibiotique macrolide (non approuvé FDA) — piste sénolytique in vitro seule",
  "subtitle_en": "Macrolide antibiotic (not FDA-approved) — in vitro senolytic hit only",
  "verdict_fr": "Tier 4 — Non recommandé en longévité (risque AMR/QT, ECR CV négatifs)",
  "verdict_en": "Tier 4 — Not recommended for longevity (AMR/QT risk, null CV RCTs)",
  "profile_fr": "La roxithromycine est un antibiotique macrolide semi-synthétique sur ordonnance (code ATC J01FA06, commercialisé hors États-Unis, non approuvé par la FDA). Elle suscite un intérêt en géroscience depuis son identification in vitro comme candidat sénolytique ciblant des fibroblastes humains sénescents (PMID 30428454), à l'instar de l'azithromycine mais contrairement à l'érythromycine. Ses effets immunomodulateurs sont étudiés dans certaines inflammations respiratoires chroniques. Aucun essai clinique humain n'a évalué son effet sur la sénescence, la santé cellulaire ou la longévité. L'usage hors AMM à long terme d'un antibiotique systémique pose un risque majeur d'antibiorésistance (AMR) et de dysbiose.",
  "profile_en": "Roxithromycin is a prescription semi-synthetic macrolide antibiotic (ATC J01FA06; marketed outside the US, not FDA-approved). It entered longevity discussions after an in vitro screen identified it alongside azithromycin—unlike parent erythromycin—as a candidate senolytic targeting senescent human fibroblasts (PMID 30428454). Anti-inflammatory/immunomodulatory effects have also been explored in chronic airway disease. However, no human clinical trials have tested senescence clearance, healthspan, or longevity endpoints. Chronic off-label repurposing of a systemic antibiotic raises major antimicrobial resistance (AMR) and microbiome-disruption concerns.",
  "dose_form_fr": "Synthèse destinée au dialogue médical uniquement — aucune recommandation posologique personnelle ni automédication. Formes orales génériques (comprimés pelliculés 150 mg / 300 mg selon les pays ; non commercialisé aux États-Unis). Régimes observés dans les essais publiés : 150 mg deux fois par jour pendant 30 jours dans l'étude pilote ROXIS (PMID 9259655), 300 mg une fois par jour pendant 28 jours dans ISAR-3 (PMID 11445102), et 150 mg une fois par jour pendant 3 mois dans la rhinosinusite chronique (PMID 16467702). Aucun schéma sénolytique ou de longévité n'est validé chez l'humain. Toute prescription reste strictement hors AMM hors infections bactériennes sensibles documentées.",
  "dose_form_en": "Doctor-discussion summary only — NO personal dosing or self-medication advice. Available as oral generic tablets (commonly 150 mg / 300 mg outside the US; not marketed in the US). Observed regimens in published clinical trials include 150 mg twice daily for 30 days in the ROXIS pilot (PMID 9259655), 300 mg once daily for 28 days in ISAR-3 (PMID 11445102), and 150 mg once daily for 3 months in chronic rhinosinusitis (PMID 16467702). No human senolytic or longevity regimen exists or has been validated. Use outside documented susceptible bacterial infections is strictly off-label and reserved for specialist evaluation.",
  "safety_fr": "Contre-indications majeures selon les RCP européens (ANSM/Rulid) : allergie aux macrolides, insuffisance hépatique sévère, myasthénie, et associations aux alcaloïdes de l'ergot de seigle (ergotamine, dihydroergotamine — ergotisme), à la colchicine, au cisapride ou au pimozide/médicaments allongeant le QT. Risques de classe : allongement du QT/torsades de pointes (signaux VigiBase incluant QT, chocs et valvulopathies, PMID 39971867), colite pseudomembraneuse (C. difficile), cytolyse hépatique et sélection d'antibiorésistance. Surveillance médicale si traitement prolongé (>2 semaines) : bilan hépatique (ASAT/ALAT, bilirubine), fonction rénale (DFGe/créatinine), NFS, ionogramme (K+, Mg2+) et ECG (QTc). Statut : Rx uniquement, hors AMM en longévité.",
  "safety_en": "Key EU SmPC contraindications include macrolide hypersensitivity, severe hepatic impairment, myasthenia gravis, and co-administration with vasoconstrictive ergot alkaloids (ergotamine, dihydroergotamine), colchicine, cisapride, or pimozide/QT-prolonging agents. Class hazards include QT prolongation/torsades de pointes (VigiBase reports highlight QT, shock, and valve signals, PMID 39971867), C. difficile pseudomembranous colitis, hepatotoxicity, and antimicrobial resistance (AMR). If prescribed beyond 2 weeks by a physician, monitoring typically covers LFTs (AST/ALT, bilirubin), renal function (eGFR/creatinine), CBC, electrolytes (K+, Mg2+), and baseline ECG (QTc). Status: Rx-only; off-label for longevity.",
  "human_evidence_fr": "Longévité / sénolyse : aucune étude humaine ; seul un criblage in vitro sur fibroblastes humains MRC-5/BJ identifie la roxithromycine comme hit sénolytique (la clairance de ~97 % et les dosages autophagiques détaillés concernent l'azithromycine, PMID 30428454). Cardiovasculaire : le signal pilote ROXIS à J31 (n=202, p=0,032, PMID 9259655) n'a pas été confirmé par ISAR-3 post-stent (n=1 010 : resténose 31 % vs 29 %, RR 1,08, p=0,43, PMID 11445102) ni par la méta-analyse JAMA de 11 ECR (n=19 217 : mortalité OR 1,02, p=0,83 ; IDM OR 0,92, p=0,19, PMID 15928286). Inflammation : modeste gain SNOT-20/IL-8 dans la rhinosinusite à bas IgE (n=64, PMID 16467702). Cohortes : pas de surmortalité cardiaque (RR 1,04, IC95 % 0,72-1,51, PMID 25139799) ni d'excès de MACE dans la BPCO (HR 1,04, p=0,60, PMID 42351625).",
  "human_evidence_en": "Longevity/senolysis: zero human trials; only an in vitro screen in MRC-5/BJ fibroblasts flagged roxithromycin as a senolytic hit (the ~97% clearance and metabolic assays reported in detail used azithromycin, PMID 30428454). Cardiovascular: ROXIS's day-31 pilot signal (n=202, p=0.032, PMID 9259655) was refuted by ISAR-3 post-stent (n=1,010: restenosis 31% vs 29%, RR 1.08, p=0.43, PMID 11445102) and a JAMA meta-analysis of 11 RCTs (n=19,217: mortality OR 1.02, p=0.83; MI OR 0.92, p=0.19, PMID 15928286). Airway inflammation: small CRS RCT (n=64) improved SNOT-20 and lavage IL-8 in low-IgE patients (PMID 16467702). Safety cohorts showed no excess cardiac death vs penicillin V (RR 1.04, 95% CI 0.72-1.51, PMID 25139799) or COPD MACE vs amoxicillin (HR 1.04, p=0.60, PMID 42351625).",
  "pk_liver_fr": "Absorption orale rapide mais saturable, fortement liée aux protéines plasmatiques (~96 %, principalement alpha-1-glycoprotéine acide, liaison saturable). Bonne pénétration tissulaire et intracellulaire (macrophages, poumons, sinus). Élimination majoritairement hépatique et biliaire/fécale, avec une faible excrétion rénale (~7-10 %) ; demi-vie d'environ 10 à 13 h chez l'adulte sain, nettement prolongée en cas de cirrhose hépatique (contre-indication si insuffisance hépatique sévère) et augmentée dans l'insuffisance rénale avancée. Inhibiteur du CYP3A4 plus faible que l'érythromycine ou la clarithromycine (cohérent avec le profil de mortalité cardiaque neutre observé en cohorte, PMID 25139799), mais les interactions critiques (alcaloïdes de l'ergot, colchicine, cisapride, pimozide, théophylline) demeurent contre-indiquées ou à surveiller strictement.",
  "pk_liver_en": "Rapid but saturable oral absorption with high, saturable plasma protein binding (~96%, primarily alpha-1-acid glycoprotein) and extensive tissue/phagocyte penetration (lungs, sinuses, macrophages). Clearance is predominantly hepatic/biliary into feces, with minor renal excretion (~7-10%). Elimination half-life is ~10-13 h in healthy adults but markedly prolonged in hepatic cirrhosis (contraindicated in severe hepatic failure) and increased in advanced renal impairment. Roxithromycin is a weaker CYP3A4 inhibitor than erythromycin or clarithromycin—consistent with its neutral cardiac-death cohort signal (PMID 25139799)—yet critical drug interactions (ergot alkaloids, colchicine, cisapride, pimozide, high-level theophylline) remain contraindicated or require close monitoring.",
  "pmids": [
    "42663598",
    "42655186",
    "42351625",
    "41911969",
    "41563522",
    "40372039"
  ],
  "refs": [
    {
      "label": "Ozsvari et al., Aging (2018) — Senolytic Screen (PMID 30428454)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30428454/"
    },
    {
      "label": "Neumann et al., Lancet (2001) — ISAR-3 RCT (PMID 11445102)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11445102/"
    },
    {
      "label": "Andraws et al., JAMA (2005) — CAD Meta-analysis (PMID 15928286)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15928286/"
    },
    {
      "label": "Wallwork et al., Laryngoscope (2006) — CRS RCT (PMID 16467702)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16467702/"
    },
    {
      "label": "Svanström et al., BMJ (2014) — Cardiac Death Cohort (PMID 25139799)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25139799/"
    },
    {
      "label": "Alispahic et al., Biomedicines (2026) — COPD MACE (PMID 42351625)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42351625/"
    }
  ]
}
```