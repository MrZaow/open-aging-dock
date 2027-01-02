<!-- task_key=generics_evidence_audit:nilvadipine_alzheimer_cerebral_blood_flow | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

### Executive Verdict: TIER 3 — Surrogate CBF Signal, Failed Phase III Outcome

**Status:** Prescription-only (`rx: true`), **doctor-discussion summary only — NOT personal dosing or self-medication advice.** Nilvadipine is a lipophilic dihydropyridine (DHP) L-type calcium channel blocker licensed for **hypertension in Japan and selected EU countries**, **not US FDA-approved**, and **not approved anywhere for Alzheimer's disease (AD) or cerebral blood flow (CBF) enhancement**.

### 1. Landmark Human Clinical Evidence

- **NILVAD Phase III RCT — Negative Primary Endpoint (Lawlor et al., *PLoS Med* 2018, PMID 30248105; NCT02017340):** 23 European centers, double-blind, placebo-controlled, 78 wk (`n=511` randomized: 253 nilvadipine, 258 placebo; mITT `n=498`; mean age 73 yr, 62% female, SMMSE 20.4, no amyloid confirmation). Failed co-primary outcomes (`p=0.465`): 78-wk ADAS-Cog 12 worsening was `9.41` (95% CI 8.09–10.73) vs `9.63` (8.33–10.93) on placebo; no substantial benefit on CDR-sb or DAD.
- **MRI-ASL CBF Substudy — Positive Surrogate (de Jong et al., *Hypertension* 2019, PMID 31203725):** Double-blind 6-mo substudy (`n=58` randomized; `n=44` analyzed, 22/22). SBP fell `−11.5 mmHg` (95% CI −19.7 to −3.2; `p<0.01`), gray-matter CBF stayed preserved (`+5.4 mL/100 g/min`, `p=0.36`), **left hippocampal CBF rose** (`+24.4`, 95% CI 4.3–44.5; `p=0.02`), right trended higher (`+20.1`, −0.6 to 40.8; `p=0.06`), posterior cingulate unchanged (`+5.2`, `p=0.63`).
- **Orthostatic Safety Substudy (de Heus et al., *J Am Heart Assoc* 2019, PMID 31088188):** Over 78 wk (`n=477`), BP fell `−7.8/−3.9` vs `−0.4/−0.8 mmHg` at wk 13 (`p<0.001`), without excess orthostatic hypotension (`OR=1.1`, 95% CI 0.8–1.5; `p=0.62`) or OH-related events.
- **Exploratory Severity & CSF Analysis (Abdullah et al., *Front Neurol* 2020, PMID 32210906):** Post-hoc stratification (`n=497`; CSF `n=55`) suggested less decline in very mild AD (MMSE ≥25), yet **moderate AD (MMSE <20) declined faster** on ADAS-Cog 12/ADCOMS with lower CSF Aβ42/Aβ40 and higher p-tau, total tau, neurogranin, and YKL-40 (hypothesis-generating).
- **Other Context:** Higher BP variability predicted faster ADAS-Cog 12 decline in NILVAD (`n=460`, de Heus et al., 2019, PMID 31542965 — prognostic). A small hypertensive MCI RCT (`n=12`, 12–16 wk, Hanyu et al., 2007, PMID 17325591) improved Logical Memory and left frontal SPECT rCBF vs amlodipine; a 6-wk open-label pilot (`n=56 vs 30`, Kennelly et al., 2011, PMID 21905098) showed tolerability; a pre-NILVAD review found no high-quality RCT cognitive evidence (Peters et al., 2015, PMID 26137206).

### 2. Observed Trial Regimens (Informational Only)

- **AD Phase III / CBF & OH substudies:** 8 mg sustained-release oral capsule once daily after breakfast for 26–78 wk (`30248105`, `31203725`, `31088188`).
- **Hypertension & PK literature:** Single 2–4 mg doses, 4 mg BID, or 8–16 mg/day sustained-release regimens (`1606993`, `11851646`, `7898101`). Not dosing advice.

