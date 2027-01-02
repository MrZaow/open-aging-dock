<!-- task_key=evidence_refresh:otc:heat_killed_lactiplantibacillus_pentosus_b240:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (2027 Q1 — 90-Day PubMed Watch)

**Verdict:** `CONFIRMED` at **Tier 2** (OTC postbiotic; *Lactiplantibacillus pentosus* b240 / ONRICb0240, formerly *Lactobacillus pentosus* b240).

#### 1. Search Scope & Pre-Fetch Discrepancy
The automated pre-fetch returned 0 hits because querying only the reclassified binomial (`Lactiplantibacillus pentosus b240`) misses legacy `Lactobacillus pentosus` and `ONRICb0240` records. A live expanded NCBI PubMed search across legacy/current taxonomy and strain aliases (`b240`, `b0240`, `ONRICb0240`, `ONRIC b0240`) retrieved **14 core records** (16 broad hits), plus a 2024–2027 heat-killed *L. pentosus* cross-check (7 hits, only 1 involving b240). All PMIDs below were verified live via NCBI `esummary.fcgi`/`efetch.fcgi`.

#### 2. New 2024–2026 PubMed Findings & Human RCT Check
- **No new human RCTs beyond `current_pmids`:** The sole 2024–2026 human RCT on heat-inactivated *L. pentosus* b240 is **PMID 42002984** (Liu A et al., *J Periodontol* 2026 Oct; epub 2026-04-19; `jRCTs031220449`), which is **already in `current_pmids`**.
  - *Nuance to retain in future copy checks:* In `n = 116` adults with mild gingival inflammation (no periodontitis) taking `b0240GC` gummies twice daily for 6 weeks, the primary endpoint reduction in bleeding on probing (BOP: 17.6 ± 8.4% vs 12.3 ± 8.6%, `p < 0.001`; placebo: 18.9 ± 8.5% vs 16.6 ± 10.1%, `p = 0.344`) reached significance in a sensitivity analysis excluding NSAID users, alongside lower Gingival Index (1.3 ± 0.4 vs 1.1 ± 0.6, `p = 0.001`, vs placebo 1.4 ± 0.4 vs 1.3 ± 0.6), with no apparent safety concerns.
- **No meta-analyses or systematic reviews** specifically evaluating strain b240 were found on PubMed.
- **Only new 2024–2026 b240 paper (preclinical/in silico):** **PMID 41425962** (Ye Z & Zhang Y, *Front Cell Infect Microbiol* 2025; epub 2025-12-04) — a bioinformatics re-analysis of the public murine lung microarray dataset `GSE43764` (48 arrays) suggesting oral *L. pentosus* B240 modulates pulmonary GSH–ROS/Nrf2 and macrophage–type I interferon responses during H1N1 challenge. Because this is secondary animal transcriptomic analysis rather than human clinical data, it does not alter Tier 2.

#### 3. Curated Baseline RCTs & Tier Calibration
Existing `current_pmids` already cover all core human trials and safety/mechanism pillars:
- **PMID 22947249** (Shinkai S et al., *Br J Nutr* 2013; corrigendum **PMID 27470085**, 2016): `n = 300` randomized / `280` completed elderly adults, 20 weeks (`2 × 10^9` or `2 × 10^10` cells/day); cumulative common cold incidence 47.3% (placebo), 34.8% (low-dose), 29.0% (high-dose), `P for trend = 0.012`; log-rank `P = 0.034`; SF-36 general health perception `P < 0.025`.
- **PMID 20796295** (Kotani Y et al., *Immun Ageing* 2010): `n = 80` elderly, 12 weeks (`4 × 10^9` cells/day); salivary SIgA secretion rate +20% vs week 0 by week 4.
- **PMID 24426193** (Shimizu K et al., *J Clin Biochem Nutr* 2014): `n = 57` analyzed low-fitness elderly adults, 12 weeks + resistance exercise; higher salivary SIgA vs placebo (`p < 0.05`).
- **PMID 24632732** (Kotani Y et al., *PLoS One* 2014): TLR2-dependent Peyer's patch dendritic cell IL-6/IgA mechanism.

Tier 2 remains well calibrated: replicated positive human RCTs across mucosal immunity, common cold incidence, and mild gingival inflammation exist, but evidence stays concentrated in Japanese cohorts with sponsor-linked trials and no independent systematic review/meta-analysis or large Western Phase 3 confirmation.

#### 4. Safety & Regulatory Check
- **PMID 21056609** (Szabo NJ et al., *Food Chem Toxicol* 2011): 91-day rat subchronic NOAEL for nonviable b240 was `2000 mg/kg/day` (highest dose tested; non-mutagenic, non-clastogenic).
- **PMID 42002984** (2026) reported no apparent safety concerns in human gingival postbiotic use.
- **EFSA / recalls:** *Lactiplantibacillus pentosus* remains listed on EFSA's Qualified Presumption of Safety (QPS) list (strain-level antimicrobial resistance verification still applies to viable food/feed strains). No recalls, FDA/EFSA safety alerts, or human bacteremia/adverse-event signals specific to heat-killed b240 were found.

#### 5. Added Supporting PMIDs (`new_pmids`)
- **41425962** (2025, *Front Cell Infect Microbiol*): secondary bioinformatics re-analysis of GSE43764 murine H1N1 microarray data.
- **23535544** (2013, *Sci Rep*): murine lethal influenza A(H1N1)pdm prophylaxis study (primary in vivo study behind transcriptomic data).
- **21095259** (2011, *Int Immunopharmacol*): murine influenza A/PR8/34 (H1N1) protection and anti-IFV IgA/IgG study.
- **21554343** (2011, *Lett Appl Microbiol*): murine *Streptococcus pneumoniae* pneumonia suppression study.

```json
{
  "new_pmids": [
    "41425962",
    "23535544",
    "21095259",
    "21554343"
  ]
}
```