<!-- task_key=generics_evidence_audit:melperone_dementia_geriatric_agitation | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Melperone (Dementia & Geriatric Agitation)

**Verdict: TIER_4 (Avoid for longevity & routine dementia use)**
**Status:** Rx-only (`rx: true`) — doctor-discussion summary ONLY (never personal dosing or self-medication).

## 1. Regulatory & Off-Label Status
Melperone is an off-patent, low-potency butyrophenone antipsychotic (5-HT2A > D2 affinity). It is **not FDA-approved** in the US and lacks centralized EMA approval, though nationally authorized in select European countries (e.g., Germany/BfArM, Sweden/*Buronil*) for psychomotor agitation, confusion, and sleep disturbances. Chronic use for dementia-related behavioral symptoms (BPSD) is off-label or restricted. **PRISCUS 2.0** flags melperone as potentially inappropriate in older adults at >=100 mg/day or >6 weeks; geriatric frameworks (AGS Beers antipsychotic-in-dementia principle; PMID 24779187) warn against routine use. In German claims (N=298,847 new users >=65 y; PMID 26871678), melperone was still the #1 initiated antipsychotic (23.4%), mainly outside schizophrenia/bipolar disorder (median class persistence 14–22 days).

## 2. Human Clinical Trials & Meta-Analyses
No modern placebo-controlled RCT establishes efficacy in dementia agitation:
- **Gutzmann 1997 (PMID 9065963):** Double-blind RCT across 24 German hospitals comparing tiapride vs. melperone in hospitalized dementia agitation (N=176; 156 efficacy). Identical CGI response (74.36%) and similar short-term safety, **but no placebo arm**. Review PMID 9850821 cites melperone 100 mg/day vs. tiapride 400 mg/day.
- **Nygaard 1992 (PMID 1353014):** Meta-analysis of two 4-week double-blind nursing-home trials (N=96; zuclopenthixol vs. melperone or haloperidol/levomepromazine). All improved agitation; **no placebo arm**, small sample.
- **Fisher 1983 (PMID 6850500):** Open-label 4-week pilot (N=17 Organic Brain Syndrome, 14 completers); drowsiness commonest.
- **Parkinson's Disease Psychosis:** Friedman 2012 (PMID 22362330) reported melperone is ineffective in PDP. A 2024 network meta-analysis (16 RCTs, N=1,252; PMID 38412585) ranked clozapine #1 for efficacy (SMD -1.31, 95% CI -1.73 to -0.89) and pimavanserin #2; melperone led only on lowest adverse-effect dropout (RR 1.02, 95% CI 0.20–5.24).

## 3. Observed Trial Regimens (Descriptive — NOT Dosing Advice)
Studied regimens include 100 mg/day orally in hospitalized dementia agitation (PMID 9065963 / 9850821), low individualized nursing-home doses over 4 weeks (PMID 1353014), and >=240 mg/day orally in adult electrophysiology testing (PMID 1688972). No personal dosing guidance is provided.

## 4. Mortality, PK, Cardiac Safety & Monitoring
- **Mortality & Care Dependency:** In **137,713** German new antipsychotic users >=65 y (90-day follow-up; PMID 27475994), melperone carried **higher adjusted mortality than risperidone** (aHR **1.13**, 95% CI 1.07–1.19; lower than haloperidol 1.45, higher than quetiapine/tiapride/olanzapine/clozapine). In dementia claims (PMID 29228107; N=6,930 LTC, N=9,950 NH, N=10,921 death), APs ~doubled LTC risk and raised NH admission ~50%; mortality increased for haloperidol, melperone, and risperidone (not quetiapine, HR 0.91), with sharper melperone excess mortality at home.
- **PK & CYP2D6:** Oral bioavailability ~60%, t1/2 ~3–4 h (~6 h IM), non-linear kinetics at 100 mg (PMID 7140807). Potent **CYP2D6 inhibitor**: elevates dose-corrected venlafaxine (3.27 vs. 0.97 ng/mL per mg/d, p<0.05, PMID 12649767; median 0.79 vs. 0.46 ng/mL/mg, ODVEN/VEN 0.90 vs. 2.39, p<0.01, N=381, PMID 25940834) and risperidone/active-moiety levels (PMID 28302501). Across 27,396 hospital cases (PMID 32519194), melperone was the #1 CYP inhibitor (n=2,504; 28.1%), paired with a victim drug in 51.0% (n=1,288).
- **QT & Other Risks:** Class III effect (>=240 mg/day prolonged QT 385±11 vs. 355±22 ms, p<0.05; 70% AEs; PMID 1688972), TdP/sudden-death risk (PMID 16096514), rare massive CK rise (PMID 8887994), falls/orthostasis/sedation, and acute intermittent porphyria exacerbation (PMID 28653147).
- **Contraindications (typical SmPC):** Hypersensitivity, prolonged QT/severe arrhythmia, QT-prolonging co-therapy, acute CNS/alcohol intoxication, coma, prior NMS, severe hypotension, prolactin-dependent tumors.
- **Lab & Clinical Monitoring:** Baseline/follow-up **ECG (QTc)**, **K+/Mg2+/Ca2+**, **eGFR/creatinine**, **LFTs**, **HbA1c/glucose**, **lipids**, prolactin if symptomatic, orthostatic BP, and fall/deprescribing review.

## 5. Bottom Line
**TIER_4.** Zero longevity benefit, no placebo-controlled dementia RCT, higher 90-day mortality than risperidone, QTc prolongation, and prevalent CYP2D6 interactions. Restrict strictly to short-term specialist rescue for refractory agitation/delirium after non-pharmacological failure.

```json
{
  "id": "melperone_dementia_geriatric_agitation",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Melpérone (démence et agitation gériatrique)",
  "name_en": "Melperone (Dementia & Geriatric Agitation)",
  "subtitle_fr": "Butyrophénone sédative hors AMM FDA — surmortalité confirmée en démence, inhibiteur CYP2D6 et allongement QT",
  "subtitle_en": "Sedating butyrophenone (not FDA-approved) — excess dementia mortality, CYP2D6 inhibition, and QT prolongation",
  "verdict_fr": "Tier 4 — À éviter (surmortalité en démence, zéro bénéfice longévité)",
  "verdict_en": "Tier 4 — Avoid (excess dementia mortality, zero longevity benefit)",
  "profile_fr": "Le melpérone est un antipsychotique butyrophénone de faible puissance (affinité relative 5-HT2A > D2), non approuvé par la FDA américaine ni par procédure centralisée EMA, mais autorisé au niveau national dans certains pays européens (ex. Allemagne, Suède) pour l'agitation psychomotrice, la confusion et les troubles du sommeil. Hors de ces indications nationales strictes, son usage chronique dans les symptômes comportementaux de la démence (SCD) est hors AMM ou fortement restreint (critères PRISCUS 2.0 : potentiellement inapproprié à ≥100 mg/j ou >6 semaines). Aucun essai ne démontre de bénéfice sur le vieillissement biologique ou la cognition. Synthèse réservée à la discussion médicale — jamais de prescription ni d'automédication.",
  "profile_en": "Melperone is a low-potency butyrophenone antipsychotic (relatively higher 5-HT2A than D2 affinity). It is not FDA-approved in the United States and lacks centralized EMA approval, though nationally authorized in select European markets (e.g., Germany, Sweden) for psychomotor agitation, confusion, and sleep disturbances. Outside narrow national labels, chronic use in behavioral and psychological symptoms of dementia (BPSD) is off-label or heavily restricted (PRISCUS 2.0 flags ≥100 mg/day or >6 weeks as potentially inappropriate in older adults). Zero evidence supports cognitive preservation or longevity benefit. Doctor-discussion summary only — never self-medication.",
  "dose_form_fr": "Formes européennes (prescription Rx uniquement, discussion médecin) : comprimés à libération immédiate et sirop/solution buvable (absence de forme approuvée aux États-Unis). Régimes observés dans les essais historiques — à titre purement documentaire et NON posologique : 100 mg/j comme comparateur au tiapride dans l'agitation démentielle hospitalière (PMID 9065963 / 9850821), faibles doses titrées en EHPAD (PMID 1353014), et ≥240 mg/j dans une étude électrophysiologique cardiaque chez l'adulte (PMID 1688972). Une demi-vie courte (3–4 h per os) imposait des prises fractionnées. Aucune recommandation de dose personnelle.",
  "dose_form_en": "European formulations (Rx-only, physician discussion): immediate-release tablets and oral syrup/liquid (no FDA-approved formulation). Observed historical trial regimens — strictly descriptive, NOT dosing advice: 100 mg/day as active comparator versus tiapride in hospitalized dementia agitation (PMID 9065963 / 9850821), low individualized nursing-home doses over 4 weeks (PMID 1353014), and ≥240 mg/day in an adult cardiac electrophysiology cohort (PMID 1688972). Short oral half-life (~3–4 h) historically required divided daily dosing. No personal dosing recommendations are provided.",
  "safety_fr": "Signaux de risque majeurs chez le sujet âgé dément : surmortalité ajustée supérieure à la rispéridone à 90 jours (aHR 1,13 ; IC95 % 1,07–1,19 ; N=137 713 ; PMID 27475994), et hausse significative des décès et de l'entrée en dépendance/EHPAD (PMID 29228107), plus marquée à domicile. Risques cardio-électriques (activité classe III, allongement du QT, Torsades de Pointes), sédation, hypotension orthostatique, chutes, élévations rares de CK et porphyrie aiguë intermittente. Contre-indications SmPC : allongement QT/arythmie sévère, associations QT, intoxication alcool/psychotropes, coma, antécédent de SNM, collapsus, tumeur prolactino-dépendante. Surveillance médicale : ECG/QTc (baseline + suivi), K+/Mg2+/Ca2+, eGFR/créatinine, bilan hépatique, glycémie/HbA1c, lipides, prolactinémie et bilan de chute.",
  "safety_en": "Major geriatric dementia hazards: higher 90-day adjusted mortality than risperidone (aHR 1.13; 95% CI 1.07–1.19; N=137,713; PMID 27475994), plus elevated mortality, ~2× long-term care risk, and ~50% higher nursing-home admission versus nonusers (PMID 29228107), with excess death sharper in private homes. Cardio-electrical risk (class III effect, QTc prolongation, Torsades de Pointes), sedation, orthostatic hypotension, falls, rare massive CK elevation, and acute intermittent porphyria exacerbation. Typical SmPC contraindications: prolonged QT/severe arrhythmia, QT-prolonging co-therapy, acute CNS intoxication, coma, prior NMS, severe hypotension, prolactin-dependent tumors. Lab/clinical monitoring if ever prescribed by a specialist: baseline/follow-up ECG (QTc), K+/Mg2+/Ca2+, eGFR/creatinine, LFTs, HbA1c/glucose, lipids, prolactin, fall review.",
  "human_evidence_fr": "Preuves cliniques limitées et défavorables sur le long terme. Aucun grand ECR moderne contrôlé par placebo ne prouve de supériorité dans l'agitation démentielle : l'ECR en double aveugle tiapride vs melpérone (N=176 hospitalisés, 24 centres ; PMID 9065963) manque de bras placebo (réponse CGI 74,36 % dans les deux bras). La méta-analyse norvégienne de 2 essais de 4 semaines en EHPAD (N=96 ; PMID 1353014) est également sans placebo et limitée. Dans la psychose parkinsonienne, la méta-analyse en réseau 2024 (16 ECR, N=1 252 ; PMID 38412585) classe la clozapine #1 en efficacité et le melpérone uniquement premier sur le faible abandon pour effets indésirables (RR 1,02 ; IC95 % 0,20–5,24). À l'inverse, deux grandes cohortes allemandes (PMID 27475994, 29228107) objectivent une surmortalité significative chez les patients âgés déments.",
  "human_evidence_en": "Human efficacy evidence is outdated and lacks modern placebo-controlled dementia trials. The pivotal German multicenter double-blind RCT comparing tiapride versus melperone in hospitalized dementia agitation (N=176, 156 efficacy; PMID 9065963) lacked a placebo arm (identical 74.36% CGI response). A 1992 Norwegian nursing-home meta-analysis of two 4-week double-blind trials (N=96; PMID 1353014) also lacked placebo control and was small. In Parkinson's disease psychosis, a 2024 network meta-analysis (16 RCTs, N=1,252; PMID 38412585) ranked clozapine #1 for efficacy and melperone lowest only for adverse-effect dropouts (RR 1.02; 95% CI 0.20–5.24), consistent with an earlier negative efficacy report (Friedman 2012, PMID 22362330). Large German observational cohorts (PMID 27475994, 29228107) decisively document excess mortality in older adults with dementia.",
  "pk_liver_fr": "Absorption orale rapide, biodisponibilité ~60 % (effet de premier passage hépatique) et demi-vie courte (3–4 h per os, ~6 h IM) avec cinétique non linéaire dès 100 mg suggérant une saturation métabolique hépatique (PMID 7140807). Faible liaison protéique plasmatique. Surtout, le melpérone est un inhibiteur cliniquement pertinent du CYP2D6 : dans un suivi TDM (N=381 ; PMID 25940834), il augmente la venlafaxine dose-corrigée (0,79 vs 0,46 ng/mL/mg ; p<0,01) et effondre le ratio ODVEN/VEN (0,90 vs 2,39 ; p<0,01). Dans 10 hôpitaux psychiatriques allemands (N=27 396 cas ; PMID 32519194), c'était l'inhibiteur CYP le plus prescrit (n=2 504 ; 28,1 %), co-prescrit avec un médicament victime dans 51,0 % des cas (n=1 288). Prudence extrême en insuffisance hépatique ou polymédication (antidépresseurs, bêta-bloquants, rispéridone).",
  "pk_liver_en": "Rapidly absorbed orally with ~60% bioavailability (hepatic first-pass metabolism) and a short elimination half-life (~3–4 h oral; ~6 h IM); non-linear kinetics at 100 mg oral indicate potential saturation of hepatic clearance (PMID 7140807). Plasma protein binding is relatively low. Critically, melperone is a clinically relevant CYP2D6 inhibitor: in a TDM survey (N=381; PMID 25940834), median dose-adjusted venlafaxine rose from 0.46 to 0.79 ng/mL/mg (p<0.01) while the ODVEN/VEN metabolic ratio dropped from 2.39 to 0.90 (p<0.01). Across 10 German psychiatric hospitals (N=27,396 cases; PMID 32519194), melperone was the #1 prescribed CYP inhibitor (n=2,504; 28.1%), paired with a victim drug in 51.0% (n=1,288). High DDI risk with SSRIs, SNRIs, risperidone, and beta-blockers; caution in hepatic impairment.",
  "pmids": [
    "27475994",
    "29228107",
    "9065963",
    "1353014",
    "38412585",
    "25940834",
    "32519194",
    "1688972"
  ],
  "refs": [
    {
      "label": "Schmedt et al., Eur Neuropsychopharmacol 2016 (Mortality, N=137,713)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27475994/"
    },
    {
      "label": "Nerius et al., J Gerontol A Biol Sci Med Sci 2018 (Dementia LTC/Death)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29228107/"
    },
    {
      "label": "Gutzmann et al., Pharmacopsychiatry 1997 (RCT vs Tiapride, N=176)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9065963/"
    },
    {
      "label": "Srisurapanont et al., Gen Hosp Psychiatry 2024 (PDP NMA, N=1,252)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38412585/"
    },
    {
      "label": "Hefner et al., J Neural Transm 2015 (CYP2D6 Inhibition TDM)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25940834/"
    },
    {
      "label": "Hefner et al., J Neural Transm 2020 (Psychiatric CYP DDIs, N=27,396)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32519194/"
    }
  ]
}
```