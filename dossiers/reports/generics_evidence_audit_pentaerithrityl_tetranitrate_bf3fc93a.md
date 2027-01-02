<!-- task_key=generics_evidence_audit:pentaerithrityl_tetranitrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Pentaerithrityl Tetranitrate (PETN) — Translational Clinical Evidence Audit (Rx Only)

**Status:** Off-patent organic nitrate (`rx: true`) — **doctor-discussion summary only; NOT personal dosing or self-medication advice.**  
**Verdict:** `TIER_3` (Exploratory / Mixed Evidence; No Longevity Efficacy) | **Category:** `cardio`

## 1. Mechanism & Redox Biology
Unlike conventional nitrates (GTN, ISDN, ISMN) that induce oxidative stress, mitochondrial `ALDH-2` inactivation, endothelial dysfunction, and tolerance, PETN spares `ALDH-2` and induces heme oxygenase-1 (`HO-1`) via Nrf2/HuR (PMID 26261901, 22506100). `ALDH-2` drives high-affinity NO/sGC activation (EC50 2.2±0.5 μM) while denitration to `PETriN` has low affinity (94.7±7.4 μM), limiting enzyme inactivation (PMID 21156756). In diabetic rats, PETN (not ISMN) prevented eNOS uncoupling and NADPH oxidase activation (PMID 21844097).

## 2. Human Clinical Trials (RCTs & Meta-Analysis)
- **Longevity / Mortality:** Zero human lifespan, healthspan, frailty, or mortality RCTs exist.
- **CLEOPATRA — Stable Angina (PMID 24071762, 2014):** Multicenter double-blind RCT (ITT n=655; 12 wk, on beta-blockers). **Primary endpoint NEGATIVE:** total exercise duration (TED), P=0.423. Subgroup TED ≤9 min (n=257): P=0.054; low-exercise symptomatic (n=120): P=0.017. AEs matched placebo.
- **PENTA — CAD Endothelial Function (PMID 19957087, 2010):** Double-blind RCT (n=80; 8 wk). **Primary endpoint NEGATIVE:** brachial FMD +1.6±3.3% vs +1.4±4.1% (P=0.7). NMD rose (P=0.004); ALDH-2, CRP, ferritin, bilirubin, and TBARS were unchanged.
- **CAD EPC Trial (PMID 20812862, 2011; NCT01030367):** n=36, 14 d vs sustained-release ISDN. PETN raised CD34+/KDR+ EPCs (P=0.02) and doubled colonies (P=0.04); ISDN worsened tonometry.
- **IR Preconditioning (PMID 22298019, 2012; 17641250, 2007):** Healthy-volunteer RCTs (n=30, n=37) showed better post-IR FMD preservation than GTN or ISMN.
- **Obstetric RCT & 2024 Meta-Analysis (PMID 35931132, 2023; 39554591, 2024):** Following a pilot RCT (n=111, PMID 24421214; erratum 26353164), the 14-center trial (n=307 analyzed) missed its **primary composite** (FGR/perinatal death: 41.1% vs 45.5%; aRR 0.90, 95% CI 0.69–1.17, P=0.43), while secondary preterm birth (aRR 0.73, P=0.01) and PIH (aRR 0.65, P=0.01) fell. Twelve-month follow-up showed favorable development without excess AEs (PMID 38460823). Meta-analysis (2 RCTs, n=417): FGR RR 0.83 (0.66–1.04, low certainty); perinatal mortality RR 0.64 (0.26–1.58, very low certainty); preterm birth RR 0.74 (0.58–0.93, moderate certainty). PAVA 10–20y cohort (n=13 PETN-exposed) found no major long-term CV changes (PMID 39405308).

## 3. Observed Trial Regimens (NOT Personal Dosing Advice)
Historical oral trial regimens only (physician context): 80 mg b.i.d. morning/mid-day × 12 wk (PMID 24071762) or 14 d (PMID 20812862); 80 mg t.i.d. × 8 wk (PMID 19957087); 80 mg daily × 6 d (PMID 22298019); 50 mg b.i.d. in pregnancy (PMID 35931132).

