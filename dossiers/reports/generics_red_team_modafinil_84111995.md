<!-- task_key=generics_red_team:modafinil | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: REJECT (Retain Tier 4; Revise Before Publishing)

**Scope note:** Tier 4 (`rx: true`) is clinically appropriate (do **not** promote to Tier 2 or Tier 3), doctor-discussion framing is sound (no personal dosing advice), and **all 6 staged PMIDs are valid** against live NCBI PubMed. Rejection is required because a draft `"unverified memory"` placeholder remains in `pk_liver`, major prescription safety warnings/contraindications are missing, and several prose/trial-context inaccuracies need correction.

---

### 1. Live NCBI PubMed Verification of Staged PMIDs (6/6 Valid)

| PMID | Verification | Notes / Nuances |
| :--- | :--- | :--- |
| **20671626** (Med Sci Monit, 2010) | Verified | Narcolepsy meta-analysis: 9 trials, 1,054 patients; ESS WMD −2.73 (−3.39 to −2.08); no cataplexy benefit; more nausea. Accurate. |
| **26846828** (Eur Respir J, 2016) | Verified (minor gap) | 10 trials, 1,466 res-OSA patients; AEs tripled, withdrawals doubled, no rise in serious AEs; EMA 2011 removal confirmed. **Gap:** pools **modafinil or armodafinil**, not modafinil alone. |
| **31433334** (J Clin Psychopharmacol, 2019) | Verified (translation & scope error) | 19 single-dose trials, overall `g = 0.10` (0.05–0.15, P < 0.001). **Errors:** (1) `"no significant moderation was found for modafinil dose (100 mg vs 200 mg)"` is mistranslated as `"sans différence de modération"` / `"no moderation difference"`; (2) sample included **both psychiatric and nonpsychiatric** non-sleep-deprived adults, not only healthy adults. |
| **32709551** (Eur Neuropsychopharmacol, 2020) | Verified | k=14 modafinil studies in healthy non-sleep-deprived adults; SMD = 0.12 (p = 0.01); memory updating SMD = 0.28; cognitive enhancement evidence judged unsupported. Accurate. |
| **38988104** (Brain Behav, 2024) | Verified | 7 MS-fatigue studies; MFIS MD −4.42, ESS MD −0.87; AEs RR 1.30 (1.03–1.66); higher-quality evidence needed. Accurate. |
| **15753235** (Hypertension, 2005) | Verified (missing context) | Crossover RCT, **n = 12** healthy adults, **single 400 mg dose**: HR +9.2 bpm, SBP +7.3 mmHg, DBP +5.3 mmHg, orthostatic plasma norepinephrine +42%, urine norepinephrine +33%, urine epinephrine +81%. **Gap:** staged text omits the `400 mg` dose and `n = 12`, skewing interpretation vs 100–200 mg. |

---

### 2. Blocking Safety, PK, Contraindication & Monitoring Omissions

1. **Draft placeholder in `pk_liver_fr/en`:** Publishing `"(memory, unverified: hepatic metabolism, adjustment in liver impairment)"` is unacceptable for an Rx Tier 4 entry. Verified data (**PMID 12537513**, *Clin Pharmacokinet* 2003; **PMID 31951804**, *Subst Abus* 2020): mainly hepatic metabolism (amide hydrolysis + minor CYP pathways) to inactive acid/sulfone metabolites, renal excretion (`<10%` unchanged), t½ ~12–15 h, slowed clearance in hepatic/renal impairment and older adults. FDA label reduces dose by **50% in severe hepatic impairment**.
2. **CYP3A4 induction & contraceptive failure:** Modafinil induces CYP3A4 (plus CYP2C19 inhibition), reducing ethinylestradiol and triazolam exposure (**PMID 12537513**; note variable plasma EV CYP3A mRNA response in **PMID 43154806**). FDA label advises **non-hormonal/backup contraception during treatment and for 1 month after stopping**.
3. **Pregnancy / teratogenicity signal:** 14-year prospective Pregnancy Exposure Registry (**PMID 41070135**, *Neurol Clin Pract* 2025) reported major congenital malformations in **13.1% (18/137; 95% CI 8.0–20.0%)** of prospective live births (**13.7%** after 1st-trimester exposure) vs **3%** MACDP baseline. Combined with contraceptive interaction, this omission is high-risk.
4. **Severe cutaneous reactions (SJS/TEN/DRESS) & pediatric ban:** Reported severe rashes including Stevens-Johnson syndrome (**PMID 31951804**; FDA/EMA warnings: stop immediately at first sign of rash; not approved in children).
5. **Psychiatric & cardiovascular contraindications:** EMA Article 31 review (2010–2011) restricts EU use to narcolepsy and **contraindicates uncontrolled moderate-to-severe hypertension and cardiac arrhythmias** (arrhythmic trigger risk reviewed in **PMID 42456408**). Psychiatric destabilization/mania warning needed (FDA/EMA; off-label mania/suicide-attempt case **PMID 42997657**).
6. **Updated 2026 OSA/SWSD meta-analysis context (optional enhancement):** **PMID 42468246** (*Sleep Med* 2026; 9 RCTs, n = 1,265) found continuous ESS in OSA non-significant (low certainty), MWT MD 2.95 min, discontinuation RR 2.50, insomnia RR 4.64, anxiety RR 3.08, nausea RR 2.57, headache RR 1.38.
7. **Clinical & lab monitoring to discuss with physician:** Baseline/follow-up BP, HR, ECG/cardiac history, psychiatric screening, pregnancy/contraception status, CYP3A4/CYP2C19 drug review, and renal/hepatic function labs (`AST/ALT`, creatinine/eGFR) when clinically indicated or impaired.

---

### 3. Required Fixes Before Approval

- Replace `pk_liver_fr/en` unverified note using **PMID 12537513** (and **PMID 31951804**) + FDA severe hepatic impairment note + lab/clinical monitoring checklist.
- Add CYP3A4/hormonal contraceptive warning (1-month post-stop backup), pregnancy MCM signal (**PMID 41070135**), SJS/TEN/DRESS + pediatric non-approval, psychiatric mania/suicidality warning, and EMA HTN/arrhythmia contraindications to `safety_fr/en`.
- Fix `"différence de modération"` / `"moderation difference"` wording in `dose_form_fr/en`, note psychiatric + nonpsychiatric mix in **PMID 31433334**, note armodafinil pooling in **PMID 26846828**, and specify `400 mg, n = 12` for **PMID 15753235**.
- Keep **Tier 4** and strict physician-discussion framing.