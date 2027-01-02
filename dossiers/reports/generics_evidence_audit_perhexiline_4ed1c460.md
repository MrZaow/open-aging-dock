<!-- task_key=generics_evidence_audit:perhexiline | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Evidence Verdict: TIER_4 (Avoid for Longevity / Specialist Cardiac Rescue Only)

*Doctor-discussion summary only — NOT personal dosing, prescribing, or self-medication advice.*

### 1. Regulatory & Off-Label Status
Perhexiline maleate is an off-patent amphiphilic antianginal from the 1970s, classically framed as a CPT-1/2 inhibitor shifting myocardial fuel toward glucose oxidation. It was **withdrawn or never broadly approved in the US, UK, EU, and most markets** in the late 1970s–1980s due to severe cumulative hepatotoxicity and peripheral neuropathy. Today it remains available mainly under specialist restriction in **Australia and New Zealand (`Pexsig`)** for refractory angina unsuitable for revascularization, strictly conditional on plasma therapeutic drug monitoring (TDM). It holds **no approval and zero human RCT evidence for longevity, lifespan, healthspan, or healthy-adult aging**.

### 2. Landmark Human Clinical Trials & Meta-Analyses
Human data consist solely of small, TDM-guided symptomatic/energetic cardiac trials plus negative perioperative surgical RCTs:
- **Refractory angina — Cole et al., *Circulation* 1990 (PMID `2180591`)**: Double-blind crossover RCT (n=17 on maximal therapy; TDM 150–600 ng/mL). Objective exercise responders: 63% vs 18% placebo (p<0.05); subjective improvement: 65% vs 0%. Minor side effects (29%) tracked transient levels >600 ng/mL.
- **Chronic HF — Lee et al., *Circulation* 2005 (PMID `16301359`)**: Double-blind RCT (n=56; 28 vs 28). Peak VO2 rose 16.1±0.6 → 18.8±1.1 mL/kg/min (P<0.001), LVEF 24±1% → 34±2% (P<0.001), Minnesota score 45±5 → 34±5 (P=0.04), with normalized skeletal muscle PCr recovery.
- **Nonobstructive HCM — Abozguia et al., *Circulation* 2010 (PMID `20921440`)**: Double-blind RCT (n=46; 24 vs 22; 4.6±1.8 mo). Improved PCr/ATP (1.27→1.73 vs 1.29→1.23, P=0.003), diastolic filling (P=0.03), peak VO2 (22.2→24.3 vs 23.6→22.3 mL/kg/min, P=0.003), and NYHA class (P<0.001).
- **DCM — Beadle et al., *JACC Heart Fail* 2015 (PMID `25650370`, NCT00841139)**: Double-blind RCT (n=50, 1 mo). PCr/ATP rose +30% (p<0.001) and NYHA improved (p=0.036); LVEF unchanged at 1 month, and a cross-heart substudy (n=22) showed no altered substrate uptake.
- **CABG — Drury et al., *EJCTS* 2015 (PMID `24948413`, NCT00845364)**: Double-blind RCT (n=286, ≥5 days pre-op). No low-cardiac-output benefit (36.7% vs 34.7%, OR 0.92, P=0.74); **reduced 6h cardiac index** (mean diff 0.19, P=0.001), **increased 12h inotropic support** (P=0.015), and no LV polar metabolome change.
- **Aortic stenosis / LVH surgery — Senanayake et al., *EJCTS* 2015 (PMID `25538197`)**: Multicenter RCT (127 randomized, 112 analyzed), **halted early on DSMB advice**; no inotrope (OR 1.65, P=0.28) or troponin/ECG benefit.
- **Syntheses**: Shang et al. 2024 HCM network meta-analysis (17 RCTs, n=1,133; PMID `39019204`) confirmed peak VO2 gains alongside mavacamten (no LVEF gain); Chew et al. 2026 (PMID `43022434`) noted larger phenotype-stratified RCTs are needed.

