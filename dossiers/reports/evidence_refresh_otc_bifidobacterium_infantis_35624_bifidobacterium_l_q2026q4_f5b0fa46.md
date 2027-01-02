<!-- task_key=evidence_refresh:otc:bifidobacterium_infantis_35624_bifidobacterium_l:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day Living-Evidence Review — *Bifidobacterium infantis* 35624 (*B. longum* 35624)

**Verdict:** `CONFIRMED` — Retain **Tier 3**. No tier or core-claim revision is warranted; harmonize nomenclature (*Bifidobacterium longum* 35624, formerly *B. infantis* 35624) on a future copy pass.

### 1. Comparison vs. Baseline (`current_pmids`)
The 7 baseline PMIDs cover foundational IBS RCTs (`16863564`, 2006; `27845337`, 2017 non-patients with discomfort/bloating), a prior IBS meta-analysis (`28166427`, 2017), human immune/Treg modulation (`23842110`, 2013; `22052061`, 2012), fecal excretion (`23549409`, 2013), and infant Phase I safety (`26832746`, 2016). No 2024–2026 PubMed record adds aging/longevity RCT endpoints or overturns existing IBS claims.

### 2. Newly Verified PubMed Evidence (2024–2026)
- **PMID `41682832` (Maslennikov R, *J Clin Med*, 2026 Feb 2; `PMC12898053`):** Strain-specific systematic review and meta-analysis of single-strain RPCTs in IBS (PROSPERO CRD420251047092; 2,643 records through Dec 2025; 32 articles, 10 strains). Reaffirms efficacy of *B. longum* (formerly *B. infantis*) 35624 for key IBS symptoms, directly reinforcing `28166427` and Tier 3.
- **PMID `37702965` (Lenoir M, *Probiotics Antimicrob Proteins*, 2025 Feb; 17(1):315–327; `PMC11832793`):** Open-label, observational post-market study in Germany (n = 37 adults, Rome IV IBS, 8 weeks). Mean Total IBS Symptom Score (TISS) fell 43.4% vs. baseline; >60% achieved clinically meaningful TISS (>30%) and IBS-SSS (>50 points) reductions. One mild adverse event (nausea) was potentially related. Real-world supportive evidence, not RCT-grade.
- **PMID `38931319` (Cruchet Muñoz S, *Nutrients*, 2024 Jun 20; `PMC11206369`):** Single-arm, open-label study in Chile (n = 64, ages 8–18, 1×10⁹ CFU/day, 12 weeks). Significant improvements across all IBS-SSS domains at weeks 6 and 12 (p < 0.0007; 96.6% clinically meaningful response; shift from moderate/severe to mild/remission p < 0.0001). Gains were **not** maintained during a 2-week washout, consistent with transient excretion (`23549409`); a confirmatory RCT is needed.
- **PMID `41129047` (Mohiuddin M, *World J Microbiol Biotechnol*, 2025 Oct 23; 41(10):401):** Narrative review on psychobiotics and the gut-brain axis citing *B. infantis* 35624 among candidate strains for anxiety/mood, noting further research is required for long-term efficacy and safety.

### 3. Screened-Out Records & Safety Watch
- **Excluded from `new_pmids`:** `41482882` (2026 rat HFD obesity microbiota), `43052729` (2026 in vitro mixed-culture postbiotics), `38931248` (2024 HMO gene conservation), and `41572095` (Tang J, *Inflammation*, 2026 Jan 23; `PMC12886324`). `41572095` found strain-unspecified *B. infantis* accelerated mild autoimmune pancreatitis (AIP) in mice via FOSL1-mediated VDR repression in pancreatic pDCs and oxidative stress. Because it is murine and does not specify strain 35624, it is logged as a watch item rather than a human safety alert.
- **Non-PubMed context:** A 2025 *SN Compr Clin Med* report (Tabesh et al.; n = 68, Rome IV functional abdominal bloating, 1×10⁸ CFU post-metronidazole run-in) showed no statistically significant superiority over placebo after multiplicity adjustment; excluded from `new_pmids` as non-PubMed-indexed.
- **Regulatory/safety:** No new FDA safety alerts, warning letters, or EFSA bans were identified for strain 35624; *B. longum* carries EFSA QPS status, with favorable adult tolerability in immunocompetent cohorts.

```json
{
  "new_pmids": [
    "41682832",
    "37702965",
    "38931319",
    "41129047"
  ]
}
```