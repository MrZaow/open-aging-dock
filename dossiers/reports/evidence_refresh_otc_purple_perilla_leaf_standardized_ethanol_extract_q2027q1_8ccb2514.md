<!-- task_key=evidence_refresh:otc:purple_perilla_leaf_standardized_ethanol_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day PubMed Refresh Assessment (2024–early 2027)

Live NCBI PubMed E-utilities searches (`esearch`, `esummary`, `efetch`) covering 2024 through January 2027 confirmed all 8 existing `current_pmids` and screened 93 additional recent records. **No new independent human monotherapy RCT, meta-analysis establishing superior efficacy, or human clinical safety alert was identified to justify changing Tier 3.**

### 1. Anchor Human & Toxicology Evidence (Already Indexed)
- **Cognitive RCT (PMID 41901135, *Nutrients*, Mar 2026):** 12-week double-blind, placebo-controlled trial of standardized ethanol extract of purple perilla (*Perilla frutescens* Britton var. *acuta* Kudo) leaves (500 mg/day, n = 50 vs. placebo, n = 50) in adults with cognitive impairment. Significant between-group gains occurred in K-MMSE-2 total (attention/calculation, language) and ADAS-Cog total (and multiple recall/naming/recognition subscales), with no significant between-group differences in plasma Aβ or BDNF and no clinically significant safety changes. No independent replication trial has been published since.
- **GLP Toxicology (PMID 43027484, *Foods*, Oct 2026):** OECD-compliant acute, 28-day, and 90-day repeated-dose oral toxicity studies of *P. frutescens* var. *frutescens* leaf extract reported LD50 > 2,000 mg/kg, NOAEL = 5,000 mg/kg/day, and negative genotoxicity assays (bacterial reverse mutation, chromosomal aberration, in vivo micronucleus).

### 2. Newly Identified Directly Relevant Studies (`new_pmids`)
- **Preclinical mechanism, exact extract (PMID 41155218, *Int J Mol Sci*, Oct 2025):** Oral standardized ethanol extract of *P. frutescens* var. *acuta* (100–500 mg/kg) reversed scopolamine-induced memory deficits in mice, upregulated hippocampal GluN2B, PSD-95, and CaMKII, and facilitated LTP (100–300 μg/mL) via mAChR and CP-AMPAR pathways.
- **Preclinical neuroinflammation, exact extract (PMID 40871065, *Pharmaceutics*, Aug 2025):** Standardized 60% ethanol extract of *P. frutescens* var. *acuta* leaves attenuated LPS-induced BV2 microglial inflammation (NO, IL-6, TNF-α, NF-κB, iNOS, COX-2, JNK/p38 MAPK) and Aβ-induced cognitive deficits in ICR mice with upregulated hippocampal CREB/BDNF signaling.
- **Allergic rhinitis systematic review & NMA (PMID 43114303, *BMC Complement Med Ther*, Sep 2026; PROSPERO CRD420251052539):** Across 27 RCTs (1,681 participants; search through Mar 2025) evaluating 24 botanicals including *P. frutescens* extract, *Perilla* was not among the top-ranked interventions across TNSS, SNOT-22, VAS, IgE, eosinophils, or IL-5 (top-ranked: tomato extract, *Glycyrrhiza glabra*, spirulina, fermented red ginseng, *Flos Magnoliae* volatile oil, and phlai).
- **Constituent developmental safety watch (PMID 43258617, *Toxicol Appl Pharmacol*, Dec 2026):** Isolated perilla ketone (2, 4, and 8 mg/L, 6–96 hpf) induced dose-dependent developmental toxicity, neurobehavioral deficits, oxidative stress (elevated ROS/MDA; reduced SOD/CAT/GPX), and NF-κB/TNF-related inflammation in zebrafish embryos. While not a human alert or a standardized leaf-ethanol extract study, it reinforces the need to avoid use in pregnancy and to characterize volatile-terpenoid chemotypes (complementing prior perillaldehyde genotoxicity papers PMID 34271990 and PMID 27593899, and a Feb 2025 perillaldehyde developmental/neurotoxicity assessment, PMID 39549861).

### 3. Adjacent Human & Safety Records (Excluded from Tier Change)
- **Non-equivalent human RCTs:** Supercritical CO2 oil blend of *Portulaca oleracea* and *P. frutescens* var. *japonica* **seed** (PPCE, 1,080 mg/day, PMID 39440465, *Food Funct*, Mar 2025) improved NK activity, IFN-γ, and IL-12 without adverse effects. Pediatric multicomponent blends containing *P. frutescens* extract plus quercetin, vitamin D3, postbiotics, or DHA (PMID 42202393, PMID 41918962, PMID 40094983) cannot isolate perilla leaf ethanol extract efficacy.
- **Other items:** Single pediatric food-allergy case report (PMID 38749713, *Arerugi*, 2024) and one retraction of a preclinical essential-oil angiogenesis paper (PMID 41080072, *Drug Des Devel Ther*, 2025). No EFSA/FDA safety-alert publications for perilla leaf extract were indexed in PubMed (2024–2027); web search was unavailable due to rate limiting (HTTP 429).

### 4. Tier Verdict
**CONFIRMED (Tier 3).** Single-center cognitive RCT evidence (PMID 41901135) awaits independent replication, allergic rhinitis NMA positioning is modest (PMID 43114303), and constituent-level toxicology (perilla ketone/perillaldehyde) remains a watch item rather than a human safety alert.

```json
{
  "new_pmids": [
    "43258617",
    "43114303",
    "41155218",
    "40871065"
  ]
}
```