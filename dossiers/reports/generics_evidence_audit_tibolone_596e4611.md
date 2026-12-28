<!-- task_key=generics_evidence_audit:tibolone | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Tibolone — Translational Clinical Evidence Audit (Rx-Only)

> **Doctor-Discussion Summary Only:** Not personal dosing, prescribing, or self-medication advice. Tibolone is a **prescription-only** synthetic steroid prodrug (**STEAR**) **not FDA-approved** in the US. Outside the US (~90 countries, EU/UK; generic *Livial*), it is licensed solely for **short-term menopausal vasomotor symptom (VMS) relief**, generally second-line in women <60 y. **Off-label longevity, dementia-prevention, or primary-prevention use is unapproved and unsupported.**

## Verdict: `TIER_4` (Unfavorable Risk-Benefit for Longevity)

Despite VMS relief and antiresorptive bone effects, tibolone fails as a longevity candidate: its largest older-adult RCT (60–85 y) **halted early for doubled stroke risk**, its largest breast-cancer-survivor RCT showed **increased recurrence**, it **lowers HDL-C**, and pooled data show **no mortality or dementia-prevention benefit**.

## Landmark Human RCTs & Meta-Analyses

- **LIFT (Cummings et al., *N Engl J Med* 2008; PMID 18703472; NCT00519857):** Double-blind RCT, n=4,538 osteoporotic women aged 60–85 y; observed regimen **1.25 mg/day** vs placebo (median 34 mo). **Halted Feb 2006 for stroke harm** (RH 2.19; 95% CI 1.14–4.23; P=0.02). Reduced vertebral fractures (70 vs 126/1,000 person-years; RH 0.55; 95% CI 0.41–0.74; P<0.001), nonvertebral fractures (RH 0.74; 0.58–0.93; P=0.01), invasive breast cancer (RH 0.32; 0.13–0.80; P=0.02), and colon cancer (RH 0.31; 0.10–0.96; P=0.04). No significant CHD or VTE difference.
- **LIBERATE (Kenemans et al., *Lancet Oncol* 2009; PMID 19167925; NCT00408863):** Non-inferiority RCT, n=3,148 breast cancer survivors (3,098 ITT; mean 52.7 y); observed regimen **2.5 mg/day** vs placebo (median 3.1 y). **Failed non-inferiority (margin 1.278) with harm:** recurrence 15.2% vs 10.7% (**HR 1.40; 95% CI 1.14–1.70; p=0.001**; PP HR 1.44; p=0.0009), despite VMS/BMD gains. Echoed in contemporary review (Sanserino 2026; PMID 41696755).
- **Cochrane Review (Formoso et al., 2016; PMID 27733017):** VMS improved vs placebo (SMD -0.99; -1.10 to -0.89; 7 RCTs, n=1,657; -0.61 excluding high-attrition trials) but inferior to combined HT (SMD 0.17; 0.06–0.28). **Unscheduled bleeding increased** (OR 2.79; 2.10–3.70; n=7,814). **Null mortality** (OR 1.06; 0.79–1.41), VTE (OR 0.85; 0.37–1.97), and CV events (OR 1.38; 0.84–2.27); endometrial cancer OR 2.04 (0.79–5.24; n=8,504); cerebrovascular events OR 1.74 (0.99–3.04; n=7,930).
- **Lipids (Lv et al., *Pharmacol Res* 2021; PMID 33865986; 26 RCTs):** Lowered TC (-18.55 mg/dL, P<0.001) and TG (-21.43 mg/dL, P<0.001), **but markedly lowered HDL-C (-9.42 mg/dL; 95% CI -11.83 to -7.01; P<0.001)**. LDL-C fell only ≤26 wk (-7.64 mg/dL, P=0.031), not >26 wk (P=0.412).
- **Dementia/MCI (Melville et al., *Lancet Healthy Longev* 2025; PMID 41448220; n=1,016,055):** No significant MHT (incl. tibolone) association with MCI/dementia; not for dementia prevention.
- **Mood, 3D-DXA & CV Debate:** RCT meta-analysis (Dong et al., 2025; PMID 41123650; 8 articles) showed lower depression scores (WMD -5.335; p=0.006; I²=99.8%) and null anxiety/mood trends. A 12-mo open-label 3D-DXA RCT (**2.5 mg/day**, n=71 completers, 45–59 y; PMID 42743657) found **no significant cortical/trabecular bone differences**. CV risk remains debated (PMID 40954990, 41490706).

## Observed Trial Regimens (Context Only)

Trials tested oral **1.25 mg/day** (LIFT) and **2.5 mg/day** (LIBERATE, 3D-DXA 2026). Both tablet strengths are AUC-bioequivalent, with similar weight-adjusted PK in early (45–55 y) vs late (65–75 y) postmenopause (Timmer & Verheul 2002; PMID 12207627).