## 4. PK, Toxicology & Off-Label Regulatory Status
Human LC-HRMS profiling (18 samples, PMID 38330519) detected no parent PETN or PETriN; active metabolites were PEDN (max 27 ng/mL maternal; 2.3 ng/mL cord) and PEMN (max 150 ng/mL maternal; 73 ng/mL cord), confirming rapid denitration and placental transfer. Two-year NTP studies (PMID 12692639) showed no methemoglobinemia or carcinogenicity in mice (equivocal Zymbal gland neoplasms in rats) and higher male mouse survival (38/50 vs 26/49). **Off-label:** Zero aging approvals; absent from current OpenFDA Drugs@FDA query. In Germany, *Pentalong®* lost reimbursement in 2011; 99% of 12,909 patients discontinued by Dec 2012 (PMID 26043680).

## 5. Contraindications, Safety & Lab Monitoring
Strict class contraindications: **PDE5 inhibitors** (sildenafil, tadalafil, vardenafil, avanafil) and **sGC stimulators** (riociguat, vericiguat) — risk of fatal hypotension; severe hypotension, shock, hypovolemia, RV infarction, obstructive cardiomyopathy, severe valvular stenosis, or raised ICP. Common AEs: headache, flushing, orthostatic hypotension, syncope, reflex tachycardia; rare methemoglobinemia. Stabilized excipients (e.g., lactose) are required (pure PETN is explosive). Monitoring: sitting/standing BP & HR, PDE5i/sGC check, eGFR/creatinine & K+ (if on antihypertensives/diuretics), lipids (LDL-C/ApoB), and HbA1c. Never replaces first-line CAD therapy.

## 6. Verdict Rationale — TIER_3
ALDH-2/HO-1 mechanistic differentiation and placebo-like trial safety are offset by negative primary endpoints in all three major RCTs, zero longevity trials, serious nitrate contraindications, and curtailed market availability.

