<!-- task_key=generics_evidence_audit:trimetazidine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Trimetazidine — Translational Clinical Evidence Audit (Rx-Only)

> **Doctor-Discussion Summary Only:** Prescription-only (`rx: true`) review of published human evidence. Not dosing advice, medical guidance, or endorsement of off-label self-medication.

## Verdict: `TIER_3`

Trimetazidine (TMZ) is an off-patent partial inhibitor of mitochondrial long-chain 3-ketoacyl-CoA thiolase (3-KAT) that shifts myocardial ATP generation from fatty acid oxidation toward glucose oxidation without hemodynamic effects. Despite preclinical geroscience hypotheses around cellular energetics and skeletal muscle, **human evidence does not support empirical longevity or anti-aging use**, given a neutral landmark outcome RCT, small open-label HF trials, regulatory limits, and parkinsonism risk.

## 1. Landmark Human Clinical Evidence

- **ATPCI (Null Post-PCI Benchmark):** Ferrari et al., *Lancet* 2020 (PMID 32877651), randomized 6,007 post-PCI patients (365 centers) to oral TMZ 35 mg modified-release twice daily vs placebo on optimal medical therapy. At median 47.5 months, the composite primary endpoint (cardiac death, cardiac hospitalization, or recurrent/persistent angina needing drug escalation or angiography) showed **no benefit**: 23.3% (700/2,998) vs 23.7% (714/3,009); **HR 0.98 (95% CI 0.88–1.09), p = 0.73**. Serious TEAEs matched placebo (40.9% vs 41.1%).
- **HFrEF Meta-Analysis:** Nassiri et al., *Open Heart* 2024 (PMID 38719498; 28 trials, n = 2,552, median N = 58, 68% open-label, mean 6 months) reported lower CV mortality (OR 0.33, 95% CI 0.21–0.53) and HF hospitalization (OR 0.42, 95% CI 0.29–0.60), plus NYHA (−0.44), 6MWT (+109 m), and QoL (SMD +0.52) gains. Authors flagged small sizes and open-label bias, urging a large pragmatic RCT.
- **2026 ICM & Non-Ischemic HF:** Davis et al., *J Cardiovasc Pharmacol* 2026 (PMID 42872952; 12 ICM studies) found LVEF (+6.35%, 95% CI 4.63–8.07, I² = 69%), LVESD (−4.51 mm), and 6MWT (+83.64 m, I² = 96%) gains, but nonsignificant raw angina frequency change and high heterogeneity. Zhao et al., *Rev Cardiovasc Med* 2021 (PMID 34957784; 6 RCTs, n = 310) showed 6MWT (+48.51 m) and 6-month LVEF (+6.09%) gains in non-ischemic HF.
- **Aging, Sarcopenia & Exploratory Uses:** Zero definitive human RCTs evaluate lifespan, healthspan, sarcopenia, or frailty. Recent 2026 reviews confine TMZ to selected symptomatic CCS patients (PMID 42797416) or exploratory work (Phase 1 omeprazole+TMZ solid tumors, n = 12, PMID 42951875; HCM review, PMID 43022434). PAD evidence is sparse (2 trials, n = 172, no ABI benefit, PMID 39018136).

## 2. Observed Trial Regimens (Informational Only)

Cardiology RCTs such as ATPCI (PMID 32877651) studied oral **35 mg modified-release twice daily** with meals; other studies tested 20 mg immediate-release three times daily or 80 mg modified-release once daily. Under the EMA SmPC for angina, moderate renal impairment (CrCl 30–60 mL/min) requires reduction to 35 mg MR once daily (morning), and CrCl < 30 mL/min is contraindicated. **No regimen is validated for longevity.**

## 3. Safety, Contraindications & Pharmacokinetics

