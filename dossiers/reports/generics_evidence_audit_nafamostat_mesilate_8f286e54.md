<!-- task_key=generics_evidence_audit:nafamostat_mesilate | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Nafamostat Mesilate — Translational Longevity & Rx Evidence Audit

**Verdict: TIER_4 — Unsuitable for chronic off-label longevity use (acute inpatient Rx only)**
*Doctor-discussion summary ONLY; never personal dosing, prescribing, or self-medication guidance.*

## 1. Regulatory & Off-Patent Status
Nafamostat mesilate is a long-off-patent synthetic serine protease inhibitor approved for decades in **Japan and South Korea** (e.g., Futhan) for acute/chronic pancreatitis, disseminated intravascular coagulation (DIC), and extracorporeal circuit anticoagulation (CRRT/hemodialysis/ECMO). It is **not marketed with routine FDA or EMA approval** (orphan designations and CRRT development programs exist outside longevity care). Any geroprotective or anti-aging use is strictly **unproven and off-label**.

## 2. Human Clinical Evidence vs. Longevity Claims
- **Aging / Longevity / Senescence RCTs:** **Zero.** PubMed shows no human RCTs evaluating lifespan, healthspan, epigenetic clocks, frailty, or chronic cardiometabolic/cognitive endpoints. Complement/KNG1 modulation in sepsis proteomics and mice (PMID 41999944) reflects acute critical-illness biology, not geroprotection.
- **CRRT / ECMO Anticoagulation (predominantly East Asian, heavily observational):**
  - *Crit Care* 2025 (16 studies, n=4,349; CRD420251110062, PMID 41444652): vs conventional anticoagulants, bleeding RR 0.53 (95% CI 0.29–0.97, P=0.040), comparable filter life (MD -1.23 h); vs no anticoagulation, filter life +4.84 h (P=0.042) and in-hospital mortality RR 0.87 (95% CI 0.77–0.97, P=0.015).
  - *Kidney Dis* 2026 (2 RCTs, 11 observational, n=1,383, PMID 41909499): vs heparin in high bleeding risk, bleeding RR 0.38 (95% CI 0.20–0.74; LMWH RR 0.20; platelets <100×10⁹/L RR 0.25); mortality RR 1.20 (P=0.256).
  - *Front Med* 2026 (8 studies, n=969 vs no anticoagulation, PMID 42985103): longer filter life (P=0.01), fewer filters (P<0.0001), unchanged systemic aPTT/PT/INR, lower mortality (P=0.02). *J Vis Exp* 2026 (n=1,189, PMID 42965335) warns mortality gains stem mainly from nonrandomized studies.
  - *Front Pharmacol* 2026 (17 studies, n=1,893, PMID 42889164): bleeding OR 0.61 (95% CI 0.43–0.86); filter life MD 1.29 h.
  - *Hemodial Int* 2026 IPTW cohort (n=81, PMID 43140375): no significant 48-h bleeding, transfusion, or clotting differences vs regional citrate; hyperkalemia appeared only in the nafamostat arm (mostly persistent baseline).
- **Post-ERCP Pancreatitis (PEP):** *Clin Pharmacol Ther* 2024 (7 RCTs, n=2,962, PMID 38032816): 20 mg OR 0.50 (95% CI 0.30–0.82), 50 mg OR 0.48 (95% CI 0.24–0.96). *Medicine* 2023 (8 RCTs, n=3,210, PMID 37832051): 4.6% vs 8.5% (RR 0.50), preoperative benefit only, no severe-PEP reduction (RR 0.91). Umbrella review (*BMC Med* 2026, PMID 42972564): Class III suggestive evidence.
- **COVID-19 (TMPRSS2):** ASCOT open-label RCT (NCT04483960, n=160, *NEJM Evid* 2023, PMID 38320527) closed early: 28-day death/organ support 5% vs 11% (aOR 0.40, 95% CrI 0.12–1.34; inconclusive). RACONA (*J Clin Med* 2023, PMID 37892756) randomized only 15/131 screened patients.