### 3. Pharmacokinetics, Hepatic & Renal Profile

Complete absorption with strong first-pass metabolism yields **14–19% bioavailability** and **15–20 h terminal t½** via slow tissue redistribution (`1283185`, `7898101`). Hepatic **CYP3A4** clearance forms inactive metabolites excreted renally. Rifampicin cut 4 mg oral AUC from `17.4 ± 8.4` to `0.6 ± 0.4 µg·L⁻¹·h`, abolishing BP lowering (`11851646`, `n=5`). **Renal impairment** minimally alters PK (`1283185`, `7898101`); **cirrhosis and mild liver dysfunction** markedly elevate plasma levels, tracking albumin and ICG retention (`1606993`).

### 4. Safety, Contraindications & Lab Monitoring

- **NILVAD safety (`30248105`):** Mortality balanced (3 vs 4), but total AEs (`1,129 vs 1,030`) and **SAEs (`146 vs 101`) were higher** on nilvadipine (14 AE withdrawals).
- **Contraindications:** DHP hypersensitivity, cardiogenic shock, unstable angina, acute MI, severe hypotension, significant aortic stenosis, pregnancy, lactation; avoid/caution in **severe hepatic impairment**.
- **CYP3A4 DDIs:** Avoid strong inhibitors (azoles, ritonavir, clarithromycin, **grapefruit**) and inducers (rifampicin, carbamazepine, phenytoin, St. John's wort).
- **MD monitoring:** Seated/standing BP & HR, LFTs/albumin, eGFR/creatinine (K+ if on RASi/diuretics), edema, falls/syncope, cognition. Glucose/lipids are neutral (`7898101`).

### 5. Verdict Rationale

**TIER 3**: randomized hippocampal CBF surrogate signal without OH excess, offset by **negative Phase III clinical endpoints**, **higher numerical SAEs**, **exploratory moderate-AD worsening**, and **no FDA or AD approval**. Discuss with a physician within licensed indications only.

```json
{
  "id": "nilvadipine_alzheimer_cerebral_blood_flow",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Nilvadipine (flux sanguin cérébral Alzheimer)",
  "name_en": "Nilvadipine (Alzheimer Cerebral Blood Flow)",
  "subtitle_fr": "Inhibiteur calcique DHP · Signal DSC hippocampique mais Phase III NILVAD négative · Hors AMM (Rx)",
  "subtitle_en": "DHP calcium channel blocker · Hippocampal CBF signal but negative Phase III NILVAD · Off-label (Rx)",
  "verdict_fr": "TIER 3 — Biomarqueur DSC positif mais échec clinique Phase III (discussion médicale seule)",
  "verdict_en": "TIER 3 — Positive CBF surrogate, negative Phase III cognitive outcome (MD discussion only)",
  "profile_fr": "La nilvadipine est un inhibiteur calcique dihydropyridine (DHP) lipophile approuvé uniquement dans l'hypertension artérielle au Japon et dans certains pays européens (non approuvée par la FDA). Aucune AMM n'existe pour la maladie d'Alzheimer (MA) ni pour augmenter le débit sanguin cérébral (DSC). L'essai de phase III NILVAD (n=511, 78 sem.) a échoué sur ses critères cognitifs principaux (p=0,465), malgré une hausse localisée du DSC hippocampique gauche dans une sous-étude IRM-ASL (n=44 analysés, p=0,02). Une analyse exploratoire suggère même un déclin accéléré dans la MA modérée (MMSE <20). Synthèse informative destinée à une discussion médicale uniquement, hors automédication.",
  "profile_en": "Nilvadipine is a lipophilic dihydropyridine (DHP) calcium channel blocker approved only for hypertension in Japan and selected European countries (not US FDA-approved). It holds no regulatory approval for Alzheimer's disease (AD) or cerebral blood flow (CBF) enhancement. Although a randomized MRI-ASL substudy (n=44 analyzed) showed increased left hippocampal CBF (p=0.02), the landmark Phase III NILVAD trial (n=511, 78 wk) failed its co-primary cognitive endpoints (p=0.465). Exploratory stratification also signaled faster decline in moderate AD (MMSE <20). Informational doctor-discussion summary only.",
  "dose_form_fr": "Aucun schéma thérapeutique personnel n'est recommandé (médicament sur ordonnance, hors AMM en neurologie). Schémas observés dans la littérature uniquement : dans l'essai de phase III NILVAD et ses sous-études DSC/orthostatisme (PMID 30248105, 31203725, 31088188), une gélule à libération prolongée de 8 mg une fois par jour après le petit-déjeuner a été évaluée pendant 26 à 78 semaines face à un placebo. Dans les études historiques d'hypertension et de pharmacocinétique (PMID 1606993, 11851646, 7898101), des prises uniques de 2 à 4 mg ou des schémas quotidiens de 8 à 16 mg (formes retard limitant les pics vasodilatateurs) ont été étudiés. Toute prescription relève exclusivement du médecin traitant.",
  "dose_form_en": "No personal dosing is recommended (Rx-only, off-label for cognition/CBF). Observed trial regimens only: NILVAD Phase III and its CBF/orthostatic substudies (PMID 30248105, 31203725, 31088188) tested an 8 mg sustained-release oral capsule once daily after breakfast for 26–78 weeks versus placebo. Historical hypertension and PK studies (PMID 1606993, 11851646, 7898101) evaluated single 2–4 mg oral doses, 4 mg BID, or 8–16 mg/day sustained-release regimens designed to blunt vasodilatory peaks. Any clinical use requires physician evaluation within licensed indications.",
  "safety_fr": "Dans NILVAD (n=511), la mortalité était comparable (3 vs 4), mais les EI (1 129 vs 1 030) et EIG (146 vs 101) étaient numériquement plus fréquents sous nilvadipine (14 arrêts pour EI), sans excès d'hypotension orthostatique (OR 1,1 ; p=0,62). Un signal exploratoire de déclin accru et de hausse des biomarqueurs tau/YKL-40 a été observé dans la MA modérée (MMSE <20). Contre-indications de classe : hypersensibilité DHP, choc cardiogénique, angor instable, IDM aigu, hypotension sévère, rétrécissement aortique serré, grossesse, allaitement ; prudence/évitement en insuffisance hépatique sévère. Suivi médical : PA assise/debout, FC, bilan hépatique/albumine, DFGe/créatinine (K+ si association SRA), œdèmes et chutes ; effets glucidiques et lipidiques globalement neutres.",
  "safety_en": "In NILVAD (n=511), mortality was similar (3 vs 4), yet total AEs (1,129 vs 1,030) and SAEs (146 vs 101) were numerically higher on nilvadipine (14 AE withdrawals), without excess orthostatic hypotension (OR 1.1; p=0.62). Exploratory analysis signaled faster decline and higher CSF tau/YKL-40 in moderate AD (MMSE <20). Class contraindications: DHP hypersensitivity, cardiogenic shock, unstable angina, acute MI, severe hypotension, significant aortic stenosis, pregnancy, lactation; avoid/caution in severe hepatic impairment. Physician monitoring: seated/standing BP, HR, LFTs/albumin, eGFR/creatinine (K+ if on RASi), edema, and falls; glucose/lipids appear broadly neutral.",
  "human_evidence_fr": "Phase III NILVAD (Lawlor 2018, PMID 30248105 ; n=511, 78 sem.) : aucun bénéfice sur l'ADAS-Cog 12 (9,41 vs 9,63 ; p=0,465), CDR-sb ou DAD (biais possible : MA établie sans confirmation amyloïde). Sous-étude IRM-ASL (de Jong 2019, PMID 31203725 ; n=58 randomisés, 44 analysés, 6 mois) : PAS -11,5 mmHg (p<0,01), DSC cortical préservé (+5,4 mL/100 g/min ; p=0,36) et DSC hippocampique gauche augmenté (+24,4 ; p=0,02 ; droit +20,1 ; p=0,06). Sous-étude orthostatique (PMID 31088188 ; n=477) : pas de surrisque. Analyse par sévérité (PMID 32210906 ; n=497) : signal favorable très léger (MMSE ≥25) mais aggravation modérée (<20). Petit ECR MCI+HTA (PMID 17325591 ; n=12) : perfusion frontale gauche améliorée vs amlodipine.",
  "human_evidence_en": "Phase III NILVAD (Lawlor 2018, PMID 30248105; n=511, 78 wk): no benefit on ADAS-Cog 12 (9.41 vs 9.63; p=0.465), CDR-sb, or DAD (established dementia without amyloid confirmation). Randomized MRI-ASL substudy (de Jong 2019, PMID 31203725; n=58 randomized, 44 analyzed, 6 mo): SBP -11.5 mmHg (p<0.01), preserved whole-brain gray-matter CBF (+5.4 mL/100 g/min; p=0.36), left hippocampal CBF +24.4 (p=0.02), right +20.1 (p=0.06). OH substudy (PMID 31088188; n=477): no excess OH. Severity analysis (PMID 32210906; n=497): less decline in very mild AD (MMSE ≥25) but worse decline in moderate AD (<20). Small MCI+HTN RCT (PMID 17325591; n=12): improved left frontal SPECT rCBF vs amlodipine.",
  "pk_liver_fr": "Absorption orale rapide et complète mais fort effet de premier passage hépatique : biodisponibilité absolue de 14–19 % et demi-vie terminale de 15–20 h par redistribution tissulaire lente (PMID 1283185, 7898101). Élimination principalement hépatique via CYP3A4, avec métabolites inactifs excrétés par le rein. Interaction CYP3A4 majeure démontrée chez l'homme (PMID 11851646, n=5) : la rifampicine réduit l'ASC de 17,4 à 0,6 µg·L⁻¹·h et abolit l'effet tensionnel ; éviter les inducteurs et inhibiteurs puissants (azolés, ritonavir, clarithromycine, pamplemousse). La pharmacocinétique n'est pas modifiée par l'insuffisance rénale, mais les concentrations plasmatiques augmentent nettement en cas de cirrhose ou d'atteinte hépatique légère (corrélation albumine/ICG ; PMID 1606993).",
  "pk_liver_en": "Rapid, complete oral absorption is limited by high hepatic first-pass metabolism: absolute bioavailability is 14–19% with a 15–20 h terminal half-life from slow tissue redistribution (PMID 1283185, 7898101). Cleared predominantly hepatically via CYP3A4, with inactive metabolites excreted renally. Major human CYP3A4 interaction (PMID 11851646, n=5): rifampicin cut 4 mg AUC from 17.4 to 0.6 µg·L⁻¹·h and abolished BP lowering; avoid strong CYP3A4 inhibitors (azoles, ritonavir, clarithromycin, grapefruit) and inducers. Renal impairment does not alter PK, whereas cirrhosis and mild liver dysfunction markedly elevate plasma concentrations, correlating with albumin and indocyanine green retention (PMID 1606993).",
  "pmids": [
    "30248105",
    "31203725",
    "31088188",
    "32210906",
    "31542965",
    "17325591",
    "11851646",
    "1606993"
  ],
  "refs": [
    {
      "label": "Lawlor et al., PLoS Med 2018 (NILVAD Phase III, PMID 30248105)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30248105/"
    },
    {
      "label": "de Jong et al., Hypertension 2019 (CBF MRI-ASL, PMID 31203725)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31203725/"
    },
    {
      "label": "de Heus et al., J Am Heart Assoc 2019 (OH Safety, PMID 31088188)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31088188/"
    },
    {
      "label": "Abdullah et al., Front Neurol 2020 (Severity & CSF, PMID 32210906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32210906/"
    },
    {
      "label": "Takata et al., Eur J Clin Pharmacol 1992 (Liver PK, PMID 1606993)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1606993/"
    },
    {
      "label": "ClinicalTrials.gov NCT02017340 (NILVAD)",
      "url": "https://clinicaltrials.gov/study/NCT02017340"
    }
  ]
}
```