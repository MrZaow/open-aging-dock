<!-- task_key=generics_evidence_audit:celiprolol | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Celiprolol — Translational Clinical Evidence Audit (Rx-Only)

**Disclaimer:** Doctor-discussion summary ONLY (`rx: true`). Not personal dosing or self-medication advice; never start, adjust, or abruptly stop a beta-blocker without physician oversight.

## 1. Verdict: TIER_3 — Niche Vascular Evidence, No General Longevity Data
Celiprolol is a hydrophilic **β1-selective blocker with partial β2-agonist (vasodilating) activity**. As a **general geroprotector**, human evidence is **absent** (zero aging, healthspan, or all-cause mortality RCTs in normotensive adults). It warrants **TIER_3** (not TIER_4) due to an established European hypertension safety profile, vascular-protection signals in rare **vascular Ehlers-Danlos syndrome (vEDS)**, and modest metabolic surrogate improvements in hypertension.

## 2. Regulatory & Off-Label Status
- **EU / UK / France:** Nationally licensed Rx generic for **essential hypertension** (effort angina in select markets); **off-label** for vEDS, though widely used in European referral centers.
- **US (FDA):** **Not approved for any indication.** Orphan Drug and Breakthrough Therapy designations granted for vEDS (*Edsivo*), but FDA issued a CRL requiring a pivotal RCT. Decentralized Phase 3 **DiSCOVER** (`NCT05432466`) is recruiting under an FDA SPA.
- **Longevity:** Off-label and unvalidated worldwide.

## 3. Landmark Human Clinical Evidence
- **BBEST (Ong et al., *Lancet* 2010; PMID 20825986; `NCT00190411`):** Open-label, blinded-endpoint RCT in clinical vEDS (n=53; 33 *COL3A1*+), stopped early at 47±5 mo. Arterial events: 5/25 (20%) vs 14/28 (50%) controls (HR 0.36; 95% CI 0.15–0.88; p=0.040). Limits: small, unblinded, no placebo, 20/53 unconfirmed *COL3A1*.
- **French Cohort (Frank et al., *JACC* 2019; PMID 30999998):** Retrospective *COL3A1*+ vEDS series (n=144, ≤17 yr, median 5.3 yr; 90.3% celiprolol). Survival 71.6% (95% CI 50–90%). Celiprolol linked to better survival (p=0.0004), higher at 400 vs <400 mg/d (p=0.003). Observational confounding possible.
- **ARCADE (Jeunemaitre et al., *Circulation* 2025; PMID 39906986; `NCT02597361`):** Double-blind RCT (n=57, 2 yr): **irbesartan** vs placebo added to background celiprolol in vEDS. Composite arterial/imaging endpoint: 8/29 (27.6%) vs 15/28 (53.6%) (HR 0.42; 95% CI 0.17–0.99; p<0.05); recurrent RR 0.37 (p=0.002); 11 hypotension events (4 downtitrated). Shows residual risk on celiprolol alone.
- **Reviews:** Saputra et al. (*Med Sci* 2025; PMID 40559232; n=323) report fewer vEDS arterial events/hospitalizations, with dizziness/hypotension limiting some users. For thoracic aortic aneurysm broadly, Tanriverdi et al. (*Vascul Pharmacol* 2025; PMID 40204023; 4 β-blocker RCTs, n=161) found **no proven benefit** (events RR 0.74; 95% CI 0.20–2.71; low certainty).
- **Metabolic RCT (Malminiemi et al., *Cardiovasc Drugs Ther* 2000; PMID 10755203):** 12-mo trial (n=169 dyslipidemic hypertensive nondiabetics): insulin sensitivity +22% (p<0.01), lower OGTT glucose/insulin AUCs, TG −15%, fasting leptin −14%; negligible cholesterol change. No hard CV or longevity endpoints.

## 4. Observed Trial Regimens (NOT Personal Dosing)
- **Hypertension (UK SmPC):** 200 mg PO once daily (morning, fasted), up to 400 mg/d.
- **vEDS Studies:** Uptitrated by 100 mg every 6 mo to 400 mg/d (BID in BBEST; dosage-error correction noted in abstract). ARCADE added irbesartan 150→300 mg/d to celiprolol.

## 5. PK, Clearance & Interactions
Hydrophilic, nonlinear oral bioavailability (~30–70%), lowered by food. **t½ ≈ 5–6 h** (PD ≥24 h). Minimal CYP metabolism; excreted largely unchanged via **bile/feces and urine (~50/50)**. **OATP1A2/2B1** and **P-gp** substrate. **Grapefruit juice** cuts AUC/Cmax ~80–90% (PMID 40122403); **orange juice** cut Cmax 89% and AUC 83% (n=10; PMID 15001969). Chlorthalidone, HCTZ, and theophylline lower bioavailability.

