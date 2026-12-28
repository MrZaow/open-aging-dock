<!-- task_key=generics_evidence_audit:nebivolol | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Nebivolol (Off-Patent Rx Generic)

> **Medical Notice:** Doctor-discussion evidence summary ONLY — never personal dosing advice or self-medication. Longevity or healthy-aging use is **strictly off-label**.

## Verdict: **TIER 2** (`category: cardio`, `rx: true`)

Nebivolol is a 3rd-generation racemic β₁-selective blocker (*d*-enantiomer) with nitric oxide (NO)-mediated vasodilating activity (*l*-enantiomer). It earns **TIER 2**: meaningful indication-specific RCT benefit in elderly heart failure and robust BP efficacy with better lipid/sexual tolerability than older beta-blockers, **but** no statistically significant standalone all-cause mortality reduction in SENIORS, inferior central SBP lowering vs telmisartan, and **no randomized lifespan/healthspan trials in healthy adults**.

## 1. Hard Endpoints vs Surrogates

- **SENIORS RCT (PMID 15642700, Flather 2005):** Double-blind, *n* = 2,128 HF patients ≥70 y (mean 76 y; 37% female; mean EF 36%; 21-mo follow-up). Titrated 1.25 mg → 10 mg/day (mean 7.7 mg/day). Composite all-cause death or CV hospitalization fell **35.3% → 31.1%** (HR 0.86, 95% CI 0.74–0.99; *p* = 0.039). Standalone **all-cause mortality** was NS (15.8% vs 18.1%; HR 0.88, 95% CI 0.71–1.08; *p* = 0.21).
- **SENIORS EF Subanalysis (PMID 19497441, van Veldhuisen 2009):** *n* = 2,111. Consistent estimates for EF ≤35% (HR 0.86, 0.72–1.04) and >35% (HR 0.81, 0.63–1.04; interaction *p* = 0.72); mortality HRs 0.84 and 0.91.
- **Post-STEMI Cohort (PMID 43227326, Lee 2026):** KAMIR matched analysis (*n* = 1,605/arm) vs bisoprolol post-PCI showed no 1- or 3-y difference in death (3-y OR 0.864, *p* = 0.472) or MACE (OR 0.905, *p* = 0.421).
- **HTN Cohort (PMID 41614331, Chang 2026):** Chang Gung database (*n* = 99,942 without HF, IPTW, 4.5 y) linked nebivolol to lower mortality (HR 0.73, 0.63–0.86) and MACE (HR 0.81, 0.74–0.90) vs carvedilol/other beta-blockers — observational, residual confounding possible.
- **BP Meta-Analysis (PMID 39467996, Manolis 2025):** 91 RCTs (*n* = 7,737): office SBP/DBP fell **-6.01/-5.01 mmHg** vs placebo; SBP matched active drugs (-0.22 mmHg, NS), DBP -0.71 mmHg. UK cohort (PMID 43102540, *n* = 1,551) reported -9.5/-4.5 mmHg with ramipril.
- **Surrogates & QoL:**
  - *Lipids (PMID 38463918, Wikananda 2024; 12 RCTs, n=1,456):* LDL-C **-8.88 mg/dL** (*p* = 0.007), HDL-C **+2.30 mg/dL** (*p* = 0.004) vs other beta-blockers; fewer AEs vs 2nd-gen agents (PMID 33081551, *n* = 1,514).
  - *Erectile Function (PMID 39713902, Lu 2025; 4 RCTs vs metoprolol, n=397):* IIEF-5 **+1.81** (95% CI 0.95–2.68; *I*² = 99%).
  - *Central BP Caveat (PMID 40490940, Lim 2026; 12-wk RCT, n=98):* Inferior central SBP drop vs telmisartan (**-17.2 vs -29.3 mmHg**, diff 12.7, *p* = 0.004) and augmentation index (+0.7 vs -7.3 mmHg, *p* = 0.002).
  - *Anthracycline NMA (PMID 43197168, Sui 2026; 13 RCTs, n=992):* Beta-blockers protected LVEF vs control (SMD 0.51), no clear inter-drug superiority.
- **Longevity Gap:** No RCTs evaluate lifespan, dementia, frailty, or cancer in healthy normotensive adults. ESC/ESH and AHA/ACC guidelines do not endorse beta-blockers as routine first-line monotherapy for uncomplicated HTN.

