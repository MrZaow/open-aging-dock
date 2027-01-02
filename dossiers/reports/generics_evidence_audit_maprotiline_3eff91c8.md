<!-- task_key=generics_evidence_audit:maprotiline | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Maprotiline — Evidence & Safety Audit (Rx-Only, Doctor-Discussion Summary)

**Verdict: `TIER_4` (Avoid for Longevity / Healthspan)**
**Status:** Off-patent tetracyclic antidepressant (TeCA; potent NET inhibitor, protein-binding-corrected occupancy ≥90% — Aboukaoud 2026, PMID 42549822). Strictly off-label for aging/neuroprotection. **Doctor-discussion summary ONLY — no personal dosing or self-medication advice.**

## 1. Human Clinical Trial Evidence

- **Longevity / mortality RCTs:** **None.** No human trials assess lifespan, frailty, epigenetic clocks, or healthspan.
- **Oncology:** Phase 1 recurrent glioblastoma trial NCT04200066 (maprotiline + tamoxifen + temozolomide) was **withdrawn** (0 enrolled; drug not commercially available).
- **Cardiometabolic NMA (Pillinger et al., *Lancet* 2025, PMID 41135546):** Across 151 RCTs and 17 FDA reports (n=58,534; 30 antidepressants vs placebo; median 8 weeks), maprotiline defined the weight-gain extreme of an ~4 kg spread vs agomelatine. Acute 8-week RCTs showed no strong signal for clinically significant QTc, Na+, K+, urea, or creatinine shifts across antidepressants.
- **Hyponatremia NMA (Norello et al., *J Endocrinol Invest* 2025, PMID 40261584):** In 10 studies (n=1,026,870; 89,403 cases), SSRIs (OR 3.31), SNRIs (OR 5.79), and pooled TCAs (OR 3.01) increased risk, whereas **maprotiline** was not associated with excess hyponatremia.
- **Post-stroke RCT (Dam et al., *Stroke* 1996, PMID 8685930):** 52 severely disabled hemiplegic patients, 3 months (maprotiline 150 mg/d vs fluoxetine 20 mg/d vs placebo). Maprotiline produced the **lowest** motor/ADL recovery; authors noted it may hinder post-stroke recovery.
- **Neuropathic pain RCTs:** Double-blind crossover in polyneuropathy (n=37, 4 wk, 75 mg/d; Vrethem 1997, PMID 9430812): global relief 14/33 maprotiline vs 22/33 amitriptyline vs 8/33 placebo (amitriptyline superior, p<0.05; 5 severe-AE discontinuations). Postherpetic neuralgia crossover (n=35; Watson 1992, PMID 1738571): less effective than amitriptyline; troublesome side effects in both arms.
- **Preclinical neuroprotection (hypothesis only):** HRH1 blockade restored ER Ca2+ homeostasis and protected mouse retinal ganglion cells (Chen 2022, PMID 36357388); topical NeuProIO nanoparticle drops (maprotiline + betaxolol) improved mouse glaucoma outcomes (Xu 2026, PMID 41726861). Not human evidence; systemic exposure does not mirror local ocular delivery.

## 2. Observed Trial & Historical Label Regimens (No Personal Dosing)

- Non-psychiatric RCTs studied **75 mg/day** (4 wk, polyneuropathy; PMID 9430812) and **150 mg/day** (3 mo, post-stroke; PMID 8685930).
- Historical FDA labeling (NDA017543; 25/50/75 mg tablets) capped adults at **150 mg/day outpatient** and **225 mg/day inpatient** to curb seizure risk.

## 3. Safety, Contraindications, PK & Monitoring

