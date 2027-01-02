<!-- task_key=generics_evidence_audit:efonidipine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Efonidipine — Translational Clinical Evidence Audit

**Disclaimer:** Prescription-only (`rx: true`) **doctor-discussion summary ONLY** — NOT personal medical advice or dosing recommendations.

## 1. Verdict: TIER_3 (Exploratory Cardiorenal Surrogates; No Longevity Proof)
- **Status:** Off-patent racemic dual **L-/T-type calcium channel blocker (CCB)** (*Landel*, PMDA-approved in Japan since 1995; select Asian markets e.g. India). **NOT approved by US FDA or EU EMA.** Strictly **off-label** for longevity or healthy aging.
- **Rationale:** ~30 years of clinical use with plausible cardiorenal mechanisms (afferent/efferent glomerular dilation, aldosterone suppression, SA-node slowing). Yet there are **zero** human lifespan/mortality superiority RCTs, no efonidipine-only meta-analysis (pooled N-/T-type classes), small surrogate cohorts (n=15–60), a null 2018 UACR RCT, and no US/EU approval — **Tier 3**.

## 2. Landmark Human Clinical Evidence (Verified PubMed)
- **Elderly Vascular Pilot RCT (Iepsen 2024, PMID 38445814, Exp Physiol):** n=15 healthy elderly men, 8 wk (efonidipine vs nifedipine). BP unchanged. Intra-arterial ACh leg blood flow (Δ0.43 L/min, p=0.006) and conductance (Δ5.38 mL/min/mmHg, p=0.005) improved within efonidipine only; **no between-group difference** vs nifedipine; no eNOS rise.
- **CKD Meta-Analysis (Zhao 2023, PMID 36986438, Pharmaceuticals):** 12 RCTs (n=967, CKD + RAS inhibitors), **N-/T- vs L-type CCBs**. Lower albuminuria/proteinuria (SMD -0.41; 95% CI -0.64 to -0.18; p<0.001) and aldosterone; no BP, creatinine, eGFR, or AE difference (RR 0.95; p=0.93).
- **Proteinuria Meta-Analysis (Thamcharoen 2015, PMID 26134125, Hypertens Res):** 17 RCTs (n=1,905), **L/N- & L/T-type CCBs** + RAAS blocker. Lower pulse rate, no extra BP drop, net proteinuria fall (-1.01; p=0.01), and higher eGFR (0.23; p<0.001).
- **Microalbuminuria RCT (Hosaka 2018, PMID 29172732, Clin Exp Hypertens):** n=115 irbesartan non-responders (trichlormethiazide/efonidipine/amlodipine, 8 wk). Home SBP fell in all arms (p<0.0002), but multivariate analysis found **no drug-specific UACR benefit**.
- **JATOS Outcome RCT (2008, PMID 19139601, Hypertens Res):** n=4,418 elderly (65–85 y), 2 yr efonidipine-based strict (<140) vs mild (140–<160 mmHg) SBP. Combined CV/renal events identical (86 vs 86, p=0.99); deaths 54 vs 42 (p=0.22); AE withdrawals 36 vs 36. Tests BP targets, not drug superiority.
- **Aldosterone & LVMI RCT (Tsutamoto 2009, PMID 19498438, Hypertens Res):** n=60 on ACEi/ARB switched from amlodipine, 18 mo. Equal BP; sustained aldosterone fall and lower LVMI (121±25 to 114±21 g/m², p<0.05).
- **Glomerulonephritis Crossover (Ishimitsu 2007, PMID 17785930, Hypertens Res):** n=21 (4 mo/arm vs amlodipine). Equal BP; lower proteinuria (1.7 vs 2.0 g/gCr, p=0.04) and aldosterone (52 vs 72 pg/mL, p=0.009).
- **Endothelial RCT (Oshima 2005, PMID 16555577, Hypertens Res):** n=40 vs nifedipine (12 wk). FMD/NTG rose (73% to 94%) with lower urinary 8-OHdG and MDA-LDL on efonidipine only.

## 3. Observed Trial Regimens (Context Only — NOT Dosing Advice)
Oral **efonidipine hydrochloride ethanolate** was studied at 40 mg/day (PMIDs 38445814, 19498438) and 20–60 mg BID titrated to BP ≤130/85 mmHg (PMID 17785930), mirroring Japanese strengths (20/40 mg; typical max 60 mg/day).

