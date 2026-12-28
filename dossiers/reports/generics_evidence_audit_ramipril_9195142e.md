<!-- task_key=generics_evidence_audit:ramipril | type=generics_evidence_audit | verdict=TIER_1 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Ramipril (Off-Patent Rx ACE Inhibitor)

> **Medical Safety Notice:** Physician-discussion summary of published human trials and regulatory pharmacology only. **Not** personal dosing advice, **not** self-medication guidance; ramipril is **prescription-only**. Any longevity/aging use in healthy normotensive adults is **off-label** and unsupported by RCTs.

## Verdict: `TIER_1` (High-Risk Target Populations Only — Rx-Only)

Ramipril meets **Tier 1** criteria because **replicated large RCTs and meta-analyses demonstrate significant reductions in all-cause mortality, MACE, and renal progression in target populations** (high vascular risk, hypertension, post-MI HF, proteinuric CKD). This grade does **not** extend to healthy normotensive adults seeking primary lifespan extension.

## 1. Landmark Human RCTs & Hard Endpoints

- **HOPE (*NEJM* 2000; PMID 10639539):** Double-blind 2x2 RCT (n=9,297; ≥55 y; vascular disease or diabetes + ≥1 risk factor; no low EF/HF). Ramipril **10 mg/d** vs placebo (mean 5 y) reduced CV death/MI/stroke (**14.0% vs 17.8%**; RR 0.78; 95% CI 0.70–0.86; P<0.001), **all-cause death (10.4% vs 12.2%; RR 0.84; P=0.005)**, CV death (RR 0.74), MI (RR 0.80), stroke (RR 0.68), HF (RR 0.77), revascularization (RR 0.85), cardiac arrest (RR 0.62; P=0.02), and diabetes complications (6.4% vs 7.6%; RR 0.84; P=0.03).
- **HOPE-TOO (*Circulation* 2005; PMID 16129815):** +2.6-year extension (n=4,528; similar post-trial ACEi use 72% vs 68%): MI RR 19% lower (0.65–1.01), revascularization 16% lower (0.70–0.99), **new diabetes 34% lower** (0.46–0.95).
- **AIRE (*Lancet* 1993; PMID 8104270):** Post-AMI with clinical HF (n=2,006; days 3–10 post-MI; mean 15 mo). **All-cause mortality fell 27%** (17% vs 23%; 95% CI 11–40%; P=0.002); composite death/severe HF/MI/stroke fell 19% (P=0.008).
- **REIN (*Lancet* 1997; PMID 9217756):** Nondiabetic proteinuric CKD (n=352). In stratum 2 (≥3 g/24 h, stopped early P=0.001), monthly GFR decline slowed (**0.53 vs 0.88 mL/min**; P=0.03) with fewer creatinine doublings/ESRD (**18 vs 40**; P=0.04).
- **ONTARGET (*NEJM* 2008; PMID 18378520):** n=25,620 high-risk patients (median 56 mo). Telmisartan 80 mg matched ramipril 10 mg (16.7% vs 16.5%; RR 1.01; 0.94–1.09) with less cough (1.1% vs 4.2%) and angioedema (0.1% vs 0.3%). **Dual ACEi+ARB added no benefit** (RR 0.99) but raised renal dysfunction (13.5% vs 10.2%), hypotension (4.8% vs 1.7%), and syncope (0.3% vs 0.2%).
- **DREAM (*NEJM* 2006; PMID 16980380):** Dysglycemia **without CVD** (n=5,269; up to 15 mg/d; median 3 y). **Neutral primary endpoint** (diabetes or death: 18.1% vs 19.5%; HR 0.91; 0.81–1.03; P=0.15); regression to normoglycemia increased (HR 1.16; P=0.001) and 2-h glucose fell (135.1 vs 140.5 mg/dL; P=0.01).

## 2. Meta-Analyses (Class Context)

- **van Vark et al. (*Eur Heart J* 2012; PMID 22511654):** 20 HTN RCTs (n=158,998). **ACEi cut all-cause mortality (HR 0.90; 0.84–0.97; P=0.004)** vs ARBs (HR 0.99; P=0.683; heterogeneity P=0.036).
- **Savarese et al. (*JACC* 2013; PMID 23219304):** 26 placebo RCTs without HF (n=108,212). ACEi reduced CV composite (OR 0.830), **all-cause death (OR 0.908; 0.845–0.975; P=0.008)**, new HF (OR 0.789), and new T2DM (OR 0.851).

