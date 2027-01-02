<!-- task_key=evidence_refresh:otc:propolis_extract_flavonoid_rich_bee_resin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Methodology & Scope
Because the pre-fetched PubMed payload returned HTTP 429, NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were queried directly for `propolis` RCTs, systematic reviews, meta-analyses, safety/pharmacovigilance records, and aging studies (2025–2027), alongside inspection of all six baseline PMIDs. External web search was unavailable due to quota limits; the PubMed human safety/alert query (covering `EFSA`, `FDA`, hepatotoxicity, anaphylaxis, nephrotoxicity, and case reports, 2025–2027) returned 3 records (`42566278`, indexed `41071287`, and `41465502`) with no new human liver-injury outbreak or regulatory withdrawal papers indexed on PubMed.

### Assessment of Baseline Evidence (Tier 3)
The six existing 2026 PMIDs accurately frame propolis extract as **Tier 3**:
- **Glycemic/metabolic surrogates:** `41767366` (20 RCTs, n=1,091, *Health Sci Rep* Mar 2026) reported lower FBS (WMD -7.93 mg/dL) and TG (WMD -12.32 mg/dL), with null effects on waist circumference, HDL-C, SBP, and DBP. `43006806` (4 Iranian poplar-type RCTs, n=178, *Phytother Res* Dec 2026) showed ultrasound steatosis improvement (RR 2.41; I²=0%) and FBS MD -3.80 mg/dL, but **very low to low GRADE certainty** and null lipid/liver-enzyme effects.
- **Inflammation/oxidative stress:** `42551575` (18 RCTs, n=498, 250–1,500 mg/day, *Complement Ther Med* Oct 2026) noted reductions in hs-CRP, IL-6, and TNF-α, while oxidative-stress gains showed substantial heterogeneity and low certainty; CRP, IL-10, MDA, and PAB were null.
- **Human PK & safety:** `42598803` (*Food Funct* Sep 2026, n=10 cross-over RCT) characterized Promunel® glucuronide/sulfate phenolic metabolites (Cmax 1.22 µM at 400 mg, 4.80 µM at 1,600 mg; 1 h). `41346028` (*Dermatitis* 2026) and `41071287` (*Arch Toxicol* Feb 2026) confirm Type IV contact sensitization and IgE/systemic allergic events—especially in atopic individuals—as the primary documented risk.

### Newly Verified PubMed Additions (`new_pmids`)
- **PMID 41141253** (2025, *Front Nutr*; 12 RCTs, n=731, T2DM; CRD42024577722): Pooled MDs favored propolis for HDL-C (+0.13), LDL-C (-0.32), TG (-0.15), FBS (-1.13), HOMA-IR (-0.95), HbA1c (-0.44), and CRP (-2.68; abstract omits units); null for TC, TNF-α, IL-6, SOD, and MDA.
- **PMID 41261111** (Nov 2025, *Nutr Diabetes*; 69 RCTs, n=3,544 across honey, royal jelly, and propolis): GRADE-assessed umbrella review reporting dose-dependent propolis cardiometabolic improvements, though abstract omits propolis-only pooled estimates.
- **PMID 39846965** (Dec 2025, *Minerva Cardiol Angiol*; fixed-effect MA, search through Oct 2023): SBP WMD -5.58 mmHg (95% CI -7.74 to -3.42), DBP null (-1.34 mmHg). Subgroup analysis of experimental designs was non-significant for SBP (-5.53, 95% CI -13.24 to 2.18), contrasting with null BP findings in newer `41767366`.
- **PMID 41074544** (Dec 2025, *J Int Soc Sports Nutr*; n=22 trained females): Brazilian green propolis EPP-AF (~54 mg artepillin C/day, 7 days) attenuated DOMS (p<0.001), muscle thickness (p=0.025), and echo intensity (p=0.043), and accelerated MVIT recovery (p=0.037).

### Additional Contextual Records & Rationale for `CONFIRMED`
Additional screened items do not shift the tier: `41465502` (*Int J Mol Sci* Dec 2025) reinforces Type I/IV allergy precautions in atopic users/beekeepers; `43166190` (*Environ Int* Dec 2026) flags contaminant-monitoring gaps across bee matrices (predominantly honey data); `40864045` (n=38 hemodialysis RCT) used combined royal jelly + propolis; `42987111` (n=60 ICU COPD mucositis) was confounded by unequal oral-care exposure; `43174966` (*C. elegans*) and `42993343` (aged mouse brain) are preclinical only. With no hard aging/clinical-event RCTs, persistent botanical/dose heterogeneity, conflicting BP/lipid sub-analyses, and low GRADE certainty, **Tier 3 remains warranted**.

```json
{
  "new_pmids": [
    "41141253",
    "41261111",
    "39846965",
    "41074544"
  ]
}
```