### 3. Observed Trial Regimens (Context Only)
Published trials studied oral perhexiline maleate tablets (100 mg in Abozguia 2010; 200 mg for 1 month in Beadle 2015) adjusted strictly to trough plasma levels of **150–600 ng/mL (0.15–0.60 mg/L)**. No regimen is validated for geroprotection; prescribing without TDM is contraindicated per Medsafe NZ.

### 4. Pharmacokinetics, Safety & Lab Monitoring
- **CYP2D6 liability**: Saturable, stereoselective hepatic metabolism via polymorphic CYP2D6 (PMID `12207628`). ~8% putative poor metabolizers (CL/F ≤50 mL/min) accumulate toxic levels (>600 ng/mL); older-adult population PK (n=88, mean age 75 yr; PMID `11802096`) showed a subgroup with ~10-fold lower clearance (2.06 vs 21.8 L/h). CYP2D6 inhibitors such as terbinafine precipitate toxicity (PMID `24373912`).
- **Geriatric toxicity**: Waters et al. 2025 (*BMJ Case Rep*, PMID `39828289`) reported hepatotoxicity, lower-limb weakness, poor coordination, recurrent falls, and hospitalizations after 6 months in a man in his 70s, improving after cessation.
- **Contraindications (Medsafe NZ)**: Hepatic impairment, renal impairment, porphyria, hypersensitivity, or unavailable TDM assays.
- **Monitoring**: Label-mandated plasma perhexiline (end of week 1 then periodic; 150–600 ng/mL, ± cis-OH-perhexiline ratio), baseline and monthly LFTs (AST/ALT, ALP, LDH), neurological exams (paresthesias, ataxia, weakness), plus baseline/periodic eGFR/creatinine, glucose/HbA1c (hypoglycemia risk), and K+/lipids per cardiac co-therapy.

### 5. Verdict Rationale
With zero longevity trials, global market withdrawal, negative CABG/AVR RCTs, and severe CYP2D6-driven hepatoneurotoxicity requiring specialized TDM, perhexiline carries an unacceptable risk-benefit profile for preventive aging: **TIER_4** (Red-Team review appropriate).