## 3. Healthy-Adult Gap, PK & Safety

- **Longevity gap:** No RCTs show mortality, frailty, dementia, or cancer benefit in healthy normotensive adults. NIA ITP rodent data (non-ramipril ACEis) showed non-significant log-rank survival for enalapril and modest median extension for captopril.
- **PK/elimination:** Prodrug (bioavailability ~28% ramipril, ~44% ramiprilat); hepatic esterase (CES1) activation; non-CYP450 substrate/inhibitor/inducer. Effective half-life 13–17 h (5–10 mg/d). ~60% renal / ~40% fecal. Hepatic impairment ~3x parent levels; CrCl <40 mL/min raises ramiprilat AUC 3–4-fold.
- **DDIs & contraindications:** **mTOR inhibitors** (sirolimus/rapamycin, everolimus, temsirolimus) raise **angioedema risk** (FDA label — key geroscience alert). Also: **pregnancy (fetal toxicity boxed warning)**, prior angioedema, **sacubitril/valsartan (36-h washout)**, **aliskiren in diabetes**, NSAIDs, lithium, K+-sparing agents.
- **Monitoring:** BP (sitting/orthostatic), creatinine/eGFR, K+, LFTs (ALT/AST), proteinuria (CKD), HbA1c/lipids per CV risk.