## 6. Contraindications & Lab Monitoring
- **Contraindications (UK SmPC):** Cardiogenic shock, uncontrolled HF, sick sinus/SA block, 2nd/3rd-degree AV block, HR ≤50 bpm, SBP <100 mmHg, CrCl <15 mL/min, acute asthma, untreated pheochromocytoma, metabolic acidosis, severe PAOD/Raynaud's, concomitant **theophylline**. Avoid verapamil/diltiazem without ECG. Never stop abruptly (rebound ischemia/hypertension; dissection risk in vEDS).
- **Monitoring:** BP/HR, ECG (conduction risk), **eGFR/CrCl** (watch HR at 15–40 mL/min), **K+** (with ARBs/diuretics), **HbA1c/glucose** (masks hypoglycemia), **lipids**, routine liver enzymes, and CTA/MRA/duplex imaging in vEDS.

```json
{
  "id": "celiprolol",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Céliprolol",
  "name_en": "Celiprolol",
  "subtitle_fr": "Bêtabloquant β1-sélectif / agoniste β2 · Niche vasculaire (SEDv) sans preuve longévité générale",
  "subtitle_en": "β1-blocker / β2-agonist · Niche vascular (vEDS) evidence, no general longevity RCTs",
  "verdict_fr": "Preuve humaine de niche (SEDv rare) et signaux métaboliques modestes, sans essai de longévité générale ni AMM FDA : intérêt strictement spécialisé à discuter avec un médecin.",
  "verdict_en": "Niche human evidence (rare vEDS) and modest metabolic signals, with no general longevity RCTs or FDA approval: strictly specialist-level physician discussion only.",
  "profile_fr": "Antagoniste sélectif β1-adrénergique hydrophile de 3e génération doté d'une activité agoniste partielle β2 (vasodilatatrice). Autorisé sur prescription (Rx) en Europe et au Royaume-Uni pour l'hypertension artérielle essentielle (et l'angor d'effort selon les pays), il est NON approuvé par la FDA aux États-Unis. Son usage dans le syndrome d'Ehlers-Danlos vasculaire (SEDv, mutation COL3A1) est hors AMM en Europe (statut orphelin/essai phase 3 DiSCOVER NCT05432466 aux États-Unis). Pour la longévité générale du sujet normotendu, aucune indication validée n'existe à ce jour.",
  "profile_en": "Third-generation hydrophilic β1-selective adrenoceptor antagonist with partial β2-agonist (vasodilating) activity. Licensed as a prescription-only (Rx) generic in Europe/UK for essential hypertension (and effort angina in select markets), but NOT FDA-approved for any indication in the US. Use in vascular Ehlers-Danlos syndrome (vEDS, COL3A1-positive) is off-label in Europe (orphan/Breakthrough designations in US; Phase 3 DiSCOVER trial NCT05432466 ongoing). General longevity/healthspan use in normotensive adults is strictly off-label and unvalidated.",
  "dose_form_fr": "Comprimés pelliculés oraux (200 mg / 400 mg en Europe) — schémas observés uniquement, AUCUN conseil de posologie personnelle. Dans le RCP britannique (HTA), le schéma étudié débute à 200 mg 1×/j le matin à jeun (30 min avant ou 2 h après le repas), jusqu'à 400 mg/j. Dans l'essai BBEST (SEDv), une titration progressive de 100 mg tous les 6 mois jusqu'à 400 mg/j a été observée (en 2 prises, erratum posologique signalé dans le résumé). Dans ARCADE, l'irbésartan (150–300 mg/j) était ajouté à un traitement de fond par céliprolol. Tout ajustement relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Oral film-coated tablets (200 mg / 400 mg in Europe) — observed trial/label regimens ONLY, NOT personal dosing advice. In the UK SmPC (hypertension), labeled initiation is 200 mg once daily in the morning (30 min before or 2 h after food), up to 400 mg/day. In the BBEST vEDS trial, celiprolol was uptitrated in 100 mg steps every 6 months up to 400 mg/day (twice daily; dosage-error correction noted in PubMed abstract). In ARCADE, irbesartan (150–300 mg/day) was added onto stable background celiprolol. Any prescription decision belongs solely to a physician.",
  "safety_fr": "Contre-indications (RCP UK) : choc cardiogénique, insuffisance cardiaque non contrôlée, dysfonction sinusale, BAV 2e/3e degré, bradycardie sévère (≤50 bpm), hypotension (PAS <100 mmHg), insuffisance rénale sévère (ClCr <15 mL/min), asthme aigu, phéochromocytome non traité, acidose métabolique, AOMI/Raynaud sévères, théophylline concomitante. Éviter vérapamil/diltiazem sans ECG. Risque de rebond grave en cas d'arrêt brutal (ischémie, dissection dans le SEDv). Suivi à discuter : PA/FC, ECG si risque de conduction, DFGe/ClCr, K+ (surtout avec ARA2/diurétique), HbA1c/glycémie (masquage de l'hypoglycémie), bilan lipidique et imagerie vasculaire dans le SEDv.",
  "safety_en": "Contraindications (UK SmPC): cardiogenic shock, uncontrolled heart failure, sick sinus/SA block, 2nd/3rd-degree AV block, severe bradycardia (≤50 bpm), SBP <100 mmHg, severe renal impairment (CrCl <15 mL/min), acute asthma, untreated pheochromocytoma, metabolic acidosis, severe PAOD/Raynaud's, concomitant theophylline. Avoid verapamil/diltiazem without ECG monitoring. Never stop abruptly (rebound ischemia/hypertension or arterial risk in vEDS). Monitoring to discuss: BP/HR, ECG if conduction risk, eGFR/CrCl, serum K+ (especially with ARBs/diuretics), HbA1c/fasting glucose (may mask hypoglycemia), lipids, and vascular imaging in vEDS.",
  "human_evidence_fr": "Aucun ECR de mortalité ou de longévité en population générale. Essai BBEST (Lancet 2010, n=53 SEDv, ouvert à évaluation aveugle, arrêté précocement à 47 mois) : événements artériels 5/25 (20%) vs 14/28 (50%) (HR 0,36 ; IC95% 0,15–0,88 ; p=0,040), limites : petit effectif et 33/53 COL3A1+. Cohorte française (JACC 2019, n=144, médiane 5,3 ans) : survie associée au céliprolol (p=0,0004 ; 400 vs <400 mg/j, p=0,003), biais observationnels possibles. ARCADE (Circulation 2025, n=57) : irbésartan ajouté au céliprolol réduit les événements artériels/imagerie (HR 0,42). Revue Med Sci 2025 (n=323) favorable dans le SEDv, mais méta-analyse anévrisme thoracique 2025 (n=161, 4 ECR bêtabloquants) non concluante (RR 0,74, faible certitude). Métabolisme (2000, n=169) : ISI +22%, TG −15%, leptine −14%.",
  "human_evidence_en": "Zero aging, healthspan, or all-cause mortality RCTs in general populations. BBEST trial (Lancet 2010, n=53 clinical vEDS, open-label blinded-endpoint, stopped early at 47 mo): arterial events 5/25 (20%) vs 14/28 (50%) (HR 0.36; 95% CI 0.15–0.88; p=0.040), limited by small sample and 33/53 COL3A1+. French cohort (JACC 2019, n=144, median 5.3 yr): survival linked to celiprolol (p=0.0004; 400 vs <400 mg/day, p=0.003), subject to observational confounding. ARCADE (Circulation 2025, n=57): add-on irbesartan reduced arterial/imaging events on background celiprolol (HR 0.42). Med Sci 2025 review (n=323) supports vEDS signal, whereas 2025 TAA β-blocker meta-analysis (n=161, 4 RCTs) showed no benefit (RR 0.74, low CoE). Dyslipidemic HTN RCT (2000, n=169): ISI +22%, TG −15%, leptin −14%.",
  "pk_liver_fr": "Molécule hydrophile à absorption intestinale incomplète et non linéaire (~30–70% dans la littérature), réduite par les repas. Demi-vie plasmatique ≈ 5–6 h (effet pharmacodynamique ≥24 h). Métabolisme hépatique CYP quasi négligeable ; excrétion quasi inchangée à parts égales dans la bile/fèces et les urines. Substrat des transporteurs OATP1A2/OATP2B1 (influx) et P-gp (efflux). Interaction majeure : jus de pamplemousse (baisse AUC/Cmax ≈ 80–90%, méta-analyse 2025) et jus d'orange (Cmax −89%, AUC −83%, essai croisé 2004). Biodisponibilité également réduite par chlorthalidone, HCTZ et théophylline. ClCr 15–40 mL/min : surveillance stricte de la FC ; <15 mL/min : contre-indiqué.",
  "pk_liver_en": "Hydrophilic drug with incomplete, nonlinear oral absorption (~30–70% in literature), impaired by food. Plasma half-life ≈ 5–6 h (pharmacodynamic effect ≥24 h). Minimal hepatic CYP metabolism; excreted largely unchanged via bile/feces and urine in roughly equal amounts. Substrate of OATP1A2/OATP2B1 uptake and P-gp efflux transporters. Major dietary interaction: grapefruit juice cuts AUC/Cmax by ~80–90% (2025 meta-analysis), and orange juice reduced Cmax 89% and AUC 83% (2004 crossover study). Chlorthalidone, HCTZ, and theophylline also reduce bioavailability. Renal impairment: CrCl 15–40 mL/min requires close HR monitoring; <15 mL/min contraindicated.",
  "pmids": [
    "20825986",
    "30999998",
    "39906986",
    "40559232",
    "40204023",
    "10755203",
    "40122403",
    "15001969"
  ],
  "refs": [
    {
      "label": "Lancet 2010 — BBEST Trial (NCT00190411)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20825986/"
    },
    {
      "label": "JACC 2019 — vEDS Long-Term Cohort (Frank et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30999998/"
    },
    {
      "label": "Circulation 2025 — ARCADE Trial (NCT02597361)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39906986/"
    },
    {
      "label": "Med Sci 2025 — Celiprolol vEDS Review (Saputra)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40559232/"
    },
    {
      "label": "UK SmPC — Celectol 200 mg (Celiprolol)",
      "url": "https://www.medicines.org.uk/emc/product/11841/smpc"
    },
    {
      "label": "ClinicalTrials.gov — DiSCOVER Phase 3 (NCT05432466)",
      "url": "https://clinicaltrials.gov/study/NCT05432466"
    }
  ]
}
```