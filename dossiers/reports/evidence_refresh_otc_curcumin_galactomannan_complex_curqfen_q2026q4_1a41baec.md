<!-- task_key=evidence_refresh:otc:curcumin_galactomannan_complex_curqfen:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Living-Evidence Watch: Curcumin-Galactomannan Complex (CurQfen / CGM)

**Scope:** OTC | **Current Tier:** 3 | **Verdict:** CONFIRMED

### Search Method & Coverage
Because the pre-fetched PubMed call returned HTTP 429, a targeted live NCBI PubMed E-utilities search (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024–2026 was executed for `CurQfen`, `curcumagalactomannan`, `curcumagalactomannoside`, `curcumin-galactomannan`, `curcumin-galactomannoside`, and `FenuMat` + `curcumin`, alongside a focused 2025–2026 turmeric/curcumin DILI title screen and regulatory alert check (FDA, EFSA, TGA, ANSES, Health Canada, USP). All 8 baseline PMIDs (`39081970`, `33295851`, `34195017`, `33210408`, `30889454`, `27043120`, `36655498`, `39297606`) were confirmed live via `esummary.fcgi`.

### Newly Verified PubMed Evidence (2024–2026)
- **PMID `42364655` (Dec 2026, *Pharm Biol*, Akhtar N et al.):** USP DSAEL Expert Committee comprehensive review of turmeric/curcuminoid hepatotoxicity. Notes rare, typically idiosyncratic/immune-mediated liver injury with possible genetic susceptibility, onset usually after 1–4 months, generally resolving upon discontinuation (rare acute liver failure), while acknowledging numerous clinical trials show no organ toxicity. Recommends adding a cautionary liver-safety statement to USP turmeric and curcuminoid monographs.
- **PMID `42942913` (Oct 2026, *Nutrients*, Dardano DM et al.):** Review covering extraction, adulteration risks, and neuroprotective pathways. Identifies CurQfen alongside Theracurmin and Longvida as bioavailable formulations with preliminary human signals on memory and amyloid/tau markers in non-demented/MCI cohorts, while flagging poor absorption of unformulated curcumin and quality-control concerns.
- **PMID `42411087` (Jul 2026, *Curr Pharm Des*, Sivamaruthi BS et al.):** Narrative review of cognitive RCTs citing Longvida®, Theracurmin®, and CurQfen®. Highlights heterogeneity across formulations, doses, and durations, concluding that larger, standardized RCTs are still required to confirm efficacy and optimal dosing.
- **PMID `39469483` (2024, *Front Allergy*, `CTRI/2021/01/030355`):** 28-day, 3-arm, double-blind, placebo-controlled trial in mild allergic rhinitis comparing Immufen™ (turmeric + ashwagandha co-delivery, CQAB), standalone CGM, and placebo. CQAB significantly improved TNSS, sleep (BIS), fatigue, and mood (POMS-SF) versus both placebo and CGM (P < 0.05); thus it does not expand standalone CurQfen efficacy claims.
- **Adjacent platform RCT (not included in `new_pmids`, combination product):** **PMID `40667507`** (2025, *Front Pharmacol*, `CTRI/2021/12/038613`, n = 105 recruited / 94 completed, 28 days, 400 mg/day) evaluated an enhanced-bioavailability *Boswellia serrata* extract (`F-BSE`) and a curcumin–*Boswellia* FenuMat® co-delivery system (`C-BSE`) versus placebo in moderate spondylitis, reducing BASDAI, NDI, NLRP3, and IL-1β (`C-BSE` > `F-BSE`). Because it combines curcumin with *Boswellia*, it cannot upgrade standalone CurQfen.

### Regulatory & Safety Context
Class-level vigilance for oral turmeric/curcuminoid supplements intensified across jurisdictions, notably **Health Canada's final Summary Safety Review (September 2025)** mandating hepatotoxicity symptom warning labels on oral natural health products, consistent with earlier TGA (Aug 2023) and ANSES advisories and USP's Dec 2026 monograph recommendation (`42364655`). However, no CurQfen-specific hepatotoxicity cluster or regulatory withdrawal was identified, and CurQfen's 90-day prospective safety study in healthy volunteers (`34195017`) remains unrefuted by controlled trial data, while idiosyncratic risk remains captured by HLA-associated DILI (`39297606`).

### Tier Rationale
No large, independent, multi-center RCT of standalone CurQfen demonstrating hard clinical or aging endpoints was published in 2024–2026. Existing pilot/small single-center RCTs (`39081970`, `33295851`, `33210408`, `30889454`, `27043120`) plus the 2024–2026 reviews and class-level safety monitoring fully support maintaining **Tier 3**.

```json
{
  "new_pmids": [
    "42364655",
    "42942913",
    "42411087",
    "39469483"
  ]
}
```