<!-- task_key=evidence_refresh:otc:delta_tocotrienol:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed review (`efetch.fcgi` / `esummary.fcgi`) of the 8 existing citations, the 7 pre-fetched 2024–2026 records, and targeted 2023–2026 RCT/review queries supports maintaining **Delta-Tocotrienol** at **Tier 3**. No new hard clinical endpoint Phase 3 trials, definitive pooled meta-analyses, or regulatory safety alerts (FDA/EFSA) justify reclassifying the tier.

### Existing Baseline (`current_pmids`)
Current evidence centers on surrogate-endpoint human RCTs of isolated/annatto δ-tocotrienol in NAFLD (PMIDs `35933083`, `32951743`, `29749323`, plus SR `36839192`), postmenopausal osteopenic bone-turnover markers (`29330573`), a lipid meta-analysis showing only HDL-C gains with high heterogeneity (`32951713`), Phase I PK/safety up to 1600 mg (`27278668`), and CYP4F2 metabolism (`34785321`).

### Key New Clinical Evidence & Why Tier 3 Holds
- **Liver / MASLD (null primary endpoint — mixed tocotrienols):** PMID `43072617` (Dec 2026, *Clin Nutr ESPEN*, NCT04704063) is the largest new multicenter double-blind RCT (n=170 noncirrhotic MASLD, 200 mg twice daily mixed tocotrienols vs placebo, 12 months). It **missed its primary endpoint** (≥30% relative MRI-PDFF reduction: 22.5% vs 13.6%; RR 1.30, 95% CI 0.95–1.77, p=0.134). Mean PDFF fell modestly (-3.05%, 95% CI -5.40% to -0.18%, p=0.036; exploratory), with similar metabolic markers and adverse events. Because it used mixed tocotrienols rather than pure δ-tocotrienol, it tempers enthusiasm for earlier single-center surrogate NAFLD trials without triggering a downgrade.
- **Direct δ-tocotrienol Phase II RCTs (2023, unindexed):** PMID `37646150` (Sep 2023, *Acta Oncol*, n=70 mCRC on FOLFOXIRI, δ-tocotrienol 300 mg three times daily vs placebo for up to 2 years) missed its primary endpoint (time to hospitalization/death HR 0.70, 95% CI 0.36–1.36), showed fewer oxaliplatin dose reductions (47% vs 71%, p=0.047), and maintained manageable toxicity. Open-label breast cancer trial `37225860` (May 2023, *Sci Rep*, n=80) likewise found no difference in response rate or serious adverse events.
- **Systematic & Narrative Reviews (2024–2026):**
  - `38916919` (Feb 2025, *Nutr Rev*, PROSPERO CRD42020204070): SR of 30 palm tocotrienol-rich fraction (TRF) RCTs (n=2,646; search cutoff Dec 2022) reporting anti-inflammatory/antioxidant promise while emphasizing unstandardized dosing and formulations.
  - `38948984` (Jun 2024, *J Pak Med Assoc*, pre-fetched): qualitative PRISMA SR comparing tocotrienol vs tocopherol in atherosclerotic CVD (26 eligible, 5 detailed; search cutoff Jan 2023), noting CRP/MDA/GGT reductions, δ-tocotrienol miRNA modulation, and consistent safety.
  - `42565029` (Sep 2026, *Int J Cardiol Cardiovasc Risk Prev*, pre-fetched): narrative review of palm TRF in T2DM/CVD reiterating the need for powered CV outcome RCTs.
- **Adjunctive Palm TRF RCTs (not pure δ-tocotrienol):** `42579941` (Sep 2026, *Nutr Res*, n=150, 50–400 mg/d × 2 mo) enhanced influenza vaccine antibody and IFN-γ responses; `40553171` (Jun 2025, *Eur J Nutr*, n=50 RA, 400 mg/d × 6 mo) reduced DAS28 without reported side effects.

### Excluded Pre-Fetched Records (Preclinical / Off-Target)
`43250591` (in silico TB docking), `42386957` (mouse radiation survival scoping review), `42080374` (synthetic δ-TT analog GAA-4OH in murine MASLD), `41599900` (rodent CRC scoping review), and `40932870` (preclinical melanoma review) do not alter human clinical tiering.

### Safety & Formulation Caveat
No new FDA/EFSA safety alerts, recalls, or hepatotoxicity signals were identified. Long-term tolerability in oncology and MASLD RCTs appears acceptable, though human evidence frequently conflates palm TRF / mixed tocotrienols with annatto-derived δ-tocotrienol; future atlas updates should preserve that distinction and watch for completed isolated δ-tocotrienol outcome trials.

```json
{
  "new_pmids": [
    "43072617",
    "38916919",
    "38948984",
    "37646150"
  ]
}
```