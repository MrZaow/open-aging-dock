<!-- task_key=generics_red_team:fingolimod | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (incomplete draft; retain Tier 4 / `rx: true` on revision)

Fingolimod belongs at **Tier 4 (`rx: true`)**; `DOWNGRADE_TIER_2` and `DOWNGRADE_TIER_3` are clinically inappropriate. This staged entry is rejected **from publication as written** because an Rx immunomodulator card must not ship with unverified placeholders (`"memory, not verified"`, `"not verified here"`, `"confirm contraindications in the label"`) while omitting mandatory FDA/EMA contraindications, post-marketing hazards, monitoring schedules, and PK data.

### 1. Live PubMed Verification (All 4 PMIDs Valid)
Verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`:
- **PMID `20089952`** — *N Engl J Med* 2010 Feb 4 (FREEDOMS, NCT00289978): 24-month RRMS RCT (n=1,272 randomized; 1,033 completed). ARR **0.18** (0.5 mg), **0.16** (1.25 mg) vs **0.40** (placebo; P<0.001). Matches draft. (Minor omission: 3-month confirmed disability progression was reduced at 0.5 mg, HR 0.70, P=0.02.)
- **PMID `20089954`** — *N Engl J Med* 2010 Feb 4 (TRANSFORMS, NCT00340834): 12-month RRMS RCT vs IM interferon beta-1a (n=1,292; 1,153 completed). ARR **0.16** (0.5 mg), **0.20** (1.25 mg) vs **0.33** (interferon; P<0.001); no significant disability-progression difference. **Two fatal infections** at **1.25 mg** (disseminated primary varicella zoster; herpes simplex encephalitis). Matches draft.
- **PMID `24685276`** — *Lancet Neurol* 2014 Jun (FREEDOMS II, NCT00355134): 24-month RRMS RCT (n=1,083). ARR **0.21** (0.5 mg) vs **0.40** (placebo; P<0.0001); disability progression non-significant (HR 0.83, 95% CI 0.61–1.12, p=0.227). Listed trial adverse events match (lymphopenia 8% vs 0%, ALT 8% vs 2%, zoster 3% vs 1%, hypertension 9% vs 3%, first-dose bradycardia 1% vs <0.5%, 1st-degree AV block 5% vs 2%, BCC 3% vs 1%, macular edema 1% vs 1%). **Missing nuance:** on Nov 12, 2009, 1.25 mg patients were switched blindly to 0.5 mg after DSMB review.
- **PMID `26827074`** — *Lancet* 2016 Mar 12 (INFORMS, NCT00731692): PPMS RCT (n=970 randomized; efficacy set n=823). Primary endpoint **negative** (HR 0.95, 95% CI 0.80–1.12, p=0.544). **Missing nuance:** cohort 1 patients on 1.25 mg were switched to 0.5 mg after Nov 19, 2009 amendment.

**Longevity check:** No human aging or longevity clinical trials were identified (preclinical neuroinflammation/lysosomal/comorbidity studies only).

### 2. Framing & Dosing Audit
- **Pass:** Strict doctor-discussion framing; no personal dosing advice; trial regimens explicitly marked as observed, not recommended.
- **Fix required:** State in `dose_form_fr/en` that **1.25 mg** was switched down to **0.5 mg** mid-trial in FREEDOMS II and INFORMS and is not the standard approved adult dose.

### 3. Blocking Safety, Monitoring & PK Gaps (Replace Placeholders)
Based on FDA Gilenya prescribing information and EMA SmPC:
1. **Contraindications:** Recent (prior 6 months) MI, unstable angina, stroke, TIA, or decompensated/Class III–IV HF; Mobitz type II 2nd-degree or 3rd-degree AV block or sick sinus syndrome without a pacemaker; baseline QTc >=500 ms; Class Ia/III antiarrhythmics. EMA SmPC Section 4.3 also contraindicates **pregnancy / women of childbearing potential without effective contraception**, **severe hepatic impairment (Child-Pugh C)**, immunodeficiency syndrome, severe/chronic active infections (hepatitis, TB), active malignancies (except cutaneous BCC), and suspected/confirmed PML.
2. **Omitted major warnings:** **PML** (JC virus) and opportunistic infections (e.g., cryptococcal meningitis); **severe MS rebound/reactivation** after stopping; **teratogenicity/fetal risk** (effective contraception during therapy and **2 months** post-stop); reduced FEV1/DLCO; rare PRES.
3. **Monitoring & vaccination schedules:**
   - **First dose:** >=6-hour medical observation with baseline and 6-hour ECG plus hourly pulse/BP (extended if HR <45 bpm, nadir at 6 h, or new 2nd-degree+ AV block).
   - **Labs/exams:** CBC (infection vigilance during therapy and 2 months post-stop); transaminases and bilirubin (stop if severe liver injury confirmed); fundus/macula exam at **baseline and 3–4 months** (plus visual changes); baseline/periodic skin exams (BCC, melanoma).
   - **VZV / vaccines:** Verify VZV immunity pre-start (vaccinate and delay 1 month if antibody-negative); avoid live attenuated vaccines during therapy and for **2 months** post-stop.
4. **PK & liver (`pk_liver_fr/en`):** Apparent terminal half-life **6–9 days** (steady state 1–2 months; **~2-month washout**). Metabolized primarily via **CYP4F2** (minor CYP2D6/2E1/3A4/4F12). Mild/moderate hepatic impairment (Child-Pugh A/B): no dose adjustment. Severe (Child-Pugh C): increased systemic exposure (EMA: contraindicated; FDA: close monitoring).

### 4. Required Action
Replace all unverified caveats with the verified FDA/EMA details above, note the 1.25 mg switch, and re-submit at **Tier 4 (`rx: true`)**.