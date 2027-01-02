<!-- task_key=generics_red_team:medroxyprogesterone_acetate_depot | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — `medroxyprogesterone_acetate_depot` (proposed Tier 4, Rx)

**Decision: `REJECT` the current staged draft for factual/safety revision — keep Tier 4 classification, `rx: true`, and doctor-discussion framing upon re-staging.**

Tier 4 is appropriate: no human longevity/aging RCT exists, it is not an NIA Interventions Testing Program compound, and all clinical evidence concerns contraception/gynecology/oncology. Doctor-only framing is properly maintained (no personal dosing advice; 150 mg/mL IM q3m is framed as an observed ECHO trial regimen). However, multiple accuracy, completeness, and safety defects prevent publishing this draft as-is.

### 1. Live PMID Verification (`esummary.fcgi` + `efetch.fcgi`)
All 5 staged PMIDs resolve to real PubMed records:
- **PMID 38537944** (Roland et al., *BMJ*, 2024) — **Verified.** Injectable MPA: 9/18,061 (0.05%) cases vs 11/90,305 (0.01%) controls; OR 5.55 (95% CI 2.27–13.56), driven by prolonged use (>=1 yr).
- **PMID 40607241** (Erhardt-Ohren et al., *AJOG Glob Rep*, 2025) — **Verified, but FR text softened.** Abstract (32 items) confirms clear BMD loss with IM DMPA 150 mg, more common in younger women and antiretroviral users, and states bone health *"can be partially or completely restored"* after stopping. FR `"plutôt réversible"` understates incomplete-recovery risk vs EN `"partly or fully recoverable"` and the FDA boxed warning.
- **PMID 31204114** (ECHO Trial Consortium, *Lancet*, 2019; NCT02550067) — **Verified, staged summary defective.** Draft claims `"the abstract excerpt read here does not allow a conclusion on the comparison"`. That is inaccurate for the full PubMed abstract (7,829 randomised; 7,715 mITT), which reports:
  - DMPA-IM vs Cu-IUD: HR 1.04 (96% CI 0.82–1.33, p=0.72)
  - DMPA-IM vs LNG implant: HR 1.23 (96% CI 0.95–1.59, p=0.097)
  - Cu-IUD vs LNG implant: HR 1.18 (96% CI 0.91–1.53, p=0.19)
  - Interpretation: no substantial difference in HIV risk among methods evaluated; all were safe and highly effective.
- **PMID 26700034** (Samson et al., *Breast Cancer Res Treat*, 2016) — **Verified, outdated as sole source.** 5/6 small studies (2000–2015) showed no association. Omits newer UK nested case-control + meta-analysis evidence (Fitzpatrick et al., 2023, *PLOS Medicine*; PMID not fetched due to PubMed 429) reporting ~20–30% higher relative breast cancer risk (RR ~1.2–1.3) in current/recent progestogen-only contraceptive users including injectables, with low absolute excess risk in younger women.
- **PMID 10454658** (Bigrigg et al., *Br J Fam Plann*, 1999) — **Verified, misattributed lipid claim.** Abstract confirms *"no appreciable effects on blood pressure or thrombosis risk"*, menstrual disturbance, and weight gain (150 mg IM q12 calendar weeks), but contains **no mention of cholesterol, triglycerides, or lipids**. Citing it for unchanged lipids without reading the full text is unverified.

### 2. Missing Evidence & Regulatory Safety Updates
- **Newer meningioma meta-analysis omitted — PMID 43120169** (Perez-Chadid et al., *Acta Neurochir (Wien)*, 2026 Sep 11; verified live): 10 studies included (7 in primary synthesis); pooled OR 3.38 (95% CI 1.88–6.07; wide 95% PI 0.49–23.16), <=1 yr OR 1.69 (1.21–2.36), >1 yr OR 2.95 (2.08–4.19); high heterogeneity.
- **Regulatory actions missing:**
  - **FDA (Dec 2025):** Depo-Provera CI / Depo-SubQ Provera 104 label updated with meningioma Warning & Precaution (monitor neurological symptoms; discontinue if diagnosed).
  - **EMA PRAC:** High-dose MPA contraindicated in current or past meningioma; permanently stop if diagnosed for contraceptive/non-oncological use.

### 3. Critical Defects in `pk_liver`, Contraindications & Lab Monitoring
- **`pk_liver` left `"not verified"`:** Must incorporate established FDA Depo-Provera CI label data: peak levels 1–3 weeks, ~90–95% plasma protein bound, extensive hepatic metabolism (hydroxylation/conjugation), ~6-week apparent elimination half-life; hepatic-impairment PK not formally studied; **stop immediately for jaundice or acute liver dysfunction**.
- **FDA Boxed Warning omitted:** Significant BMD loss increasing with duration, may not be completely reversible, peak-bone-mass concern in adolescents/young adults; **avoid >2 years** unless other methods are inadequate.
- **Core contraindications omitted:** Active thrombophlebitis, current/past thromboembolic or cerebrovascular disease (tension with the uncontextualized 1999 `10454658` quote), known/suspected breast malignancy, significant liver disease, pregnancy, undiagnosed vaginal bleeding, hypersensitivity, and current/past meningioma (EU).
- **Monitoring gaps:** Add LFTs/bilirubin (hepatic safety), baseline/ongoing pregnancy and bleeding assessment, neurological symptom surveillance (headache, vision changes, seizures, weakness), vascular/thromboembolic signs, and weight/menstrual counseling alongside BMD, BP, lipids, glucose, and HIV-prevention counseling.

### 4. Required Fixes Before Re-Submission
1. Remove the unsupported cholesterol/triglyceride attribution to PMID 10454658.
2. Quote the full ECHO trial HRs, p-values, and non-significant conclusion (PMID 31204114).
3. Add PMID 43120169, FDA Dec 2025 / EMA meningioma updates, and updated breast cancer nuance (Fitzpatrick et al., 2023).
4. Replace `"not verified"` PK/liver text with FDA label PK, Boxed Warning (>2 yr), full contraindications, and LFT/neuro/pregnancy monitoring; align FR BMD wording (`"partiellement ou complètement réversible, parfois incomplète"`).
5. Confirm whether `category: "cells"` is intentional in the atlas taxonomy.