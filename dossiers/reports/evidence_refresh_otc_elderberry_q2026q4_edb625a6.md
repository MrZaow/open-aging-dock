<!-- task_key=evidence_refresh:otc:elderberry:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2 unchanged)

Because the pre-fetched NCBI call returned HTTP 429, live verification was performed directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`), confirming all 8 existing PMIDs and screening 2024–2026 clinical, systematic-review, and safety literature. No large-scale randomized controlled trial (RCT), definitive meta-analysis, or regulatory alert warrants changing **Tier 2** or the core respiratory-focused verdict.

### Baseline Evidence Confirmation (Already Indexed)
- **PMID 42839197** (*Phytother Res*, Dec 2026, epub Oct 2026; AMSTAR-2 overview of 18 systematic reviews across 16 herbal medicines): 7 reviews—including black elderberry—showed *some benefits* for acute respiratory infections (ARIs), with no serious adverse events reported (likely underreported). Methodological flaws in primary trials prevent strong clinical recommendations, directly aligning with Tier 2 alongside earlier baseline reviews (**33827515**, **30670267**), mixed RCTs (**15080016**, **27023596**, **32929634**), PK data (**18040528**), and the 1-week metabolic crossover RCT (**39458549**).

### Newly Verified 2024–2026 Literature (Added to Watchlist)
- **PMID 41097219** (*Nutrients*, Oct 2025 — follow-up PBMC RNA-seq of **39458549**): In a subsample (*n* = 10 overweight/obese adults, two 1-week crossover periods), American black elderberry juice yielded 234 vs. 59 differentially expressed genes during the fasted-to-fed meal transition (44 shared), enriching insulin, FoxO, and PI3K-Akt signaling (27 vs. 7 KEGG metabolic-flexibility pathways). Mechanistically interesting, but exploratory and short-term.
- **PMID 38673938** (*Int J Mol Sci*, Apr 2024 — pilot RCT): Double-blind, placebo-controlled trial of American elderberry (*S. nigra* subsp. *canadensis*) juice (5 mL TID × 6 months) in mild cognitive impairment (*n* = 24; inflammatory subsample *n* = 12). Compliance was 97% in both arms; visuospatial problem-solving trended faster (*p* = 0.09) with preliminary decreases/trends in peripheral markers (vasorin, prenylcysteine oxidase 1, complement Factor D). A secondary composite analysis (**PMID 40002317**, *Antioxidants*, Jan 2025) noted a global cognitive flexibility interaction (*p* = 0.049), but sample size and subspecies differences preclude upgrading European *S. nigra* aging claims.
- **PMID 38596626** (*Mol Clin Oncol*, May 2024 — case report): Soft-tissue sarcoma patient taking long-term OTC elderberry supplement with pazopanib (400→800 mg/day) developed grade 3 liver injury (5× rise in liver enzymes) at week 4, normalizing within 4 weeks after stopping all agents; pazopanib resumed cleanly without elderberry. Authors propose possible CYP3A4 inhibition (weak in vitro). Actionable drug-interaction precaution, not a general hepatotoxicity signal.
- **PMID 42572604** (*Cureus*, Jul 2026 — case report): 75-year-old woman (prior cholecystectomy; concurrent losartan, atenolol, niacin, aspirin, latanoprost) presented with mild acute pancreatitis (lipase 3016 U/L; normal CT, triglycerides 105 mg/dL, calcium, and bilirubin) during daily black elderberry extract use. Improved after supportive care and discontinuation; authors conservatively classify causality as *possible* given confounders.

### Other Screened Signals & Regulatory Status
- **PMID 42196994** (*Nutrients*, May 2026 review of 94 clinical reports/66 RCTs) rates *S. nigra* favorably for RTIs, though less rigorously than the AMSTAR-2 overview (**42839197**).
- **PMID 39770987** (*Nutrients*, Dec 2024, *n* = 110) tested a lutein/zeaxanthin/elderberry blend (100 mg elderberry × 20 days): dry-eye scores improved, while immune status (ISQ) showed no significant difference vs. placebo.
- **PMID 41589548** (*Iran J Pharm Res*, 2025) issued an Expression of Concern for a 2017 preclinical mechanistic influenza paper; no impact on human RCT evidence.
- **Regulatory/Safety**: No 2024–2026 FDA or EFSA recalls or alerts link properly heat-processed *S. nigra* extracts to intrinsic hepatotoxicity. EFSA's Compendium of Botanicals flags cyanogenic glycosides (e.g., sambunigrin) in raw/unripe berries, leaves, bark, and roots, neutralized by processing; FDA enforcement remains focused on unsubstantiated disease claims.

### Conclusion
Maintain **Tier 2** and append the 4 newly verified PMIDs (`41097219`, `38673938`, `42572604`, `38596626`) for living-evidence monitoring of metabolic/cognitive pilot signals and post-marketing pharmacovigilance.

```json
{
  "new_pmids": [
    "41097219",
    "38673938",
    "42572604",
    "38596626"
  ]
}
```