- **Parkinsonism Risk:** A 14-year Korean matched cohort (n = 9,712 vs 29,116 controls, PMID 33020406) showed higher parkinsonism risk (9.34 vs 6.71 / 1,000 person-years; **aHR 1.38, 95% CI 1.26–1.51**), amplified by cumulative dose and concurrent parkinsonism-inducing drugs. A systematic review (88 cases, PMID 32158422) noted full (55.7%) or marked (44.3%) recovery after withdrawal; stopping TMZ in 42 PD patients improved MDS-UPDRS Part III by −28.5% (p < 0.001, PMID 32572075).
- **Contraindications (EMA):** Parkinson's disease, parkinsonian symptoms, tremors, restless legs syndrome, related movement disorders, CrCl < 30 mL/min, hypersensitivity. Discontinue permanently if movement disorders emerge.
- **PK & Renal Accumulation:** Eliminated mainly unchanged renally (~60–80% urine), ~16% protein binding, minimal CYP metabolism, half-life ~6–7 h (young) vs ~12 h (>65 y). Multi-dose PK (n = 73, PMID 32128844): AUC(0-τ)ss ratios vs 55–65 y controls rose to **140.5%** (>75 y), **213.0%** (moderate RI, OD), and **247.4%** (severe RI, q48h).
- **Monitoring:** Baseline/periodic **eGFR/CrCl**, neurological/gait screening, comedication review, and contextual cardiometabolic labs (lipids, HbA1c, K+, AST/ALT) for underlying cardiac care.

## 4. Regulatory & Off-Label Status

**Not FDA-approved** (unavailable in the US). The **EMA 2012 Article 31 referral** restricted EU use to second-line add-on therapy for stable angina (ENT/visual indications revoked); **ESC 2024 CCS guidelines** rate it **Class IIb**. **Prohibited at all times by WADA** (S4.4). All longevity, frailty, and sarcopenia uses remain off-label and unsupported.

