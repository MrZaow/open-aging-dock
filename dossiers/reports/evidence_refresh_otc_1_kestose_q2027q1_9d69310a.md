<!-- task_key=evidence_refresh:otc:1_kestose:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Methodology
Because the pre-fetched PubMed feed returned HTTP 429, a live query was executed directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024–2026 for 1-kestose (72 total hits; 11 matching clinical trial, meta-analysis, or safety filters), alongside targeted regulatory/safety web searches. All cited PMIDs below were verified live via `esummary.fcgi`.

### Key Newly Verified Records (Added to `new_pmids`)
- **PMID 42280385 — Noh et al., *Nutrients* (May 2026; 18(11); doi:10.3390/nu18111742) [RCT, exploratory]:** Two acute human physiological investigations tested allulose, 1-kestose, resistant maltodextrin, and FOS powder alone and alongside a reference meal. Consumed alone, all low-digestible carbohydrates elicited minimal plasma glucose responses; paired with the reference meal, 1-kestose significantly reduced postprandial glucose and insulin iAUC versus the reference meal alone (allulose showed the strongest overall effect, including GLP-1 elevation). Acute postprandial design limits extrapolation to long-term metabolic or aging outcomes.
- **PMID 38781004 — Limketkai et al., *Inflamm Bowel Dis* (May 2025; 31(5):1220–1230; doi:10.1093/ibd/izae115) [Systematic Review & Meta-Analysis]:** Across 17 IBD prebiotic studies, kestose improved clinical remission induction in ulcerative colitis (RR 2.75, 95% CI 1.05–7.20; n=40), consistent in sample size with the existing UC pilot RCT (PMID 36644995), whereas oligofructose-enriched inulin (OF-IN) and lactulose did not. Overall certainty of evidence was explicitly rated **very low**. Flatulence/bloating increased with OF-IN, while adverse events for other prebiotics resembled controls.
- **PMID 43152092 — Ang et al., *Front Allergy* (2026; 7:1997955; doi:10.3389/falgy.2026.1997955) [Secondary exploratory human analysis]:** In 30 children with severe cow's milk allergy (1-kestose n=23, control n=7) consuming baked milk for 6 months, *Faecalibacterium longum* was selectively enriched and inversely correlated with serum milk- and casein-specific IgE shifts, while *F. duncaniae* correlated positively with oral food challenge threshold changes. Unbalanced, exploratory cohort.
- **PMID 42587890 — Fujii et al., *Foods* (Jul 2026; 15(15); doi:10.3390/foods15152631) [Review]:** Evaluates high-purity 1-kestose as a candidate precision prebiotic mediated by GH32-dependent utilization in bifidobacteria and butyrate producers across GI, metabolic, immune, neonatal, oncological, and bowel-habit contexts. Explicitly concludes that **prospective, independently replicated trials are still needed** to establish clinical effectiveness.

### Additional Contextual & Safety Verification
- **Safety / Toxicology:** No active FDA, EFSA, or international safety alerts or recalls specifically targeting 1-kestose were identified. Existing 90-day OECD TG 408 oral toxicity data in Sprague-Dawley rats (PMID 42894513, Dec 2026) already support a NOAEL of 5,000 mg/kg bw/day in both sexes. Newly verified GLP/OECD testing of a *Aspergillus fijiensis* SYG-K1 β-fructofuranosidase manufacturing enzyme for 1-kestose-enriched scFOS (PMID 42868186, Oct 2026) reported a NOAEL of 1,643.9 mg TOS/kg bw/day and negative genotoxicity assays.
- **Other 2024–2025 Human Records:** A pediatric atopic dermatitis DB-RCT of advanced FOS containing 4.25 g 1-kestose (PMID 38741747, 2024) noted sleep-disturbance and epidermal ceramide improvements (SCORAD/itching improved in both arms). A pilot RCT in 26 low-birth-weight neonates (PMID 39364124, 2024) showed higher total bacterial counts versus lactulose without severe adverse events (*E. coli* was higher at day 7). The KITY eczema-prevention RCT remains at protocol stage (PMID 39692192, May 2025).

### Verdict Rationale (`CONFIRMED`, Tier 3)
Existing clinical evidence—including pilot RCTs already tracked (`36644995`, `38149305`, `39275204`, `41376027`, `34578862`, `19508323`)—is directionally reinforced, and safety remains reassuring. However, new human studies are acute, exploratory, or very-low-certainty/small-n, and no large independently replicated confirmatory RCT or aging-endpoint trial has emerged. Tier 3 remains accurately calibrated.

```json
{
  "new_pmids": [
    "42280385",
    "38781004",
    "43152092",
    "42587890"
  ]
}
```