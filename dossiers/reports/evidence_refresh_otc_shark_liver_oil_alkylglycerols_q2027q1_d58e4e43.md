<!-- task_key=evidence_refresh:otc:shark_liver_oil_alkylglycerols:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Shark Liver Oil (Alkylglycerols)

**Verdict: CONFIRMED (Tier 3 retained)**

#### Search Scope & Verification
Because the pre-fetched 2024–2026 PubMed query encountered HTTP 429, a live search was run directly via NCBI Entrez (`esearch`, `esummary`, `efetch`) covering 2024-01-01 to 2027-12-31 for shark liver oil, alkylglycerols, and alkoxyglycerols (**32 records** retrieved and individually inspected), supplemented by a 2020–2027 PubMed safety/contaminant query (**6 records**), Europe PMC, PMC XML (`PMC13364014`), and ClinicalTrials.gov API v2 (**4 records**). Note: external web search was unavailable due to HTTP 429 quota exhaustion during this run, so verification is strictly grounded in indexed PubMed/PMC/ClinicalTrials.gov records (no unverified external regulatory web alerts claimed).

#### Baseline Evidence (`current_pmids`, verified via PubMed)
- Small short-term isolated SLO/AKG trials show biochemical and surrogate vascular/inflammatory shifts: plasmalogen enrichment with lower free cholesterol, triglycerides, and CRP in overweight/obese men (`34146594`, n=10, 4 g/d Alkyrol, 3 wk); linear reductions in cholesterol, C3, C4, and VEGF in obese adults (`27188987`, n=26, 10–20 mg AKG, 3 wk); preserved microvascular perfusion (LDPI, P=0.002 vs placebo) without overall CAVI change in middle-aged/elderly men (`26622368`, n=41, 8 wk); and lower CRP/PBMC cholesterol plus omega-3 index increase (3.6% to 4.2%) in young women (`34684329`, 6 wk).
- Supporting records include a low-evidence 2009–2010 telephone survey (`21912812`), a Polish supplement mercury analysis showing low Hg in SLO (mean 0.065 µg/kg, all 36 products below 0.10 mg/kg; `36767496`), and a 2026 scoping review of 16 human and animal studies concluding that immunomodulatory evidence is "promising but preliminary" (`41621932`).

#### New 2024–2026 Evidence (`new_pmids`)
- **PMID 43263449** (*Prog Lipid Res*, Dec 2026, Review): Evaluates plasmalogens in cardiometabolic health and alkylglycerol/precursor supplementation. Explicitly notes human evidence remains predominantly observational and distinguishes biochemical target engagement from proven clinical benefit.
- **PMID 38861870** (*EBioMedicine*, Jul 2024, Observational + crossover validation): Derives a plasmalogen score (`Pls Score`) in AusDiab (n=10,339) and BHS (n=4,492), inversely associated with prevalent T2DM (Q5 vs Q1 OR 0.31), incident T2DM (OR 0.39), prevalent CVD (OR 0.42), and 17-year all-cause mortality (HR 0.66, 95% CI 0.56–0.78). Validates biomarker responsiveness in a placebo-controlled SLO crossover trial (n=10 men), mirroring the earlier lipidomic design (`34146594`) rather than providing a new clinical-outcome RCT.
- **PMID 40034703** (*Front Immunol*, 2025, Double-blind RCT, `NCT05080920`): Tests rosemary phenolic diterpenes formulated with bioactive alkylglycerols (`Lipchronic`) vs placebo in lung, colorectal, and breast cancer patients on standard therapy (building on the 2019 healthy-volunteer pilot `31450563`). Well tolerated with lower NLR in the lung cancer subgroup, but multi-ingredient formulation precludes isolating AKG effects.
- **PMID 42451184** (*Nutrients*, Jul 2026, 12-wk RCT): 46 women with endometriosis received diet alone vs diet plus a sponsor-supplied four-fish-oil blend (`BioMarine Medical Immuno & Neuro Lipids`, containing omega-3 fatty acids, AKG, and squalene; confirmed via `PMC13364014`). IL-10 rose (ANCOVA p=0.019) and ≥1-point VAS responder rate increased (73.9% vs 34.8%; adj RR 2.11, p=0.014), but mean VAS, EHP-30 Pain, fecal calprotectin, and most cytokines did not differ between groups. Again, AKG cannot be isolated.

#### Safety, Preclinical Context & Rationale
No new 2024–2026 human toxicity alerts, case reports, or severe adverse-event signals for purified SLO/AKG appeared in PubMed (earlier contaminant papers such as `32772639` on 3-MCPD/glycidyl esters in fish oil supplements and `31014105` on raw shark liver POPs/metals reinforce standard sourcing/purification caveats). Other 2024–2026 hits were mechanistic/observational (`41580817`, human adipose AGMO/PEDS1) or preclinical (e.g., Walker-256 mammary tumor animal meta-analysis `41594884`, I²=93.3%). Because no standalone clinical-endpoint RCT or new safety alert alters the risk-benefit profile, **Tier 3 is confirmed**.

```json
{
  "new_pmids": [
    "43263449",
    "38861870",
    "40034703",
    "42451184"
  ]
}
```