- **Seizures:** Dose-dependent lowering of convulsive threshold even within labeled ceilings; delayed events after weeks at stable dose suggest a long-acting metabolite (Dessain 1986, PMID 3942475).
- **Cardiotoxicity & overdose lethality:** TCA-like Na+-channel blockade causing PR/QRS/QT prolongation and torsades de pointes (Herrmann 1983, PMID 6829452). Fatal toxicity index resembled older TCAs (Cassidy 1987, PMID 3690249). Across 82,802 US suicidal single-agent overdoses (White 2008, PMID 19031375), maprotiline ranked **2nd worst (211 major/fatal outcomes per 1,000 ingestions; mean 79)**.
- **Contraindications:** Hypersensitivity, known/suspected seizure disorders, MAOIs (<14 days), acute post-MI recovery. High geriatric burden (anticholinergic, sedative, orthostatic, seizure).
- **PK/DDIs:** Tmax ~12 h (8–24 h), bioavailability ~66–70%, protein binding ~88–90%, hepatic **CYP2D6** N-demethylation, t1/2 ~51 h (27–58 h; steady state ~2 wk), ~70% urine / ~30% feces. CYP2D6 poor metabolizers or inhibitors elevate exposure. No caffeine interaction (Truong 2025, PMID 39870954). Post-bariatric surgery alters exposure; TDM advised (Wever 2026, PMID 42455492).
- **Monitoring (if used psychiatrically):** ECG (PR/QRS/QTc), weight, HbA1c, lipids, AST/ALT, eGFR, Na+/K+, orthostatic BP/HR, TDM when exposure changes.

## 4. Supply & Regulatory Quality

- **US:** All FDA Drugs@FDA listings (NDA017543 Ludiomil & generics) are **Discontinued**; DailyMed has 0 active SPL labels.
- **France (ANSM, July 2025):** Nationwide recall of all Ludiomil lots (25 mg: F0016, F0017; 75 mg: F0018) for **N-nitroso-maprotiline** >18 ng/day EU limit; manufacturing suspended since March 2025, advising no new initiations and supervised switch to amitriptyline or mirtazapine.

## 5. Balanced Assessment

Despite neutral acute hyponatremia/caffeine signals and preclinical HRH1/ER-stress biology, absent longevity RCTs, adverse post-stroke recovery, major weight gain, seizures, arrhythmia/overdose lethality, US discontinuation, and France's nitrosamine recall firmly warrant **`TIER_4`**.

