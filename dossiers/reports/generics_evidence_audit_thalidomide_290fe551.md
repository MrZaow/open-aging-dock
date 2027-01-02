<!-- task_key=generics_evidence_audit:thalidomide | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Translational Clinical Audit: Thalidomide (Rx-Only)

**Verdict: TIER_4 — Unfavorable Risk-Benefit for Longevity / Preventive Aging (Doctor-Discussion Summary Only)**

> **Clinical Scope:** Physician-discussion summary of published human trials, monitoring, and PK — **never** personal dosing or self-medication advice. Thalidomide (`rx: true`) is restricted under mandatory pregnancy-prevention programs (**THALOMID REMS**, US; **Pregnancy Prevention Programme**, EU).

## 1. Regulatory & Off-Label Status
- **Approved:** FDA approves thalidomide (+ dexamethasone) for newly diagnosed multiple myeloma (MM) and acute/maintenance cutaneous moderate-to-severe erythema nodosum leprosum (ENL). EMA authorizes Thalidomide BMS under restricted distribution for MM.
- **Off-Label:** Evaluated in small-intestinal angiodysplasia (SIA), idiopathic pulmonary fibrosis (IPF) cough, refractory pediatric Crohn's disease, and cirrhotic gastrointestinal vascular malformations (GIVM). **Not approved or supported for aging, longevity, frailty, or Alzheimer's disease (AD).**

## 2. Mechanism
Immunomodulatory and anti-angiogenic agent binding **cereblon (CRBN)**, which forms an E3 ubiquitin ligase complex with **DDB1 and Cul4A** (PMID 20223979). CRBN inhibition mediates teratogenicity. Preclinical AD mouse models suggested BACE1/amyloid lowering, but human translation failed on tolerability.

## 3. Landmark Human Clinical Evidence
- **Alzheimer's / Aging (Negative — PMID 28124585):** 24-week NIH-supported Phase IIa double-blind RCT (target 400 mg/day; 185 pre-screened, 25 randomized, mean age 73.6 y). **14/25 (56%) exited early due to adverse events**; none of the 44% completers reached 400 mg/day; **no cognitive benefit** vs placebo.
- **Multiple Myeloma, Elderly (Approved — PMID 21670471):** IPD meta-analysis of 6 RCTs (n=1,685; MPT vs MP). Improved OS (HR 0.83, 95% CI 0.73-0.94, P=0.004; median 39.3 vs 32.7 mo, +6.6 mo) and PFS (HR 0.68, 95% CI 0.61-0.76, P<0.0001).
- **Small-Intestinal Angiodysplasia (Off-Label — PMID 37913505):** Multicenter double-blind RCT (n=150; 100 mg/day, 50 mg/day, or placebo x 4 mo; >=1-y follow-up). >=50% bleeding reduction: **68.6%** (100 mg), **51.0%** (50 mg), **16.0%** (placebo; P<0.001). More constipation, somnolence, limb numbness, edema, dizziness, and elevated liver enzymes.
- **Cirrhotic GIVM (Observational — PMID 43128203):** Retrospective cohort (n=57, mean age 56.8 y, started at 50 mg/day). In 54 evaluable patients, >=50% transfusion drop occurred in **85.2%** (median 3-mo PRBC 2.0 to 0.5 U; 12-mo IRR 0.31, P<0.001; weaker in Child-Pugh C). Treatment-limiting neuropathy: **8.8%** (5/57).
- **IPF Cough (Off-Label — PMID 22986377):** 24-week crossover RCT (n=23 treated, mean age 67.6 y). Improved CQLQ (-11.4, P<0.001) and cough VAS (-31.2, P<0.001), but **AEs in 74% vs 22%**.
- **Pediatric Crohn's (Off-Label — PMID 24281461):** Multicenter RCT (n=54 analyzed; 1.5-2.5 mg/kg/day x 8 wk). Week-8 remission: **46.4%** vs **11.5%** (RR 4.0, P=0.01).

