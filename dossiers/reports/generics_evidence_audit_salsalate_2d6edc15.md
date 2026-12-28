<!-- task_key=generics_evidence_audit:salsalate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Clinical Audit: Salsalate (Rx Generic) — TIER_3

**Scope:** Translational evidence audit for physician discussion only (rx: true). No personal dosing or self-medication advice.

### 1. Pharmacology, PK & Off-Label Status
- **Mechanism:** Nonacetylated dimer of salicylic acid (salicylsalicylic acid) targeting chronic low-grade inflammation (including NF-κB). Unlike aspirin, it **does not inhibit platelet aggregation** (FDA/DailyMed label).
- **FDA label & off-label status:** Rx oral tablets (500 mg, 750 mg) approved for rheumatoid arthritis, osteoarthritis, and related rheumatic disorders (usual labeled adult regimen: 3,000 mg/d divided; lowest effective dose, shortest duration). **Off-label** for longevity, aging, T2D, prediabetes, CVD, and neurodegeneration.
- **PK & hepatic/renal handling:** Acid-insoluble (<0.1 mg/mL, pH 1.0); dissolves in the small intestine with partial hydrolysis to two salicylic acid molecules. Rapid esterase hydrolysis (parent half-life ~1 h); ~13% excreted renally as parent glucuronide, remainder as salicylic acid/metabolites (~15% less available salicylic acid than aspirin equivalent). Salicylic acid protein binding shifts with nutrition, serum proteins, and competing drugs. Borderline LFT elevations occur in up to 15% on NSAIDs.

### 2. Landmark Human Trials (Observed Trial Regimens)
- **TINSAL-T2D Stage 1 (PMID 20231565; NCT00392678; 2010):** 14-wk RCT (n=27/arm; 3.0, 3.5, or 4.0 g/d). HbA1c fell -0.36% (P=0.02), -0.34% (P=0.02), -0.49% (P=0.001) vs placebo; TG and adiponectin improved. Mild hypoglycemia occurred only with sulfonylureas; urine albumin rose in all salsalate arms.
- **TINSAL-T2D Stage 2 (PMID 23817699; NCT00799643; 2013):** 48-wk RCT (n=286 randomized, 283 analyzed; 3.5 g/d). HbA1c -0.37% (95% CI -0.53% to -0.21%; P<0.001) despite more background diabetes drug reductions. WBC, neutrophils, lymphocytes, fasting glucose, uric acid, and TG fell; adiponectin and hematocrit rose. **Weight and LDL-C increased**, and **urinary albumin rose** (reversible off drug; eGFR unchanged).
- **TINSAL-CVD (PMID 27438317; NCT00624923; 2016):** 30-mo RCT in statin-treated CHD (n=257 randomized, 190 completed; 3.5 g/d). **Null primary endpoint:** noncalcified coronary plaque -1 mm³ (95% CI -11 to 9 mm³; P=0.87; placebo did not progress); CRP unchanged. WBC, fasting glucose, TG, uric acid, and bilirubin fell; **urinary albumin, tinnitus, and atrial arrhythmias were more common** with salsalate.
- **TINSAL-CVD Nondiabetic Subanalysis (PMID 28295931; 2017):** 30-mo (n=192): fasting glucose -5.70 mg/dL (P<0.001), HbA1c -0.11% (P=0.046), glycated serum protein -81.8 µg/mL (P<0.001), WBC -0.7×10³/µL, adiponectin +1.8 µg/mL, but **albuminuria +16.7 µg/mg** (P<0.001).
- **Mechanistic RCTs:** 12-wk IFG/IGT (PMID 23370525; up to 4 g/d; n=71): fasting glucose -6%, TG -25%, adipose NF-κB -16% vs +42% (P=0.005), adiponectin +53%; glucose disposal unchanged (tinnitus n=4 vs n=2). 4-wk IR (PMID 24963111; 3.5 g/d; n=41): glucose -7%, TG -25%, **insulin clearance -23%** (P<0.001), without altering insulin action or secretion.
- **Neurologic & Microvascular:** PSP-RS Phase 1 futility (PMID 32373661; 2,250 mg/d × 6 mo; n=10): **no effect** on PSPRS (+5.6 vs +5.6 historical), midbrain volume, or CSF NfL. Alzheimer's Phase 1b (NCT03277573; n=40) completed Feb 2022 with no posted results. 2025 endometriosis study (PMID 40047802; 3,000 mg/d × 5 d; n=11): **impaired cutaneous microvascular dilation** via non-NO pathways (FMD unchanged).