```json
{
  "id": "pentaerithrityl_tetranitrate",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Pentaérithrityl tétranitrate (PETN)",
  "name_en": "Pentaerithrityl Tetranitrate (PETN)",
  "subtitle_fr": "Nitrate organique hors brevet épargnant ALDH-2 — aucun essai de longévité, critères primaires négatifs",
  "subtitle_en": "Off-patent ALDH-2-sparing organic nitrate — no longevity trials, negative primary RCT endpoints",
  "verdict_fr": "TIER 3 — Exploratoire (mécanisme vasculaire distinct, preuves cliniques mixtes/négatives, hors AMM longévité)",
  "verdict_en": "TIER 3 — Exploratory (distinct vascular redox mechanism, negative primary RCTs, off-label for aging)",
  "profile_fr": "Donneur de NO à longue durée d'action (Rx) historiquement utilisé en prophylaxie de l'angor. Contrairement au GTN, à l'ISDN et à l'ISMN, le PETN induit l'hème oxygénase-1 (HO-1) via Nrf2/HuR et limite le stress oxydatif vasculaire ainsi que la tolérance aux nitrates en épargnant la déshydrogénase mitochondriale ALDH-2 (PMID 26261901, 21156756). En clinique, aucun essai randomisé de longévité ou de mortalité n'existe, et le médicament ne remplace pas les traitements de référence à bénéfice pronostique (statines, IEC/ARA2, bêtabloquants). Résumé destiné exclusivement à une discussion médicale ; jamais d'automédication.",
  "profile_en": "Long-acting prescription organic nitrate historically used for angina prophylaxis. Unlike GTN, ISDN, and ISMN, PETN induces heme oxygenase-1 (HO-1) via Nrf2/HuR and limits vascular oxidative stress and nitrate tolerance by sparing mitochondrial ALDH-2 inactivation. Clinically, zero human longevity, healthspan, or mortality-reduction RCTs exist, and nitrates never replace prognostically proven first-line cardiovascular therapies (statins, ACEi/ARBs, beta-blockers). Intended strictly as a doctor-discussion summary, not personal medical or dosing advice.",
  "dose_form_fr": "Forme orale stabilisée (ex. lactose monohydraté ; le PETN pur non stabilisé est explosif). Schémas observés uniquement dans les essais publiés (NON une posologie personnelle) : 80 mg ×2/j matin et midi pendant 12 sem. dans l'angor stable (CLEOPATRA, PMID 24071762) ou 14 j dans la coronaropathie (PMID 20812862) ; 80 mg ×3/j pendant 8 sem. (PENTA, PMID 19957087) ; 80 mg ×1/j pendant 6 j chez des volontaires sains (PMID 22298019) ; 50 mg ×2/j (Pentalong) en grossesse à risque (PMID 35931132). Hors AMM pour la longévité ; déremboursé en Allemagne depuis 2011 (PMID 26043680) et absent des enregistrements FDA actuels.",
  "dose_form_en": "Oral tablet stabilized with inert excipients (e.g., lactose monohydrate; pure unstabilized PETN is explosive). Regimens observed solely in published trials (NOT personal dosing advice): 80 mg b.i.d. morning/mid-day for 12 weeks in stable angina (CLEOPATRA, PMID 24071762) or 14 days in CAD (PMID 20812862); 80 mg t.i.d. for 8 weeks (PENTA, PMID 19957087); 80 mg once daily for 6 days in healthy volunteers (PMID 22298019); 50 mg b.i.d. (Pentalong) in high-risk pregnancy (PMID 35931132). Off-label for aging/longevity; German reimbursement expired in 2011 (PMID 26043680) and absent from current OpenFDA Drugs@FDA queries.",
  "safety_fr": "Contre-indications de classe strictes : inhibiteurs de la PDE5 (sildénafil, tadalafil, vardénafil, avanafil) et stimulateurs de la sGC (riociguat, vériciguat) en raison d'un risque d'hypotension sévère potentiellement fatale ; hypotension marquée, choc, hypovolémie, infarctus du VD, cardiomyopathie obstructive, sténose valvulaire sévère ou HTIC. Effets fréquents : céphalées, bouffées vasomotrices, hypotension orthostatique, syncope, tachycardie réflexe ; méthémoglobinémie rare en cas d'excès. Suivi médical recommandé : PA assise/debout, FC, réconciliation médicamenteuse, eGFR/créatinine et K+ (si antihypertenseurs/diurétiques), lipides et HbA1c selon le risque global. Tolérance globale comparable au placebo dans CLEOPATRA.",
  "safety_en": "Strict nitrate-class contraindications: concomitant PDE5 inhibitors (sildenafil, tadalafil, vardenafil, avanafil) and sGC stimulators (riociguat, vericiguat) due to potentially fatal severe hypotension; also severe hypotension, shock, hypovolemia, RV infarction, obstructive cardiomyopathy, severe aortic/mitral stenosis, or elevated ICP. Common effects: nitrate headache, flushing, orthostatic hypotension, dizziness/syncope, reflex tachycardia; rare methemoglobinemia with excess exposure. Suggested physician monitoring: sitting/standing BP and HR, PDE5i/sGC medication reconciliation, eGFR/creatinine and K+ (if on antihypertensives/diuretics), plus lipids and HbA1c for CV risk context. Overall trial AEs matched placebo in CLEOPATRA.",
  "human_evidence_fr": "Aucun essai humain de longévité ou mortalité. Les 3 grands ECR sont négatifs sur leur critère primaire : CLEOPATRA (n=655, angor stable, 12 sem.) : durée totale d'exercice P=0,423 (signal exploratoire si capacité réduite ≤9 min, P=0,054 ; symptômes précoces n=120, P=0,017 ; PMID 24071762). PENTA (n=80, coronaropathie, 8 sem.) : FMD brachiale inchangée (+1,6% vs +1,4%, P=0,7) mais NMD augmentée (P=0,004 ; PMID 19957087). Essai obstétrical multicentrique (n=307 analysés) : critère primaire RCIU/décès périnatal négatif (41,1% vs 45,5%, P=0,43), confirmé par méta-analyse 2024 (2 ECR, n=417 : RR 0,83 [0,66-1,04]) mais baisse de la prématurité (RR 0,74 ; PMID 35931132, 39554591). Petits essais positifs sur EPC (n=36, PMID 20812862) et préconditionnement I/R (n=30, PMID 22298019).",
  "human_evidence_en": "Zero human longevity or mortality RCTs. All 3 major RCTs missed their primary endpoints: CLEOPATRA (n=655, stable angina, 12 wk) showed no gain in total exercise duration (P=0.423; subgroup TED ≤9 min P=0.054; low-exercise symptomatic n=120 P=0.017; PMID 24071762). PENTA (n=80, CAD, 8 wk) found no brachial FMD gain (+1.6% vs +1.4%, P=0.7) though NMD rose (P=0.004; PMID 19957087). Multicenter pregnancy RCT (n=307 analyzed) missed its composite FGR/perinatal death endpoint (41.1% vs 45.5%, P=0.43), echoed by a 2024 meta-analysis (2 RCTs, n=417: FGR RR 0.83 [0.66-1.04]), with lower secondary preterm birth (RR 0.74; PMID 35931132, 39554591). Small RCTs favored PETN on EPCs (n=36, PMID 20812862) and IR-FMD preconditioning (n=30, PMID 22298019).",
  "pk_liver_fr": "Dénitration présystémique rapide et étendue via ALDH-2 mitochondriale : activation NO/sGC à haute affinité sans inactivation notable de l'enzyme (contrairement au GTN). Analyse LC-HRMS sur 18 plasmas humains (PMID 38330519) : molécule mère PETN et trinitrate (PETriN) indétectables ; métabolites circulants actifs identifiés = dinitrate PEDN (max 27 ng/mL maternel ; 2,3 ng/mL cordon) et mononitrate PEMN (max 150 ng/mL maternel ; 73 ng/mL cordon), confirmant le passage placentaire des métabolites. Données PK hépatiques et rénales modernes standardisées limitées chez le sujet âgé : prudence clinique et suivi tensionnel en cas d'insuffisance hépatique ou rénale sévère. Absence de méthémoglobinémie subchronique dans l'étude NTP rongeurs.",
  "pk_liver_en": "Rapid, extensive presystemic and enzymatic denitration involving mitochondrial ALDH-2: high-affinity NO/sGC bioactivation with minimal enzyme inactivation compared with GTN. In human LC-HRMS plasma profiling (18 samples, PMID 38330519), parent PETN and trinitrate (PETriN) were undetectable; circulating active metabolites were dinitrate PEDN (max 27 ng/mL maternal; 2.3 ng/mL cord) and mononitrate PEMN (max 150 ng/mL maternal; 73 ng/mL cord), confirming placental metabolite transfer. Standardized modern hepatic/renal PK dosing data in older adults remain limited, warranting caution and hemodynamic monitoring in severe organ impairment. Subchronic rodent NTP studies showed no methemoglobinemia.",
  "pmids": [
    "24071762",
    "35931132",
    "39554591",
    "19957087",
    "20812862",
    "22298019",
    "38330519",
    "26043680"
  ],
  "refs": [
    {
      "label": "CLEOPATRA RCT — Eur Heart J (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24071762/"
    },
    {
      "label": "PETN Multicenter RCT — Am J Obstet Gynecol (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35931132/"
    },
    {
      "label": "FGR Meta-Analysis — Eur J Obstet Gynecol Reprod Biol X (2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39554591/"
    },
    {
      "label": "PENTA RCT — Clin Res Cardiol (2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19957087/"
    },
    {
      "label": "Human Metabolite LC-HRMS PK — J Chromatogr B (2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38330519/"
    },
    {
      "label": "Pentalong Reimbursement Study — Pharmacoepidemiol Drug Saf (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26043680/"
    }
  ]
}
```