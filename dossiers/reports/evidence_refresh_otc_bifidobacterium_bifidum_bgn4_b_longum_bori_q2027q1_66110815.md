<!-- task_key=evidence_refresh:otc:bifidobacterium_bifidum_bgn4_b_longum_bori:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (2024–2026)

- **Scope & Tier**: OTC probiotic strain pair — *Bifidobacterium bifidum* BGN4 & *Bifidobacterium longum* BORI — **Tier 3 confirmed**.
- **Search Verification**: Because the pre-fetched PubMed feed returned HTTP 429, NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) were queried directly on 2027-01-02 across 2024–2027 publication and Entrez dates, alongside targeted web searches for regulatory/safety notices. All 8 `current_pmids` were verified live.

### Newly Indexed Human RCTs, Meta-Analyses & Safety Alerts

- **New human RCTs (not already tracked)**: **None.** The only 2024–2026 human RCT identified on PubMed is **PMID 42116047** (*Nutr Metab (Lond)*, May 2026; KCT0010817, registered July 28, 2025), which is **already in `current_pmids`**.
- **New meta-analyses (not already tracked)**: **None.** **PMID 40752774** (*Ageing Res Rev*, Sep 2025; PROSPERO CRD42023460809; 18 studies, 1,195 patients) is already tracked and evaluates the broader *Bifidobacterium* genus (MMSE WMD = 2.26, 95% CI 1.69–2.83, p = 0.049 vs placebo; <70 y subgroup WMD = 2.81) rather than BGN4+BORI exclusively.
- **Safety / regulatory alerts**: **None.** No bacteremia, sepsis, toxicity reports, recalls, or adverse FDA/EFSA safety alerts linked to BGN4 or BORI were found in 2024–2026 PubMed records or regulatory searches. **PMID 29747442** (*Int J Mol Sci*, 2018) remains unchallenged (no hemolysis, mucin degradation, ammonia, or histamine/tyramine/cadaverine; non-transferable intrinsic gentamicin resistance in BGN4 [CP001361.1] and chromosomal `tet(W)` in BORI).

### Key Existing Clinical Evidence (Verified)

- **Healthy older adults (PMID 32300799, 2021; companion PMID 37150125, 2023)**: Single multicenter double-blind RCT (n = 63, ≥65 y, 12 weeks) showing improved mental flexibility, stress score, and serum BDNF (p < 0.05), alongside indole-3-propionic acid (IPA)-linked neuroprotective pathways. No independent replication RCT in older adults has been published since.
- **Excess adiposity (PMID 42116047, May 2026)**: 8-week RCT of *B. bifidum* BGN4 alone (9 × 10⁹ CFU/day; 60 enrolled, 58 completed). **Null** on BMI, body fat percentage, and the primary outcome (hs-CRP). Significant secondary reductions in serum zonulin (−1.61 ± 2.69 ng/mL), TNF-α (−0.17 ± 0.26 pg/mL), and fasting insulin (−3.52 ± 10.25 μIU/mL), with no adverse effects on liver enzymes, blood pressure, or GI symptoms.
- **Hemodialysis cohort (PMID 34974660, 2022)**: Small open-label/pilot study (n = 22, 3 months, 2.0 × 10¹⁰ CFU twice daily) showing higher fecal SCFAs and CD4+CD25+ Tregs (3.5% vs 8.6%) and lower CD14+CD16+ monocytes (310 vs 194/mm²), calprotectin, and LPS-stimulated IL-6.

### New Preclinical Studies Added (`new_pmids`)

Two late-2026 direct in vivo mammalian studies of *B. bifidum* BGN4 are added strictly for mechanistic watch completeness (neither alters Tier 3):
- **PMID 43064882** (*Daru*, Nov 2026): High-fat-diet MAFLD mouse model and hepatocyte assays — BGN4 elevated intestinal 6-hydroxynicotinic acid and alleviated oxidative stress/ferroptosis via the Nrf2/SREBP1/CYP2E1 axis.
- **PMID 42183993** (*Probiotics Antimicrob Proteins*, Sep 2026): Cyclophosphamide-induced immunosuppressed mice and in vitro assays — BGN4 enhanced NK cell/macrophage activation (MAPK/NF-κB) and attenuated leukopenia and spleen/thymus reductions.

*Screened and excluded from `new_pmids`*: **PMID 37723650** (Jan 2024, in vitro LO2 hepatocyte fractions), **PMID 42183943** (May 2026, agmatine-only metabolite follow-up), and **PMID 42682915** (Sep 2026, *Tenebrio molitor* mealworm feed study).

### Verdict Rationale

**CONFIRMED (Tier 3).** Evidence remains encouraging for strain-specific gut–brain and barrier/inflammatory biomarkers, with benign safety, yet falls short of Tier 2 due to lack of an independent replication RCT in healthy older adults and the null primary hs-CRP endpoint in the May 2026 BGN4 trial.

```json
{
  "new_pmids": [
    "43064882",
    "42183993"
  ]
}
```