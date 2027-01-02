<!-- task_key=generics_evidence_audit:amisulpride_low_dose_dysthymia | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Amisulpride (Low-Dose, Dysthymia)

**Doctor-discussion summary only (`rx: true`).** Not personal dosing or self-medication advice. Amisulpride is an off-patent, Rx-only substituted benzamide (selective D2/D3 antagonist). Higher doses block postsynaptic D2/D3 receptors in psychosis; low regimens studied in chronic depression preferentially block presynaptic autoreceptors, facilitating mesocorticolimbic dopamine signaling.

## Verdict: TIER_3 (Psychiatric Indication Only — No Longevity Evidence)

- **Dysthymia / persistent depressive disorder (PDD):** Supported by multiple double-blind RCTs, a Cochrane review, a network meta-analysis, and a 2021 meta-analysis.
- **Longevity / healthspan / mortality:** **Zero human trials demonstrate healthspan, lifespan, or mortality benefit.** Off-label healthy-aging use is **not supported** due to endocrine, QTc/arrhythmia, and age-related renal accumulation risks. 5-HT7R tauopathy findings (PMID 37218673) are strictly **preclinical** (cells, iPSC neurons, mice).

## Regulatory & Off-Label Status

- **US (FDA):** Oral amisulpride is **not FDA-approved** for dysthymia or any psychiatric condition; only IV amisulpride (Barhemsys) is approved for PONV.
- **Europe:** Select markets (e.g., Italy, Deniban 50 mg) authorize low-dose amisulpride for dysthymia. Core French/UK SmPCs (Solian) cover schizophrenia only, making dysthymia **off-label** in France, the UK, and the US, and longevity **off-label worldwide**.

## Landmark Human Trials & Meta-Analyses

- **Zangani 2021 (PMID 34727399):** Meta-analysis, 11 RCTs (n=2,065; 8 dysthymia). Amisulpride 50 mg/day beat placebo (SMD -0.70, 95% CI -0.92 to -0.49; I2=0%) and matched SSRIs (SMD -0.08, 95% CI -0.23 to 0.06; I2=0%).
- **Kriston 2014 (PMID 24448972):** PDD network meta-analysis (45 drug RCTs, n=5,806). Beat placebo (OR 5.63) and fluoxetine (OR 1.92); fewer dropouts than imipramine (OR 0.53).
- **Komossa 2010 (PMID 21154393):** Cochrane review (5 dysthymia RCTs, n=1,313): benefit vs placebo/antidepressants but **worse overall tolerability**.
- **DB-RCTs (observed oral regimen: 50 mg/day):**
  - *Lecrubier 1997 (PMID 9165379):* 6 mo, n=219; beat placebo vs imipramine 100 mg/day (CGI/MADRS/ERD/SANS); more female endocrine AEs.
  - *Smeraldi 1998 (PMID 9495601):* 3 mo, n=281; MADRS >=50% response 74.1% vs 67.4% (fluoxetine 20 mg/day, p=0.23); greater HAM-A drop (63% vs 54%, p=0.021).
  - *Boyer 1999 (PMID 9892856):* 3 mo, n=323; CGI-2 responders 63% vs 64% (amineptine 200 mg/day) vs 33% (placebo, p<0.0001).
  - *Ravizza 1999 (PMID 10512080):* 6 mo, n=250; MADRS response 60% vs 62% (amitriptyline 25-75 mg/day); fewer CNS (24% vs 41%) and autonomic (16% vs 45%) AEs, **more endocrine AEs (18% vs 7%, p=0.023)**.
  - *Amore 2001 (PMID 11712619):* 12 wk, n=313; faster response vs sertraline 50-100 mg/day at wk 4 (63% vs 50%) and wk 8 (82% vs 69%), equal at wk 12.
- **2026 mechanistic RCTs (single 100 mg):** fMRI (n=115; PMID 42601468) and ASL (n=111; PMID 42350630) showed higher VTA activation and ventral striatal perfusion (surrogate neuroimaging only).

