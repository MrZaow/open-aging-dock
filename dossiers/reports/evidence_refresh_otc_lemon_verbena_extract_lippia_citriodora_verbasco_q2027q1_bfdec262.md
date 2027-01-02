<!-- task_key=evidence_refresh:otc:lemon_verbena_extract_lippia_citriodora_verbasco:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: **CONFIRMED (Tier 3)**

A 90-day PubMed watch (`esearch`/`esummary`/`efetch`) and regulatory scan through January 2027 found no new landmark adult human RCTs, intrinsic hepatotoxicity signals, or FDA/EFSA safety alerts/recalls warranting a tier change for **Lemon Verbena Extract (*Lippia citriodora* / *Aloysia citrodora*, verbascoside)**.

#### Alignment with Existing Dossier Anchors
- **Cardiometabolic (`PMID 42191680`, May 2026, *Nutr Diabetes*, already listed):** Meta-analysis of 11 RCTs (`n = 503`, 3–12 weeks, *L. citriodora* alone or combined with *Hibiscus sabdariffa*) reported modest improvements in body weight (WMD −2.09 kg), BMI (−0.70 kg/m²), fat mass (−0.62%), total cholesterol (−9.06 mg/dL), SBP (−8.59 mmHg), DBP (−3.73 mmHg), and HDL-C (+2.10 mg/dL), with no significant glycemic effects. Still limited by short duration, small trials, and multi-ingredient formulas.
- **Sleep (`PMID 43088491`, Nov 2026, *Curr Issues Mol Biol*, already listed; `PMID 38794761`, May 2024, *Nutrients*):** The Nov 2026 review (literature through 16 Oct 2026) concludes that RCTs show subjective sleep benefits (and 90-day actigraphy/melatonin gains in `38794761`, `n = 71`), but objective effects remain modest and heterogeneous, with no human polysomnography, limited independent replication, uncertain CNS exposure, and insufficient long-term safety data to establish efficacy for chronic insomnia.

#### Newly Verified PubMed Evidence Added (`new_pmids`)
1. **`40251851` (Aug 2025, *J Psychopharmacol*, DOI: `10.1177/02698811251324574`):** Exploratory randomized, double-blind, placebo-controlled 56-day trial in 120 healthy children/adolescents (8–17 years) displaying sub-clinical ADHD-type behaviours receiving 15 mg/kg bw/day *A. citriodora* extract. Active treatment increased subjective fatigue (lower POMS energy) without cognitive impairment, lowered day-56 depressive symptoms vs placebo, and showed a trend toward lower parent-rated hyperactivity/impulsivity. Well-tolerated with no unexpected safety events; does not shift adult aging/healthspan tiering.
2. **`43038781` (Dec 2026, *Food Chem*, DOI: `10.1016/j.foodchem.2026.151530`):** Human-to-cellular investigation anchored in a randomized, placebo-controlled trial comparing *L. citriodora*, *Olea europaea*, and *Silybum marianum* extracts. Verbascoside (with other bioavailable metabolites) was consistently detected in human plasma via HPLC-ESI-QTOF-MS; subsequent non-toxic cellular assays in senescent fibroblasts and hypertrophic adipocytes showed reduced ROS/triglycerides and modulation of SIRT1, Nrf2, and LC3. Mechanistic/PK enrichment rather than clinical endpoint proof.
3. **`43171519` (Dec 2026, *J Agric Food Chem*, DOI: `10.1021/acs.jafc.6c12924`):** Acute human urinary metabolomics (`n = 25`) after *O. europaea* or *L. citriodora* leaf capsules identified 92 shared metabolites (predominantly phase II conjugates derived from hydroxytyrosol and caffeic acid), with antioxidant/anti-neuroinflammatory activity evaluated in vitro in SH-SY5Y and BV-2 cells. Strengthens human PK context (alongside plasma metabolomics in `39437164`, Nov 2024).
4. **`42940235` (Oct 2026, *Foods*, DOI: `10.3390/foods15203598`):** Pilot LC-MS/MS monitoring of 53 European tea and herbal infusion samples (primarily Portugal) for five pyrrolizidine alkaloids (PAs) and N-oxides (PANOs). Target PA/PANO totals were ~2-fold higher in herbal infusions than teas, with chamomile highest followed by lemon verbena (N-oxides predominating). Signals a **botanical contaminant / sourcing QC risk** for loose herbal infusions rather than intrinsic extract toxicity, reinforcing preference for PA-tested standardized extracts.

#### Supporting Context (Not Added to `new_pmids`)
- Preclinical/review updates align with Tier 3: mouse sleep receptor modulation (`40565187`, Jun 2025, adenosine A1 / GABA_A α2, β2), preclinical acteoside neuroprotection meta-analysis (`42014645`, May 2026), and low genotoxic potential in *Lippia* spp. reviews (`42545798`, Nov 2026).

#### Conclusion & Monitoring Triggers
Maintain **Tier 3**. Revisit if independent, adequately powered adult RCTs with polysomnography, longer-term (>6–12 month) standardized-extract safety/hepatic monitoring, or formal EFSA/FDA PA-contamination actions emerge.

```json
{
  "new_pmids": [
    "40251851",
    "43038781",
    "43171519",
    "42940235"
  ]
}
```