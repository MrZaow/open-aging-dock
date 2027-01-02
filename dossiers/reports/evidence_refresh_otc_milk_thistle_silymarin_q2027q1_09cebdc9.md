<!-- task_key=evidence_refresh:otc:milk_thistle_silymarin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch — Milk Thistle (Silymarin) (`milk_thistle_silymarin`, OTC, Tier 2)

**Refresh Date:** 2027-01-02 (pre-fetched NCBI queries returned HTTP 429; live rate-limited NCBI E-utilities `esearch`/`esummary`/`efetch` succeeded across 2024–2026 RCTs, systematic reviews, meta-analyses, and safety records, alongside a regulatory search for FDA/EFSA alerts).

#### 1. Key New Human Evidence (2025–2026)

1. **Cochrane MASLD Review — PMID `40552569`** (Wang et al., *Cochrane Database Syst Rev*, Jun 2025; doi:10.1002/14651858.CD015524.pub2)
   - Included **17 RCTs (n = 2,069)** in adults with MASLD/MASH (follow-up 4–48 weeks; 9 monotherapy, 8 complex trials; search through 15 May 2024).
   - **Monotherapy vs placebo/no intervention:** may lower ALT (**MD −7.21 U/L**, 95% CI −10.62 to −3.80; 6 trials, n = 409; *very low-certainty*) and GGT (**MD −8.30 U/L**, 95% CI −12.43 to −4.17; 1 trial, n = 45; *very low-certainty*); AST not pooled due to heterogeneity (I² = 77%). Neither monotherapy nor complex lowered liver enzymes versus active comparators.
   - **Hard endpoints absent:** **0 trials** reported all-cause mortality or quality of life.
   - **Safety:** little to no difference in serious AEs for monotherapy vs placebo (Peto OR 1.55, 95% CI 0.26 to 9.28; 4 trials, n = 304; *low-certainty*) or complex vs active comparators (0 events; 3 trials, n = 920; *moderate-certainty*); non-serious AEs very uncertain (RR 1.29, 95% CI 0.88 to 1.89; *very low-certainty*).

2. **Chronic Liver Disease Meta-Analysis — PMID `43030311`** (Lee et al., *Nutrients*, Nov 2026; doi:10.3390/nu18213685)
   - **47 studies (37 RCTs, 10 non-randomized)** searched through 11 Jun 2026.
   - Placebo-controlled monotherapy RCTs confirmed **ALT MD −7.25 IU/L** (95% CI −11.60 to −2.89; 6 trials) and **AST MD −5.36 IU/L** (95% CI −8.45 to −2.27; 4 trials).
   - Exploratory meta-analysis of 3 placebo-controlled RCTs suggested reduced liver stiffness (**LSM MD −0.60 kPa**, 95% CI −1.04 to −0.16); authors note long-term histological/fibrosis RCTs remain needed.

3. **Liver Injury Subgroup Meta-Analysis — PMID `40221681`** (Shahsavari et al., *BMC Complement Med Ther*, Apr 2025; doi:10.1186/s12906-025-04886-y)
   - **55 RCTs (n = 3,545):** reductions in AST (SMD −0.670) and ALT (SMD −0.912); null on ALP (p = 0.159). Effects held in NAFLD and viral hepatitis, but were **non-significant in DILI, alcohol-related liver disease, and BMI ≥ 30**.

4. **Insulin Resistance Meta-Analysis — PMID `39855603`** (Yin et al., *Diabetes Res Clin Pract*, Feb 2025; doi:10.1016/j.diabres.2025.112008)
   - **6 RCTs (n = 673, low risk of bias):** borderline HOMA-IR reduction (**WMD −2.29**, 95% CI −4.55 to −0.03, p = 0.047) driven by T2DM subgroups (null in NAFLD), and null fasting insulin (p = 0.862). Complemented by a 2025 Bayesian NMA in T2DM (PMID `40439602`, 17 studies, n = 1,337) noting glycemic improvements requiring larger validation.

5. **Other 2025–2026 Signals:** An NAFLD meta-analysis (PMID `40738719`, 25 studies, n = 2,283) noted GI-driven adverse-effect excess (**RR 1.98**, 95% CI 1.11 to 3.54). A pilot exercise RCT (PMID `43158818`, n = 20 men, 14 days at 6 mg/kg/day) reported slightly smaller post-run CK rise (p = 0.046). A clinical toxicology review (PMID `43091916`, Nov 2026) reiterates distinguishing IV silibinin (amatoxin poisoning, observational) from oral OTC silymarin.

#### 2. Safety & Regulatory Watch
- **FDA / EFSA:** No new recalls, bans, or confirmed causal hepatotoxicity alerts identified for oral silymarin in 2024–2026.
- **Pharmacovigilance & PK:** A FAERS disproportionality study (2004–2021; PMID `43266191`) flagged a milk thistle–hepatic pain signal (ROR 14.2; O/E 3.25), though spontaneous reports cannot establish causality and are heavily confounded by indication. A rat MASH study (PMID `42892542`, Dec 2026) showed milk thistle raised **resmetirom** AUC0-t by 37% and cut oral clearance by 25%, reinforcing existing caution around hepatic drug interactions (already represented by human losartan PK PMID `19221727`).

#### 3. Verdict Rationale
**CONFIRMED at Tier 2.** The 2025 Cochrane review and Nov 2026 meta-analysis closely corroborate the existing evidence profile: modest, reproducible biochemical improvements (ALT/AST ~5–7 U/L) with acceptable short-term tolerability, low-to-very-low GRADE certainty, and **no mortality, QoL, or confirmed longevity-endpoint data**. Adding PMIDs `40552569`, `43030311`, `40221681`, and `39855603` updates the reference set without requiring a tier change.

```json
{
  "new_pmids": [
    "40552569",
    "43030311",
    "40221681",
    "39855603"
  ]
}
```