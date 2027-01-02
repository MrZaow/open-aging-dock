<!-- task_key=evidence_refresh:otc:nanocurcumin:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

No newly published human RCT, meta-analysis, or regulatory finding from the 2026 Q4 PubMed watch justifies promoting **Nanocurcumin** above Tier 3 or demoting it below Tier 3. The updated literature continues to support modest, context-dependent biomarker and symptom signals in specific inflammatory or disease states, counterbalanced by null findings in healthy populations, high formulation heterogeneity, and a formally reaffirmed (though very rare) idiosyncratic hepatotoxicity risk.

### Comparison Against Baseline Evidence (`current_pmids`)

Existing Tier 3 anchors already capture a mixed efficacy profile and an enhanced-bioavailability liver-injury signal:
- **Mixed RCT outcomes:** Improved liver enzymes without fibrosis/steatosis superiority in ≥F2 NAFLD (`41168313`), improved FEV1/FVC and IL-6 in severe COPD (`38178561`), and improved 1-month clinical/endoscopic scores in mild-moderate ulcerative colitis as an adjunct to 5-ASA (`40820062`), alongside a null 16-week trial in diabetic peripheral neuropathy (`40682175`).
- **T2DM meta-analysis (`42171191`):** 7 RCTs (n=453) showed no significant pooled effect on fasting glucose, HbA1c, lipids, or CRP, with benefits limited to oxidative stress markers (TAC and MDA).
- **Baseline safety signal (`32656820`):** Tuscan phytovigilance cases (7) and literature review (23 cases) linking high-bioavailability/high-dose *Curcuma longa* supplements to rare acute cholestatic hepatitis.

### Key New Evidence (2026)

1. **Systemic inflammation systematic review — PMID `42965769` (*Inflammopharmacology*, Dec 2026):** Reviewed 32 RCTs (40–1000 mg/day, most frequently 80 mg/day; 4 days to 6 months). Reductions in CRP, IL-6, and TNF-α were reported more often in clinical conditions (cancer, endometriosis, NAFLD, autoimmune disease, sepsis, COVID-19, CKD), whereas **healthy individuals generally showed no significant changes**. Marked heterogeneity across nanoformulations, doses, and durations precludes strong generalized efficacy claims.
2. **USP hepatotoxicity safety review — PMID `42364655` (*Pharm Biol*, Dec 2026):** The USP Dietary Supplement Admission Evaluation and Labeling Expert Committee concluded that liver injury from turmeric/curcuminoid supplements is very rare (typically 1–4 months after initiation, usually resolving after discontinuation, rarely acute liver failure, consistent with idiosyncratic immune-mediated injury and possible genetic susceptibility) and recommended explicit cautionary labeling on USP monographs (consult a practitioner if prior liver problems; stop for abdominal pain, dark urine, or jaundice). This reinforces, rather than escalates beyond, the risk already captured by `32656820`.
3. **Paclitaxel-induced peripheral neuropathy RCT — PMID `43067927` (*Iran J Pharm Res*, 2026):** Double-blind RCT (80 enrolled, 60 completed; 40 mg twice daily vs placebo). Improved NDS, NSS, MNSI scores, fatigue, and muscle cramps with no discontinuations for adverse events, but no significant difference in large-fiber neuropathy incidence. Encouraging, but small and single-center—balancing against the null DPN RCT (`40682175`).
4. **Endometriosis systematic review — PMID `42900597` (*Reprod Fertil*, Oct 2026):** Across 24 RCTs (2,019 participants), nanomicellar curcumin (alone or adjunct to dienogest) showed pain and QoL improvements (and endometrioma size reduction with selenium), whereas conventional curcumin showed no clear benefit; fertility markers did not translate into higher pregnancy rates, and evidence remains insufficient for routine standalone use.

### Other Screened Publications (No Tier Impact)

- **CVD translational review — PMID `42745984` (*Front Pharmacol*, 2026):** Highlights low GRADE certainty for cardiometabolic markers and notes nanocurcumin did not reduce postoperative atrial fibrillation in a larger perioperative trial.
- **Excluded from `new_pmids` as narrative/preclinical:** Preclinical studies (`43223259`, `43068843`, `42981109`), a narrative MASLD delivery review (`43093416`), and a single-author-screened Ayurvedic DPN narrative review (`43129062`).

### Conclusion

Retain **Tier 3** and append `42965769`, `42364655`, `43067927`, and `42900597`. Future promotion would require standardized, formulation-specific multicenter RCTs demonstrating reproducible hard clinical or healthy-aging outcomes; safety copy should continue highlighting USP-aligned liver-injury precautions for concentrated/enhanced-bioavailability products.

```json
{
  "new_pmids": [
    "42965769",
    "42364655",
    "43067927",
    "42900597"
  ]
}
```