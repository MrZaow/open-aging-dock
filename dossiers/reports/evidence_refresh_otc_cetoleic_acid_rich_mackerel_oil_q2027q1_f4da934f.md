<!-- task_key=evidence_refresh:otc:cetoleic_acid_rich_mackerel_oil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Watch Verdict: Tier 3 CONFIRMED
A live NCBI PubMed E-utilities refresh (covering 2024–2027 records plus safety/mechanism terms) and a ClinicalTrials.gov v2 check found **no newly published human RCTs, meta-analyses, or human safety alerts** beyond the evidence already tracked in `current_pmids`. Existing **Tier 3** remains appropriate: human efficacy rests on small, short-duration (4–8 week) surrogate-endpoint trials, with no hard cardiovascular, morbidity, or longevity outcome trials.

### 2. Audit of Pre-Fetched & Existing Evidence (`current_pmids`)
- **PMID 42529937** (*Br J Nutr*, 2026 Aug 28 — pre-fetched, already indexed): Double-blind RCT in healthy adults (37 women, 12 men; 4 weeks) comparing cetoleic-acid-rich mackerel oil vs n-3-matched control oil. Increased plasma 20:4n-3 and EPA (20:5n-3), erythrocyte 20:4n-3, and reduced PBMC ELOVL5 expression, with **no differences** in lipids, glucose, or CRP.
- **PMID 42087284** (*Br J Nutr*, 2026 Sep 28; epub 2026 May 6 — already indexed): Double-blind RCT in adults with overweight/obesity (80 enrolled, 75 analyzed; 8 weeks) testing a CA concentrate (1480 mg CA + 232 mg EPA/d) vs EPA-matched soybean oil comparator (258 mg EPA/d). LDL-C changed by median −0.1 vs +0.2 mmol/L (F = 19.35, P = 0.033, ηp² = 0.212; ~7% relative reduction).
- **Earlier human surrogate RCTs** already tracked: **PMID 38788345** (2024, pilot trials N = 55 omega-3 index / N = 28 skin erythema), **PMID 33775867** (2021, N = 60 saury oil endothelial function & TMAO), and **PMID 26400963** (2015, herring vs beef meal crossover, NCT02381613).
- **Preclinical meta-analysis**: **PMID 37737066** (2024, rodent total cholesterol reduction).
- **Class safety meta-analyses**: **PMID 42517224** (*Circ Arrhythm Electrophysiol*, 2026 Aug; 35 RCTs, n = 114,592) showed excess AF risk only with high-dose EPA/DHA (>1500 mg/d) in high-CVD-risk patients (OR 1.43, 95% CI 1.14–1.79; abs diff 0.8%); **PMID 38742535** (*J Am Heart Assoc*, 2024; 11 RCTs, n = 120,643) found no overall bleeding increase (RR 1.09, P = 0.34), with a modest +0.6% absolute difference for high-dose purified EPA.

### 3. Newly Verified PubMed Records (`new_pmids`)
Four verified papers not in `current_pmids` refine the mechanistic and background context without altering the tier:
1. **PMID 43078237** (*J Lipid Res*, 2026 Nov 24): Most notable new 90-day hit, but **preclinical** (`ApoE-/-` mice, 8-week preventive and therapeutic arms vs atherogenic diet and matched n-3 PUFA). CA reduced and halted plaque progression with lower aortic/systemic inflammation (RNA-seq); in vitro CA-treated macrophages showed reduced inflammation and higher cholesterol efflux, and monocytes showed reduced chemotaxis.
2. **PMID 41731924** (*Br J Nutr*, 2026 Jun 28): Obese Zucker fa/fa rats (n = 30, 5 wk); herring oil (0.70 wt% CA) and CA concentrate (1.40 wt% CA) lowered serum total cholesterol by 17% and 20% via downregulated de novo lipogenesis, cholesterol esterification, and VLDL lipidation.
3. **PMID 41102944** (*Br J Nutr*, 2025 Dec 14): Obese Zucker fa/fa rats (n = 30, 5 wk); CA concentrate lowered adipose TNFα/IL-6/MCP-1/MMP-3/integrin αM and hepatic CD68 without increasing tissue EPA vs herring oil, indicating anti-inflammatory effects may act independently of EPA biosynthesis.
4. **PMID 31784345** (*J Clin Lipidol*, 2020 Jan–Feb): Older crossover human RCT (n = 30 healthy adults, 8 wk) using saury oil (3.5 g LCMUFA + 3.4 g n-3 FAs) vs sardine/olive control; safe, 12% lower LDL particle count (P < 0.001).

Additional verified 2024–2026 preclinical/review context (not added to the 4-PMID cap): **PMID 42567361** (2026 Oct, obese rats: lower pulmonary ACE2 and lung cytokines, unchanged BP), **PMID 41699650** (2026 Feb, review: limited direct neuroprotection data), **PMID 41080165** (2025, CETO3 rat lipid/safety data), **PMID 39948031** (2025, ZDSD rats: no brain CA accumulation, unchanged EPA/DHA), and **PMID 39297194** (2024, ZDSD rats: TC −14% with herring vs anchovy oil).

### 4. Safety & Pending Trials
No new cetoleic-acid-specific human adverse-event or cardiotoxicity reports appeared on PubMed (historical myocardial lipidosis reports from 1978–1983 involved partially hydrogenated oils / high-dose docosenoic acids in animals: PMIDs 415615, 416402, 6926827). Web search was rate-limited (HTTP 429), so verification relied solely on live NCBI PubMed E-utilities and ClinicalTrials.gov v2. Key watch item: **NCT07994012** (*Cetoleic Acid and Carotid Atherosclerosis*, active not recruiting, primary completion 2027-03-01) and **NCT06172335** (recruiting).

```json
{
  "new_pmids": [
    "43078237",
    "41731924",
    "41102944",
    "31784345"
  ]
}
```