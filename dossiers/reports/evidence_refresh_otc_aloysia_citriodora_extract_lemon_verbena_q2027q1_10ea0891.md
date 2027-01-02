<!-- task_key=evidence_refresh:otc:aloysia_citriodora_extract_lemon_verbena:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Verdict: CONFIRMED (Tier 3)

Because the pre-fetched 2024–2026 PubMed query hit HTTP 429, a live NCBI PubMed `esearch`/`esummary`/`efetch` sweep (32 hits for 2024–2027; 21 total trial/review records; 3 safety-keyword hits) and targeted regulatory/safety web checks were executed. **Tier 3 remains accurately calibrated.** No newly published human RCT, meta-analysis, or intrinsic toxicity alert outside the existing PMID set warrants upgrading to Tier 2 or downgrading below Tier 3.

### Coverage Check of Existing PMIDs
All landmark 2024–2026 clinical publications are already tracked in `current_pmids`:
- **PMID 42191680** (*Nutr Diabetes*, May 2026; systematic review/meta-analysis of 11 RCTs, n=503, 3–12 wk): pooled reductions in body weight (−2.09 kg), BMI (−0.70 kg/m²), fat mass (−0.62%), total cholesterol (−9.06 mg/dL), SBP (−8.59 mmHg), and DBP (−3.73 mmHg), plus HDL-C (+2.10 mg/dL); null for glycemic markers and other lipids. Benefits were stronger in ≤8-wk studies, metabolic syndrome, and combined *Hibiscus sabdariffa* formulations—preventing standalone attribution to *A. citrodora* for Tier 2 upgrade.
- **PMID 43088491** (*Curr Issues Mol Biol*, Nov 2026; narrative review through Oct 2026): reinforces Tier 3 by noting modest, heterogeneous objective sleep effects, absent human polysomnography, limited independent replication, uncertain CNS exposure, and insufficient long-term safety data.
- **PMID 43038781** (*Food Chem*, Dec 2026): human-to-cellular RCT detecting circulating verbascoside and gardoside after extract intake with SIRT1/Nrf2/LC3 modulation in vitro (mechanistic/exploratory, not a clinical longevity endpoint).
- **PMID 40251851** (*J Psychopharmacol*, Aug 2025; n=120, ages 8–17, 15 mg/kg/d × 56 d): exploratory sub-clinical ADHD-like behavior trial showing reduced subjective energy without cognitive impairment, lower day-56 depression symptoms, and good tolerability.
- **PMID 38794761** (*Nutrients*, May 2024; n=71, 90 d): improved VAS sleep quality (p=0.021), PSQI global (p=0.008), actigraphy parameters (p=0.001), and nocturnal plasma melatonin (199.7 vs. 174.7 pg/mL, p=0.048). Earlier core RCTs (30450627, 34104096, 29410606) remain consistent.

### Newly Verified PMIDs Added (`new_pmids`)
- **PMID 35011093** (*Nutrients*, Jan 2022; DOI `10.3390/nu14010218`): Previously omitted standalone DB-PC RCT (8-wk intervention + 4-wk washout) of phenylpropanoid-purified *L. citriodora* extract reporting reduced perceived stress and cortisol plus improved wearable-tracked deep/REM sleep.
- **PMID 43171519** (*J Agric Food Chem*, Dec 2026; DOI `10.1021/acs.jafc.6c12924`): Acute urinary metabolomics in n=25 volunteers comparing *Olea europaea* and *L. citriodora* extracts (92 shared metabolites, mainly phase II conjugates).
- **PMID 39437164** (*J Agric Food Chem*, Nov 2024; DOI `10.1021/acs.jafc.4c05325`): Acute double-blind human plasma metabolomics identifying 66 circulating metabolites (9 shared with *O. europaea*, including homovanillic acid and hydroxytyrosol conjugates), clarifying PK heterogeneity.
- **PMID 42940235** (*Foods*, Oct 2026; DOI `10.3390/foods15203598`): European pilot LC-MS/MS monitoring of 53 tea/herbal infusion samples (mostly Portugal; LOD 0.41–6.60 ng/g, LOQ 1.25–20.0 ng/g). Target pyrrolizidine alkaloids/N-oxides (PAs/PANOs) were ~2× higher in herbal infusions than teas, with lemon verbena second highest behind chamomile—an extrinsic contamination/QC risk rather than intrinsic plant toxicity.

### Safety, Regulatory & Screening Notes
No intrinsic hepatotoxicity, DILI signal, or FDA/EFSA ban emerged in 2024–2026 PubMed or web checks; EMA/HMPC framing remains traditional use with insufficient pregnancy/lactation data. Prior RCT 30005170 (n=60) used lemon verbena leaf tea as a breastfeeding placebo with no intervention-attributable adverse events through 12 months. Quality-control alerts center on contaminants (PA/PANOs in 42940235; periodic RASFF microbial/pesticide notices). Older supportive RCTs (20967458, 25617561) do not shift Tier 3. Note: PMID 39286661 (*Clin Cosmet Investig Dent*, 2024) was excluded due to taxonomic mislabeling (*Cymbopogon citratus*, lemongrass).

```json
{
  "new_pmids": [
    "35011093",
    "43171519",
    "42940235",
    "39437164"
  ]
}
```