## Pharmacokinetics & Older Adults

Oral bioavailability ~48-50%, protein binding ~17%, minimal hepatic metabolism, predominantly **renal unchanged excretion** (oral t1/2 ~12 h). In older adults/AD (n=45; Reeves 2016, PMID 27481049), weight-scaled clearance fell **54% from age 65 to 85**. SmPCs advise reduction for CrCl 30-60 mL/min (halve), 10-30 mL/min (one-third), and extreme caution/limited data <10 mL/min.

## Safety, Contraindications & Lab Monitoring

- **Hyperprolactinemia (even at 50 mg/day):** Open study (n=10, 9/10 co-medicated; Kopecek 2004, PMID 15665803): 100% affected (mean 16 to 113 ng/mL, p=0.027; females 160 vs males 48 ng/mL), risking galactorrhea, amenorrhea, gynecomastia, sexual dysfunction, bone loss, and rare prolactinomas.
- **QTc / arrhythmia:** Overdose series (n=83, >1 g; PMID 20531221): 73% abnormal QT-HR, 7% TdP (1 death at 32 g). WHO VigiBase 2010-2026 (39.5M reports; PMID 42956455) placed amisulpride among the top 4 antipsychotics for VTA and QT co-reporting (hypothesis-generating, dose-unstratified).
- **Contraindications (SmPC):** Hypersensitivity, **prolactin-dependent tumors** (prolactinoma, breast cancer), **pheochromocytoma**, **levodopa**, children pre-puberty. Caution with QT drugs, bradycardia, electrolyte deficits, and elderly frailty.
- **Monitoring to discuss:** **eGFR/creatinine**, **ECG (QTc)**, **K+/Mg2+/Ca2+**, **prolactin**, **HbA1c/glucose, lipids, BMI/BP** (real-world SGA monitoring gaps in SNDS cohort n=320,756; PMID 43217851).

