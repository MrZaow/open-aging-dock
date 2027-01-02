<!-- task_key=evidence_refresh:otc:salacia_reticulata_standardized_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (2024–2027 PubMed Watch)

**Verdict:** `CONFIRMED` — **Tier 2** remains accurate for *Salacia reticulata* (Standardized Extract, OTC).

Because the pre-fetched 2024–2026 PubMed window returned HTTP 429, live searches were run directly against NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering `"Salacia reticulata"[Title/Abstract]` (2024–2027), broader genus-level `Salacia`/salacinol/kotalanol clinical and safety queries (2024–2027), and all-time systematic review, meta-analysis, and safety/hepatotoxicity records. External web search was unavailable due to a transient quota limit (HTTP 429), so no unverified FDA/EFSA regulatory claims are asserted beyond PubMed-indexed literature.

### Key Findings vs. Current Atlas Evidence

1. **No additional human RCTs beyond current index (already at Tier 2):**
   - **PMID 42663504** (2026 Dec, *J Med Food*, already indexed): 12-week double-blind RCT in 100 adults with prediabetes (500 mg/day standardized extract, n=50 vs placebo n=50). Significantly reduced FPG, 90- and 120-min PPG, OGTT AUCs (0–30, 0–60, 0–90, 0–120 min), glucose spikes, HbA1c, and triglycerides; increased 1,5-anhydroglucitol; showed a significant between-group difference in total GLP-1; no clinically meaningful safety concerns.
   - **PMID 42187323** (2026 Nov, *J Med Food*, already indexed): 12-week double-blind RCT in overweight/obese adults (mITT n=66 vs n=67). Mixed coprimary DXA endpoints: total body fat mass decreased significantly vs placebo (LS mean diff −482.30 g; 95% CI −907.05 to −57.54 g; Wilcoxon P=0.0158), while body fat percentage did not (−0.30%; 95% CI −0.73% to 0.12%; P=0.1453). Authors explicitly caution that findings are preliminary given retrospective registration.
   - No other 2024–2027 human *S. reticulata* RCTs appeared on PubMed. Other recent hits were preclinical or non-target (e.g., alloxan-diabetic rat polyherbal study PMID 42514866, synthetic sulfonium/selenonium analogs PMIDs 40853507 and 40649370, and green-synthesized nanoparticle zebrafish toxicity studies PMIDs 39001930 and 37314742).

2. **No systematic reviews or meta-analyses:**
   - PubMed returned **0** systematic reviews or meta-analyses for `"Salacia"[Title/Abstract]`, preventing progression above Tier 2.

3. **Safety & product quality:**
   - **No new human hepatotoxicity alerts, case reports, or clinical safety signals** were identified in 2024–2027 PubMed queries.
   - The key quality caveat remains **PMID 39687830** (2024 Nov, *Cureus*, already indexed), showing variable disintegration compliance across Japanese functional-claim salacinol tablets. Preclinical caution for pregnancy remains grounded in high-dose (10 g/kg) Wistar rat adverse pregnancy outcomes (**PMID 12845381**, 2003, *Braz J Med Biol Res*).

### Newly Added Verified PMIDs (`new_pmids`)

- **42943244** (2026 Sep 30, *Pharmaceuticals (Basel)*, Review): Critical review identifying thiosugar-containing *Salacia* extracts alongside iminosugar-rich mulberry as top botanical chemistry-to-clinic α-glucosidase examples for postprandial glycemia, while stressing standardization, luminal exposure, GI tolerance, and acute-vs-durable evidence limits.
- **40523228** (2025 Oct, *J Med Food*, Preclinical/In Vitro): Mechanistic OLETF rat (25 and 50 mg/kg bw, 16 weeks) and C2C12 myotube study demonstrating α-glucosidase/α-amylase suppression, IRS-1/PI3K/Akt/AMPK/GLUT4 activation, and elevated GLP-1/adiponectin — contextualizing the GLP-1 signal observed in PMID 42663504.
- **26630568** (2015, *PLoS One*, Human RCT, UMIN000011732): Randomized placebo-controlled human trial showing immune-gene/T-cell proliferation changes and gut microbiota shifts (*Bifidobacterium* increase, *Clostridium* decrease) following *S. reticulata* extract ingestion.
- **26031882** (2015 Jul, *Phytother Res*, Review): Foundational efficacy and safety review of *S. reticulata* and related species reporting glycemic/lipid improvements without reported adverse events in earlier human trials (and highlighting the lack of weight-loss RCTs prior to PMID 42187323).

### Conclusion

Current Tier 2 classification accurately reflects modest-to-promising standardized human RCT evidence for glycemic stabilization (strongest in prediabetes, mixed in body composition), absence of meta-analyses, absence of new human safety alerts, and persistent commercial standardization concerns.

```json
{
  "new_pmids": [
    "42943244",
    "40523228",
    "26630568",
    "26031882"
  ]
}
```