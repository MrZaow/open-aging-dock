<!-- task_key=evidence_refresh:otc:bifidobacterium_animalis_subsp_lactis_gcl2505:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day PubMed Watch & Verification

- **Candidate:** *Bifidobacterium animalis* subsp. *lactis* GCL2505 (OTC; "BifiX" strain)
- **Current Tier:** 3 — **Verdict: CONFIRMED**
- **Data access note:** The pre-fetched PubMed payload failed with `HTTP Error 429: Too Many Requests`. A live rate-limited NCBI E-utilities query (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) succeeded and returned **14 total PubMed records** for `GCL2505` (confirmed with a supplemental `BifiX` / `Ezaki Glico` / `GCL-2505` query yielding no additional strain-specific human records).

## Assessment of Newly Identified Records (Not in `current_pmids`)

1. **PMID 42006125** — Azuma N et al., *Biosci Microbiota Food Health* 2026;45(2):139-148 (epub 2025 Dec 4; DOI `10.12938/bmfh.2025-026`; `PMC13083149`).
   - **Study type:** Secondary multi-omics follow-up analysis (blood inflammatory markers + fecal metagenomics), **not** a new independent RCT.
   - **Findings:** Conducted on the previously indexed 2023 cognitive trial cohort (PMID 37836458). Synbiotic intake (GCL2505 + inulin) increased SCFA-producing taxa including *Faecalibacterium* and *Bifidobacterium*. In the subgroup with greater cognitive score improvement, inflammatory markers declined and *Faecalibacterium* increased, supporting an anti-inflammatory / SCFA-linked gut-brain axis mechanism.
   - **Tier impact:** Mechanistically corroborative, but derived from an existing trial cohort; does not merit tier escalation.

2. **PMID 37849220** — Azuma N et al., *Biosci Biotechnol Biochem* 2023 Dec 19;88(1):86-96 (DOI `10.1093/bbb/zbad148`).
   - **Study type:** Randomized, double-blind, placebo-controlled, parallel-group human trial (*n* = 60 healthy adults; 12 weeks; 1.0 × 10^10 CFU GCL2505 + 2.0 g inulin/100 g daily).
   - **Findings:** Primary endpoint was flow-mediated dilation (FMD%). A **subgroup analysis** (GCL2505 + inulin *n* = 24 vs. placebo *n* = 23) showed a significant increase in ΔFMD% from weeks 0 to 12, with improving trends in LDL cholesterol and PAI-1.
   - **Tier impact:** Relevant omitted RCT expanding vascular surrogate evidence, though the positive finding rests on subgroup analysis rather than the full randomized cohort and remains co-formulated with inulin.

*(Non-target/preclinical omitted hits noted for completeness: PMID 35202009, 2022 colonoscopy bowel-prep RCT; PMID 32139755, 2020 GPR43 mechanistic study; PMID 28252037, 2017 preclinical metabolic study; PMID 27826427, 2016 rat model; PMID 26594607, 2015 microbiota dynamics.)*

## Safety & Regulatory Status (2024–2026)

- No EFSA, FDA, or international safety alerts, recalls, or adverse event warnings specific to GCL2505 were identified for 2024–2026.
- *Bifidobacterium animalis* retains **EFSA QPS** status (conditional on unambiguous taxonomic identification and absence of transferable antimicrobial resistance genes, aligned with the already-indexed *tet(W)* phylogenetic evaluation in PMID 34335493).

## Evidence Synthesis & Tier Rationale

Already-indexed human RCTs cover visceral/total fat (PMID 27867803, *n* = 137; PMID 38140284, *n* = 120), cognition (PMID 37836458, *n* = 80), resting energy expenditure (PMID 39064788, *n* = 44; +84.4 kcal/day at 4 weeks), fecal SCFAs/metagenomics (PMID 40366770, *n* = 120 crossover, 2 weeks), bifidobacteria colonization (PMID 31139397), and defecation frequency (PMID 22284965). Key limitations remain unchanged: short durations (2–12 weeks), modest sample sizes, predominantly single-region Japanese / manufacturer-linked cohorts, heavy reliance on synbiotic co-administration with inulin (making monotherapy attribution uncertain), absence of independent meta-analyses, and surrogate rather than hard longevity/clinical endpoints. **Tier 3 remains appropriate.**

```json
{
  "new_pmids": [
    "42006125",
    "37849220"
  ]
}
```