```json
{
  "id": "amisulpride_low_dose_dysthymia",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Amisulpride (faible dose, dysthymie)",
  "name_en": "Amisulpride (Low-Dose, Dysthymia)",
  "subtitle_fr": "Antagoniste D2/D3 hors brevet (Rx) — Preuves en dysthymie, zéro essai longévité",
  "subtitle_en": "Off-patent D2/D3 antagonist (Rx) — Dysthymia RCTs only, zero longevity trials",
  "verdict_fr": "Palier 3 · Preuves solides en dysthymie, mais aucune preuve de longévité ni de gain d'espérance de vie en bonne santé ; effets endocriniens et cardiaques limitant l'usage au suivi psychiatrique strict.",
  "verdict_en": "Tier 3 · Strong dysthymia RCT evidence, but zero human longevity or healthspan evidence; endocrine, cardiac QT, and renal accumulation risks restrict use to specialist psychiatric care.",
  "profile_fr": "Benzamide substitué antagoniste sélectif D2/D3, sur ordonnance uniquement (Rx). À faible dose étudiée en psychiatrie, il bloque préférentiellement les autorécepteurs présynaptiques D2/D3 et facilite la neurotransmission dopaminergique mésocorticolimbique (confirmé en 2026 en IRMf/ASL après dose unique de 100 mg). Synthèse destinée uniquement à la discussion médicale : aucun essai humain ne documente un bénéfice sur la longévité, le vieillissement en santé ou la mortalité. Hors AMM pour la dysthymie en France, au Royaume-Uni et aux États-Unis (autorisé en Italie sous Deniban 50 mg) ; la FDA n'approuve que la forme IV (Barhemsys) pour les NVPO. Hors AMM partout pour la longévité.",
  "profile_en": "Prescription-only off-patent substituted benzamide and selective D2/D3 receptor antagonist. At low regimens studied in chronic depression, it preferentially blocks presynaptic D2/D3 autoreceptors to disinhibit mesocorticolimbic dopamine signaling (mechanistically supported by 2026 single-dose 100 mg fMRI/ASL trials). Doctor-discussion summary only: zero human trials support longevity, healthspan, or mortality benefit. Oral psychiatric use is not FDA-approved (US FDA approves IV Barhemsys solely for PONV); Italy authorizes Deniban 50 mg for dysthymia, whereas core French/UK Solian labels cover schizophrenia only. Longevity use is off-label worldwide.",
  "dose_form_fr": "Comprimés oraux hors brevet (dosages 50 mg dans les essais dysthymie). Régimes observés dans les essais cliniques publiés uniquement — jamais une posologie personnelle : 50 mg/jour par voie orale durant 12 à 24 semaines dans les RCT de dysthymie (Lecrubier 1997, Smeraldi 1998, Boyer 1999, Ravizza 1999, Amore 2001). Les RCP européens décrivent une réduction de dose en insuffisance rénale (ClCr 30–60 mL/min : moitié ; 10–30 mL/min : tiers ; <10 mL/min : absence de données, prudence extrême). Toute décision thérapeutique relève exclusivement d'un médecin prescripteur.",
  "dose_form_en": "Off-patent oral tablets (50 mg strength used in dysthymia trials). Observed trial regimens only — NOT personal dosing advice: 50 mg/day orally for 12 to 24 weeks across landmark dysthymia RCTs (Lecrubier 1997, Smeraldi 1998, Boyer 1999, Ravizza 1999, Amore 2001). Regulatory SmPCs note renal adjustment thresholds (CrCl 30–60 mL/min: halve dose; 10–30 mL/min: one-third; <10 mL/min: lack of clinical experience, extreme caution). Any initiation, titration, or discontinuation belongs strictly to a licensed physician.",
  "safety_fr": "Hyperprolactinémie fréquente même à 50 mg/jour (Kopecek 2004, n=10 : 10/10 cas, moyenne 16 à 113 ng/mL, p=0,027 ; femmes 160 ng/mL) : galactorrhée, aménorrhée, gynécomastie, dysfonction sexuelle, perte osseuse à long terme et rares prolactinomes. Allongement du QTc et signal d'arythmie ventriculaire/torsades de pointes (VigiBase 2010–2026 : top 4 des antipsychotiques pour le signal VTA/QT). Contre-indications RCP : tumeurs prolactino-dépendantes (prolactinome, cancer du sein), phéochromocytome, lévodopa, enfants avant puberté, hypersensibilité. Suivi discuté avec le médecin : DFGe/créatinine, ECG (QTc), K+/Mg2+/Ca2+, prolactine, HbA1c/glycémie, bilan lipidique, poids/TA.",
  "safety_en": "Marked hyperprolactinemia occurs even at 50 mg/day (Kopecek 2004, n=10, 9/10 co-medicated: 100% affected, mean 16 to 113 ng/mL, p=0.027; females mean 160 ng/mL), risking galactorrhea, amenorrhea, gynecomastia, sexual dysfunction, bone loss, and rare prolactinomas. QTc prolongation and ventricular tachyarrhythmia (VTA)/TdP risk: WHO VigiBase (2010–2026) ranked amisulpride among the top 4 antipsychotics for VTA/QT co-reporting. SmPC contraindications: prolactin-dependent tumors (prolactinoma, breast cancer), pheochromocytoma, levodopa, hypersensitivity, children before puberty. Monitoring to discuss: eGFR, ECG (QTc), K+/Mg2+/Ca2+, prolactin, HbA1c/glucose, lipids, BMI/BP.",
  "human_evidence_fr": "Preuves solides dans la dysthymie mais nulles pour la longévité. Méta-analyse Zangani 2021 (11 RCT, n=2 065 ; 8 en dysthymie) : amélioration vs placebo à 50 mg/j (DMS −0,70, IC95 % −0,92 à −0,49 ; I²=0 %), équivalent aux ISRS (DMS −0,08). Méta-analyse en réseau Kriston 2014 (45 essais, n=5 806) : RC 5,63 vs placebo, 1,92 vs fluoxétine, moins d'arrêts que l'imipramine (RC 0,53). Revue Cochrane Komossa 2010 (5 RCT, n=1 313) : efficacité confirmée mais tolérance globale inférieure aux comparateurs. AMILONG (Ravizza 1999, 6 mois, n=250) : événements endocriniens plus fréquents vs amitriptyline (18 % vs 7 %, p=0,023). Aucune étude de mortalité ou de longévité ; données tauopathies (5-HT7R) uniquement précliniques.",
  "human_evidence_en": "Strong psychiatric RCTs in dysthymia, zero human longevity trials. Zangani 2021 meta-analysis (11 RCTs, n=2,065; 8 dysthymia): 50 mg/day improved symptoms vs placebo (SMD −0.70, 95% CI −0.92 to −0.49; I²=0%), comparable to SSRIs (SMD −0.08). Kriston 2014 NMA (45 drug RCTs, n=5,806): OR 5.63 vs placebo, OR 1.92 vs fluoxetine, lower dropout vs imipramine (OR 0.53). Komossa 2010 Cochrane review (5 RCTs, n=1,313): benefit vs placebo/antidepressants but worse overall tolerability. Ravizza 1999 (6 mo, n=250): endocrine AEs higher vs amitriptyline (18% vs 7%, p=0.023). Lecrubier 1997 (6 mo, n=219) confirmed superiority vs placebo. Tauopathy 5-HT7R data remain preclinical only.",
  "pk_liver_fr": "Biodisponibilité orale ~48–50 %, faible liaison protéique (~17 %), métabolisme hépatique très limité (faible risque d'interaction CYP450, pas de toxicité hépatique majeure rapportée). Élimination majoritairement rénale sous forme inchangée (demi-vie orale ~12 h chez l'adulte jeune). Chez les sujets âgés et patients Alzheimer (Reeves 2016, n=45, pharmacocinétique de population), la clairance ajustée au poids diminue de 54 % entre 65 et 85 ans, augmentant l'exposition plasmatique et le risque d'accumulation/QTc. Un suivi de la fonction rénale (DFGe/ClCr) est donc incontournable avant et pendant tout traitement.",
  "pk_liver_en": "Oral bioavailability ~48–50%, low plasma protein binding (~17%), and minimal hepatic metabolism (low CYP450 interaction burden and minimal hepatic clearance dependency). Eliminated predominantly unchanged via the kidneys (oral terminal half-life ~12 h in younger adults). In older people and Alzheimer's patients (Reeves 2016 population PK, n=45), weight-adjusted clearance fell 54% between age 65 and age 85, driving higher systemic exposure and heightened accumulation/QTc risk. Renal function assessment (eGFR/CrCl) is therefore critical in middle-aged and older adults before discussing therapy.",
  "pmids": [
    "34727399",
    "24448972",
    "21154393",
    "9165379",
    "10512080",
    "27481049",
    "15665803",
    "42956455"
  ],
  "refs": [
    {
      "label": "Zangani et al. 2021 — Meta-analysis (Hum Psychopharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34727399/"
    },
    {
      "label": "Kriston et al. 2014 — Network meta-analysis (Depress Anxiety)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24448972/"
    },
    {
      "label": "Komossa et al. 2010 — Cochrane review (SGAs in dysthymia)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21154393/"
    },
    {
      "label": "Reeves et al. 2016 — Older adult population PK (Psychopharmacology)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27481049/"
    },
    {
      "label": "Kopecek et al. 2004 — Prolactin at 50 mg (Neuro Endocrinol Lett)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15665803/"
    },
    {
      "label": "Aboukaoud et al. 2026 — VigiBase VTA/QT analysis (Gen Hosp Psychiatry)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42956455/"
    }
  ]
}
```