## PK, Contraindications & Lab Monitoring

- **PK/Liver:** GI/hepatic conversion to **3α-OH** and **3β-OH-tibolone** (estrogenic; t1/2 ~6–8 h), **Δ4-isomer** (progestogenic/androgenic), and sulfated reservoirs. Potent **CYP3A4 inducers** (carbamazepine, rifampicin, St. John's wort) can reduce efficacy.
- **Contraindications (SmPC):** Current/past/suspected breast cancer or estrogen-dependent malignancy; untreated endometrial hyperplasia; undiagnosed genital bleeding; VTE/thrombophilia; arterial thromboembolism (stroke, TIA, MI, angina); active/unnormalized liver disease; porphyria; pregnancy/lactation. Avoid initiating >60 y.
- **Monitoring (Supervised Use):** SmPC requires **blood pressure**, **breast/pelvic screening**, **LFTs** if hepatic symptoms arise, **prompt workup of unscheduled bleeding**, and **annual review**. Baseline **fasting lipids** (HDL-C/TG/LDL-C), **HbA1c**, and **eGFR/K+** (when comorbidities/co-medications warrant) support cardiometabolic risk stratification.

```json
{
  "id": "tibolone",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "Tibolone",
  "name_en": "Tibolone",
  "subtitle_fr": "Stéroïde synthétique STEAR (Rx) — symptômes ménopausiques uniquement hors USA",
  "subtitle_en": "Synthetic STEAR steroid (Rx) — non-US menopausal symptom use only",
  "verdict_fr": "Défavorable pour la longévité : AVC doublé après 60 ans (LIFT) et récidive mammaire accrue (LIBERATE), sans gain de mortalité.",
  "verdict_en": "Unfavorable for longevity: doubled stroke risk >60 y (LIFT) and breast cancer recurrence (LIBERATE), with no mortality benefit.",
  "profile_fr": "La tibolone est une prodrogue stéroïdienne synthétique sur ordonnance (STEAR : régulateur sélectif de l'activité œstrogénique tissulaire). Hors États-Unis (non approuvée par la FDA), elle est autorisée à court terme uniquement pour les symptômes vasomoteurs de la ménopause, généralement en seconde intention avant 60 ans. Son usage hors AMM pour la longévité, la prévention de la démence ou la prévention primaire chronique n'est pas validé ni recommandé. Résumé destiné exclusivement au dialogue médical.",
  "profile_en": "Tibolone is a prescription-only synthetic steroid prodrug (STEAR: selective tissue estrogenic activity regulator). Never approved by the US FDA, it is licensed outside the US solely for short-term relief of menopausal vasomotor symptoms, typically as a second-line option below age 60. Off-label use for longevity, dementia prevention, or routine primary prevention is unapproved and unsupported. This entry is strictly a doctor-discussion summary, not prescribing advice.",
  "dose_form_fr": "Comprimés oraux (génériques de Livial). Aucune recommandation de posologie personnelle : dans les essais cliniques publiés, les schémas observés étaient de 1,25 mg/jour (essai LIFT chez les femmes ostéoporotiques de 60 à 85 ans) et de 2,5 mg/jour (essai LIBERATE et essai 3D-DXA 2026). Les études pharmacocinétiques montrent une bioéquivalence d'ASC entre 1,25 mg et 2,5 mg, sans indication validée pour une prise préventive de longévité.",
  "dose_form_en": "Oral tablets (generics of Livial). No personal dosing advice is provided: observed clinical trial regimens were 1.25 mg/day (LIFT trial in osteoporotic women aged 60-85 y) and 2.5 mg/day (LIBERATE trial and the 2026 3D-DXA study). Pharmacokinetic data confirm AUC bioequivalence between the 1.25 mg and 2.5 mg formulations, with no approved preventive longevity regimen.",
  "safety_fr": "Contre-indications SmPC : antécédent, suspicion ou cancer du sein actif ; tumeur œstrogéno-dépendante ; hyperplasie endométriale non traitée ; saignements génitaux inexpliqués ; MTEV actuelle/antérieure ou thrombophilie ; maladie thromboembolique artérielle (AVC, AIT, infarctus, angor) ; hépatopathie active/non normalisée ; porphyrie ; grossesse/allaitement. Éviter l'initiation après 60 ans (risque d'AVC). Suivi médical : tension artérielle, bilan lipidique (baisse notable du HDL-C), bilan hépatique si symptôme, exploration de tout saignement imprévu, dépistage mammaire, réévaluation annuelle ; HbA1c, eGFR et K+ selon comorbidités.",
  "safety_en": "SmPC contraindications: current, past, or suspected breast cancer; estrogen-dependent malignancy; untreated endometrial hyperplasia; undiagnosed genital bleeding; current/prior VTE or thrombophilia; arterial thromboembolism (stroke, TIA, MI, angina); active/unnormalized liver disease; porphyria; pregnancy/lactation. Avoid initiating over age 60 (stroke risk). Clinician monitoring: blood pressure, lipid panel (marked HDL-C drop), LFTs if hepatic symptoms occur, workup for unscheduled bleeding, breast screening, and annual risk-benefit review; HbA1c, eGFR, and K+ based on comorbidities.",
  "human_evidence_fr": "LIFT (2008, n=4 538, 60-85 ans, 1,25 mg/j) a été arrêté prématurément pour excès d'AVC (RH 2,19 ; IC 95 % 1,14-4,23 ; P=0,02), malgré moins de fractures vertébrales (RH 0,55), non vertébrales (RH 0,74) et de cancers du sein invasifs (RH 0,32). LIBERATE (2009, n=3 098 ITT, survivantes du cancer du sein, 2,5 mg/j) a montré plus de récidives (HR 1,40 ; p=0,001). Cochrane (2016) : soulage les bouffées de chaleur (SMD -0,99) mais moins que l'HT combinée, augmente les saignements imprévus (OR 2,79) sans gain de mortalité (OR 1,06). Baisse marquée du HDL-C (-9,42 mg/dL, 26 ECR). Aucun effet démontré contre la démence (Lancet Healthy Longev 2025, n=1 016 055). Essai 3D-DXA 2026 non significatif ; méta-analyse dépression (2025) très hétérogène (I²=99,8 %).",
  "human_evidence_en": "LIFT (2008, n=4,538, ages 60-85, 1.25 mg/day) was halted early for stroke harm (RH 2.19; 95% CI 1.14-4.23; P=0.02), despite fewer vertebral (RH 0.55) and nonvertebral fractures (RH 0.74) and invasive breast cancers (RH 0.32). LIBERATE (2009, n=3,098 ITT, breast cancer survivors, 2.5 mg/day) increased recurrence (HR 1.40; p=0.001). Cochrane (2016): reduced VMS (SMD -0.99) but less than combined HT, raised unscheduled bleeding (OR 2.79), with null all-cause mortality (OR 1.06). Across 26 RCTs, HDL-C fell -9.42 mg/dL. No dementia benefit (Lancet Healthy Longev 2025, n=1,016,055). 2026 3D-DXA RCT was non-significant; 2025 depression meta-analysis showed extreme heterogeneity (I²=99.8%).",
  "pk_liver_fr": "Absorption orale rapide suivie d'une métabolisation intestinale et hépatique intense en trois métabolites actifs : 3α-OH-tibolone et 3β-OH-tibolone (œstrogéniques, demi-vie ~6-8 h) et l'isomère Δ4 (progestatif et androgénique), ainsi qu'en sulfoconjugués circulants réactivables localement par les sulfatases tissulaires. L'exposition ajustée au poids est similaire entre 45-55 ans et 65-75 ans (PMID 12207627). Les inducteurs puissants du CYP3A4 (carbamazépine, rifampicine, millepertuis) peuvent accélérer son élimination et réduire son efficacité. Contre-indiquée en cas d'atteinte hépatique active ou non normalisée.",
  "pk_liver_en": "Rapid oral absorption followed by extensive intestinal and hepatic metabolism into three active metabolites: 3α-OH-tibolone and 3β-OH-tibolone (estrogenic, elimination half-life ~6-8 h), and the Δ4-isomer (progestogenic/androgenic), plus circulating sulfate conjugates locally reactivated by tissue sulfatases. Weight-adjusted exposure is similar in early (45-55 y) vs late (65-75 y) postmenopausal women (PMID 12207627). Potent CYP3A4 inducers (carbamazepine, rifampicin, St. John's wort) can accelerate clearance and lower efficacy. Contraindicated in active or unnormalized liver disease.",
  "pmids": [
    "18703472",
    "19167925",
    "27733017",
    "33865986",
    "41448220",
    "41123650",
    "42743657",
    "12207627"
  ],
  "refs": [
    {
      "label": "Cummings et al., LIFT RCT (N Engl J Med, 2008)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18703472/"
    },
    {
      "label": "Kenemans et al., LIBERATE RCT (Lancet Oncol, 2009)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19167925/"
    },
    {
      "label": "Formoso et al., Cochrane Review (2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27733017/"
    },
    {
      "label": "Lv et al., Lipid Profile Meta-Analysis (Pharmacol Res, 2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33865986/"
    },
    {
      "label": "Melville et al., MHT & Dementia Meta-Analysis (Lancet Healthy Longev, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41448220/"
    },
    {
      "label": "Dong et al., Mood & Depression Meta-Analysis (Arch Womens Ment Health, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41123650/"
    }
  ]
}
```