<!-- task_key=evidence_refresh:otc:scallop_derived_purified_plasmalogen:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (2024–2026) — Scallop-Derived Purified Plasmalogen

**Verdict:** `CONFIRMED` at **Tier 3** (preliminary/exploratory human evidence; OTC).

Because the pre-fetched PubMed feed returned HTTP 429, live queries were executed directly against NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), PMC (`PMC13506472`), ClinicalTrials.gov API v2, and the OpenFDA food enforcement API. (Web search was rate-limited with HTTP 429, so external EFSA/FDA novel-food notice pages could not be separately retrieved.)

#### 1. New Human Clinical Evidence (2024–2026)
- **Fukuchi et al., 2026 — PMID `42656342`** (*Front Nutr* 13:1906996, epub 2026-08-12; `PMC13506472`; `UMIN000057985`): Randomized, double-blind, placebo-controlled 12-week trial in cognitively healthy Japanese adults aged ≥40 y with below-average baseline verbal memory. Of 168 screened and 68 randomized (1:1), 66 were analyzed (full analysis set) receiving **1 mg/day scallop-derived plasmalogens (sPls)** vs placebo. Primary outcome (standardized verbal memory on Cognitrax) favored sPls (estimated marginal mean difference `10.1`, 95% CI `0.4–19.9`, `p = 0.042`), with exploratory gains in selected attention-related domains. Plasma BDNF increased in both groups with **no significant between-group difference**. No adverse events or clinically meaningful safety concerns were reported (physical exams, urinalysis, liver/renal panels, glucose, lipids). **Limitations:** modest sample size (n=66), borderline lower CI bound (`0.4`), single-country cohort, and commercial affiliation (funded by B&S Corporation Co., Ltd.; co-authors include an executive officer/shareholder and employee of B&S Corporation plus an ORTHOMEDICO Inc. employee).
- **Pescatore, 2024 — PMID `39316546`** (*Altern Ther Health Med* 30:18–20): Open in-office pilot (n=30, 15/group, 90 days) comparing Hokkaido scallop oil plasmalogen (Daiwa Brain Health) against Prevagen (apoaequorin) without a placebo arm. Reported higher AMTS and SMMSE scores vs baseline and vs Prevagen; low methodological rigor limits inferential weight.
- **Contextual, non-identical formulations (noted for distinction):**
  - **Smith et al., 2025 — PMID `40083139`** (*Clin Transl Sci* 18:e70195; `PMC11906485`): Phase I randomized, double-blind, placebo-controlled SAD (10–100 mg/kg) and MAD (75 and 100 mg/kg/day) study of **PPI-1011**, a synthetic plasmalogen precursor developed for RCDP (distinct molecule and far higher dosing than 1 mg/day sPls). Mild GI adverse events occurred similarly in active and placebo oil arms; sustained serum `PlsEtn 16:0/22:6` elevation persisted beyond 14 days.
  - **Yamada et al., 2024 — PMID `39313395`** (*J Oleo Sci* 73:1319–1328): 16-week RCT (per-protocol n=123) of Ascidiacea (*Halocynthia roretzi*) plasmalogen (0.5 mg) combined with tuna-derived elastin (100 mg); not purified scallop plasmalogen monotherapy.

#### 2. New Preclinical Mechanistic Context
- **Zhai et al., 2024 — PMID `38272156`** (*Brain Res* 1828:148790): In an AD plus cerebral hypoperfusion mouse model, scallop-derived plasmalogen attenuated `pSTAT3/PIM1/NFATc1` signaling (independent of RAGE) and suppressed NLRP3 inflammasome activation.

#### 3. Ongoing Pipeline & Safety Monitoring
- **ClinicalTrials.gov (Orthomedico Inc.):** `NCT06907537` (completed 2025-12-22; sleep-improving RCT of plasmalogen-containing food) and `NCT06715475` (active, not recruiting; long-term consumption safety RCT of plasmalogen-containing food). Source species is unspecified in the registry titles.
- **Safety / Recalls:** OpenFDA food enforcement query for `plasmalogen` returned HTTP 404 (zero matching recall entries). No human hepatotoxicity, renal, or serious adverse-event signals emerged in PMID `42656342` or existing trials (`28259590`, `35721497`).

#### 4. Tier Rationale
While PMID `42656342` is a notable positive primary-endpoint RCT at the standard 1 mg/day dose, it remains a small (n=66), industry-affiliated Japanese study with a wide confidence interval (0.4–19.9) and no independent replication. The largest prior RCT (PMID `28259590`, n=276 completed, 24 weeks, mild AD/MCI) was null on primary and secondary outcomes in ITT analysis, and PMID `35721497` (n=40, 2 mg/day) showed borderline TMD change (`p = 0.07`). Taken together, evidence does not yet justify promotion to Tier 2; **Tier 3 is confirmed**.

```json
{
  "new_pmids": [
    "42656342",
    "39316546",
    "38272156",
    "40083139"
  ]
}
```