```json
{
  "id": "maprotiline",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Maprotiline",
  "name_en": "Maprotiline",
  "subtitle_fr": "Antidépresseur tétracyclique (TeCA, inhibiteur NET) — prescription uniquement",
  "subtitle_en": "Tetracyclic antidepressant (TeCA, NET inhibitor) — prescription only",
  "verdict_fr": "Tier 4 — À éviter en longévité : aucun essai clinique géroprotecteur, index thérapeutique étroit (convulsions, cardiotoxicité, surdosage létal) et ruptures/rappel nitrosamine.",
  "verdict_en": "Tier 4 — Avoid for longevity: zero geroprotection trials, narrow therapeutic index (seizures, cardiotoxicity, lethal overdose), and US discontinuation / EU nitrosamine recall.",
  "profile_fr": "Antidépresseur tétracyclique (TeCA) génériqué hors brevet (ex-Ludiomil), inhibiteur puissant et sélectif de la recapture de la noradrénaline (occupation NET corrigée ≥90 % selon Aboukaoud 2026, PMID 42549822) avec antagonisme H1 marqué et effets anticholinergiques de type tricyclique. L'intérêt récent en repositionnement repose uniquement sur des modèles précliniques (antagonisme HRH1 réduisant le stress du réticulum endoplasmique et la perte des cellules ganglionnaires rétiniennes chez la souris ; Chen 2022, PMID 36357388 ; collyre nanoparticulaire NeuProIO, Xu 2026, PMID 41726861). Statut strictement hors AMM pour le vieillissement.",
  "profile_en": "Off-patent tetracyclic antidepressant (TeCA, former brand Ludiomil) acting as a potent norepinephrine reuptake inhibitor (protein-binding-corrected NET occupancy ≥90%; Aboukaoud 2026, PMID 42549822) with strong H1 antagonism and TCA-like anticholinergic activity. Repurposing interest rests solely on preclinical models (HRH1 blockade relieving ER stress and protecting retinal ganglion cells in mouse optic neuropathy; Chen 2022, PMID 36357388; NeuProIO nanoparticle eye drop, Xu 2026, PMID 41726861). Strictly off-label with no geroprotection indication.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement — aucun conseil posologique ni automédication. Formes historiques : comprimés oraux de 25, 50 et 75 mg (chlorhydrate de maprotiline). Schémas observés dans les essais et AMM historiques : 75 mg/j dans la polyneuropathie douloureuse (Vrethem 1997, PMID 9430812) et 150 mg/j dans l'AVC post-aigu (Dam 1996, PMID 8685930). Plafonds FDA historiques : 150 mg/j en ambulatoire et 225 mg/j chez l'hospitalisé sévère (risque convulsif au-delà). Tous les produits US (NDA017543 et génériques) sont discontinués ; en France, rappel de tous les lots Ludiomil en juillet 2025 (N-nitroso-maprotiline >18 ng/j).",
  "dose_form_en": "Doctor-discussion summary only — no personal dosing or self-medication advice. Historical dosage forms: 25, 50, and 75 mg oral tablets (maprotiline hydrochloride). Regimens observed in published RCTs: 75 mg/day in painful polyneuropathy (Vrethem 1997, PMID 9430812) and 150 mg/day in post-stroke rehabilitation (Dam 1996, PMID 8685930). Historical FDA label ceilings: 150 mg/day outpatient, 225 mg/day hospitalized severe depression due to seizure risk. All US FDA Drugs@FDA listings (NDA017543 and generics) are Discontinued; France recalled all Ludiomil lots in July 2025 (N-nitroso-maprotiline >18 ng/day).",
  "safety_fr": "Risque défavorable hors psychiatrie réfractaire. Convulsions dose-dépendantes même aux doses thérapeutiques (abaissement du seuil épileptogène ; Dessain 1986, PMID 3942475). Toxicité cardiaque de type tricyclique : allongement PR/QRS/QT et torsades de pointes (Herrmann 1983, PMID 6829452). Létalité élevée en surdosage : 2e indice de gravité US (211 événements majeurs ou fatals / 1 000 ingestions suicidaires ; White 2008, PMID 19031375), proche des anciens TCA (Cassidy 1987, PMID 3690249). Prise de poids majeure (écart ~4 kg vs agomélatine ; Lancet 2025, PMID 41135546). Contre-indications : épilepsie/seuil convulsif bas, IMAO (<14 j), post-IDM aigu, hypersensibilité.",
  "safety_en": "Unfavorable risk profile outside specialist refractory depression. Dose-dependent seizures even within labeled ranges (lowered convulsive threshold; Dessain 1986, PMID 3942475). TCA-like cardiac sodium-channel blockade with PR/QRS/QT prolongation and torsades de pointes (Herrmann 1983, PMID 6829452). Severe overdose lethality: 2nd-highest US hazard index (211 major/fatal outcomes per 1,000 suicidal ingestions; White 2008, PMID 19031375), comparable to older TCAs (Cassidy 1987, PMID 3690249). Notable weight gain (~4 kg gap vs agomelatine; Lancet 2025, PMID 41135546). Contraindicated in seizure disorders, MAOIs (<14 days), acute post-MI recovery, hypersensitivity.",
  "human_evidence_fr": "Aucun essai clinique randomisé (ECR) humain en longévité, santé métabolique ou géroprotection. L'essai phase 1 en glioblastome récidivant (NCT04200066, maprotiline + tamoxifène + témozolomide) a été retiré (0 inclus, molécule indisponible). Dans l'AVC hémiplégique (n=52, 3 mois ; Dam 1996, PMID 8685930), la maprotiline (150 mg/j) a donné la plus faible récupération motrice face à la fluoxétine et au placebo. En neuropathie douloureuse (n=35-37 ; Watson 1992, PMID 1738571 ; Vrethem 1997, PMID 9430812), efficacité inférieure à l'amitriptyline et effets indésirables fréquents. Méta-analyses 2025 : prise de poids marquée sans signal aigu fort sur QTc/électrolytes/créatinine à ~8 sem. (PMID 41135546) ni hyponatrémie accrue (PMID 40261584).",
  "human_evidence_en": "Zero human RCTs in longevity, healthspan, or geroprotection. Phase 1 recurrent glioblastoma trial NCT04200066 (maprotiline + tamoxifen + temozolomide) was withdrawn (0 enrolled; drug unavailable). In post-stroke hemiplegia (n=52, 3 months; Dam 1996, PMID 8685930), maprotiline (150 mg/day) produced the lowest functional recovery vs fluoxetine and placebo. In neuropathic pain crossovers (n=35-37; Watson 1992, PMID 1738571; Vrethem 1997, PMID 9430812), it was less effective than amitriptyline with frequent side effects. 2025 NMAs show ~4 kg weight-change gap vs agomelatine with no strong acute 8-week QTc/electrolyte/creatinine signal (PMID 41135546) and no excess hyponatremia (PMID 40261584).",
  "pk_liver_fr": "Absorption orale lente et complète (Tmax ~12 h, 8-24 h ; biodisponibilité ~66-70 %), liaison protéique ~88-90 %. Métabolisme hépatique étendu via CYP2D6 (N-déméthylation en métabolite actif) et hydroxylation. Demi-vie d'élimination longue (~51 h, 27-58 h ; état d'équilibre en ~2 semaines), élimination ~70 % urinaire / ~30 % fécale. Risque d'accumulation chez les métaboliseurs lents CYP2D6 ou avec inhibiteurs CYP2D6 (ex. bupropion, ISRS). Aucune interaction caféine notable (Truong 2025, PMID 39870954). Expositions modifiées après chirurgie bariatrique (suivi TDM recommandé ; Wever 2026, PMID 42455492). Surveillance : ECG (PR/QRS/QTc), poids, HbA1c, lipides, bilan hépatique, DFGe, ionogramme (Na+/K+), TA/FC.",
  "pk_liver_en": "Slow, complete oral absorption (Tmax ~12 h, range 8-24 h; bioavailability ~66-70%), plasma protein binding ~88-90%. Extensively metabolized hepatically, primarily via CYP2D6 N-demethylation to an active metabolite plus hydroxylation. Long elimination half-life (~51 h, range 27-58 h; steady state ~2 weeks); ~70% renal, ~30% fecal excretion. Accumulation risk in CYP2D6 poor metabolizers or with CYP2D6 inhibitors. No meaningful caffeine PK/PD interaction (Truong 2025, PMID 39870954). Post-bariatric surgery alters exposure, warranting TDM (Wever 2026, PMID 42455492). Monitoring: ECG (PR/QRS/QTc), weight, HbA1c, lipids, AST/ALT, eGFR, Na+/K+, BP/HR.",
  "pmids": [
    "41135546",
    "40261584",
    "42549822",
    "42455492",
    "41726861",
    "36357388",
    "8685930",
    "19031375"
  ],
  "refs": [
    {
      "label": "Pillinger et al., Lancet 2025 — Cardiometabolic NMA (PMID 41135546)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41135546/"
    },
    {
      "label": "Norello et al., J Endocrinol Invest 2025 — Hyponatremia NMA (PMID 40261584)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40261584/"
    },
    {
      "label": "White et al., J Med Toxicol 2008 — Overdose Hazard Index (PMID 19031375)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19031375/"
    },
    {
      "label": "Dam et al., Stroke 1996 — Post-stroke Recovery RCT (PMID 8685930)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8685930/"
    },
    {
      "label": "Chen et al., Nat Commun 2022 — HRH1/ER-stress Mouse Model (PMID 36357388)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36357388/"
    },
    {
      "label": "ClinicalTrials.gov — NCT04200066 (Withdrawn Phase 1 GBM Trial)",
      "url": "https://clinicaltrials.gov/study/NCT04200066"
    }
  ]
}
```