## 3. Observed Trial Regimens & Pharmacokinetics
Approved formulations are **IV infusion only** due to rapid esterase breakdown and poor oral solubility. Observed inpatient regimens (descriptive only): CRRT 10–20 mg/h fixed or post-filter aPTT-targeted 2.5–5 mg/h (46–70 s, *Sci Rep* 2026, PMID 42477433); RACONA 0.10 mg/kg/h IV × 7 d (PMID 37892756); pre-ERCP 20–50 mg IV (PMID 38032816). An investigational oral MAD study (KCT0005647, n=8/arm, *Transl Clin Pharmacol* 2026, PMID 42416313) tested 100–400 mg QID × 7 d: steady-state Tmax 0.50–0.88 h (parent), 1.75–2.00 h (6-amidino-2-naphthol, AN), 2.50–3.50 h (4-guanidinobenzoic acid, GBA); terminal half-lives 0.61–3.84 h, 21.24–31.44 h (AN), 8.28–14.70 h (GBA); supraproportional accumulation at 400 mg QID (parent ratio 23.86; AN 7.43–13.73).

## 4. Safety, Contraindications & Monitoring
- **Severe acute hazards:** JADER (Q1 2004–Q3 2024, n=2,051 valid reports, PMID 42470012) flagged **anaphylactic shock (n=746)**, **shock (n=341)**, and **hyperkalemia (n=200)** across 4 algorithms; **58.55% occurred on day 1** (median 1 d; 82.63% within 30 d). ASCOT (PMID 38320527): **hyperkalemia 9% vs 1%**, **clinically relevant bleeding 8% vs 1%**. FAERS (233 NM reports, PMID 42889164): DIC (likely confounded by indication), GI hemorrhage, decreased platelets.
- **Contraindications:** Known hypersensitivity; extreme caution/avoidance in hyperkalemia, active bleeding/coagulopathy, renal dysfunction without ICU monitoring, and pregnancy.
- **Hospital Monitoring:** 24-h allergy/hemodynamic surveillance on initiation; serial **K+**, **eGFR/creatinine**, **aPTT/PT/INR** (post-filter aPTT in CKRT), and **CBC/platelets** (leukopenia/thrombocytopenia). Baseline HbA1c/lipids serve general preventive framing only.