## 2. PK, Elimination & Drug Interactions

Per FDA DailyMed (NDA 021742) and Hanif 2023 (PMID 37849071):
- **Absorption/Distribution:** Tmax 1.5–4 h (food-independent); ~98% albumin-bound; absolute bioavailability undetermined.
- **Metabolism:** Direct glucuronidation + polymorphic **CYP2D6** oxidation. Effective *t*1/2 **~12 h (EM)** vs **~19 h (PM)**; AUC0-∞ up to **~15×** higher in PMs, partly offset by active hydroxylated/glucuronide metabolites.
- **Excretion/Impairment:** 38% urine / 44% feces (EM) vs 67% / 13% (PM). AUC ~3× in CKD; unstudied on dialysis. Lower initial regimen (2.5 mg/d) noted for CrCl <30 mL/min or moderate hepatic impairment; **severe hepatic impairment (Child-Pugh >B) contraindicated**.
- **DDIs:** CYP2D6 inhibitors (fluoxetine, paroxetine, bupropion, duloxetine, fluvoxamine, quinidine, propafenone, lansoprazole); AV-nodal depressants (verapamil, diltiazem, digoxin, disopyramide); clonidine/reserpine.

## 3. Safety, Contraindications & Monitoring

- **Contraindications (FDA):** Severe bradycardia, AV block >1st degree, cardiogenic shock, decompensated HF, sick sinus syndrome (no pacemaker), severe hepatic impairment (Child-Pugh >B), hypersensitivity.
- **Warnings:** Avoid **abrupt cessation** in CAD (angina/MI/arrhythmia rebound); bronchospastic caution; may mask hypoglycemia in diabetes; α-blockade first in pheochromocytoma; orthostasis/fall risk in frail seniors.
- **Monitoring:** Seated/standing BP, resting HR (ECG if indicated), **eGFR/creatinine**, **K+** (with ACEi/ARB), **glucose/HbA1c**, **lipids**, **LFTs (ALT/AST)**.

