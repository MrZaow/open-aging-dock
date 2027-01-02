<!-- task_key=evidence_refresh:otc:phospholipid_rich_herring_roe_oil_romega:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch — Phospholipid-Rich Herring Roe Oil (Romega)

**Verdict:** `CONFIRMED` at **Tier 3** (OTC).

#### Search Coverage & Limitation
The pre-fetcher encountered `HTTP 429` for 2024–2026 PubMed queries. Live queries were run directly against NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`) for herring roe oil/caviar, Romega, HRO350, HeROPA, and late-2026 omega-3 safety alerts (Aug 2026–Jan 2027), plus ClinicalTrials.gov API v2 (`NCT06125808`). Note: external web search was unavailable due to a transient quota limit (HTTP 429), so non-PubMed press releases or regulatory notices not yet indexed in PubMed or ClinicalTrials.gov could not be checked in this pass.

#### Human Clinical Evidence & Registry Status (Unchanged)
No new peer-reviewed human RCTs or meta-analyses specific to herring roe oil were indexed beyond the existing bibliography:
- **PMID `32378724`** (2020, *Acta Derm Venereol*; `NCT03359577`, n=64 plaque psoriasis, 26 wk DBPC) and its exploratory post hoc CBC biomarker analysis **PMID `42614141`** (2026, *Front Med*; n=60, reductions in SII, SIRI, PLR at week 26; Arctic Bioscience-affiliated) remain the main efficacy evidence.
- **PMID `27151222`** (2016, crossover RCT, n=32) shows higher acute 0–12 h plasma PC iAUC vs fish oil (p<0.01) but no significant difference after 2 weeks of daily dosing (p=0.422). **PMID `24886291`** (2014, pilot, n=21) and **PMID `40690043`** (2025, observational POAG cohort, 50 eyes, 3 mo) remain small/non-randomized.
- **HeROPA Phase 2b (`NCT06125808`, Arctic Bioscience):** Registry status is `COMPLETED` (actual enrollment n=521; primary completion 2024-10-07; last update 2025-03-25; HRO350 1,050 mg or 2,100 mg/d vs placebo; primary outcome PASI50 at week 26), but **`hasResults: false`**, and no peer-reviewed primary results paper is indexed on PubMed as of January 2, 2027.

#### Newly Verified PubMed Records Added (`new_pmids`)
1. **PMID `42707987`** (2026, entrez 2026-09-08, *Front Med (Lausanne)*, doi:10.3389/fmed.2026.1684328): *In vitro* study showing herring roe oil reduced IL-23 (macrophages) and IL-17 (T-cells), attenuated IL-17-induced S100A7 expression, and limited keratinocyte proliferation in fibroblast co-culture. Mechanistic only; authors FP and RG employed by Arctic Bioscience AS.
2. **PMID `41812728`** (2026 Apr, entrez 2026-03-11, *J Lipid Res*, doi:10.1016/j.jlr.2026.101016): *In vitro* LC-MS/MS study reporting herring roe phospholipids promoted specialized pro-resolving mediator (SPM) biosynthesis (dominantly resolvin E2 and E3; plus resolvin D2, protectin DX, and PCTR2 in macrophages). Mechanistic only; partially funded by and co-authored with Arctic Bioscience AS employees.
3. **PMID `42965921`** (2026 Oct 31, *Eur J Prev Cardiol*, doi:10.1093/eurjpc/zwag577): Class-level expert opinion published inside the 90-day watch window contextualizing **PMID `42517224`** (2026 Aug, 35 RCTs, n=114,592; high-CVD-risk + >1,500 mg/d EPA/DHA OR 1.43, 95% CI 1.14–1.79; ARD 0.8%, 0.40%–1.1%). Concludes intakes up to 1,500 mg/d (possibly 2,400 mg/d) in the general adult population do not meaningfully elevate AF risk.
4. **PMID `41016602`** (2025 Nov, *J Lipid Res*, doi:10.1016/j.jlr.2025.100913): Negative mouse replication study (30-day gavage, 1 mg/d DHA as sn-1 LPC-DHA, di-DHA-PC, or nonesterified DHA) showing systemic plasma DHA rose in all DHA groups with **no significant increase in brain DHA** in any region versus control or nonesterified DHA, tempering preclinical PL-DHA brain-targeting claims.

#### Safety & Regulatory Context
Existing **PMID `41542352`** (2026 Jan, *EFSA J*) retains the **1 g/day safe level of intake** for supplemental DHA alone (EPA/DHA ratio <0.3, which applies to DHA-dominant herring roe oil) across all chemical forms, including phospholipids, citing spontaneous bleeding as the critical effect. Combined with `42517224`/`42965921`, safety framing remains accurate with no new herring-roe-specific safety alerts.

#### Conclusion
Mechanistic psoriasis papers add biological plausibility but carry industry affiliation and do not raise human clinical certainty; null preclinical brain-DHA replication supports restraint. Keep **Tier 3** pending peer-reviewed publication of `NCT06125808` (HeROPA).

```json
{
  "new_pmids": [
    "42707987",
    "41812728",
    "42965921",
    "41016602"
  ]
}
```