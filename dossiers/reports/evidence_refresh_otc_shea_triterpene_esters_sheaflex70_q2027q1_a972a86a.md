<!-- task_key=evidence_refresh:otc:shea_triterpene_esters_sheaflex70:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched 2024–2026 PubMed payload returned empty, a live 90-day watch was executed directly via NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`), ClinicalTrials.gov API v2, and web regulatory search through January 2, 2027. Searches covered `SheaFlex70`/`SheaFlex75`/`FlexNow`, `shea nut oil`, `shea triterpene*`, `Vitellaria paradoxa`, `Butyrospermum parkii` (55 hits in 2024–2027 after excluding Society for Healthcare Epidemiology of America acronym collisions), and `butyrospermol`/`α-/β-amyrin` OA/RCT terms.

### Current Anchor Evidence (Verified)
- **PMID 20013816** (2010, *Phytother Res*, RCT): 15-week single-site, double-blind, placebo-controlled trial (n=89 knee/hip OA) of SheaFlex70. Full cohort CTX-II fell 10.6% vs +11.6% placebo (p=0.016); in the upper-quartile baseline biomarker subgroup, TNF-α fell 23.9% vs 6% (p=0.041) and CTX-II fell 28.7% vs +17.6% (p=0.018). Osteocalcin fell 9.2% within-group (p=0.014) vs 1.2% (ns), between-group p=0.096.
- **PMID 24454485** (2013, *Evid Based Complement Alternat Med*): Uncontrolled 16-week intervention (n=33 knee OA, SheaFlex75) reporting improved vastus medialis oblique contraction metrics and reduced pain scores.
- Preclinical rat OA models (**27583436**, **31002699**, **32099450**) and oral bioavailability context (**39842209**, 2025, camellia-oil butyrospermol showing low oral bioavailability and rat hepatic degradation) remain unchanged. Notably, no replication oral RCT has been published since 2010.

### New 2024–2026 Evidence Checked (Added to `new_pmids`)
- **PMID 41134023** (Dec 2025, *Biosci Biotechnol Biochem* 90:76–87): Preclinical in vitro study showing shea-derived β-amyrin selectively induced caspase-independent cell death in senescent murine and human fibroblasts via CB2 receptor signaling. Mechanistically notable for aging research, but strictly cell-based.
- **PMID 41619863** (Apr 2026, *J Ethnopharmacol* 361:121293): Small 4-arm quasi-experimental randomized *topical* study in Nigeria (n=34 adults, chronic wounds >4 weeks) testing 50 mg/mL purified shea lupeol, α-amyrin, and β-amyrin ointments thrice weekly for 4 weeks vs standard care. No adverse events were reported; MMP-8 decreased and EGF increased across groups, but **intergroup differences were not statistically significant (p>0.05)**. Not applicable to oral OA dosing.
- **PMID 38166445** (Feb 2024, *Int J Toxicol* 43:82S–95S): Expert Panel for Cosmetic Ingredient Safety assessment of 13 *B. parkii*-derived ingredients, concluding they are safe under current cosmetic use practices and concentrations when formulated to be non-sensitizing. Applies to topical cosmetics, not oral ADI/EFSA limits.
- **PMID 42987637** (Dec 2026, *Food Chem* 533:151777): GC-MS characterization of 21 West African shea kernel samples reporting 3.6 ± 0.4 g/100 g total triterpenoids, with triterpene acetates and cinnamates comprising >99% and free alcohols only 0.3–0.6%. Supports analytical standardization context.

### Trial Registry & Safety Watch
- **ClinicalTrials.gov**: 0 entries for `SheaFlex`; `NCT02569359` (*Shea Nut Oil in Hemophilic Arthropathy*) remains `TERMINATED` (updated 2021-04-01). No active oral OA/joint trials identified.
- **Safety/Regulatory**: No FDA warnings, EFSA novel-food/safety opinions, or oral hepatotoxicity alerts identified for SheaFlex70 or shea triterpene esters (2024–2026). One isolated topical allergy case report (PMID **38123238**, 2024, *Contact Dermatitis* 90:323–324, cheilitis) reinforces known rare contact sensitization, without altering oral OTC risk framing.

### Rationale for Keeping Tier 3
No new oral human RCTs, meta-analyses, or systemic safety signals emerged to upgrade or downgrade the existing Tier 3 classification. Existing caveats (single small 2010 RCT, absence of modern replication, uncertain oral pharmacokinetics) remain fully valid.

```json
{
  "new_pmids": [
    "41134023",
    "41619863",
    "38166445",
    "42987637"
  ]
}
```