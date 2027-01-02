<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_gliclazide_modified_release | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Creatine Monohydrate + Gliclazide (Modified Release)

**Classification:** `CAUTION` (Severity **2/4** — mild-to-moderate monitoring precaution; no contraindication and no established moderate/high-severity PK interaction).

### 1. Direct Evidence & Database Status
No controlled human trial has directly evaluated oral **creatine monohydrate** co-administered with **gliclazide modified release (MR)**. A 2026 PRISMA-aligned narrative and evidence-mapping review (Ostojic, PMID 42757020) screened 132 unique PubMed/Scopus/CENTRAL records and queried seven major interaction resources (UpToDate, DDInter, Medscape, DrugBank, Drugs.com, Merck Manual, and FDA resources). Zero human studies directly assessed creatine–prescription drug interactions, and no moderate- or high-severity clinically established creatine–drug interactions were identified; reported signals were uniformly minor or theoretical (renal handling and biomarker interpretation).

### 2. Pharmacokinetics (CYP, Transporters, Protein Binding)
- **Gliclazide MR:** Hydrophilic matrix tablet providing 24-hour sustained release; ~95% plasma protein bound (mainly albumin), extensively metabolized hepatically to inactive metabolites, with <1% excreted unchanged in urine. In a human PK/PD study (Kang et al., 2023; n=27, single 80 mg oral dose; PMID 37097441), clearance relied predominantly on **CYP2C19** (poor metabolizers: 2.41-fold higher AUC0–∞, −59.6% CL/F vs normal metabolizers) and **CYP2C9** (two combined defective alleles: 2.34-fold higher AUC0–∞, −57.1% CL/F).
- **Creatine monohydrate:** Not an established inhibitor or inducer of CYP2C19/CYP2C9, does not meaningfully displace albumin-bound drugs, and does not chelate gliclazide MR. Given <1% unchanged renal excretion of gliclazide, theoretical tubular competition is clinically minor for the parent drug.

### 3. Laboratory Confounding (Serum Creatinine & eGFR)
Creatine converts non-enzymatically to creatinine, raising serum creatinine without proven renal injury in controlled trials:
- **de Souza Almeida et al. (2026; 26 RCTs, n=1,036; PMID 42507286):** Serum creatinine increased (**MD +0.14 mg/dL**, 95% CI 0.05–0.22; P=0.002) and creatinine-based eGFR declined (**MD −10.75 mL/min**, 95% CI −17.48 to −4.02; P=0.002), while 51Cr-EDTA GFR (MD +5.89 mL/min; P=0.06), urea, albuminuria, and proteinuria showed no significant adverse shift.
- **Raihan & Supriyanta (2026; 12 trials, n=325 analyzed; PMID 43050022):** Serum creatinine rose **+12.10 µmol/L** (~0.14 mg/dL) with no urea change, noting the scarcity of directly measured non-creatinine GFR data (low-to-very-low certainty).
- **Gualano et al. (2011; T2DM RCT, NCT00992043; PMID 20976468):** After 12 weeks with exercise, 51Cr-EDTA GFR was unchanged (creatine 90.4→96.1 vs placebo 97.9→96.4 mL/min/1.73 m²; p=0.58), as were creatinine clearance, urea, electrolytes, proteinuria, and albuminuria.

**Relevance to gliclazide MR:** Because gliclazide MR is contraindicated in severe renal impairment and T2DM requires routine nephropathy monitoring, undisclosed creatine intake can cause false eGFR drops or unnecessary drug changes. Clinicians may consider **cystatin C** to assess filtration independently of creatinine.

### 4. Pharmacodynamics (Glycemia & Hypoglycemia Vigilance)
- **Creatine + exercise in T2DM:** In a 12-week double-blind RCT (Gualano et al., 2011; n=25 analyzed; PMID 20881878), creatine (5 g/day) plus exercise reduced HbA1c versus placebo plus exercise (7.4%→6.4% vs 7.5%→7.6%; diff **−1.1%**, 95% CI −1.9% to −0.4%; P=0.004) with increased sarcolemmal GLUT-4 translocation and comparable adverse events. A systematic review of 3 RCTs (n=87; Mancini de Sousa et al., 2022; PMID 34931982) rated this glycemic-lowering evidence as low certainty.
- **Gliclazide MR exercise context:** A double-blind crossover pilot in healthy adults *without* supplemental creatine (Martins et al., 2024; n=10; PMID 39420894) showed blood glucose decreased significantly after resistance exercise with gliclazide MR versus placebo (p=0.018).
- **Additive signal:** No clinical hypoglycemia cases from creatine + gliclazide MR are documented, yet pairing an insulin secretagogue with an exercise/supplement regimen enhancing muscle glucose uptake justifies cautious glycemic monitoring.

