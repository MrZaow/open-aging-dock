<!-- task_key=evidence_refresh:otc:gnetin_c_melinjo_seed_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh — Gnetin C (Melinjo Seed Extract) (`gnetin_c_melinjo_seed_extract`)

**Verdict:** `CONFIRMED` — **Current Tier 3 (OTC)** remains accurate as of January 2027.

#### Search Coverage & Verification
- The pre-fetched recent PubMed query returned `HTTP 429: Too Many Requests`, so 2024–2026 coverage was supplemented via EuropePMC REST API (`2024-01-01` to `2027-12-31`: 8 title/abstract hits for `"gnetin C"` / `"gnetin-C"` / `"melinjo seed extract"` and 9 for `"melinjo"`), alongside targeted web searches of clinical trial registries (NCT/jRCT/UMIN) and FDA/EFSA safety notices.
- All three newly added PMIDs (`41290813`, `40393106`, `38611022`) and four existing PMIDs (`40077738`, `24495149`, `24602829`, `26947597`) were explicitly verified live via NCBI PubMed `esummary.fcgi`. Existing PMIDs `32152335`, `31234376`, and `24454499` were verified in the pre-fetched evidence.

#### Baseline Human & Safety Evidence (Already Tracked)
- **Human trials/PK (2013–2020):** Small studies established serum uric acid reduction in nonobese Japanese males (PMID 24454499, *Evid Based Complement Alternat Med*, 2013), oral pharmacokinetics and tolerability of melinjo seed extract (MSE) powder (PMID 24495149, *J Agric Food Chem*, 2014), immunomodulatory/metabolic biomarker shifts after pure Gnetin C supplementation (PMID 31234376, *Nutrients*, 2019), and adiponectin multimerization findings (PMID 32152335, *Sci Rep*, 2020).
- **Toxicology & drug interactions:** Acute/subchronic toxicity studies (PMID 24602829, *Food Chem Toxicol*, 2014) and a mouse interaction signal showing *trans*-resveratrol enhances warfarin anticoagulant activity (PMID 26947597, *J Atheroscler Thromb*, 2016).
- **2025 Review:** PMID 40077738 (*Nutrients*, 2025 Feb 28) summarizes Gnetin C across cancer and metabolic contexts, noting prior safety demonstration in healthy volunteers and concluding that dedicated human efficacy trials remain needed.

#### Newly Identified 2024–2026 Literature
No new human RCTs, meta-analyses, or completed clinical efficacy trials were identified in 2024–2026. The most relevant new peer-reviewed publications are strictly preclinical:
- **PMID 41290813** (*Sci Rep*, 2025 Nov 25): In high-fat diet mice, Gnetin C improved body weight and fasting glucose via enhanced adiponectin multimerization (adipose PPARγ–DsbA-L axis) and hepatic Sirt1/FGF21 signaling. Mechanistically extends existing adiponectin evidence (PMID 32152335) without adding human data.
- **PMID 40393106** (*Biochem Biophys Res Commun*, 2025 Jul 12): In vitro study in darolutamide-resistant prostate cancer (22Rv1 Dar-R) cells showing Gnetin C downregulated NMNAT2, depleted intracellular NAD⁺, altered Drp1/Mitofusin-2, and impaired mitochondrial and glycolytic metabolism.
- **PMID 38611022** (*Cancers (Basel)*, 2024 Mar 29): Preclinical mouse model evaluating the therapeutic efficacy and mechanism of action of Gnetin C in advanced prostate cancer.
- Remaining 2024–2026 hits were limited to chemical syntheses, network pharmacology, narrative reviews, and early non-human exploratory studies.

#### Safety & Regulatory Watch (2024–2026)
- No FDA safety alerts, EFSA warnings, product recalls, or documented hepatotoxicity signals involving Gnetin C or melinjo seed extract were identified.
- The existing clinical precaution regarding potential warfarin potentiation by *trans*-resveratrol (PMID 26947597) remains appropriate.

#### Conclusion
Because human evidence still rests solely on small early-phase Japanese studies (2013–2020) and no new 2024–2026 human RCTs or regulatory safety alerts have appeared, **Tier 3 is confirmed** with three verified preclinical PMIDs appended for mechanistic watch tracking.

```json
{
  "new_pmids": [
    "41290813",
    "40393106",
    "38611022"
  ]
}
```