## 4. PK, Safety, Contraindications & Lab Monitoring
- **PK/liver:** Bioavailability ~25%, Tmax ~1.5–2.5 h, protein binding ≥99%, t½ ~4–6 h (slow receptor dissociation prolongs effect). Major hepatic **CYP3A4** metabolism; biliary/fecal excretion (≥62%), <1% renal. Caution in hepatic impairment; avoid grapefruit juice and strong CYP3A4 inhibitors/inducers; review CYP3A4/P-gp substrates (preclinical repaglinide DDI).
- **Contraindications/cautions:** Dihydropyridine hypersensitivity, pregnancy/possible pregnancy, cardiogenic shock, severe hypotension. SA-node T-type blockade slows HR (caution in bradycardia/conduction disease). Possible dizziness, flushing, headache, mild edema, GI upset, rash, AST/ALT/γ-GTP elevations.
- **Labs for clinician review:** BP/HR (ECG if bradycardia risk), eGFR/creatinine, UACR/proteinuria, K+/Na+ (especially with ACEi/ARB/MRA), AST/ALT/γ-GTP, and routine cardiometabolic panel (HbA1c, lipids; glucose if on interacting antidiabetics).

```json
{
  "id": "efonidipine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Éfonidipine",
  "name_en": "Efonidipine",
  "subtitle_fr": "Inhibiteur calcique Rx double L/T (approuvé Japon, non FDA/EMA) — signaux rénaux et endothéliaux préliminaires",
  "subtitle_en": "Rx dual L-/T-type calcium channel blocker (Japan-approved, non-FDA/EMA) — preliminary renal & endothelial signals",
  "verdict_fr": "Niveau 3 (Rx exploratoire — aucune preuve de longévité) : signaux de substitution vasculaires/rénaux chez l'humain (protéinurie, aldostérone, HVG, FMD), mais aucun essai de mortalité supérieur, méta-analyses groupant plusieurs classes (N/T) et absence d'AMM FDA/EMA.",
  "verdict_en": "Tier 3 (exploratory Rx — no longevity proof): human surrogate signals for proteinuria, aldosterone, LVMI, and endothelial function, but zero mortality/longevity superiority trials, class-pooled N-/T-type meta-analyses, and no FDA/EMA approval.",
  "profile_fr": "L'éfonidipine (Landel, générique hors brevet au Japon) est un inhibiteur calcique dihydropyridine double L/T sur ordonnance, autorisé au Japon depuis 1995 (PMDA) et dans certains pays asiatiques (ex. Inde), mais non approuvé par la FDA ni l'EMA. Contrairement aux inhibiteurs L purs (amlodipine), il dilate les artérioles glomérulaires afférentes et efférentes, freine la sécrétion surrénalienne d'aldostérone et atténue la tachycardie réflexe (nœud sinusal). En longévité, tout usage est strictement hors AMM et relève d'une discussion médicale — jamais d'automédication.",
  "profile_en": "Efonidipine (Landel, off-patent generic in Japan) is a prescription dual L-/T-type dihydropyridine calcium channel blocker approved by PMDA in Japan (since 1995) and select Asian markets (e.g., India), but NOT FDA- or EMA-approved. Unlike pure L-type CCBs (e.g., amlodipine), it dilates both afferent and efferent glomerular arterioles, suppresses adrenal aldosterone secretion, and blunts reflex tachycardia via SA-node T-type blockade. For longevity/aging, any consideration is strictly off-label and physician-only—never self-medication.",
  "dose_form_fr": "Résumé pour discussion médicale uniquement (AUCUNE recommandation posologique personnelle). Comprimés oraux de chlorhydrate éthanolate d'éfonidipine (20 et 40 mg au Japon). Régimes observés dans les essais cliniques publiés : 40 mg/j sur 8 semaines (fonction vasculaire âgée, PMID 38445814) ou 18 mois (aldostérone/HVG, PMID 19498438) ; 20 à 60 mg 2×/j titrés selon la PA (glomérulonéphrite, PMID 17785930). Toute prescription et titration relèvent exclusivement du médecin.",
  "dose_form_en": "Doctor-discussion summary ONLY (NO personal dosing advice). Oral efonidipine hydrochloride ethanolate tablets (20 and 40 mg in Japan). Regimens observed strictly in published clinical trials: 40 mg/day for 8 weeks (elderly vascular pilot, PMID 38445814) or 18 months (aldosterone/LVMI, PMID 19498438); 20–60 mg twice daily titrated to BP target (chronic glomerulonephritis, PMID 17785930). Prescribing and titration are exclusively physician-directed.",
  "safety_fr": "Contre-indications : hypersensibilité aux dihydropyridines, grossesse ou projet de grossesse, choc cardiogénique ou hypotension sévère. Effets possibles : hypotension/vertiges, bouffées vasomotrices, céphalées, œdèmes légers, troubles digestifs, rash, bradycardie (blocage T sinusal — prudence si trouble de conduction) et hausse des transaminases. Bilan à discuter avec le médecin : PA/FC (ECG si risque de bradycardie), eGFR/créatinine, UACR ou protéinurie, K+/Na+ (surtout avec IEC/ARA2), AST/ALT/γ-GTP, et contexte métabolique (HbA1c, lipides).",
  "safety_en": "Contraindications: hypersensitivity to dihydropyridines, pregnancy or possible pregnancy, cardiogenic shock or severe hypotension. Possible adverse effects: excessive BP drop/dizziness, flushing, headache, mild peripheral edema, GI upset, rash, bradycardia (SA-node T-type blockade—caution in conduction disease), and liver enzyme elevations. Monitoring to discuss with a physician: BP/HR (ECG if bradycardia risk), eGFR/creatinine, morning UACR or proteinuria, K+/Na+ (especially with ACEi/ARB), AST/ALT/γ-GTP, plus cardiometabolic context (HbA1c, lipids).",
  "human_evidence_fr": "Aucun essai humain de longévité/mortalité versus placebo ou comparateur actif. En 2024, un RCT pilote chez 15 hommes âgés sains (PMID 38445814) a montré une hausse intragroupe du flux sanguin à l'ACh (p=0,006), sans différence significative contre nifédipine. Dans JATOS (n=4 418, 65–85 ans, PMID 19139601), le contrôle tensionnel strict vs modéré sous éfonidipine était neutre (p=0,99). Deux méta-analyses poolant CCB N/T vs L sous IEC/ARA2 (PMID 36986438, n=967 ; PMID 26134125, n=1 905) réduisent la protéinurie (SMD -0,41 ; p<0,001). Petits RCT positifs sur HVG/aldostérone (n=60, PMID 19498438), glomérulonéphrite (n=21, PMID 17785930) et FMD/8-OHdG (n=40, PMID 16555577), mais un RCT récent (n=115, PMID 29172732) est nul sur l'UACR en analyse multivariée.",
  "human_evidence_en": "No human longevity or all-cause-mortality superiority RCT exists. A 2024 pilot RCT in 15 healthy elderly men (PMID 38445814) showed within-group ACh leg blood flow gain (p=0.006) but no between-group difference vs nifedipine. In JATOS (n=4,418, ages 65–85, PMID 19139601), efonidipine-based strict vs mild SBP targets yielded identical CV/renal events (86 vs 86, p=0.99). Two meta-analyses pooling N-/T-type vs L-type CCBs on RAS blockade (PMID 36986438, n=967; PMID 26134125, n=1,905) reduced albuminuria/proteinuria (SMD -0.41; p<0.001). Small RCTs improved LVMI/aldosterone (n=60, PMID 19498438), proteinuria (n=21, PMID 17785930), and FMD/8-OHdG (n=40, PMID 16555577), yet a 2018 add-on RCT (n=115, PMID 29172732) was null for UACR on multivariate analysis.",
  "pk_liver_fr": "Biodisponibilité orale faible (~25 %) par fort premier passage intestinal et hépatique ; Tmax ~1,5–2,5 h ; liaison protéique ≥99 % ; demi-vie d'élimination ~4–6 h (effet prolongé lié à une dissociation lente des récepteurs). Métabolisme hépatique majeur via le CYP3A4 et élimination principalement biliaire/fécale (≥62 %), avec <1 % sous forme inchangée dans les urines. Prudence en cas d'insuffisance hépatique (exposition accrue). Interactions majeures : jus de pamplemousse, inhibiteurs/inducteurs puissants du CYP3A4 et substrats sensibles CYP3A4/P-gp (ex. répaglinide en préclinique).",
  "pk_liver_en": "Low oral bioavailability (~25%) due to extensive gut/hepatic first-pass metabolism; Tmax ~1.5–2.5 h; plasma protein binding ≥99%; elimination half-life ~4–6 h (prolonged action via slow receptor dissociation). Extensively metabolized by hepatic CYP3A4 and primarily excreted via bile/feces (≥62%), with <1% unchanged renal excretion. Caution in hepatic impairment (elevated systemic exposure). Key interactions: grapefruit juice, strong CYP3A4 inhibitors/inducers, and sensitive CYP3A4/P-gp substrates (e.g., repaglinide in preclinical studies).",
  "pmids": [
    "38445814",
    "36986438",
    "26134125",
    "29172732",
    "19139601",
    "19498438",
    "17785930",
    "16555577"
  ],
  "refs": [
    {
      "label": "Iepsen et al. (2024) — Elderly vascular function pilot RCT (Exp Physiol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38445814/"
    },
    {
      "label": "Zhao et al. (2023) — N-/T- vs L-type CCB in CKD meta-analysis (Pharmaceuticals)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36986438/"
    },
    {
      "label": "Thamcharoen et al. (2015) — L/N- & L/T-type CCB proteinuria meta-analysis (Hypertens Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26134125/"
    },
    {
      "label": "JATOS Study Group (2008) — Elderly BP-target RCT n=4,418 (Hypertens Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19139601/"
    },
    {
      "label": "Tsutamoto et al. (2009) — 18-mo aldosterone & LVMI RCT (Hypertens Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19498438/"
    },
    {
      "label": "PubChem CID 119171 — Efonidipine",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/119171"
    }
  ]
}
```