```json
{
  "id": "nafamostat_mesilate",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Nafamostat mésilate",
  "name_en": "Nafamostat Mesilate",
  "subtitle_fr": "Inhibiteur de sérine protéases IV (soins aigus) — usage longévité non démontré",
  "subtitle_en": "IV serine protease inhibitor (acute care) — unproven for longevity",
  "verdict_fr": "Niveau 4 — Inadapté à la longévité hors AMM (réservé aux soins aigus hospitaliers ; aucun essai anti-âge chez l'humain)",
  "verdict_en": "Tier 4 — Unsuitable for off-label longevity use (acute inpatient care only; zero human aging or healthspan trials)",
  "profile_fr": "Le nafamostat mésilate est un inhibiteur synthétique génériqué à large spectre des sérine protéases (thrombine, trypsine, kallicréine, complément, TMPRSS2). Il est approuvé au Japon et en Corée du Sud (ex. Futhan) pour la pancréatite aiguë, la coagulation intravasculaire disséminée (CIVD) et l'anticoagulation des circuits extracorporels (CRRT/ECMO). Il ne dispose d'aucune AMM de routine auprès de la FDA ni de l'EMA. Sur le plan géroscientifique, la piste reste purement théorique (modulation de la thrombo-inflammation et du complément) : aucun essai humain ne démontre de bénéfice sur le vieillissement, la sénescence cellulaire ou la longévité en bonne santé. Résumé destiné exclusivement au dialogue avec un médecin.",
  "profile_en": "Nafamostat mesilate is an off-patent, broad-spectrum synthetic serine protease inhibitor (targeting thrombin, trypsin, kallikrein, complement cascades, and TMPRSS2). It is approved in Japan and South Korea (e.g., Futhan) for acute pancreatitis, disseminated intravascular coagulation (DIC), and extracorporeal circuit anticoagulation (CRRT/ECMO). It holds no routine FDA or EMA marketing authorization. From a geroscience standpoint, any longevity rationale remains purely speculative (thromboinflammation and complement modulation): zero human clinical trials show benefit on aging, cellular senescence, frailty, or healthspan. Doctor-discussion summary only; not personal medical or dosing advice.",
  "dose_form_fr": "Forme approuvée : perfusion intraveineuse (IV) hospitalière uniquement (faible solubilité/stabilité orale). Régimes observés dans les essais (descriptifs uniquement, aucune posologie personnelle) : en CRRT/CKRT, perfusions continues empiriques de 10–20 mg/h ou titrées à 2,5–5 mg/h selon l'aPTT post-filtre cible 46–70 s (PMID 42477433) ; dans l'essai COVID-19 RACONA, 0,10 mg/kg/h IV pendant 7 jours (PMID 37892756) ; en prophylaxie de la pancréatite post-CPRE, protocoles IV de 20 mg ou 50 mg pré-procédure (PMID 38032816). Une forme orale expérimentale a été évaluée en phase 1 chez des volontaires sains (100–400 mg 4×/j sur 7 jours ; KCT0005647, PMID 42416313), sans validation clinique chronique.",
  "dose_form_en": "Approved formulation: hospital intravenous (IV) infusion only (poor oral stability/solubility). Observed trial regimens (descriptive only — NEVER personal dosing instructions): in CRRT/CKRT, empirical continuous infusions of 10–20 mg/h or post-filter aPTT-guided titration at 2.5–5 mg/h targeting 46–70 s (PMID 42477433); in the RACONA COVID-19 trial, 0.10 mg/kg/h IV for 7 days (PMID 37892756); in post-ERCP pancreatitis prophylaxis, pre-procedure IV regimens of 20 mg or 50 mg (PMID 38032816). An investigational oral tablet underwent Phase 1 PK testing in healthy men (100–400 mg QID for 7 days; KCT0005647, PMID 42416313), with no chronic outpatient efficacy validation.",
  "safety_fr": "Risque aigu majeur incompatible avec un usage ambulatoire prolongé. Pharmacovigilance JADER (2004–2024, n=2 051, PMID 42470012) : choc anaphylactique (n=746), choc (n=341) et hyperkaliémie (n=200) ; 58,55 % surviennent dès le jour 1 (médiane : 1 jour). Essai ASCOT (COVID-19, PMID 38320527) : hyperkaliémie 9 % vs 1 % et saignements pertinents 8 % vs 1 %. Signaux FAERS (PMID 42889164) : CIVD, hémorragie digestive, thrombopénie. Contre-indications : hypersensibilité connue ; prudence extrême si hyperkaliémie, coagulopathie, insuffisance rénale ou grossesse. Suivi hospitalier requis : surveillance allergique/hémodynamique sur 24 h, K+, eGFR/créatinine, aPTT/PT/INR, NFS-plaquettes (HbA1c/lipides uniquement pour le bilan préventif global).",
  "safety_en": "Major acute hazard profile incompatible with unmonitored outpatient or chronic longevity use. JADER post-marketing data (2004–2024, n=2,051, PMID 42470012) flagged anaphylactic shock (n=746), shock (n=341), and hyperkalemia (n=200); 58.55% occurred on day 1 (median: 1 day). ASCOT COVID-19 RCT (PMID 38320527): hyperkalemia 9% vs 1% and clinically relevant bleeding 8% vs 1% vs usual care. FAERS signals (PMID 42889164): DIC, GI hemorrhage, thrombocytopenia. Contraindications: known hypersensitivity; extreme caution with hyperkalemia, coagulopathy, renal impairment, or pregnancy. Required inpatient monitoring: 24-h allergy/hemodynamic surveillance, serum K+, eGFR/creatinine, aPTT/PT/INR, CBC/platelets (baseline HbA1c/lipids only for general risk framing).",
  "human_evidence_fr": "Aucun essai contrôlé randomisé (ECR) humain n'a évalué le nafamostat pour le vieillissement, la longévité, la sénescence ou la santé cardiovasculaire chronique. Les preuves humaines concernent les soins aigus (surtout en Asie de l'Est) : en épuration extrarénale (16 études, n=4 349, PMID 41444652), moins de saignements vs anticoagulants classiques (RR 0,53 ; P=0,040) et mortalité hospitalière réduite vs sans anticoagulant (RR 0,87 ; P=0,015), surtout sur cohortes observationnelles. Vs héparine à haut risque hémorragique (n=1 383, PMID 41909499) : RR saignement 0,38. En post-CPRE (7 ECR, n=2 962, PMID 38032816), baisse des pancréatites (OR 0,50 à 20 mg ; Classe III suggestive, PMID 42972564). En COVID-19 (ASCOT, n=160, PMID 38320527), arrêt prématuré non concluant (ORa 0,40 ; CrI 95 % 0,12–1,34).",
  "human_evidence_en": "Zero human RCTs have evaluated nafamostat for aging, longevity, cellular senescence, or chronic cardiometabolic outcomes. Human evidence is strictly acute-care and predominantly East Asian: in blood purification (16 studies, n=4,349, PMID 41444652), lower bleeding vs conventional anticoagulants (RR 0.53; P=0.040) and lower in-hospital mortality vs no anticoagulation (RR 0.87; P=0.015), heavily driven by observational cohorts. High-bleeding-risk CRRT vs heparin (n=1,383, PMID 41909499): bleeding RR 0.38. In post-ERCP pancreatitis (7 RCTs, n=2,962, PMID 38032816), lower incidence (20 mg OR 0.50; Class III suggestive umbrella evidence, PMID 42972564). In hospitalized COVID-19 (ASCOT, n=160, PMID 38320527), early closure precluded definitive conclusions (aOR 0.40; 95% CrI 0.12–1.34).",
  "pk_liver_fr": "Pharmacocinétique IV incompatible avec un usage chronique : hydrolyse estérasique sanguine ultra-rapide et demi-vie plasmatique très courte imposant une perfusion continue hospitalière (PMID 42889164). Les métabolites principaux — 6-amidino-2-naphtol (AN) et acide 4-guanidinobenzoïque (GBA) — persistent plus longtemps que la molécule mère. En phase 1 orale MAD chez l'homme sain (KCT0005647, PMID 42416313), Tmax à l'équilibre : 0,50–0,88 h (parent), 1,75–2,00 h (AN), 2,50–3,50 h (GBA) ; demi-vies terminales : 0,61–3,84 h, 21,24–31,44 h et 8,28–14,70 h ; ratio d'accumulation de 23,86 à 400 mg 4×/j (7,43–13,73 pour AN). Élimination surtout extrahépatique (estérases) plutôt que CYP ; risque d'hyperkaliémie tubulaire rénale imposant un suivi électrolytique.",
  "pk_liver_en": "IV pharmacokinetics are unsuitable for chronic outpatient use: ultra-rapid esterase hydrolysis in blood yields a very short plasma half-life requiring continuous hospital infusion (PMID 42889164). Major metabolites — 6-amidino-2-naphthol (AN) and 4-guanidinobenzoic acid (GBA) — persist far longer than parent drug. In a Phase 1 healthy-male oral MAD trial (KCT0005647, PMID 42416313), steady-state Tmax was 0.50–0.88 h (parent), 1.75–2.00 h (AN), and 2.50–3.50 h (GBA), with terminal half-lives of 0.61–3.84 h, 21.24–31.44 h, and 8.28–14.70 h; accumulation ratio hit 23.86 for parent at 400 mg QID (none at 100/200 mg) and 7.43–13.73 for AN. Clearance is primarily extrahepatic esterase-driven rather than classic CYP metabolism, yet renal tubular potassium retention mandates close electrolyte monitoring.",
  "pmids": [
    "41444652",
    "41909499",
    "42985103",
    "42889164",
    "38320527",
    "38032816",
    "42470012",
    "42416313"
  ],
  "refs": [
    {
      "label": "Crit Care 2025 — Blood purification meta-analysis (n=4,349)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41444652/"
    },
    {
      "label": "Kidney Dis 2026 — NM vs heparin in high-risk CRRT (n=1,383)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41909499/"
    },
    {
      "label": "Front Pharmacol 2026 — ECMO/CRRT & FAERS safety study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42889164/"
    },
    {
      "label": "NEJM Evid 2023 — ASCOT COVID-19 RCT (NCT04483960)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38320527/"
    },
    {
      "label": "Clin Pharmacol Ther 2024 — PEP meta-analysis (7 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38032816/"
    },
    {
      "label": "Medicine 2026 — JADER safety analysis (2,051 AE reports)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42470012/"
    }
  ]
}
```