```json
{
  "id": "ramipril",
  "tier": 1,
  "category": "cardio",
  "rx": true,
  "name_fr": "Ramipril",
  "name_en": "Ramipril",
  "subtitle_fr": "Inhibiteur de l'enzyme de conversion (IEC) — mortalité CV/totale et néphroprotection chez les sujets à haut risque (sur ordonnance)",
  "subtitle_en": "ACE inhibitor — CV/all-cause mortality and renoprotection in high-risk populations (prescription only)",
  "verdict_fr": "Niveau 1 (haut risque uniquement, sur ordonnance) : le ramipril dispose d'essais randomisés majeurs (HOPE, AIRE, REIN) et de méta-analyses démontrant une baisse significative de la mortalité totale et des événements cardiovasculaires chez les patients à haut risque, hypertendus ou en insuffisance cardiaque post-infarctus. En revanche, l'essai DREAM a été neutre sur la prévention du diabète chez les sujets sans maladie cardiovasculaire, et aucun essai n'établit un bénéfice de longévité chez l'adulte sain normotendu. Synthèse destinée uniquement à la discussion avec un médecin.",
  "verdict_en": "Tier 1 (high-risk populations only, Rx-only): ramipril is backed by landmark RCTs (HOPE, AIRE, REIN) and meta-analyses showing significant reductions in all-cause mortality and major adverse cardiovascular events in high-risk vascular, hypertensive, or post-MI heart failure cohorts. However, DREAM was neutral on diabetes prevention in patients without CVD, and no RCT supports longevity use in healthy normotensive adults. Evidence summary for physician discussion only.",
  "profile_fr": "Le ramipril est une prodrogue convertie par les estérases hépatiques en ramiprilate, un inhibiteur compétitif de l'enzyme de conversion de l'angiotensine (IEC). En bloquant la conversion de l'angiotensine I en angiotensine II et en freinant la dégradation de la bradykinine, il réduit la vasoconstriction, la sécrétion d'aldostérone, le stress oxydatif vasculaire et le remodelage fibrotique myocardique et rénal. En géroscience, l'inhibition du système rénine-angiotensine-aldostérone (SRAA) est étudiée pour son potentiel anti-fibrotique et endothélial, mais l'intérêt clinique démontré reste lié au risque cardiovasculaire, hypertensif ou rénal sous-jacent. Les IEC se distinguent des sartans par une baisse démontrée de la mortalité totale dans les méta-analyses (van Vark 2012, Savarese 2013).",
  "profile_en": "Ramipril is a prodrug hydrolyzed by hepatic esterases into ramiprilat, a competitive angiotensin-converting enzyme (ACE) inhibitor. By blocking angiotensin I-to-II conversion and slowing bradykinin breakdown, it attenuates vasoconstriction, aldosterone release, vascular oxidative stress, and myocardial/renal fibrotic remodeling. In geroscience, renin-angiotensin-aldosterone system (RAAS) blockade is studied for endothelial and anti-fibrotic pathways, yet proven human benefits remain anchored in underlying cardiovascular, hypertensive, or renal risk. In pooled meta-analyses (van Vark 2012, Savarese 2013), ACE inhibitors showed significant all-cause mortality reductions unlike ARBs.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement ; aucune prescription ni automédication) : dans HOPE (haut risque CV ≥55 ans) et le bras comparateur d'ONTARGET, le ramipril oral a été évalué à 10 mg une fois par jour. Dans DREAM (dysglycémie sans maladie CV), le protocole montait jusqu'à 15 mg/jour. Dans AIRE (insuffisance cardiaque post-infarctus), l'instauration avait lieu entre les jours 3 et 10 post-IDM ; dans REIN, il était titré en ajout au traitement visant une PAD <90 mmHg. Selon l'étiquetage FDA (Altace), les gélules orales sont avalées entières ; toute adaptation dépend strictement de l'indication, de la pression artérielle et du DFGe (baisse initiale si ClCr ≤40 mL/min).",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; never personal dosing or self-medication): in HOPE (high CV risk ≥55 y) and the ONTARGET comparator arm, oral ramipril was studied at 10 mg once daily. In DREAM (dysglycemia without CVD), titration went up to 15 mg daily. In AIRE (post-MI heart failure), therapy began days 3–10 post-MI; in REIN, ramipril was added to conventional therapy targeting DBP <90 mmHg. Per FDA labeling (Altace), oral capsules are swallowed whole; any clinical titration strictly depends on indication, blood pressure, and eGFR (reduced starting dose if CrCl ≤40 mL/min).",
  "safety_fr": "Médicament sur ordonnance uniquement ; tout usage pour la « longévité » ou le vieillissement chez l'adulte sain normotendu est strictement hors AMM et non validé. Contre-indications majeures : grossesse (toxicité fœtale grave, encadré FDA — arrêt immédiat), antécédent d'angiœdème (spontané, héréditaire ou sous IEC), association au sacubitril/valsartan (délai minimal de 36 h), aliskiren chez le diabétique. Risques notables : toux sèche bradykinique (4,2 % vs 1,1 % telmisartan dans ONTARGET), angiœdème rare mais vital (0,3 %), hypotension, syncope, insuffisance rénale aiguë et hyperkaliémie. Surveillance indispensable : pression artérielle (dont orthostatique), créatininémie/DFGe, kaliémie (K+), bilan hépatique (ASAT/ALAT), protéinurie/albuminurie si MRC, et glycémie/HbA1c ou lipides selon le risque CV.",
  "safety_en": "Prescription-only drug; any use solely for aging or longevity in healthy normotensive adults is strictly off-label and unsupported by RCTs. Key contraindications: pregnancy (FDA boxed warning for fetal toxicity; discontinue immediately), prior hereditary/idiopathic or ACEi-induced angioedema, concomitant sacubitril/valsartan (mandatory 36-hour washout), and aliskiren in diabetes. Major risks: dry bradykinin cough (4.2% vs 1.1% telmisartan in ONTARGET), rare life-threatening angioedema (0.3%), hypotension, syncope, acute kidney injury, and hyperkalemia. Required clinical and lab monitoring: sitting/orthostatic blood pressure, serum creatinine/eGFR, potassium (K+), LFTs (ALT/AST), proteinuria/albuminuria in CKD, plus HbA1c/lipids per CV risk.",
  "human_evidence_fr": "HOPE (n=9 297, 5 ans, PMID 10639539) : 10 mg/j vs placebo réduit le critère composite CV (14,0 % vs 17,8 % ; RR 0,78 ; IC95% 0,70–0,86 ; P<0,001), la mortalité CV (RR 0,74), l'IDM (RR 0,80), l'AVC (RR 0,68) et la mortalité totale (10,4 % vs 12,2 % ; RR 0,84 ; P=0,005). HOPE-TOO (n=4 528, +2,6 ans) confirme le maintien des gains et moins de diabètes incidents (RR -34 %). AIRE (n=2 006, post-IDM avec IC) réduit la mortalité totale de 27 % (17 % vs 23 %, P=0,002). REIN (n=352, protéinurie ≥3 g/24 h) ralentit la perte de DFG (0,53 vs 0,88 mL/min/mois, P=0,03). ONTARGET (n=25 620) montre une équivalence telmisartan/ramipril mais plus de dysfonction rénale en bithérapie (13,5 % vs 10,2 %). DREAM (n=5 269, sans MCV) est neutre sur diabète/décès (HR 0,91, P=0,15). Méta-analyses : baisse de mortalité totale sous IEC de ~10 % (van Vark 2012, n=158 998 ; Savarese 2013, n=108 212).",
  "human_evidence_en": "HOPE (n=9,297, 5 y, PMID 10639539): 10 mg/d vs placebo cut CV death/MI/stroke (14.0% vs 17.8%; RR 0.78, 95% CI 0.70–0.86, P<0.001), CV death (RR 0.74), MI (RR 0.80), stroke (RR 0.68), and all-cause death (10.4% vs 12.2%; RR 0.84, P=0.005). HOPE-TOO (n=4,528, +2.6 y) showed sustained benefit and 34% lower incident diabetes RR. AIRE (n=2,006, post-MI HF) cut all-cause death 27% (17% vs 23%, P=0.002). REIN (n=352, proteinuria ≥3 g/24 h) slowed GFR decline (0.53 vs 0.88 mL/min/mo, P=0.03) and ESRD/doubled creatinine (18 vs 40, P=0.04). ONTARGET (n=25,620) matched telmisartan to ramipril; dual blockade worsened renal dysfunction (13.5% vs 10.2%). DREAM (n=5,269, no CVD) was neutral on diabetes/death (HR 0.91, P=0.15). Meta-analyses confirm ~10% lower all-cause mortality with ACEi (van Vark 2012, n=158,998; Savarese 2013, n=108,212).",
  "pk_liver_fr": "Absorption orale rapide (~1 h), biodisponibilité absolue ~28 % (ramipril) et ~44 % (ramiprilate) ; l'alimentation ralentit la vitesse sans altérer significativement l'AUC. Activation hépatique par estérases (notamment carboxylestérase CES1) en ramiprilate actif, puis glucuronidation ; ni substrat, ni inhibiteur, ni inducteur des CYP450 (faible potentiel d'interactions CYP). Liaison protéique : ~73 % (ramipril), ~56 % (ramiprilate). Demi-vie triphasique du ramiprilate : 2–4 h (distribution), 13–17 h (effective à 5–10 mg/j), >50 h (terminale, dissociation ACE). Élimination ~60 % urinaire / ~40 % fécale (<2 % inchangé). Insuffisance hépatique : activation ralentie (ramipril ~3x) ; ClCr <40 mL/min : AUC du ramiprilate 3–4x plus élevée. Interactions majeures : inhibiteurs mTOR (sirolimus/évérolimus : risque accru d'angiœdème), sacubitril, AINS, lithium, épargneurs de K+, double blocage SRAA.",
  "pk_liver_en": "Rapid oral absorption (Tmax ~1 h); absolute bioavailability ~28% (ramipril) and ~44% (ramiprilat). Food slows rate without meaningfully altering AUC. Hepatically hydrolyzed by esterases (notably CES1) to active ramiprilat, then glucuronidated; not a CYP450 substrate, inhibitor, or inducer (low CYP interaction liability). Protein binding: ~73% ramipril, ~56% ramiprilat. Triphasic ramiprilat half-life: 2–4 h (distribution), 13–17 h (effective at 5–10 mg/d), >50 h (terminal ACE dissociation). Excretion: ~60% renal, ~40% fecal (<2% unchanged ramipril). Hepatic impairment slows esterase activation (~3-fold higher parent levels); CrCl <40 mL/min raises ramiprilat AUC 3–4-fold. Key DDIs: mTOR inhibitors (sirolimus/everolimus/temsirolimus raise angioedema risk), sacubitril (36-h washout), NSAIDs, lithium, K+-sparing diuretics/supplements, dual RAAS blockade.",
  "pmids": [
    "10639539",
    "16129815",
    "16980380",
    "18378520",
    "8104270",
    "9217756",
    "22511654",
    "23219304"
  ],
  "refs": [
    {
      "label": "HOPE Trial — Yusuf et al., NEJM 2000 (PMID: 10639539)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10639539/"
    },
    {
      "label": "HOPE-TOO Extension — Circulation 2005 (PMID: 16129815)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16129815/"
    },
    {
      "label": "DREAM Trial — Bosch et al., NEJM 2006 (PMID: 16980380)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16980380/"
    },
    {
      "label": "ONTARGET Trial — NEJM 2008 (PMID: 18378520)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18378520/"
    },
    {
      "label": "RAASi Mortality Meta-Analysis — Eur Heart J 2012 (PMID: 22511654)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22511654/"
    },
    {
      "label": "No-HF ACEi/ARB Meta-Analysis — JACC 2013 (PMID: 23219304)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23219304/"
    }
  ]
}
```