```json
{
  "id": "nebivolol",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Nébivolol",
  "name_en": "Nebivolol",
  "subtitle_fr": "Bêta-bloquant β₁-sélectif de 3ᵉ génération à libération de NO — preuve cardiovasculaire ciblée (sujet âgé IC / HTA), longévité hors AMM",
  "subtitle_en": "3rd-gen β₁-selective NO-releasing beta-blocker — targeted CV evidence (elderly HF / HTN), off-label for longevity",
  "verdict_fr": "Niveau 2 (preuve modérée, spécifique à une indication). Sur ordonnance uniquement : dans l'essai pivot SENIORS (≥70 ans insuffisants cardiaques), le nébivolol réduit le critère composite décès/hospitalisation cardiovasculaire (HR 0,86 ; p = 0,039) sans réduire significativement la mortalité isolée (HR 0,88 ; p = 0,21). Son profil lipidique et de tolérance surpasse les bêta-bloquants anciens, mais aucun essai randomisé ne démontre de gain de longévité chez l'adulte sain. Synthèse destinée à la discussion médicale uniquement.",
  "verdict_en": "Tier 2 (moderate, indication-specific evidence). Prescription-only: in the landmark SENIORS trial (HF patients ≥70 y), nebivolol lowered the composite of all-cause death or CV hospitalization (HR 0.86; p = 0.039) without statistical significance for standalone all-cause mortality (HR 0.88; p = 0.21). Lipid and tolerability profiles compare favorably with older beta-blockers, yet no RCT demonstrates longevity gains in healthy adults. For physician discussion only.",
  "profile_fr": "Racémate à parts égales (d- et l-nébivolol) combinant un antagonisme β₁ hautement cardiosélectif (d-nébivolol) et une vasodilatation dépendante de l'endothélium via la voie L-arginine/monoxyde d'azote (l-nébivolol). Cette double action abaisse les résistances périphériques tout en préservant mieux les lipides et la fonction érectile que les bêta-bloquants de 2ᵉ génération. Son efficacité sur la pression aortique centrale reste toutefois inférieure à celle du telmisartan. En gérontologie, les recommandations ne placent pas les bêta-bloquants en première ligne de l'HTA non compliquée.",
  "profile_en": "Equal-parts racemate (d- and l-nebivolol) combining highly cardioselective β₁-receptor blockade (d-nebivolol) with endothelium-dependent vasodilation via the L-arginine/nitric oxide (NO) pathway (l-nebivolol). This dual mechanism lowers peripheral resistance while better preserving lipid profiles and erectile function than second-generation beta-blockers. However, central aortic systolic BP lowering trails telmisartan. International hypertension guidelines do not place beta-blockers as first-line monotherapy for uncomplicated HTN without a compelling cardiac indication.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucune prescription ni automédication) : comprimés oraux en prise unique quotidienne, indépendamment des repas. Dans SENIORS (insuffisance cardiaque ≥70 ans), titration progressive de 1,25 mg/j vers une cible de 10 mg/j (dose moyenne atteinte : 7,7 mg/j). Dans les essais d'hypertension, schémas étudiés généralement entre 2,5 et 10 mg/j (jusqu'à 40 mg/j dans l'étiquetage FDA), avec schéma initial réduit (2,5 mg/j) décrit en cas d'insuffisance rénale sévère ou hépatique modérée.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — never personal dosing or self-medication): oral tablets taken once daily with or without food. In the SENIORS elderly HF trial (≥70 y), titration started at 1.25 mg once daily toward a 10 mg target (mean maintenance dose: 7.7 mg/day). In hypertension RCTs, studied regimens typically ranged from 2.5 to 10 mg/day (FDA-labeled range up to 40 mg/day), with lower initial regimens (2.5 mg/day) noted in severe renal impairment (CrCl <30 mL/min) or moderate hepatic impairment.",
  "safety_fr": "Statut hors AMM strict pour la longévité ou le vieillissement sain (indications usuelles : HTA, insuffisance cardiaque légère à modérée chez le sujet âgé en Europe). Contre-indications FDA : bradycardie sévère, bloc AV >1ᵉʳ degré, choc cardiogénique, IC décompensée, maladie du sinus sans stimulateur, insuffisance hépatique sévère (Child-Pugh >B), hypersensibilité. Risques : arrêt brutal exposant à angor/infarctus/arythmie rebond chez le coronarien, bronchospasme, masquage d'hypoglycémie chez le diabétique, hypotension orthostatique et chutes chez le sujet âgé fragile. Suivi requis : PA, FC (ECG si doute), créatinine/DFGe, kaliémie (avec IEC/ARA2), glycémie/HbA1c, lipides et transaminases (ALAT/ASAT).",
  "safety_en": "Strictly off-label for longevity or healthy aging (approved uses: HTN; mild-to-moderate HF in older adults in Europe). FDA contraindications: severe bradycardia, heart block >1st degree, cardiogenic shock, decompensated HF, sick sinus syndrome without a pacemaker, severe hepatic impairment (Child-Pugh >B), and hypersensitivity. Warnings: abrupt cessation in CAD may trigger angina, MI, or ventricular arrhythmias; caution in bronchospastic disease, diabetes (masks hypoglycemia), pheochromocytoma (alpha-blockade first), and orthostasis/falls in frail seniors. Required monitoring: BP, heart rate/ECG as indicated, eGFR/creatinine, K+ (with ACEi/ARB), glucose/HbA1c, lipids, and LFTs (ALT/AST).",
  "human_evidence_fr": "SENIORS (Flather 2005, n=2 128, ≥70 ans avec IC, 21 mois) : critère composite décès/hospitalisation CV réduit (31,1 % vs 35,3 % ; HR 0,86 ; IC95 % 0,74–0,99 ; p=0,039) ; mortalité isolée NS (HR 0,88 ; p=0,21). Sous-analyse FE (van Veldhuisen 2009, n=2 111) : effet homogène FE ≤35 % (HR 0,86) et >35 % (HR 0,81 ; p=0,72). Méta-analyse 91 ECR HTA (Manolis 2025, n=7 737) : PA réduite vs placebo (-6,01/-5,01 mmHg). Vs autres bêta-bloquants : LDL-C (-8,88 mg/dL) et HDL-C (+2,30 mg/dL ; Wikananda 2024, 12 ECR) ; score IIEF-5 supérieur au métoprolol (+1,81 ; Lu 2025, 4 ECR). Limite : PA centrale inférieure au telmisartan (Lim 2026, -17,2 vs -29,3 mmHg ; p=0,004). Cohorte observationnelle (Chang 2026, n=99 942) : mortalité réduite (HR 0,73), biais résiduels possibles.",
  "human_evidence_en": "SENIORS (Flather 2005, n=2,128, HF ≥70 y, 21 mo): composite death/CV hospitalization reduced (31.1% vs 35.3%; HR 0.86, 95% CI 0.74–0.99; p=0.039); standalone mortality NS (HR 0.88; p=0.21). EF subanalysis (van Veldhuisen 2009, n=2,111): consistent for EF ≤35% (HR 0.86) and >35% (HR 0.81; p=0.72). 91-RCT HTN meta-analysis (Manolis 2025, n=7,737): BP lowered vs placebo (-6.01/-5.01 mmHg). vs other beta-blockers: lower LDL-C (-8.88 mg/dL) and higher HDL-C (+2.30 mg/dL; Wikananda 2024, 12 RCTs); higher IIEF-5 vs metoprolol (+1.81; Lu 2025, 4 RCTs). Caveat: lower central SBP drop vs telmisartan (Lim 2026, -17.2 vs -29.3 mmHg; p=0.004). Observational cohort (Chang 2026, n=99,942): lower mortality (HR 0.73), confounding possible.",
  "pk_liver_fr": "Tmax 1,5–4 h (repas sans effet) ; liaison albumine ≈98 % ; biodisponibilité absolue non déterminée. Métabolisme hépatique par glucuronoconjugaison directe et CYP2D6 (polymorphique). Demi-vie effective : 12 h (EM) vs 19 h (PM) selon la FDA ; AUC0-∞ jusqu'à ~15× plus élevée chez les PM (Hanif 2023), en partie compensée par des métabolites hydroxylés actifs. Élimination en métabolites/glucuronides : 38 % urine / 44 % fèces (EM) vs 67 % / 13 % (PM). AUC ≈3× en MRC ; non étudié sous dialyse (épuration négligeable). Interactions majeures : inhibiteurs CYP2D6 (fluoxétine, paroxétine, bupropion, duloxétine, fluvoxamine, quinidine, propafénone, lansoprazole), bradycardisants/AV (vérapamil, diltiazem, digoxine, disopyramide), clonidine.",
  "pk_liver_en": "Tmax 1.5–4 h (unaffected by food); ~98% albumin-bound; absolute bioavailability undetermined. Hepatic metabolism via direct glucuronidation and polymorphic CYP2D6 oxidation. Effective half-life: ~12 h (EM) vs ~19 h (PM) per FDA label; AUC0-∞ up to ~15-fold higher in PMs (Hanif 2023), partially offset by active hydroxylated/glucuronide metabolites. Excreted as metabolites/conjugates: 38% urine / 44% feces (EM) vs 67% / 13% (PM). AUC ~3-fold higher in CKD; unstudied on dialysis (unlikely cleared). Key DDIs: CYP2D6 inhibitors (fluoxetine, paroxetine, bupropion, duloxetine, fluvoxamine, quinidine, propafenone, lansoprazole), AV-nodal depressants (verapamil, diltiazem, digoxin, disopyramide), clonidine/reserpine.",
  "pmids": [
    "15642700",
    "19497441",
    "39467996",
    "38463918",
    "39713902",
    "40490940",
    "41614331",
    "37849071"
  ],
  "refs": [
    {
      "label": "FDA / DailyMed — Bystolic (nebivolol) Prescribing Information (NDA 021742)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8"
    },
    {
      "label": "SENIORS Trial — Flather et al., Eur Heart J 2005 (PMID 15642700)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15642700/"
    },
    {
      "label": "SENIORS EF Subanalysis — van Veldhuisen et al., JACC 2009 (PMID 19497441)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19497441/"
    },
    {
      "label": "Manolis et al., 91-RCT HTN Meta-Analysis, 2025 (PMID 39467996)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39467996/"
    },
    {
      "label": "Lim et al., Central BP RCT vs Telmisartan, 2026 (PMID 40490940)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40490940/"
    },
    {
      "label": "Hanif et al., Clinical PK & CYP2D6 Review, 2023 (PMID 37849071)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37849071/"
    }
  ]
}
```