## 4. Observed Trial Regimens (NOT Personal Dosing)
Trials used **50-100 mg/day oral** (SIA/GIVM), **1.5-2.5 mg/kg/day** (pediatric Crohn's), higher MM/ENL regimens, and an unreached **400 mg/day target** (AD). No longevity regimen exists.

## 5. Safety, Contraindications & Lab Monitoring
- **Boxed Warning — Teratogenicity:** Severe birth defects or fetal death from **even a single dose**. Contraindicated in pregnancy, reproductive potential outside REMS/PPP (dual contraception, serial pregnancy tests >=50 mIU/mL; present in semen), and hypersensitivity.
- **Boxed Warning — VTE (PMID 21255254):** Newly diagnosed MM on thalidomide + dexamethasone: **4.1 VTE per 100 patient-cycles** (95% CI 2.8-5.9); thromboprophylaxis commonly required.
- **Other Risks:** Dose-dependent, potentially irreversible axonal peripheral neuropathy; somnolence, constipation, dizziness, bradycardia/syncope, neutropenia, thrombocytopenia, hepatotoxicity.
- **Monitoring:** REMS/PPP pregnancy tests; **CBC/ANC** (avoid initiation/reassess if ANC <750/mm³) and platelets; **LFTs**; periodic neuropathy exams; heart rate/bradycardia checks; VTE assessment; baseline eGFR, K+, HbA1c, and lipids per comorbidities/steroids.

## 6. Pharmacokinetics
Slow oral absorption (Tmax ~2-5 h; flip-flop kinetics; apparent t1/2 ~5-7 h); protein binding ~55% (R) / ~65% (S); crosses blood-brain barrier and enters semen. Cleared mainly via **non-enzymatic hydrolysis** in plasma; minimal CYP450 metabolism and minimal unchanged renal excretion (<1% to <3.5% across labels). No formal hepatic-impairment PK studies; caution in Child-Pugh C cirrhosis and severe renal disease.

## 7. Bottom Line
Established specialist utility in MM, ENL, and selected refractory vascular/inflammatory disorders, but **severe toxicity and zero longevity efficacy** mandate **TIER_4**.

```json
{
  "id": "thalidomide",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Thalidomide",
  "name_en": "Thalidomide",
  "subtitle_fr": "Immunomodulateur Rx (CRBN) — usage spécialisé sous REMS/PPP uniquement",
  "subtitle_en": "Rx immunomodulator (CRBN) — specialist use under REMS/PPP only",
  "verdict_fr": "TIER 4 — À éviter pour la longévité (risques majeurs)",
  "verdict_en": "TIER 4 — Do not repurpose for longevity (severe risks)",
  "profile_fr": "Médicament Rx immunomodulateur et anti-angiogénique ciblant la céréblon (CRBN, complexe E3 ubiquitine ligase avec DDB1 et Cul4A ; PMID 20223979). Approuvé FDA/EMA dans le myélome multiple (MM) et (FDA) l'érythème noueux lépreux (ENL). Aucune preuve d'efficacité en longévité humaine : l'essai de phase IIa dans la maladie d'Alzheimer (PMID 28124585) a échoué par intolérance sévère. Réservé exclusivement aux indications onco-hématologiques ou réfractaires spécialisées sous programme strict de prévention des grossesses (REMS/PPP).",
  "profile_en": "Prescription-only immunomodulatory and anti-angiogenic drug targeting cereblon (CRBN, E3 ubiquitin ligase complex with DDB1 and Cul4A; PMID 20223979). Approved by FDA/EMA for multiple myeloma (MM) and (FDA) erythema nodosum leprosum (ENL). No human longevity efficacy exists: the Phase IIa Alzheimer's RCT (PMID 28124585) failed due to severe intolerance. Strictly confined to specialist oncology or refractory indications under mandatory pregnancy-prevention programs (REMS/PPP).",
  "dose_form_fr": "Gélules orales Rx uniquement (délivrance restreinte REMS/PPP). Aucune posologie personnelle ni schéma de longévité n'est recommandé. Schémas observés en essais publiés uniquement : 50 à 100 mg/j pendant 4 mois dans l'angiodysplasie grêlique (PMID 37913505) ; initiation à 50 mg/j en cohorte cirrhotique (PMID 43128203) ; 1,5 à 2,5 mg/kg/j dans le Crohn pédiatrique (PMID 24281461) ; cible de 400 mg/j jamais atteinte dans l'essai Alzheimer (PMID 28124585). Toute discussion relève exclusivement d'un médecin spécialiste certifié.",
  "dose_form_en": "Rx-only oral capsules (restricted REMS/PPP distribution). No personal dosing or longevity regimen exists. Published trial regimens (contextual only): 50-100 mg/day for 4 months in small-intestinal angiodysplasia (PMID 37913505); 50 mg/day start in cirrhotic GIVM cohort (PMID 43128203); 1.5-2.5 mg/kg/day in pediatric Crohn's (PMID 24281461); 400 mg/day target never reached in the AD trial (PMID 28124585). All therapeutic decisions require a certified specialist physician.",
  "safety_fr": "Avertissements encadrés FDA : tératogénicité extrême (malformations graves ou mort fœtale dès une seule dose ; contraception stricte et tests de grossesse obligatoires, passage dans le sperme) et thromboembolie veineuse (4,1/100 cycles-patients en MM + dexaméthasone ; PMID 21255254). Contre-indications : grossesse, potentiel reproductif hors REMS/PPP, hypersensibilité. Autres risques : neuropathie périphérique axonale parfois irréversible (8,8 % d'arrêt en cirrhose), somnolence, constipation, bradycardie/syncope, neutropénie, hépatotoxicité. Suivi spécialisé : tests grossesse, NFS/PNN (seuil <750/mm³), bilan hépatique, examen neurologique, FC, risque MTEV, et bilans de fond (DFGe, K+, HbA1c, lipides si corticoïdes).",
  "safety_en": "FDA Boxed Warnings: extreme teratogenicity (severe birth defects or fetal death from a single dose; mandatory REMS/PPP contraception, serial pregnancy tests, presence in semen) and venous thromboembolism (4.1/100 patient-cycles in newly diagnosed MM + dexamethasone; PMID 21255254). Contraindications: pregnancy, reproductive potential outside REMS/PPP, hypersensitivity. Other risks: potentially irreversible axonal peripheral neuropathy (8.8% treatment-limiting in cirrhosis), somnolence, constipation, bradycardia/syncope, neutropenia, hepatotoxicity. Specialist monitoring: pregnancy tests, CBC/ANC (threshold <750/mm³), LFTs, neuropathy exams, heart rate, VTE risk, plus baseline eGFR, K+, HbA1c, and lipids with co-therapies.",
  "human_evidence_fr": "Longévité / Alzheimer : négatif. Phase IIa Alzheimer (PMID 28124585, n=25) : 56 % d'arrêts précoces pour effets indésirables, cible 400 mg/j non atteinte, aucun bénéfice cognitif. Myélome multiple (approuvé) : méta-analyse IPD (6 ECR, n=1 685 ; PMID 21670471), survie globale améliorée (HR 0,83 ; +6,6 mois médians). Hors AMM : angiodysplasie grêlique (NEJM 2023, n=150 ; PMID 37913505), réponse >=50 % à 68,6 % (100 mg) et 51,0 % (50 mg) vs 16,0 % (placebo, P<0,001). GIVM cirrhotiques (PMID 43128203, n=54 évaluables) : 85,2 % de réponse transfusionnelle. Toux FPI (PMID 22986377, n=23) : CQLQ amélioré mais 74 % d'EI vs 22 %. Crohn pédiatrique (PMID 24281461) : rémission S8 46,4 % vs 11,5 %.",
  "human_evidence_en": "Longevity / Alzheimer's: negative. Phase IIa AD RCT (PMID 28124585, n=25): 56% stopped early due to adverse events, 400 mg/day target unreached, no cognitive benefit. Multiple myeloma (approved): IPD meta-analysis (6 RCTs, n=1,685; PMID 21670471) improved OS (HR 0.83; +6.6 months median). Off-label: small-intestinal angiodysplasia (NEJM 2023, n=150; PMID 37913505) achieved >=50% bleeding reduction in 68.6% (100 mg) and 51.0% (50 mg) vs 16.0% placebo (P<0.001). Cirrhotic GIVM cohort (PMID 43128203, n=54 evaluable): 85.2% transfusion response. IPF cough RCT (PMID 22986377, n=23): improved CQLQ, but 74% AEs vs 22%. Pediatric Crohn's (PMID 24281461): week-8 remission 46.4% vs 11.5%.",
  "pk_liver_fr": "Absorption orale lente (Tmax ~2-5 h ; cinétique flip-flop ; demi-vie apparente ~5-7 h). Liaison aux protéines plasmatiques ~55 % (R) / ~65 % (S) ; passe la barrière hémato-encéphalique et le sperme. Élimination principalement par hydrolyse non enzymatique plasmatique ; métabolisme CYP450 négligeable (peu d'interactions CYP) et excrétion rénale inchangée minime (<1 à <3,5 % selon les notices). Aucune étude PK formelle en insuffisance hépatique ; prudence en cirrhose (bénéfice moins constant en Child-Pugh C ; PMID 43128203) et en insuffisance rénale sévère, avec surveillance clinique des transaminases.",
  "pk_liver_en": "Slow oral absorption (Tmax ~2-5 h; flip-flop kinetics; apparent half-life ~5-7 h). Plasma protein binding ~55% (R) / ~65% (S); crosses blood-brain barrier and distributes into semen. Cleared predominantly via non-enzymatic hydrolysis in plasma; minimal CYP450 involvement (unlikely CYP drug interactions) and minimal unchanged renal excretion (<1% to <3.5% across labels). No formal hepatic impairment PK studies exist; caution is warranted in cirrhosis (weaker response in Child-Pugh C; PMID 43128203) and severe renal impairment, with periodic liver-enzyme monitoring.",
  "pmids": [
    "37913505",
    "21670471",
    "28124585",
    "22986377",
    "24281461",
    "21255254",
    "20223979",
    "43128203"
  ],
  "refs": [
    {
      "label": "FDA/DailyMed — THALOMID (thalidomide) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2eda833b-1357-4ed4-a093-194524fcb061"
    },
    {
      "label": "EMA EPAR — Thalidomide BMS",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/thalidomide-bms-previously-thalidomide-celgene"
    },
    {
      "label": "THALOMID REMS Restricted Distribution Program",
      "url": "https://www.thalidomiderems.com/"
    },
    {
      "label": "Chen et al., N Engl J Med 2023 (PMID 37913505)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37913505/"
    },
    {
      "label": "Fayers et al., Blood 2011 (PMID 21670471)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21670471/"
    },
    {
      "label": "Decourt et al., Curr Alzheimer Res 2017 (PMID 28124585)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28124585/"
    }
  ]
}
```