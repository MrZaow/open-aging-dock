<!-- task_key=evidence_refresh:otc:polar_lipid_microalgal_epa_almegapl:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Summary (Window: 2024–Jan 2027)
Live NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`) and ClinicalTrials.gov API v2 searches confirm that **Tier 3 remains accurate** for **Polar-Lipid Microalgal EPA (AlmegaPL)**. Pre-fetched 2024–2026 evidence was empty; direct querying identified **no newly published AlmegaPL or *Nannochloropsis* human RCTs, no meta-analyses specific to this extract, and no product-specific safety alerts**.

### Core Human Evidence Status (Unchanged)
- **Single published double-blind RCT — PMID `32585854`** (Rao et al., 2020, *Nutrients*): n=120 healthy adults, 1 g/day AlmegaPL (>15% polar lipids, >25% EPA, no DHA) vs placebo for 12 weeks. Omega-3 Index rose from 4.96 ± 0.90% to 5.75 ± 0.90% and EPA from 0.82 ± 0.37% to 1.27 ± 0.36%; VLDL decreased 25% and total cholesterol declined without LDL elevation.
- **Real-world open-label cohort — PMID `38379539`** (Ganuza et al., 2024, *Front Nutr*; `NCT05267301`): 1,000–1,100 mg/day in normolipidemic consumers showed TG −8.0% at 3 months (−0.13 ± 0.59 mmol/L, p < 0.001) and −14.2% at 6 months (−0.23 ± 0.64 mmol/L, p < 0.001), plus 6-month TC −5.0%, non-HDL −5.5%, and remnant cholesterol −14.9%.
- **Pending registered trial to watch — `NCT06538324`** (RIO-Study, Universidad San Sebastián, Chile): double-blind randomized crossover (n=40 overweight/obese adults with hypertriglyceridemia; 1 g *Nannochloropsis* sp. = 250 mg EPA/day vs high-oleic sunflower oil placebo, 6-week phases, 10-week washout). Status `COMPLETED` (primary completion `2025-06-30`), `hasResults: false`, and no linked PubMed publication yet.

### Four Newly Verified Supporting PMIDs (2025–2026)
1. **PMID `40602521`** (Qu et al., Nov 2025, *Regul Toxicol Pharmacol*): Novel-food toxicology of *Nannochloropsis gaditana* oil — acute oral LD50 > 8.4 g/kg BW; negative Ames, micronucleus, and chromosomal aberration tests; rat teratogenicity and 90-day subchronic NOAEL 2.8 g/kg BW. Reinforces prior *N. oculata* safety (`25305242`), though species differs from *N. oculata*.
2. **PMID `39736417`** (Alijani et al., Jan 2025, *Prog Lipid Res*): Comprehensive human EPA/DHA bioavailability review — ranks acute isolated forms NEFA > PL > rTAG > unmodified TAG > EE, while cautioning that acute absorption gains often fail to translate into long-term chronic blood-status superiority.
3. **PMID `43216306`** (Wang et al., Dec 2026, *Food Chem*): EPA molecular-form review comparing TAG, PL, EE, FFA, and microalgal glycolipids/betaine lipids — concludes digestive and early systemic differences largely converge via enterocyte re-esterification and lipoprotein transport.
4. **PMID `41590701`** (Makay et al., Dec 2025, *Mar Drugs*): Class-resolved HPTLC-GC-MS lipidomics across marine sources — confirms 60–80% of microalgal EPA resides in glycolipids (vs >90% TAG in *Schizochytrium*/fish and ~70% PC-bound DHA in krill).

### Safety, Regulatory & Adjacent Context
- **Atrial fibrillation (already indexed, PMID `42517224`)**: Aug 2026 meta-analysis (35 RCTs, n=114,592) found increased AF risk only for >1,500 mg/d EPA/DHA in high-CVD-risk patients (OR 1.43, 95% CI 1.14–1.79; ARD 0.8%), not at low doses (OR 1.07 high-risk / 1.06 low-risk). Typical OTC AlmegaPL dosing (~250 mg EPA/d) falls well below that high-dose threshold.
- **Other verified 2025–2026 context (not added to `new_pmids`)**: `41542352` (EFSA Jan 2026) retains 1 g/day safe level for supplemental DHA-only (EPA/DHA < 0.3) and does not set an EPA-only UL; `41096614` (Sep 2025, n=74) supports non-inferiority of unspecified microalgal vs fish oil; `41514392` (Jan 2026 pilot RCT, n=44 completers) found no significant TG (p = 0.416) or O3I advantage for PL vs standard EPA+DHA; `40704302` (2025) is preclinical mouse work on *Nannochloropsis* LDGTS + TAG-DHA.

### Limitations & Rationale for CONFIRMED
Live web search was unavailable (HTTP 429 quota limit), so regulatory checks relied on PubMed and ClinicalTrials.gov API v2. Without new independent human RCT outcomes, no tier change is warranted.

```json
{
  "new_pmids": [
    "40602521",
    "39736417",
    "43216306",
    "41590701"
  ]
}
```