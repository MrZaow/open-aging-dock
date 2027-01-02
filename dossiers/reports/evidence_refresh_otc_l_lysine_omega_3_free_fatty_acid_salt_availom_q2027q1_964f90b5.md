<!-- task_key=evidence_refresh:otc:l_lysine_omega_3_free_fatty_acid_salt_availom:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Scope & Status
The pre-fetched 2024–2026 PubMed query encountered HTTP 429; targeted live queries were therefore executed via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) alongside ClinicalTrials.gov API v2 on 2027-01-02. All 8 `current_pmids` (`33360684`, `39781273`, `37686880`, `32114706`, `34612056`, `38742535`, `30661148`, `42016086`) were verified. No new safety alerts or withdrawals specific to AvailOm® were identified.

### Formulation-Specific Evidence (`AvailOm®` / ω-3 L-Lysine Salt)
- **No new standalone clinical-outcome RCTs (2024–2026):** `AvailOm[All Fields]` returns only 3 PubMed records total: the already-cited fasting 3-way crossover PK study (`39781273`, DRKS00029183; n=21 healthy adults, 9.33×/8.09× higher 0–12 h/0–24 h EPA+DHA AUC vs ethyl ester and 1.57×/1.44× vs triglyceride), the already-cited knee-pain RCT (`37686880`), and an older preclinical mouse resistance-artery study (`35624759`, Apr 2022).
- **New synbiotic RCT — PMID `38732601` (Apr 2024, *Nutrients*):** 28-day double-blind parallel RCT in healthy adults (n=72) comparing `SynΩ3` (250 mg EPA+DHA lysine salts + 2 billion CFU *Bacillus megaterium* DSM 32963; n=23), placebo (n=24), and fish oil (300 mg EPA+DHA; n=25). `SynΩ3` significantly raised circulating SPM precursors (18-HEPE + 5-HEPE) versus placebo/fish oil; Omega-3 Index rose slightly in both active arms. Confounded by the probiotic co-intervention, so it cannot isolate the lysine salt effect.
- **New ex vivo / preclinical work — PMID `42712478` (2026, *Front Immunol*):** *B. megaterium* DSM 32963 / ω-3 PUFA lysine salt synbiotic attenuated pro-inflammatory cytokines and promoted a pro-resolving macrophage profile in ex vivo colon biopsies from ulcerative colitis patients and healthy subjects. Additional mechanistic publications (`40491918`, 2025 murine arthritis; `39997730`, Feb 2025 dynamic human gut model) remain preclinical/in vitro.
- **Trial registry watch (`NCT06150261`):** Helse Stavanger HF trial of AvailOm (5 capsules/day vs placebo, est. n=100, clinical and biological markers of healthy ageing; started Dec 2023, est. completion Aug 2025) currently holds status `UNKNOWN` with no posted results.

### Class-Level EPA/DHA Efficacy & Safety Updates (2026)
- **Atrial fibrillation — PMID `42517224` (Aug 2026, *Circ Arrhythm Electrophysiol*):** Expanded meta-analysis of 35 RCTs (37 datasets; n=114,592; ≥500 mg/d EPA/DHA, ≥12 months, age ≥50 y), substantially enlarging the 2021 *Circulation* review (`34612056`). New-onset AF risk increased significantly **only** in high-CVD-risk patients on high-dose EPA/DHA (>1500 mg/d): pooled OR 1.43 (95% CI 1.14–1.79; absolute risk difference 0.8%, 0.40%–1.1%). Other strata were non-significant (high risk/low dose OR 1.07; low risk/low dose OR 1.06; low risk/high dose OR 1.03). Note: because fasting Lys-FFA increases acute bioavailability per mg, high-CVD-risk users should account for effective systemic EPA/DHA exposure.
- **MACE neutrality — PMID `42144851` (Jun 2026, *Pharmacol Res Perspect*):** Meta-analysis of 25 RCTs (n=25,578; literature window Jan 2010–Dec 2021) found no significant reduction in MACE (effect estimate 0.042 ± 0.0499, 95% CI [-0.055, 0.140], p=0.396) or AF/POAF (-0.198 ± 0.1498, 95% CI [-0.491, 0.096], p=0.187) with moderate-dose combined EPA+DHA in established CVD.
- **Molecular-form kinetics — PMID `43216306` (Dec 2026, *Food Chem*, review):** Notes that EPA molecular forms (TAG, PL, EE, FFA) differ mainly in digestion and early systemic exposure before converging via enterocyte re-esterification and lipoprotein transport, leaving habitual-intake mediator advantages uncertain.

### Verdict Rationale
**CONFIRMED at Tier 3.** AvailOm® has solid acute human PK superiority under fasting conditions, supportive but confounded synbiotic SPM data (`38732601`), and an overdue healthy-aging RCT (`NCT06150261`). The 2026 EPA/DHA meta-analyses refine AF risk stratification and reinforce MACE neutrality without justifying a tier change.

```json
{
  "new_pmids": [
    "38732601",
    "42517224",
    "42144851",
    "42712478"
  ]
}
```