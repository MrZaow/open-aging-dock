<!-- task_key=evidence_refresh:otc:natural_eggshell_membrane_nem:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch`/`esummary`/`efetch`) screening for 2024–2026 turned up four relevant records not present in `current_pmids` (`39203777`, `32633648`, `31381494`, `35684140`, `41009682`), compensating for the empty automated `pubmed_recent_2024_2026` pre-fetch. None warrant upgrading Natural Eggshell Membrane (NEM) above **Tier 3** or downgrading it due to safety alerts.

### Baseline Anchor (Already in Atlas)
- **PMID 39203777** (2024 Aug 10, *Nutrients*, DOI: 10.3390/nu16162640): Systematic review and meta-analysis of 7 knee osteoarthritis (KOA) RCTs (5 pooled) showing modest symptom relief versus placebo: total WOMAC effect size −0.34 (95% CI: −0.56 to −0.13; p < 0.001) and pain subscale SMD −0.23 (95% CI: −0.42 to −0.04; p < 0.02). Authors note further high-quality, longer-term RCTs are needed.

### Newly Verified PubMed Evidence (Added to `new_pmids`)
1. **PMID 40806131** (2025 Aug 3, *Nutrients*, DOI: 10.3390/nu17152547): Systematic review and Bayesian network meta-analysis (39 RCTs / 42 studies; 4,599 patients) comparing 7 KOA supplements—including eggshell membrane, Boswellia, curcumin, collagen, ginger, krill oil, and vitamin D—versus placebo. No supplement increased adverse events versus placebo. In abstract-level rankings, Boswellia ranked highest for pain and stiffness, with krill oil and curcumin highlighted for function; eggshell membrane did not displace top-ranked comparators.
2. **PMID 41346947** (2025 Dec, *EFSA J*, DOI: 10.2903/j.efsa.2025.9709): EFSA NDA Panel scientific opinion concluding enzymatically hydrolyzed egg membrane collagen peptides (15%–30% collagen peptides) are safe as a novel food in adult food supplements (excluding pregnant and lactating women) up to **500 mg/day**, with no additional toxicological studies required. This builds on the 2018 alkaline-hydrolysate opinion (PMID **32625994**, 450 mg/day).
3. **PMID 41613921** (2025, *Front Nutr*, DOI: 10.3389/fnut.2025.1689701): Randomized clinical trial comparing 300 mg/day fresh eggshell membrane (MKARE®) vs 8,000 mg/day hydrolyzed collagen vs placebo on Cutometer/Tewameter/Corneometer/VISIA skin parameters at 28 and 57 days. Reported significant improvements in skin firmness/flexibility and elasticity at day 57, but carries commercial conflict-of-interest context (author affiliations include Arandovo SL, producer of MKARE®, and Labex), so independent replication is needed before expanding core claims beyond joints.
4. **PMID 42384340** (2026 Aug, *Mol Cell Biochem*, DOI: 10.1007/s11010-026-05608-9): In vitro translational critique evaluating NEM®, Torolis®, and Biova® under physiological saline and simulated gastric (pH 2) / intestinal (pH 5.8) digestion plus human PBMC assays. NEM® and Torolis® exhibited <0.3% solubility (even with DTT), while Biova® (~90% soluble) generated minimal peptides during simulated digestion and increased IL-6 in LPS-stimulated PBMCs without significant TNFα reduction or IL-17A/granzyme B effects—underscoring mechanistic uncertainty.

### Additional Context & Regulatory Watch
- **PMID 38872992** (2024 Jun, *Bone Rep*): Systematic review proposing bone-health plausibility based on extracellular-matrix composition, in vitro osteoblast data, and a pilot clinical pain study (not pooled RCT proof).
- **EU / FDA Regulatory Status (non-PubMed web verification)**: No FDA or EFSA safety alerts or recalls were identified. Commission Implementing Regulation (EU) 2026/1427 (July 2, 2026) authorized enzymatically produced eggshell membrane hydrolysate for adults in supplements with mandatory egg-allergen labeling and adult-only warnings. FDA GRAS notice GRN 001194 (ESM Technologies, partially hydrolyzed powder for conventional foods at 500 mg/serving) reflects routine protein-characterization and broader-exposure review rather than a supplement safety warning.

### Rationale for Keeping Tier 3
Clinical efficacy remains modest and short-term (centered on KOA symptoms in small-to-moderate trials), the new skin RCT is industry-affiliated, and 2026 digestibility data raises mechanistic skepticism—preventing any upgrade—while EFSA's 2025 safety opinion and the 2025 KOA network meta-analysis confirm favorable short-term tolerability for non-egg-allergic adults at ≤500 mg/day.

```json
{
  "new_pmids": [
    "40806131",
    "41346947",
    "41613921",
    "42384340"
  ]
}
```