### 3. Safety, Contraindications & Lab Monitoring
- **FDA warnings/contraindications:** NSAID boxed GI bleeding/ulceration/perforation and CV thrombotic risks. Contraindicated in salicylate hypersensitivity, aspirin/NSAID-induced asthma/urticaria, and perioperative CABG pain. Warnings: Reye's syndrome, pregnancy oligohydramnios (≥20 wk) and ductus arteriosus closure (≥30 wk), renal papillary necrosis/injury, LFT elevations (up to 15%), and salicylism (tinnitus, hearing loss, vertigo, nausea).
- **Monitoring to discuss:** eGFR/creatinine, UACR, lipids/LDL-C, HbA1c/glucose, AST/ALT, CBC/hematocrit, K+, plus tinnitus/hearing and GI bleeding screening.

### 4. Verdict Rationale (TIER_3)
Reproducible NF-κB/WBC, TG, adiponectin, and modest HbA1c signals are outweighed by zero mortality/longevity trials, null coronary plaque and PSP futility outcomes, impaired microvascular dilation (2025), reversible albuminuria, LDL-C/weight increases, tinnitus, atrial arrhythmia signals, and NSAID boxed warnings.

```json
{
  "id": "salsalate",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Salsalate",
  "name_en": "Salsalate",
  "subtitle_fr": "Salicylate non acétylé (prodrogue) — modulateur NF-κB étudié hors AMM en inflammation métabolique",
  "subtitle_en": "Nonacetylated salicylate prodrug — NF-κB modulator studied off-label in metabolic inflammation",
  "verdict_fr": "Palier 3 — Exploratoire (bénéfice/risque mitigé)",
  "verdict_en": "Tier 3 — Exploratory (mixed risk-benefit)",
  "profile_fr": "Le salsalate (acide salicylsalicylique) est un dimère non acétylé de l'acide salicylique, approuvé aux États-Unis sur ordonnance (Rx) pour la polyarthrite rhumatoïde et l'arthrose. Contrairement à l'aspirine, il n'inhibe pas l'agrégation plaquettaire et reste insoluble en milieu gastrique acide (< 0,1 mg/mL à pH 1,0). Repositionné en recherche clinique pour cibler l'inflammation chronique de bas grade (voie NF-κB) dans le diabète de type 2, la résistance à l'insuline, l'athérosclérose et les tauopathies, il abaisse modestement l'HbA1c, les triglycérides et les leucocytes, tout en augmentant l'adiponectine. Aucun essai humain de longévité ou de mortalité n'existe, et des signaux cardiorénaux mitigés limitent fortement sa pertinence géroprotectrice. Résumé destiné uniquement à une discussion avec un médecin.",
  "profile_en": "Salsalate (salicylsalicylic acid) is a nonacetylated dimer of salicylic acid approved as an Rx generic in the US for rheumatoid arthritis, osteoarthritis, and related rheumatic disorders. Unlike aspirin, it does not inhibit platelet aggregation and is poorly soluble in acidic gastric fluid (<0.1 mg/mL at pH 1.0). Investigated off-label in translational trials targeting chronic low-grade inflammation (NF-κB signaling) across type 2 diabetes, insulin resistance, coronary disease, and tauopathies, it modestly lowers HbA1c, triglycerides, and leukocyte counts while raising adiponectin. However, no human longevity or mortality RCTs exist, plaque progression and PSP futility trials were neutral, and mixed cardiorenal signals constrain its translational appeal. Doctor-discussion summary only.",
  "dose_form_fr": "Forme autorisée (étiquette FDA, Rx uniquement) : comprimés oraux de 500 mg et 750 mg ; posologie adulte usuelle dans l'arthrite : 3 000 mg/j en prises fractionnées (p. ex. 1 500 mg × 2 ou 1 000 mg × 3), à la dose minimale efficace sur la durée la plus courte. Schémas observés exclusivement dans les essais cliniques métaboliques/neurologiques : 3,0 à 4,0 g/j (TINSAL-T2D phase 2, 14 sem.), 3,5 g/j (TINSAL-T2D phase 3, 48 sem. ; TINSAL-CVD, 30 mois ; essais IR de 4 sem.), jusqu'à 4 g/j (IFG/IGT, 12 sem.), 3,0 g/j × 5 j (endométriose) et 2 250 mg/j × 6 mois (PSP-RS). Hors AMM pour le vieillissement, le métabolisme ou la neurologie. Aucune recommandation de posologie personnelle ni d'automédication : toute évaluation relève exclusivement d'un médecin prescripteur.",
  "dose_form_en": "FDA-labeled Rx formulation: oral 500 mg and 750 mg tablets; usual labeled adult arthritis regimen is 3,000 mg/day in divided doses (e.g., 1,500 mg twice daily or 1,000 mg three times daily), using the lowest effective dose for the shortest duration. Regimens observed strictly in clinical trials (NOT personal dosing recommendations): 3.0–4.0 g/day (TINSAL-T2D Stage 1, 14 wk), 3.5 g/day (TINSAL-T2D Stage 2, 48 wk; TINSAL-CVD, 30 mo; 4-wk IR trial), up to 4 g/day (IFG/IGT, 12 wk), 3.0 g/day for 5 days (endometriosis study), and 2,250 mg/day for 6 months (PSP-RS open-label). Off-label for aging, metabolic, or neurologic indications; no self-medication advice — discuss strictly with a licensed physician.",
  "safety_fr": "Avertissements encadrés FDA (classe AINS) : risque grave d'ulcération, saignement ou perforation gastro-intestinale et d'événements thrombotiques cardiovasculaires. Contre-indications : hypersensibilité aux salicylates, asthme/urticaire/anaphylaxie sous aspirine ou AINS, douleur péri-opératoire de pontage coronarien (PAC/CABG). Précautions : syndrome de Reye, toxicité fœtale/oligohydramnios (≥ 20 sem.) et fermeture du canal artériel (≥ 30 sem.), nécrose papillaire rénale, élévation des transaminases (jusqu'à 15 %), salicylisme (acouphènes, hypoacousie réversible, vertiges, nausées, éruption). Essais : albuminurie réversible constante, hausses de LDL-C et du poids (T2D), arythmies atriales et acouphènes accrus (TINSAL-CVD), hypoglycémies sous sulfonylurées. Surveillance biologique à discuter : eGFR/créatinine, albuminurie (RAC), bilan lipidique, HbA1c/glycémie, ASAT/ALAT, NFS/hématocrite, K+ et symptômes auditifs.",
  "safety_en": "FDA NSAID boxed warnings: serious GI bleeding, ulceration, or perforation and cardiovascular thrombotic risk. Contraindications: salicylate hypersensitivity, aspirin/NSAID-induced asthma/urticaria/allergic reactions, and perioperative CABG pain. Other warnings: Reye's syndrome, pregnancy oligohydramnios/fetal renal dysfunction (≥20 wk) and ductus arteriosus closure (≥30 wk), renal papillary necrosis/injury, borderline LFT elevations (up to 15%), and salicylism (tinnitus, reversible hearing loss, vertigo, nausea, rash). Trial signals: consistent reversible albuminuria, LDL-C and weight increases (T2D), more frequent tinnitus and atrial arrhythmias (TINSAL-CVD), and mild hypoglycemia only with sulfonylureas. Physician-ordered lab monitoring: eGFR/creatinine, urinary albumin (UACR), lipids/LDL-C, HbA1c/glucose, LFTs, CBC/hematocrit, K+, and auditory symptoms.",
  "human_evidence_fr": "TINSAL-T2D phase 2 (NCT00392678, 14 sem., n=27/bras) : baisse de l'HbA1c de -0,36 % (3,0 g), -0,34 % (3,5 g) et -0,49 % (4,0 g) vs placebo ; hausse de l'albuminurie. Phase 3 (NCT00799643, 48 sem., n=286 randomisés, 283 analysés, 3,5 g/j) : HbA1c -0,37 % (IC95 % -0,53 à -0,21 ; P<0,001), baisse des leucocytes, TG et acide urique, hausse adiponectine, hématocrite, poids et LDL-C, albuminurie réversible. TINSAL-CVD (NCT00624923, 30 mois, n=257 sous statine, 3,5 g/j) : aucun effet sur la plaque coronarienne non calcifiée (-1 mm³, P=0,87) ni la CRP ; chez 192 non-diabétiques : HbA1c -0,11 % (P=0,046), glycémie -5,70 mg/dL, albuminurie +16,7 µg/mg (P<0,001). IFG/IGT (12 sem., n=71) : glycémie -6 %, TG -25 %, adiponectine +53 %, NF-κB adipeux réduit ; clearance insulinique -23 % (4 sem., n=41). PSP-RS (2 250 mg/j × 6 mois, n=10) : futilité. Endométriose (2025, n=11) : altération microvasculaire non-NO.",
  "human_evidence_en": "TINSAL-T2D Stage 1 (NCT00392678, 14 wk, n=27/arm) lowered HbA1c by -0.36% (3.0 g), -0.34% (3.5 g), and -0.49% (4.0 g) vs placebo with higher urine albumin. Stage 2 (NCT00799643, 48 wk, n=286 randomized, 283 analyzed, 3.5 g/d) reduced HbA1c by -0.37% (95% CI -0.53% to -0.21%; P<0.001), WBC, TG, and uric acid, while raising adiponectin, hematocrit, weight, LDL-C, and reversible urine albumin (eGFR unchanged). TINSAL-CVD (NCT00624923, 30 mo, n=257 on statins, 3.5 g/d) failed to slow noncalcified coronary plaque (-1 mm³, P=0.87) or lower CRP; among 192 nondiabetics, HbA1c fell -0.11% (P=0.046), fasting glucose -5.70 mg/dL, and albuminuria rose +16.7 µg/mg (P<0.001). IFG/IGT (12 wk, n=71): glucose -6%, TG -25%, adiponectin +53%, adipose NF-κB down; 4-wk trial (n=41) showed -23% insulin clearance. Open-label PSP-RS (n=10, 6 mo): futile. Endometriosis (2025, n=11): impaired non-NO microvascular dilation.",
  "pk_liver_fr": "Insoluble en milieu gastrique acide (< 0,1 mg/mL à pH 1,0), le salsalate traverse l'estomac intact puis se solubilise dans l'intestin grêle où il est partiellement hydrolysé en deux molécules d'acide salicylique. Une fraction notable est absorbée sous forme mère puis rapidement hydrolysée par les estérases (demi-vie plasmatique de la molécule mère ≈ 1 heure). Environ 13 % sont éliminés par voie rénale sous forme de glucuroconjugué du salsalate et le reste en acide salicylique et métabolites (~15 % d'acide salicylique disponible en moins qu'une dose équivalente d'aspirine). La liaison protéique du salicylate dépend de l'état nutritionnel, des protéines sériques et des médicaments concurrents. Prudence en insuffisance rénale ou hépatique sévère ; des élévations limites des enzymes hépatiques surviennent jusqu'à 15 % sous AINS.",
  "pk_liver_en": "Insoluble in acidic gastric fluid (<0.1 mg/mL at pH 1.0), salsalate passes largely unchanged through the stomach into the small intestine, where it dissolves and is partially hydrolyzed into two salicylic acid molecules. A significant fraction is absorbed unchanged and rapidly hydrolyzed by esterases (parent compound plasma half-life ~1 hour). Roughly 13% is excreted renally as a parent glucuronide conjugate, with the remainder cleared as salicylic acid and metabolites (~15% less total salicylic acid available than an equivalent aspirin dose). Salicylic acid protein binding shifts with nutritional status, serum protein fluctuations, and competing drugs. Exercise caution in renal impairment, dehydration, or severe hepatic dysfunction; borderline liver test elevations occur in up to 15% of patients taking NSAIDs.",
  "pmids": [
    "23817699",
    "20231565",
    "27438317",
    "28295931",
    "32373661",
    "23370525",
    "24963111",
    "40047802"
  ],
  "refs": [
    {
      "label": "Goldfine et al., Ann Intern Med 2013 (TINSAL-T2D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23817699/"
    },
    {
      "label": "Hauser et al., JAMA Cardiol 2016 (TINSAL-CVD)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27438317/"
    },
    {
      "label": "Salastekar et al., Diabetes Obes Metab 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28295931/"
    },
    {
      "label": "VandeVrede et al., Mov Disord Clin Pract 2020 (PSP)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32373661/"
    },
    {
      "label": "FDA/DailyMed Salsalate Tablets Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=213f0930-4a4a-4894-90b9-70c12daaa093"
    },
    {
      "label": "ClinicalTrials.gov NCT03277573 (SAL-AD)",
      "url": "https://clinicaltrials.gov/study/NCT03277573"
    }
  ]
}
```