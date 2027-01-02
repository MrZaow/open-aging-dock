<!-- task_key=evidence_refresh:otc:calanus_finmarchicus_wax_ester_omega_3_oil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched PubMed feed returned HTTP 429, NCBI E-utilities (`esearch`, `esummary`, `efetch`) were queried directly with polite pacing across 2023–2027 publications and all-time clinical-trial/meta-analysis records (`calanus`), supplemented by targeted regulatory and clinical web searches. **No independent meta-analysis, hard-endpoint aging/cardiovascular RCT, or safety alert** was found that warrants revising Tier 3.

### Status of Already-Tracked 2025–2026 Evidence
Two pivotal recent trials are already included in `current_pmids` and anchor the current Tier 3 assessment:
- **PMID 40278260** (*Mar Drugs*, Mar 2025, DOI `10.3390/md23040139`; n = 266, 12-week double-blind RCT, partially funded by Zooca): In obese adults with insulin resistance, `HOMA` index showed a baseline-severity interaction (p = 0.011). Post hoc analysis favored 2 g/day + lifestyle intervention (EMM -0.19, 95% CI -0.80 to 0.41, p = 0.021), and secondary analysis favored 4 g/day in mild IR (`HOMA` 2.5–5.0; EMM -0.76, 95% CI -1.53 to 0.03, p = 0.043).
- **PMID 43261149** (*Front Nutr*, 2026, DOI `10.3389/fnut.2026.1926124`; NCT02908828 post-hoc NMR analysis, n = 58 normolipidemic adults, 6 months at 2 g/day; Calanus AS funded protocol/capsules): **No between-group effect** on plasma lipid fractions or subfractions (triglycerides -6.22 [-13.4 to 25.9] mg/dL, total cholesterol 0.97 [-10.9 to 9.0] mg/dL, ApoB 0.70 [-5.0 to 3.7] mg/dL).

### Newly Verified PubMed Additions (`new_pmids`)
- **PMID 41002980** (*Metabolites*, Sep 2025, DOI `10.3390/metabo15090596`; partially Zooca-funded): New **single-arm, uncontrolled** 12-week pilot in 20 obese prediabetic women given 4 g/day Calanus oil (276 mg EPA + 256 mg DHA). Reported improved diastolic function (`E/A` ratio, p = 0.023), Met-S score and TyG-WHtR (p < 0.001 each), and lower diastolic BP and resting heart rate (p = 0.047), with no change in PWV or systolic BP. Lack of a placebo group precludes causal upgrading.
- **PMID 35990804** (*Clin Interv Aging*, 2022, DOI `10.2147/CIA.S368079`): Missing older RCT in 55 healthy women aged 65–80 undergoing 16 weeks of exercise (Calanus oil n = 28 vs placebo n = 27). Short-term episodic memory (`POBAV`) improved with exercise with **no added benefit** from Calanus oil, and BDNF was unchanged in both groups.
- **PMID 32708396** (*Nutrients*, 2020, DOI `10.3390/nu12072139`): Missing 12-week pilot RCT (n = 134 untrained adults, mean age 59.4 yr; capsules supplied by Calanus AS without design/analysis role). Fat-mass loss was highest with exercise + 2 g/day Calanus oil (-1.70 ± 2.45 kg, p < 0.001) and exercise + dietary counseling (-1.41 ± 2.13 kg, p = 0.008); glucose and blood-lipid markers were unchanged across all groups.
- **PMID 34836079** (*Nutrients*, 2021, DOI `10.3390/nu13113824`): Subset analysis of the same 12-week exercise RCT reporting greater `SIRT1` activity increases vs control in EXCO (p = 0.003) and EXDC (p = 0.010), and `SIRT3` increases across all exercise arms (EX p = 0.007, EXDC p < 0.001, EXCO p = 0.004), with less pronounced `SIRT5` differences.

### Safety & Regulatory Watch
- **No safety alerts, recalls, or bans** were identified through 2026.
- **EU Novel Food Update — Commission Implementing Regulation (EU) 2025/1513** (adopted 28 Jul 2025, published 29 Jul 2025, effective 18 Aug 2025; amending EU 2017/2470, previously updated via EU 2022/966) raised adult (14+ yr) maximum daily supplement intake to **3.1 g/day** (up from 2.3 g/day; astaxanthin esters ≤0.25%), with caps of 2.2 g/day (10–13 yr), 0.9 g/day (3–9 yr), exclusion under 3 yr, and mandatory labelling against same-day use of other astaxanthin supplements. Note for future copy review: the 4 g/day research dose used in `40278260` and `41002980` exceeds the updated 3.1 g/day EU supplement cap.

### Evidence Gaps & Rationale for Tier 3
Clinical evidence remains limited to modest-scale surrogate-endpoint studies, frequent manufacturer funding/capsule supply, mixed null findings (normolipidemic lipids, VO2max, cognition/BDNF), and no independent pooled meta-analysis. Tier 3 remains appropriate pending placebo-controlled replication of diastolic/metabolic endpoints and independent hard-outcome trials.

```json
{
  "new_pmids": [
    "41002980",
    "35990804",
    "32708396",
    "34836079"
  ]
}
```