### 5. Physician/Pharmacist Discussion Points
Frame any decision strictly with the prescribing physician or pharmacist (no self-adjustment of doses): disclose creatine prior to renal blood panels (considering cystatin C if creatinine/eGFR shifts), discuss closer glucose monitoring around initiation and exercise, and review extra precautions if chronic kidney disease or known CYP2C19/CYP2C9 slow-metabolizer status is present.

```json
{
  "id": "creatine_monohydrate_plus_gliclazide_modified_release",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Gliclazide (Modified Release)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Gliclazide (LP)",
  "name_en": "Creatine Monohydrate + Gliclazide (MR)",
  "subtitle_fr": "Aucune interaction pharmacocinétique établie, mais prudence pour le biais créatinine/DFGe et la glycémie.",
  "subtitle_en": "No established PK interaction, but monitor creatinine/eGFR confounding and additive glycemic effects.",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune étude humaine n’a évalué directement l’association créatine + gliclazide à libération prolongée (LP) et aucun conflit pharmacocinétique modéré ou majeur n’est répertorié dans les grandes bases d’interactions. L’association ne constitue pas une contre-indication, mais soulève deux points de vigilance à discuter avec le médecin ou le pharmacien : un biais de laboratoire (hausse bénigne de la créatininémie abaissant faussement le DFGe) et un potentiel effet hypoglycémiant additif théorique (surtout avec l’exercice).",
  "verdict_en": "Moderate caution (severity 2/4): no human study has directly evaluated creatine monohydrate with modified-release (MR) gliclazide, and major interaction databases list no established moderate or severe creatine–drug interactions. Co-use is not contraindicated, but warrants physician or pharmacist review for two practical reasons: laboratory confounding (a benign rise in serum creatinine falsely lowering creatinine-based eGFR) and a theoretical additive glucose-lowering effect, especially when paired with exercise.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le gliclazide est principalement métabolisé au niveau hépatique par le CYP2C19 et le CYP2C9 (excrétion rénale sous forme inchangée < 1 %), et la créatine n’est pas un inhibiteur ou inducteur établi de ces enzymes ni de la liaison protéique. Le principal mécanisme d’interférence est analytique : la créatine se dégrade de façon non enzymatique en créatinine, élevant la créatininémie (~0,14 mg/dL ou ~12 µmol/L) et réduisant le DFGe estimé sans traduire de lésion rénale réelle. Sur le plan pharmacodynamique, le gliclazide LP stimule la sécrétion d’insuline (risque intrinsèque d’hypoglycémie), tandis que la créatine associée à l’exercice favorise la translocation musculaire de GLUT-4 et la captation du glucose, créant un risque théorique additif.",
  "mechanism_en": "Pharmacokinetically, gliclazide undergoes hepatic metabolism primarily via CYP2C19 and CYP2C9 (<1% excreted unchanged in urine); creatine is not an established inhibitor or inducer of these enzymes or a relevant plasma-protein displacer. The primary practical interference is diagnostic: non-enzymatic conversion of creatine to creatinine raises serum creatinine (~0.14 mg/dL or ~12 µmol/L) and lowers creatinine-based eGFR without indicating true renal injury. Pharmacodynamically, gliclazide MR stimulates insulin secretion (carrying intrinsic hypoglycemia risk), whereas creatine plus exercise enhances skeletal muscle GLUT-4 translocation and glucose uptake, creating a theoretical additive glucose-lowering signal.",
  "clinical_evidence_fr": "Une revue PRISMA de 2026 (Ostojic) couvrant 7 grandes bases d’interactions n’a recensé aucune étude humaine directe créatine–médicament ni interaction modérée ou sévère établie. Dans le diabète de type 2 (DT2), un essai randomisé de 12 semaines (Gualano 2011, n=25 sous exercice) rapporte une baisse d’HbA1c avec créatine 5 g/j vs placebo (−1,1 %, p=0,004) sans effets indésirables accrus ; une revue systématique de 3 essais (n=87, faible certitude) confirme ce signal. Côté rénal, l’essai DT2 NCT00992043 ne montre aucune altération du DFG mesuré au 51Cr-EDTA ni de l’albuminurie. Deux méta-analyses de 2026 confirment la hausse de créatininémie (+0,14 mg/dL ; DFGe −10,75 mL/min) sans baisse du DFG au 51Cr-EDTA. Enfin, un essai croisé (n=10 sujets sains) souligne la baisse glycémique post-exercice sous gliclazide LP seul.",
  "clinical_evidence_en": "A 2026 PRISMA evidence-mapping review (Ostojic) across 7 major databases found zero direct human creatine–prescription drug interaction studies and no established moderate or severe interactions. In type 2 diabetes (T2DM), a 12-week RCT with exercise (Gualano 2011, n=25) showed HbA1c dropped more with creatine 5 g/day vs placebo (−1.1%, p=0.004) with comparable adverse events; a systematic review of 3 RCTs (n=87, low certainty) supported modest glycemic lowering. Renally, T2DM RCT NCT00992043 showed unchanged 51Cr-EDTA GFR and albuminuria. Two 2026 meta-analyses confirmed higher serum creatinine (+0.14 mg/dL; creatinine-based eGFR −10.75 mL/min) without significant 51Cr-EDTA GFR loss. Separately, a crossover pilot (n=10 healthy adults) confirmed post-exercise glucose drops with gliclazide MR alone.",
  "guidance_fr": "Avant d’envisager la créatine avec le gliclazide LP, parlez-en systématiquement avec le médecin prescripteur ou le pharmacien (aucune auto-adaptation des doses). Points clés à aborder en consultation : 1) Signaler la prise de créatine avant tout bilan rénal afin d’éviter une mauvaise interprétation d’une hausse de créatininémie ou d’une baisse du DFGe ; le médecin peut envisager un marqueur indépendant de la créatine (ex. cystatine C) pour suivre la fonction rénale et vérifier l’absence d’insuffisance rénale sévère (contre-indication du gliclazide). 2) Discuter d’un suivi glycémique rapproché en début d’utilisation et autour des séances d’exercice, en restant attentif aux signes d’hypoglycémie. 3) Éviter l’usage hors avis médical en cas de néphropathie diabétique ou de polymorphisme CYP2C19/CYP2C9 connu.",
  "guidance_en": "Always discuss creatine supplementation with your prescribing physician or pharmacist before combining it with gliclazide MR; do not self-adjust prescription or supplement doses. Key discussion points include: (1) disclosing creatine before any renal blood panel so a benign creatinine rise or lower creatinine-based eGFR is not mistaken for worsening diabetic nephropathy—your clinician may consider a creatinine-independent marker such as cystatin C to confirm absence of severe renal impairment (a contraindication to gliclazide); (2) planning closer blood glucose monitoring when starting supplementation or exercising to watch for hypoglycemia symptoms; and (3) exercising extra caution if chronic kidney disease or known CYP2C19/CYP2C9 slow-metabolizer status is present.",
  "pmids": [
    "42757020",
    "20881878",
    "20976468",
    "34931982",
    "42507286",
    "43050022",
    "37097441",
    "39420894"
  ],
  "refs": [
    {
      "label": "Ostojic (2026) — Creatine & Rx drug interactions review (PMID 42757020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42757020/"
    },
    {
      "label": "Gualano et al. (2011) — Creatine in T2DM RCT (PMID 20881878)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20881878/"
    },
    {
      "label": "Gualano et al. (2011) — Renal safety in T2DM, NCT00992043 (PMID 20976468)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20976468/"
    },
    {
      "label": "de Souza Almeida et al. (2026) — Kidney health meta-analysis (PMID 42507286)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    },
    {
      "label": "Kang et al. (2023) — CYP2C9/CYP2C19 PK/PD of gliclazide (PMID 37097441)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37097441/"
    },
    {
      "label": "ClinicalTrials.gov — NCT00992043 Creatine & T2DM renal trial",
      "url": "https://clinicaltrials.gov/study/NCT00992043"
    }
  ]
}
```