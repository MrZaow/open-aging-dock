<!-- task_key=evidence_refresh:otc:alpha_hydroxyisocaproic_acid_hica:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Verdict: CONFIRMED (Tier 3)

**Watch Date:** 2027-01-02 (2024–2026 publication window)  
**Sources Checked:** Because the pre-fetch hit NCBI HTTP 429, live lookups were completed via NCBI PubMed E-utilities (`esearch.fcgi` / `esummary.fcgi`), Europe PMC REST API (titles, abstracts, and core metadata), ClinicalTrials.gov API v2, and openFDA CAERS (`food/event.json`). *(Note: general web search returned HTTP 429 quota exhaustion, so non-indexed agency press releases such as EFSA/TGA could not be separately scraped.)*

### 1. Existing Human Clinical Baseline (Unchanged)
All 8 existing `current_pmids` were verified via NCBI `esummary.fcgi`:
- **Positive pilot trial (small):** PMID `20051111` (2010, *J Int Soc Sports Nutr*) — 4-week double-blind trial in 15 male soccer players (HICA n=8 at 1.5 g/day as sodium salt; placebo n=7) reported modest gains in whole lean body mass (p<0.05) and lower-extremity lean mass (+400 g vs -150 g, p<0.01), plus lower week-4 DOMS (p<0.05), without strength or speed differences.
- **Null resistance-training RCT reports:** PMIDs `30102677` (2019, *Med Sci Sports Exerc*), `30588860` (2019, *Eur J Sport Sci*), `31079555` (2019, *J Sports Sci*), and `33337947` (2021, *Appl Physiol Nutr Metab*) from `NCT03511092` (8-week double-blind pragmatic RCT; n=40 in 2019 analyses with α-HICA n=10, n=53 in 2021 with α-HICA n=12) found no significant between-group or group×time benefit on muscle thickness, DXA body composition, inflammatory markers (IL-6, hsCRP, TNF-α), phase angle/BIVA, or 1RM strength versus placebo.
- **Supporting context:** PMID `29962922` (2018 case report in type 1 diabetes atrophy), PMID `8360777` (1993 normal human branched-chain acid kinetics), and PMID `24495238` (2014 dairy quantification).

### 2. 2024–2026 Search Findings
- **Human RCTs, meta-analyses, and systematic reviews:** None identified. Of 57 raw PubMed 2024–2027 hits, the majority were false positives (bacterial *hicAB* toxin-antitoxin systems, Health Informatics Competency Assessment, endodontic/dental assays, or untargeted metabolomics). ClinicalTrials.gov v2 returned no new active HICA supplement trials (`NCT06884449` tests Arrabina for satiety; `NCT06836752` on yoghurt in prediabetes was terminated).
- **Safety alerts:** No human oral toxicity alerts, hepatotoxicity case reports, or FDA CAERS brand-name matches (`hydroxyisocaproic`, `leucic`, `HICA` each returned 0 matches in openFDA `food/event.json`). One prior in vitro dental stem-cell assay (PMID `38132408`, 2023) found HICA non-cytotoxic up to 10 mg/mL (cytostatic across tested concentrations) and non-genotoxic below 5 mg/mL locally, which does not establish chronic oral human safety.

### 3. New Preclinical & Translational Signals (Added to `new_pmids`)
Four 2025–2026 studies highlight gut-microbial leucic acid / HICA in energy and lipid metabolism — all preclinical or associative, and **directionally mixed**:
- **PMID `43176223`** (Jang HR et al., *Int J Mol Sci* 2026 Nov 27; 27(23), doi:10.3390/ijms272310785): Dietary leucic acid reduced high-fat-diet weight gain, adiposity, and glucose intolerance in mice via adipose AMPK/OXPHOS activation and elevated RER (non-AKT-dependent), increasing ECAR in C2C12 myotubes.
- **PMID `42769757`** (Hu B et al., *iMeta* 2026 Oct; 5(5):e70173, doi:10.1002/imt2.70173): Human cohort validation plus mouse experiments linked *Enterococcus faecium*-derived leucic acid to mitochondrial OXPHOS activation and dietary-fiber (glucomannan) anti-obesity, lipid, and hepatic-steatosis effects.
- **PMID `41146521`** (Choi J et al., *Clin Mol Hepatol* 2026 Jan; 32(1):239-257, doi:10.3350/cmh.2025.0475): *Bacteroides eggerthii* improved MASLD in Western-diet mice; untargeted metabolomics highlighted HICA, which lowered lipid accumulation in vitro.
- **PMID `40120026`** (Li Y et al., *Sci China Life Sci* 2025 Jun; 68(6):1727-1739, doi:10.1007/s11427-024-2794-4): Contrasting signal — *Lactobacillus johnsonii*-derived (R)-leucic acid increased intestinal fatty acid absorption and tissue lipid deposition in pigs and IPEC-J2 cells via CD36 upregulation, underscoring stereoisomer- and tissue-context dependence.

Additionally, prior mechanistic context (PMID `34371902`, 2021, *Nutrients*) showed HICA lowered basal protein synthesis in C2C12 myotubes while attenuating TNFα/IFNγ-induced atrophy and 3-methylhistidine release, aligning with null hypertrophy results in healthy resistance-trained adults.

### 4. Rationale for Retaining Tier 3
No new human intervention data alter HICA's core muscle/longevity efficacy profile or safety status. Emerging gut-metabolite studies warrant monitoring but are conflicting and preclinical, so Tier 3 remains appropriate.

```json
{
  "new_pmids": [
    "43176223",
    "42769757",
    "41146521",
    "40120026"
  ]
}
```