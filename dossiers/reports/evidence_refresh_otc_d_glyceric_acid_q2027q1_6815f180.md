<!-- task_key=evidence_refresh:otc:d_glyceric_acid:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Search Coverage (through 2027-01-02)
- Audited pre-fetched PubMed evidence plus targeted follow-up queries across NCBI PubMed E-utilities (`esearch`/`esummary`), Europe PMC (2024–2027 exact-term screen: 40 hits for `D-glyceric`, `D-glycerate`, `calcium D-glycerate`, `GLYCTK`, or `Panavital`), and ClinicalTrials.gov API v2.
- All cited PMIDs below were verified live via NCBI `esummary.fcgi` or present in `current_pmids`.

### Assessment of Pre-Fetched Evidence
- **PMID 41569335** (*Inflammation*, 2026 Jan 22 — *A Melittin-Derived Lead Compound Ameliorates Severe Acute Pancreatitis by Restoring Oxidative Homeostasis and Macrophage Metabolism*): **Irrelevant false positive.** The study evaluates a histidine-substituted melittin peptide (HMLT) in murine severe acute pancreatitis and LPS-stimulated RAW264.7 macrophages. Metabolomics showed downregulation of endogenous glycolytic intermediates including **2-phospho-D-glyceric acid**, not exogenous D-glyceric acid / calcium D-glycerate supplementation. Excluded from `new_pmids`.

### Clinical Trials, Meta-Analyses & Regulatory Status
- **Human RCTs / Meta-analyses:** All-time PubMed query for D-glyceric acid / calcium D-glycerate combined with RCT/placebo/clinical trial/meta-analysis/systematic review/EFSA terms yielded only two records: **PMID 35822033** (*Front Aging*, 2021, already cited) and **PMID 36311224** (*Front Physiol*, 2022, unrelated enteric-coated sodium bicarbonate metabolomics study). No new independent human RCTs, replications, or meta-analyses were found for 2024–2026.
- **Trial registry:** ClinicalTrials.gov lists only **NCT04713319** (sponsor: Petteri Hirvonen, Industry; n = 27; completed 2021-12-31; last updated 2022-10-25), corresponding to the existing 25-day trial dataset reported in **PMID 35822033** and **PMID 36552529**.
- **Unreviewed preprint (not assigned a PMID):** Hirvonen & Kainulainen posted a Research Square preprint on 2025-03-04 (`doi:10.21203/rs.3.rs-6128316/v1`, *D-glyceric acid enhances the maintenance of glycerophospholipid membranes in 50-60-year-old healthy humans*) reporting non-acute blood metabolite and mRNA pathway analyses from a 5-timepoint cohort with placebo control. Still unindexed/non-peer-reviewed as of 2027-01-02; insufficient to upgrade evidence tier.
- **EFSA / Safety alerts:** No new EFSA novel-food, FEEDAP, or human safety alert was indexed; **PMID 32874280** (*EFSA J*, 2020, incomplete characterization for poultry additive Panavital feed) remains the sole EFSA entry.

### Newly Verified Pathway Papers (`new_pmids`)
- **PMID 39619776** (*Mol Genet Metab Rep*, 2024 Dec — *D-glyceric aciduria due to GLYCTK mutation: Disease or non-disease?*): Brief report adding one patient with a novel homozygous *GLYCTK* variant (previously only 7 genetically confirmed cases described). Reinforces phenotypic heterogeneity (variable neurological symptoms vs. asymptomatic cases) alongside **PMID 41330740** (already cited, confirming human GLYCTK is exclusively mitochondrial); does not constitute an exogenous supplement toxicity alert.
- **PMID 42112339** (*Front Immunol*, 2026 — *WSTF-associated regulation of GLYCTK and metabolic adaptation in colorectal cancer*): Preclinical/multi-omics SMR study linking WSTF/BAZ1B-associated, methylation-dependent *GLYCTK* expression with colorectal cancer (CRC) risk and CRC cell proliferation/migration/invasion. Reflects endogenous *GLYCTK* biology in tumor models rather than direct harm from oral calcium D-glycerate; monitor in future refreshes.

### Verdict Rationale
**CONFIRMED (Tier 3).** Human evidence remains anchored to a single small, industry-sponsored 25-day trial (n = 27 healthy 50–60-year-olds; **PMID 35822033**, **PMID 36552529**), with no independent replication, no long-term safety trial, and no regulatory clearance for human supplementation. Existing Tier 3 rating and caution remain fully warranted.

```json
{
  "new_pmids": [
    "39619776",
    "42112339"
  ]
}
```