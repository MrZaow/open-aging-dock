<!-- task_key=evidence_refresh:otc:oral_nadh:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) and regulatory web checks conducted on 2027-01-02 found **no landmark 2024–2026 human RCTs, quantitative meta-analyses, or oral safety alerts** on standalone oral NADH that warrant upgrading or downgrading `current_tier: 3`. All 8 existing PMIDs (`10071523`, `15377055`, `15134388`, `18074300`, `25386668`, `26212172`, `34444817`, `37971292`) were verified live.

### 1. New PubMed Literature Check (2024–2026) & Supplemental Citations
- **PMID 39940333 (*Nutrients*, 2025 Jan 28)** — PRISMA systematic review of dietary supplements for ME/CFS fatigue (1994–2024; 14 studies, N = 809). Confirms NADH and NADH+CoQ10 showed fatigue reductions in some trials, but high risk of bias (missing data, selection bias) and small sample sizes prevent firm conclusions. Six included studies reported adverse effects such as nausea and insomnia.
- **PMID 40755709 (*Cureus*, 2025 Jul)** — Systematic review of ME/CFS nutraceutical interventions across registries and databases. Identifies NADH and CoQ10 as suggestive for subjective symptom improvement while highlighting inconsistent adoption of standardized NIH/NINDS common data elements (CDEs).
- **PMID 20447621 (*Rev Clin Esp*, 2010 Jun)** — Pre-fetched oral NADH monotherapy RCT missing from `current_pmids` (20 mg/day oral NADH vs placebo for 2 months, 3-month follow-up; 86 CFS patients enrolled, 77 completed). Found modest anxiety reduction (-1.0 pt vs -0.2 placebo) and lower peak heart rate post-stress test (-8.1 vs +1.7 beats/min), with no between-group differences on most clinical outcomes, global functional performance, or perceived efficacy.
- **PMID 41706850 (*Sci Adv*, 2026 Feb 20)** — Neuropsychiatric redox therapy review noting that clinical efficacy of NAD+/NADH-targeted interventions remains limited due to incomplete understanding of subcellular cycling and lack of in vivo target-engagement biomarkers.

### 2. Excluded / Non-Qualifying Studies
- **Non-PubMed pilot (no PMID):** Klymenko et al. (2025, *European Journal of Medical and Health Sciences*, DOI `10.24018/ejmed.2025.7.4.2395`) reported a small double-blind placebo-controlled trial (n = 16 healthy male students; sublingual NADH 40 mg/day for 3 weeks) with higher PWC170 (+25.6%) and estimated VO2max (+23.9%), but no significant leukocyte NADH, NAD+, ATP, or p-AMPKα1 changes. Not PubMed-indexed and far too small to alter Tier 3.
- **Non-oral / non-monotherapy PubMed hits:** PMID 40969372 (*Front Endocrinol*, 2025) studied ex vivo human oocyte IVM media supplementation, not oral dosing; PMID 41540253 (*Nat Metab*, 2026 Jan; n = 65) compared Nam, NR, and NMN precursors; PMID 43208835 (*Integr Med*, 2026 Dec; n = 25) tested a multi-ingredient Qualia NAD+ formula.

### 3. Safety & Regulatory Surveillance
- **FDA / EFSA:** No FDA or EFSA safety alerts, recalls, or hepatotoxicity warnings targeting **oral NADH** supplements were identified for 2024–2026. Note that FDA safety communications concerning unapproved or food-grade bulk *NAD+* pertain to sterile IV/injectable compounding contamination risks (endotoxins, chills, shaking, vomiting), distinct from oral NADH.
- **Clinical tolerability:** Existing systematic review evidence (PMID 37971292, 10 studies, n = 489; PMID 39940333) characterizes oral NADH/NAD strategies as generally tolerated, with mild reported adverse events including nausea, insomnia, headache, sleep disturbance, fatigue, and muscle pain.

### 4. Rationale for Retaining Tier 3
Evidence for standalone oral NADH remains limited and heterogeneous—anchored by small or dated monotherapy trials and larger CoQ10 co-supplementation studies (e.g., PMID 34444817, n = 207) showing mainly within-group improvements. Without adequately powered independent oral NADH monotherapy RCTs or validated target-engagement biomarkers, Tier 3 remains accurately calibrated.

```json
{
  "new_pmids": [
    "39940333",
    "40755709",
    "20447621",
    "41706850"
  ]
}
```