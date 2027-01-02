<!-- task_key=evidence_refresh:otc:oligomerized_lychee_polyphenol_oligonol:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3, OTC)

Live NCBI PubMed (`esearch` / `esummary` / `efetch`, 2024–2026) and ClinicalTrials.gov v2 screening identified one new small human intervention trial not yet indexed in the Atlas, plus several preclinical studies and a preclinical review. None warrants upgrading **Oligomerized Lychee Polyphenol (Oligonol®)** from **Tier 3** or revising its safety profile.

#### 1. Baseline Clinical Anchors (Already Indexed)
- **PMID 40887285** (*J Nutr Sci Vitaminol (Tokyo)*, 2025; RCT, already in `current_pmids`): 66 overweight Japanese adults (BMI 25 to <30 kg/m²; 63 analyzed: placebo n=32, Oligonol n=31), 200 mg/day Oligonol (40 mg flavanol monomers/dimers) vs placebo for 12 weeks. CT-quantified abdominal visceral fat area declined significantly vs placebo, with no clinically relevant adverse events reported.
- **PMID 39884667** (*Am J Physiol Regul Integr Comp Physiol*, 2025; SR/meta-analysis, already in `current_pmids`): Pooled 3 Oligonol studies showing lower peak core temperature in hot conditions (Hedges' g = -0.50, p = 0.014).
- Older clinical anchors remain unchanged: muscle/metabolic RCT in older adults (**35985196**, n=103 analyzed, 200 mg/d × 12 wk; aligns with NCT03788577, n=120), neutral-primary-endpoint NAFLD RCT (**36074799**, n=40, ≥30% MRI-PDFF drop 20% vs 15%, p = 0.50), NAFLD/microbiota RCT (**35889878**, n=38), and endurance pilot (**22448090**, n=70, between-group p = 0.33).

#### 2. Newly Verified 2024–2026 Publications
- **Human Trial — PMID 41750630** (*Antioxidants (Basel)*, Feb 2026; 15(2), doi:10.3390/antiox15020250; not in pre-fetch list, missed by strict RCT PubType filter): Randomized, single-blind crossover study in healthy young men (n=10 completing all arms; ≥2-week washouts) testing placebo vs single-dose 200 mg Oligonol (S-LMWP) vs 5-day 200 mg Oligonol (5-LMWP) in 500 mL water. Exercise performance did not differ. At 30 min post-exercise, blood lactate was lower vs placebo (17.09 ± 1.29 vs S-LMWP 8.36 ± 0.73 and 5-LMWP 9.18 ± 0.60; p = 0.005), and % malondialdehyde (MDA) change was lower in S-LMWP vs placebo (26.80 ± 3.01 vs -8.41 ± 4.86; p = 0.007). Limitations: very small (n=10), single-blind, healthy young men, acute surrogate recovery markers only; authors explicitly call for larger controlled studies.
- **Preclinical Review — PMID 42135923** (*Brain Behav*, May 2026): Systematic review (searched through Aug 2025) of *Litchi chinensis* phytochemicals including Oligonol solely in preclinical Alzheimer's disease models.
- **Preclinical Mechanistic — PMID 39519101** (*Int J Mol Sci*, Oct 2024) & **PMID 39191029** (*Biomed Pharmacother*, Oct 2024): Aged-mouse sarcopenia (LAT1/BCAT2/BCAA signaling; contextualizes **35985196**) and HFD-mouse cognition/neurite-outgrowth studies.
- **Assessed but excluded from `new_pmids`**: Pre-fetched **42118756** (*J Agric Food Chem*, Jul 2026) examines non-Oligonol litchi shell/pulp proanthocyanidins binding litchi thaumatin-like protein in RAW264.7 cells (in vitro chemistry). **39709169** (2025) and **39161943** (2024) are in vitro oncology studies. **NCT07703215** (completed Apr 2026, n=55) tests a multi-ingredient blend (NPQ Plus: Oligonol® + NMN + PQQ + CoQ10 + minerals) without published results.

#### 3. Safety & Regulatory Check
- PubMed safety/regulatory query returned 14 records and **zero** case reports of hepatotoxicity/DILI, bleeding, serious adverse events, or safety alerts. Baseline toxicology (**24326174**, **18848969**, **17081671**) and 2025 RCT tolerability (**40887285**) remain unchanged.
- *Scope note*: External web search returned HTTP 429 during this run, so verification relied strictly on live NCBI PubMed E-utilities and ClinicalTrials.gov v2 (no non-PubMed FDA/EFSA bulletin sweep).

#### 4. Conclusion
Maintain **Tier 3**. The new 2026 crossover study (**41750630**) adds exploratory post-exercise recovery data but does not establish hard clinical aging, metabolic, or mortality endpoints needed for a tier change.

```json
{
  "new_pmids": [
    "41750630",
    "42135923",
    "39519101",
    "39191029"
  ]
}
```