```json
{
  "id": "perhexiline",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Perhexiline",
  "name_en": "Perhexiline",
  "subtitle_fr": "Modulateur métabolique cardiaque (inhibiteur CPT-1) à marge thérapeutique très étroite — hors usage longévité",
  "subtitle_en": "Narrow-therapeutic-index cardiac metabolic modulator (CPT-1 inhibitor) — unsuitable for longevity",
  "verdict_fr": "TIER 4 — À éviter en longévité. Retirée des États-Unis et d'Europe (usage restreint Australie/NZ sous Pexsig) : aucun essai de survie ou de vieillissement, risque majeur d'hépatotoxicité et de neuropathie sans dosage plasmatique obligatoire (TDM).",
  "verdict_en": "TIER 4 — Avoid for longevity. Withdrawn in US/UK/EU (restricted to AU/NZ as Pexsig): zero lifespan or healthy-aging trials, severe hepatotoxicity/neuropathy risk, and negative CABG trial outcomes. Strictly reserved for specialist refractory cardiac care with TDM.",
  "profile_fr": "Molécule antiangineuse amphiphile des années 1970 (maléate de perhexiline, Pexsig), développée pour l'angor réfractaire non revascularisable. Classiquement décrite comme inhibiteur de la carnitine palmitoyltransférase-1/2 (CPT-1/2) orientant la consommation myocardique des acides gras vers le glucose pour économiser l'oxygène. Toutefois, deux essais humains de 2015 (CMD, PMID 25650370 ; CABG, PMID 24948413) n'ont pas détecté de modification aiguë de la captation des substrats ni du métabolome myocardique in vivo, suggérant des mécanismes alternatifs ou dépendants du phénotype.",
  "profile_en": "Amphiphilic antianginal developed in the 1970s (perhexiline maleate, Pexsig) for refractory angina unsuitable for revascularization. Classically described as a carnitine palmitoyltransferase-1/2 (CPT-1/2) inhibitor shifting myocardial fuel preference from long-chain fatty acids toward glucose to spare oxygen. However, two 2015 human trials (DCM, PMID 25650370; CABG, PMID 24948413) detected no acute change in cardiac substrate uptake or polar myocardial metabolome in vivo, suggesting CPT-1-independent or phenotype-specific mechanisms.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement — aucune recommandation posologique personnelle ni automédication. Forme étudiée : comprimés oraux de maléate de perhexiline (schémas observés en essais : 100 mg dans Abozguia 2010 et 200 mg sur 1 mois dans Beadle 2015), toujours titrés selon la concentration plasmatique à l'équilibre (cible thérapeutique stricte : 150–600 ng/mL, soit 0,15–0,60 mg/L). Hors indication validée en longévité ; prescription contre-indiquée sans laboratoire de dosage plasmatique (TDM) accessible.",
  "dose_form_en": "Doctor-discussion summary only — no personal dosing or self-medication advice. Studied formulation: oral perhexiline maleate tablets (observed trial regimens included 100 mg in Abozguia 2010 and 200 mg for 1 month in Beadle 2015), strictly titrated by trough plasma therapeutic drug monitoring (TDM target window: 150–600 ng/mL, i.e., 0.15–0.60 mg/L). No approved longevity or anti-aging indication. Per Medsafe NZ prescribing rules, perhexiline must NOT be prescribed where plasma level assay facilities are unavailable.",
  "safety_fr": "Retirée ou non approuvée aux États-Unis, au Royaume-Uni et en Europe (fin années 1970–1980) pour toxicité cumulative sévère. Effets majeurs : hépatotoxicité (cytolyse, hépatite, cirrhose), neuropathie périphérique sensitivo-motrice et autonome (paresthésies, faiblesse, ataxie, chutes récurrentes chez le sujet âgé, PMID 39828289) et hypoglycémie sévère. Contre-indications (Medsafe NZ) : insuffisance hépatique ou rénale, porphyrie, hypersensibilité, absence de TDM. Surveillance : perhexilinémie (semaine 1 puis régulière, 150–600 ng/mL), bilan hépatique mensuel (ASAT/ALAT, PAL, LDH), examen neurologique, eGFR/créatinine, glycémie/HbA1c et K+/lipides selon co-traitements.",
  "safety_en": "Withdrawn or unapproved in the US, UK, and EU (late 1970s–1980s) for severe cumulative toxicity. Major harms: hepatotoxicity (transaminitis, hepatitis, cirrhosis), sensorimotor/autonomic peripheral neuropathy (paresthesias, weakness, ataxia, recurrent falls in older adults; PMID 39828289), and severe hypoglycemia. Contraindications (Medsafe NZ): hepatic or renal impairment, porphyria, hypersensitivity, or lack of TDM. Mandatory monitoring: plasma perhexiline (week 1 then periodic, 150–600 ng/mL), baseline and monthly LFTs (AST/ALT, ALP, LDH), neurological exams, plus eGFR/creatinine, glucose/HbA1c, and K+/lipids per cardiac co-therapy.",
  "human_evidence_fr": "Aucun essai randomisé humain de mortalité, de longévité ou de vieillissement en bonne santé. Petits essais cardiaques positifs sous TDM : angor réfractaire (Cole 1990, n=17, 63 % vs 18 % répondeurs à l'effort, p<0,05 ; PMID 2180591), insuffisance cardiaque chronique (Lee 2005, n=56, VO2max +2,7 mL/kg/min et FEVG 24 %→34 %, P<0,001 ; PMID 16301359), CMH non obstructive (Abozguia 2010, n=46, 4,6 mois, PCr/ATP 1,27→1,73 et VO2max 22,2→24,3, P=0,003 ; PMID 20921440 ; confirmé en méta-analyse réseau 2024, n=1 133, PMID 39019204), et CMD (Beadle 2015, n=50, 1 mois, PCr/ATP +30 %, P<0,001, sans gain FEVG ; PMID 25650370). À l'inverse, deux essais chirurgicaux sont négatifs : pontage coronarien (Drury 2015, n=286, baisse de l'index cardiaque à 6 h, P=0,001, plus d'inotropes ; PMID 24948413) et sténose aortique (Senanayake 2015, arrêté précocement, PMID 25538197).",
  "human_evidence_en": "Zero human RCTs evaluating mortality, lifespan, epigenetic aging, or healthspan. Small TDM-guided cardiac trials show energetic/functional gains: refractory angina (Cole 1990, n=17, 63% vs 18% exercise responders, p<0.05; PMID 2180591), chronic HF (Lee 2005, n=56, peak VO2 16.1→18.8 mL/kg/min and LVEF 24%→34%, P<0.001; PMID 16301359), nonobstructive HCM (Abozguia 2010, n=46, 4.6 mo, PCr/ATP 1.27→1.73 and peak VO2 22.2→24.3, P=0.003; PMID 20921440; pooled in 2024 HCM NMA, n=1,133, PMID 39019204), and DCM (Beadle 2015, n=50, 1 mo, PCr/ATP +30%, P<0.001, unchanged LVEF; PMID 25650370). Perioperative trials failed or signaled harm: CABG (Drury 2015, n=286, lower 6h cardiac index, P=0.001, more inotropes; PMID 24948413) and AVR for aortic stenosis (Senanayake 2015, halted early, PMID 25538197).",
  "pk_liver_fr": "Métabolisme hépatique stéréosélectif et saturable principalement médié par le cytochrome polymorphe CYP2D6 vers les métabolites hydroxyperhexiline (PMID 12207628). Environ 8 % des patients (métaboliseurs lents CYP2D6, clairance orale CL/F ≤50 mL/min) accumulent rapidement le médicament vers des concentrations toxiques (>600 ng/mL), expliquant le profil historique d'hépatotoxicité et de neuropathie. Dans une cohorte PK de population (n=88, âge moyen 75 ans), un sous-groupe présentait une clairance ~10 fois inférieure (2,06 vs 21,8 L/h ; PMID 11802096). Fort risque d'interactions avec les inhibiteurs de CYP2D6 (ex. terbinafine, PMID 24373912). Le ratio cis-OH-perhexiline/perhexiline aide au repérage précoce des métaboliseurs lents.",
  "pk_liver_en": "Undergoes saturable, stereoselective hepatic metabolism predominantly via polymorphic CYP2D6 to mono-hydroxyperhexiline metabolites (PMID 12207628). Roughly 8% of patients (putative CYP2D6 poor metabolizers, oral clearance CL/F ≤50 mL/min) rapidly accumulate toxic levels (>600 ng/mL), driving hepatotoxicity and peripheral neuropathy. A sparse population PK study (n=88, mean age 75 yr) identified a slow-clearing subgroup with ~10-fold lower clearance (2.06 vs 21.8 L/h; PMID 11802096). CYP2D6 inhibitors (e.g., terbinafine, PMID 24373912) can precipitate sudden toxicity. The cis-OH-perhexiline/parent ratio helps identify slow metabolizers early.",
  "pmids": [
    "2180591",
    "16301359",
    "20921440",
    "25650370",
    "24948413",
    "39019204",
    "12207628",
    "39828289"
  ],
  "refs": [
    {
      "label": "Medsafe NZ — Pexsig (perhexiline) Data Sheet",
      "url": "https://www.medsafe.govt.nz/profs/datasheet/p/Pexsigtab.pdf"
    },
    {
      "label": "Lee et al., Circulation 2005 (CHF RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16301359/"
    },
    {
      "label": "Abozguia et al., Circulation 2010 (HCM RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20921440/"
    },
    {
      "label": "Drury et al., EJCTS 2015 (CABG RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24948413/"
    },
    {
      "label": "Shang et al., Am J Cardiol 2024 (HCM NMA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39019204/"
    },
    {
      "label": "Waters et al., BMJ Case Rep 2025 (Toxicity)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39828289/"
    }
  ]
}
```