```json
{
  "id": "trimetazidine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Trimétazidine",
  "name_en": "Trimetazidine",
  "subtitle_fr": "Modulateur métabolique anti-ischémique (3-KAT), prescription uniquement",
  "subtitle_en": "Metabolic anti-ischemic modulator (3-KAT), prescription only",
  "verdict_fr": "TIER 3 — Preuves cardiovasculaires mixtes (ATPCI neutre), aucun essai de longévité humaine, risque de parkinsonisme : non recommandé hors indication cardiologique encadrée.",
  "verdict_en": "TIER 3 — Mixed cardiovascular evidence (neutral ATPCI), zero human longevity trials, and parkinsonism risk: unsuitable outside supervised cardiac indications.",
  "profile_fr": "La trimétazidine inhibe partiellement la 3-cétoacyl-CoA thiolase à chaîne longue (3-KAT), déplaçant l'utilisation énergétique myocardique de l'oxydation des acides gras vers celle du glucose sans modifier la fréquence cardiaque ni la pression artérielle. Elle n'est pas approuvée par la FDA (non commercialisée aux États-Unis). En Europe, la réévaluation EMA Article 31 (2012) a restreint son autorisation au traitement symptomatique additif de l'angor stable insuffisamment contrôlé ou intolérant aux traitements de première intention, en révoquant les indications ORL et visuelles (acouphènes, vertiges, troubles visuels). Les recommandations ESC 2024 (syndromes coronariens chroniques) la classent en Classe IIb. Aucune autorisation ni preuve clinique ne soutient un usage géroprotecteur ou anti-âge. Substance interdite en permanence par l'AMA (catégorie S4.4).",
  "profile_en": "Trimetazidine partially inhibits long-chain 3-ketoacyl-CoA thiolase (3-KAT), shifting myocardial energy metabolism from fatty acid oxidation toward glucose oxidation without altering heart rate or blood pressure. It is not FDA-approved and is unavailable commercially in the United States. In Europe, the 2012 EMA Article 31 referral restricted marketing authorization strictly to add-on symptomatic therapy for stable angina inadequately controlled by or intolerant to first-line antianginal drugs, revoking ENT and visual-field indications (tinnitus, vertigo, visual disturbances). ESC 2024 chronic coronary syndrome guidelines position it as a Class IIb second-line adjunct. It holds no longevity or anti-aging indication and is prohibited at all times by WADA under S4.4 Metabolic Modulators.",
  "dose_form_fr": "Synthèse destinée uniquement à la discussion médicale (aucun conseil de posologie personnelle ni d'automédication). Dans les essais cliniques de référence (notamment ATPCI, PMID 32877651), le schéma évalué était la trimétazidine orale 35 mg à libération modifiée deux fois par jour avec les repas (ou 20 mg IR trois fois par jour et 80 mg MR une fois par jour dans d'autres protocoles cardiologiques/revues). Selon le RCP européen (EMA), une insuffisance rénale modérée (ClCr 30–60 mL/min) impose dans les schémas d'angor une réduction à 35 mg MR une fois par jour le matin, et une ClCr < 30 mL/min constitue une contre-indication stricte. Tout usage hors AMM (longévité, sarcopénie, fragilité) relève de l'expérimental non validé.",
  "dose_form_en": "Doctor-discussion summary only (not personal dosing or self-medication advice). In landmark trials such as ATPCI (PMID 32877651), investigators evaluated oral trimetazidine 35 mg modified-release twice daily with meals; other cardiology studies and reviews evaluated 20 mg immediate-release three times daily or 80 mg modified-release once daily. Under the EMA SmPC for stable angina, moderate renal impairment (CrCl 30–60 mL/min) requires reduction to 35 mg modified-release once daily in the morning, and CrCl < 30 mL/min is strictly contraindicated. No regimen is established or recommended for longevity, sarcopenia, or frailty.",
  "safety_fr": "Contre-indications strictes (EMA) : maladie de Parkinson, symptômes parkinsoniens, tremblements, syndrome des jambes sans repos, troubles du mouvement apparentés, insuffisance rénale sévère (ClCr < 30 mL/min) et hypersensibilité. Une cohorte coréenne sur 14 ans (n = 9 712 vs 29 116 témoins, PMID 33020406) montre un risque accru de parkinsonisme (aHR 1,38 ; IC 95 % 1,26–1,51 ; 9,34 vs 6,71 / 1 000 personnes-années), cumulatif selon la dose et amplifié par d'autres inducteurs. Une revue (88 cas, PMID 32158422) observe une régression complète (55,7 %) ou marquée (44,3 %) après arrêt ; chez 42 patients parkinsoniens (PMID 32572075), l'arrêt améliore le score MDS-UPDRS III de −28,5 % (p < 0,001). Suivi médical à discuter : DFGe/ClCr, examen neurologique/marche, comédications et bilans contextuels (lipides, HbA1c, K+, transaminases).",
  "safety_en": "Strict EMA contraindications: Parkinson's disease, parkinsonian symptoms, tremors, restless legs syndrome, related movement disorders, severe renal impairment (CrCl < 30 mL/min), and hypersensitivity. In a 14-year nationwide South Korean matched cohort (n = 9,712 vs 29,116 controls, PMID 33020406), trimetazidine raised parkinsonism risk (aHR 1.38; 95% CI 1.26–1.51; 9.34 vs 6.71 per 1,000 person-years), with cumulative-dose and comedication amplification. A systematic review (88 cases, PMID 32158422) showed complete (55.7%) or significant (44.3%) regression after withdrawal; discontinuing TMZ in 42 PD patients improved MDS-UPDRS Part III by −28.5% (p < 0.001, PMID 32572075). Physician-directed monitoring: baseline/periodic eGFR/CrCl, neurological/gait exam, comedication reconciliation, and contextual cardiometabolic labs (lipids, HbA1c, K+, liver panel).",
  "human_evidence_fr": "Aucun ERC humain n'évalue la longévité, la survie globale ou la prévention de la sarcopénie/fragilité chez l'adulte sain. L'ERC pivot double aveugle ATPCI (n = 6 007 post-angioplastie, suivi médian 47,5 mois, PMID 32877651) est neutre sur le critère composite (23,3 % vs 23,7 % ; HR 0,98 ; IC 95 % 0,88–1,09 ; p = 0,73), avec des effets indésirables graves similaires au placebo (40,9 % vs 41,1 %). Dans l'insuffisance cardiaque (HFrEF), une méta-analyse de 28 essais (n = 2 552, taille médiane N = 58, 68 % en ouvert, suivi moyen 6 mois, PMID 38719498) rapporte moins de décès CV (OR 0,33) et d'hospitalisations (OR 0,42). Une méta-analyse 2026 en cardiomyopathie ischémique (12 études, PMID 42872952) note une hausse de FEVG (+6,35 % ; I² = 69 %) et du TM6 (+83,64 m ; I² = 96 %), limitée par une forte hétérogénéité.",
  "human_evidence_en": "Zero human RCTs assess longevity, healthspan, or sarcopenia/frailty prevention in healthy adults. The landmark double-blind ATPCI RCT (n = 6,007 post-PCI, median follow-up 47.5 months, PMID 32877651) was strictly null on its primary composite endpoint (23.3% vs 23.7%; HR 0.98; 95% CI 0.88–1.09; p = 0.73), with similar serious TEAEs versus placebo (40.9% vs 41.1%). Conversely, in HFrEF, a meta-analysis of 28 mostly small open-label trials (n = 2,552; median N = 58; 68% open-label; mean follow-up 6 months, PMID 38719498) reported lower CV mortality (OR 0.33; 95% CI 0.21–0.53) and HF hospitalizations (OR 0.42; 95% CI 0.29–0.60). A 2026 ischemic cardiomyopathy meta-analysis (12 studies, PMID 42872952) showed LVEF (+6.35%, I² = 69%) and 6MWT (+83.64 m, I² = 96%) gains, tempered by high heterogeneity.",
  "pk_liver_fr": "Élimination principalement rénale sous forme inchangée (env. 60–80 % dans les urines sous 24–48 h ; env. 6 % dans les fèces). Faible liaison aux protéines plasmatiques (~16 %) et grand volume de distribution (~4,8 L/kg). Métabolisme hépatique minime (métabolites mineurs inactifs) avec très faible dépendance aux cytochromes CYP450 et faible potentiel d'interactions enzymatiques ; l'insuffisance hépatique conventionnelle n'impose généralement pas d'ajustement strict, bien que la clairance diminue avec l'âge. Demi-vie moyenne de ~6–7 h chez le sujet jeune vs ~12 h après 65 ans. Dans une étude PK à doses multiples (n = 73, PMID 32128844), l'ASC(0-τ) à l'état d'équilibre augmentait à 140,5 % (IC 90 % 115,9–170,3) après 75 ans, 213,0 % en insuffisance rénale modérée (prise 1x/j) et 247,4 % en IR sévère (q48h) par rapport aux témoins de 55–65 ans.",
  "pk_liver_en": "Cleared predominantly unchanged by the kidneys (~60–80% recovered in urine within 24–48 h; ~6% fecal). Plasma protein binding is low (~16%) with a large apparent volume of distribution (~4.8 L/kg). Hepatic biotransformation is minimal (minor inactive metabolites), with negligible CYP450 reliance and low enzyme-mediated interaction potential; conventional hepatic impairment generally requires no rigid adjustment, though clearance declines with age. Mean elimination half-life doubles from ~6–7 h in young adults to ~12 h in adults >65 years. In a multiple-dose PK study (n = 73, PMID 32128844), steady-state AUC(0-τ) geometric mean ratios versus 55–65-year healthy controls rose to 140.5% (>75 y; 90% CI 115.9–170.3), 213.0% (moderate RI, once daily), and 247.4% (severe RI, q48h).",
  "pmids": [
    "32877651",
    "38719498",
    "42872952",
    "42797416",
    "33020406",
    "32572075",
    "32158422",
    "32128844"
  ],
  "refs": [
    {
      "label": "Ferrari et al., Lancet 2020 — ATPCI RCT (n=6,007)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32877651/"
    },
    {
      "label": "Nassiri et al., Open Heart 2024 — HFrEF Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38719498/"
    },
    {
      "label": "Davis et al., J Cardiovasc Pharmacol 2026 — ICM Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42872952/"
    },
    {
      "label": "Kim et al., IJERPH 2020 — Parkinsonism Cohort Study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33020406/"
    },
    {
      "label": "Nenchev et al., Drug Dev Res 2020 — Age & Renal PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32128844/"
    },
    {
      "label": "EMA 2012 Article 31 Referral — Trimetazidine",
      "url": "https://www.ema.europa.eu/en/medicines/human/referrals/trimetazidine"
    }
  ]
}
```