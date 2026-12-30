<!-- task_key=evidence_refresh:otc:glynac:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2 Maintained)

A live NCBI PubMed refresh (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi` — resolving the pre-fetch HTTP 429 error) identified **no new 2024–2026 human randomized controlled trials or meta-analyses** of GlyNAC (glycine + N-acetylcysteine) in aging, and **no safety alerts** from the FDA or EFSA. Existing Tier 2 classification remains appropriate.

### PubMed Search Summary (2023–2026)
- `GlyNAC[tiab]` (2023–2026): **13** indexed records (reviews, preclinical studies, and previously known `35975308`).
- Broad `glycine + N-acetylcysteine` + RCT/CT/meta-analysis filter (2024–2026): **3** hits, none human GlyNAC aging trials (`42768774` rat alcohol study; `42654282` ME/CFS & fibromyalgia narrative review; `41381957` soybean RNA-seq meta-analysis).
- Non-human / off-scope hits screened out include `41980553` (heat-stressed chickens, *Poult Sci*, 2026), `37975960` (spinal cord injury model, *Inflammation*, 2024), and `39060742` (general muscle/mitochondria review, *Sports Med*, 2024).

### Key Evidence & New PMIDs Added (`new_pmids`)
- **PMID 35821844** (Lizzo et al., *Front Aging*, 2022) — **Critical independent counterweight not in `current_pmids`**: randomized, controlled 2-week trial in **114 healthy older adults** (mean age 65 y; young reference n=20) testing 2.4, 4.8, or 7.2 g/day GlyNAC (1:1). Safe and well tolerated, but **null on primary endpoints**: GSH-F:GSSG (placebo 12.49 vs 7.2 g 12.65, p=0.739) and GSH-T (placebo 903.5 vs 7.2 g 959.6 mg/L, p=0.278). Post-hoc subgroup analyses suggested increased GSH generation only among participants with high baseline oxidative stress (MDA above median) and low baseline GSH-T (below median) at medium/high doses.
- **PMID 42232577** (Wang et al., *Front Nutr*, 2026) — Review examining glycine and NAC, with or without exercise, for brain health, sarcopenia, and frailty; emphasizes context-dependent effects.
- **PMID 42186383** (Draganidis et al., *Curr Opin Clin Nutr Metab Care*, Jul 2026) — Review of glutathione precursors (NAC and glycine) in obesity/metabolic health; notes human evidence remains limited to small-scale trials.
- **PMID 39492659** (Angelini et al., *J Gerontol A Biol Sci Med Sci*, Jan 2025) — Preclinical 12-week GlyNAC diet study in 21-month-old mice finding cardiac metabolic and diastolic benefits in **old male but not old female mice**, highlighting a sex-difference hypothesis warranting human evaluation.

Additional contextual reviews verified (not added to 4-PMID cap): **42234350** (*Curr Nutr Rep*, Jun 2026; 32 human healthy-aging studies, noting variable findings across populations and doses) and **41754089** (*Nutrients*, Feb 2026; HIV/HIV-TB review noting mostly mild GI discomfort and rare serious toxicities).

### Baseline Evidence vs. Unresolved Pipeline
- **Current PMIDs remain the core aging human data**: **35975308** (Kumar et al., *J Gerontol A Biol Sci Med Sci*, Jan 2023; 16-week RCT, 24 older adults: n=12 GlyNAC vs n=12 alanine placebo + n=12 young adults for 2 weeks; improvements across GSH deficiency, OxS, mitochondrial fatty-acid oxidation, inflammation, IR, aging hallmarks, and physical function) and **33783984** (*Clin Transl Med*, Mar 2021; 36-week open-label pilot, n=8 older + n=8 young adults).
- **Pending trials (no published 2024–2026 PubMed readouts)**: `NCT04740580` (24-week GlyNAC vs alanine placebo in Alzheimer's disease) and `NCT06083480` (perioperative GlyNAC 200 mg/kg/day after total knee arthroplasty). `NCT04703036` (COVID-19) was modified/terminated due to recruitment challenges.

### Regulatory & Safety Update
- **No safety alerts or bans** from FDA or EFSA.
- On **November 16–17, 2026**, the FDA issued a proposed rule (Docket **FDA-2025-N-2699**, 91 FR 73717; 21 CFR Part 190) to provide that NAC is not excluded from the dietary supplement definition, explicitly noting its safety review identified **no safety concerns** over 30+ years of commercial use. The August 2022 enforcement discretion policy stays in effect pending finalization (public comment closes January 19, 2027).

### Rationale for Tier 2
Small single-center positive efficacy (`35975308`, n=12/arm) is balanced by a larger null short-term RCT on primary redox endpoints (`35821844`, n=114), with no independent multicenter long-term human RCT or meta-analysis through Dec 2026 and no emerging safety risk. Keep **Tier 2**; monitor `NCT04740580` and future baseline-stratified aging trials.

```json
{
  "new_pmids": [
    "35821844",
    "42232577",
    "42186383",
    "39492659"
  ]
}
```