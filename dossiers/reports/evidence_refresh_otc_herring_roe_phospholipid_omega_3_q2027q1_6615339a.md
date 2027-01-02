<!-- task_key=evidence_refresh:otc:herring_roe_phospholipid_omega_3:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch: Herring Roe Phospholipid Omega-3 (`otc`, Tier 3)

#### Search & Verification Summary
Because the pre-fetched PubMed payload returned `HTTP Error 429: Too Many Requests`, direct rate-limited NCBI E-utilities queries (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), ClinicalTrials.gov v2 API lookups, and openFDA Food Enforcement checks were executed for 2024–2027. Note: live web search returned HTTP 429 quota exhaustion during this run, so non-PubMed/non-API regulatory pages (e.g., EFSA) were not separately scraped.

#### Current Baseline Check
All 8 existing `current_pmids` (`27151222`, `24886291`, `32378724`, `37744329`, `42614141`, `34612056`, `42016086`, `31644217`) were verified via `esummary.fcgi`. Notably, `42614141` (2026, *Front Med (Lausanne)*) already captures the exploratory post hoc analysis of `NCT03359577` (N = 64; n = 60 with baseline CBCs) reporting reductions in SII, SIRI, and PLR at week 26 in mild-to-moderate psoriasis.

#### Newly Identified Verified PubMed Evidence (Not in `current_pmids`)
- **PMID `40690043`** — *Int Ophthalmol* (2025 Jul; DOI: `10.1007/s10792-025-03693-1`). Preliminary 3-month, single-center observational evaluation in 50 eyes of IOP-controlled primary open-angle glaucoma (POAG) patients (1 capsule/day herring caviar oil phospholipid-rich omega-3, n = 19, vs control, n = 31). Visual field median deviation improved (`p = 0.01`), with borderline changes in PSD (`p = 0.08`) and IOP (`p = 0.07`) and no reported adverse events. Too small and non-randomized to change tier.
- **PMID `41812728`** — *J Lipid Res* (2026 Apr; DOI: `10.1016/j.jlr.2026.101016`). In vitro study showing herring roe phospholipids promoted specialized pro-resolving mediator (SPM) biosynthesis (resolvin E2, E3, D2; protectin DX; PCTR2) in human monocyte-derived macrophages and IL-17A-stimulated keratinocyte/fibroblast cocultures. Mechanistic support only.
- **PMID `42707987`** — *Front Med (Lausanne)* (2026; DOI: `10.3389/fmed.2026.1684328`). In vitro study showing herring roe oil reduced IL-23 and IL-17 secretion in primary human macrophages/T-cells, attenuated IL-17-induced S100A7 expression, and limited keratinocyte proliferation in fibroblast coculture. Mechanistic support only.
- **PMID `42517224`** — *Circ Arrhythm Electrophysiol* (2026 Aug; DOI: `10.1161/CIRCEP.125.014785`). Class-level updated meta-analysis of 35 omega-3 RCTs (37 datasets; n = 114,592; >=500 mg/d EPA/DHA, >=12 months, age >=50 y) assessing new-onset atrial fibrillation (AF), updating `34612056`. Only high-CV-risk patients taking >1,500 mg/d EPA/DHA showed a significant increase (OR 1.43, 95% CI 1.14–1.79; ARD 0.8%, 0.40%–1.1%). No statistically significant risk increase was seen in high risk/low dose (OR 1.07), low risk/low dose (OR 1.06), or low risk/high dose (OR 1.03).

#### Trials & Safety Status
- **ClinicalTrials.gov v2**: `NCT06125808` (Phase 2 HeROPA study of HRO350 in mild-to-moderate psoriasis) is marked `COMPLETED` (last update `2025-03-21`), with `hasResults: false` and no peer-reviewed primary results indexed in PubMed yet.
- **openFDA Food Enforcement**: No recall or enforcement entries matched `"herring roe"`, `"HRO350"`, or `"Romega"` (HTTP 404 = 0 hits).

#### Verdict Rationale: `CONFIRMED` (Tier 3)
No new human RCT demonstrating clinical longevity or hard aging endpoints for herring roe phospholipid omega-3 was published, and no new recall or class-level safety signal contradicts existing Tier 3 positioning. The new herring-roe studies are preliminary observational or cellular/mechanistic, while `42517224` refines class-level AF risk stratification to high-CV-risk individuals using >1,500 mg/d EPA/DHA. Revisit once peer-reviewed results from `NCT06125808` (HeROPA) are published.

```json
{
  "new_pmids": [
    "40690043",
    "41812728",
    "42707987",
    "42517224"
  ]
}
```