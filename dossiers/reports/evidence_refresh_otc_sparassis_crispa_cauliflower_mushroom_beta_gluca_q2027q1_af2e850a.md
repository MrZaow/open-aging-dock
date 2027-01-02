<!-- task_key=evidence_refresh:otc:sparassis_crispa_cauliflower_mushroom_beta_gluca:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Refresh (Q1 2027) — *Sparassis crispa* (Tier 3 Confirmed)

**Scope & Verification:** Queried NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) across 2024–early 2027 using *Sparassis crispa*, *Sparassis latifolia*, *cauliflower mushroom*, and *Hanabiratake*, cross-checked ClinicalTrials.gov, and reviewed regulatory alerts (FDA/EFSA). All 8 existing `current_pmids` were verified live.

#### 1. Human Clinical Evidence (Unchanged)
- **No new human RCTs or meta-analyses** were identified in 2024–early 2027. The all-dates PubMed clinical-trial query returned only previously indexed records (`24018675`, `29772715`, `42792150`).
- Prior baseline remains limited: one small double-blind, placebo-controlled oral study (`24018675`, 2013, *Biosci Biotechnol Biochem*) reporting lower cheek transepidermal water loss (TEWL) at 4 weeks, and a heterogeneous meta-analysis (`29772715`, 2018, *Int J Mol Sci*) pooling 33 randomized controlled experiments (diabetes subgroup `I² = 91.9%`; serum insulin `SMD = 1.92`, wound rates `SMD = 3.55`).
- The 2026 review (`42792150`, *Antioxidants*) explicitly characterizes *S. crispa* oral human evidence as smaller trials lacking exposure biomarkers compared with ergothioneine-rich *Pleurotus*.
- **ClinicalTrials.gov:** Only one registered study exists (`NCT01736787`, completed, started 2012-09-17, cauliflower mushroom extract immunity trial), with no posted results.

#### 2. Notable Newly Identified PubMed Records (`new_pmids`)
- **`41272157`** (2026 Aug, *Anal Bioanal Chem*, DOI `10.1007/s00216-025-06201-7`): Arsenic speciation of four *S. crispa* fruiting bodies from Austria and Czechia identified α-glycerophosphorylarsenocholine as a major arsenic species and a novel natural compound, β-methyl arsenocholine, alongside known organic arsenicals (arsenocholine, TMAO, trimethyl(2-carboxyethyl)arsonium, arsenobetaine amide, tetramethylarsonium ion). This is an analytical characterization of organoarsenic species rather than an inorganic-arsenic toxicity alert, so it does not trigger a tier downgrade, but it reinforces sourcing and contaminant-speciation monitoring (consistent with `42792150`).
- **`40583786`** (2026, *Crit Rev Food Sci Nutr*): Genus-level review corroborating β-glucan content up to 43.6% dry weight (matching `42354121`) while highlighting limited cultivation and ongoing research gaps.
- **`42486675`** (2026 Aug 5, *J Agric Food Chem*): Preclinical mouse study (HFD/STZ model) reporting *S. latifolia* polysaccharides reshaped gut microbiota, restored SCFAs, and reduced fasting blood glucose by ~40% via PXR-SGK2-associated intestinal gluconeogenesis.
- **`42916530`** (2026 Sep 23, *J Agric Food Chem*): *In vitro* dynamic digestion and fecal fermentation study extending `35337591` (2022), showing partial gastric breakdown, microbial utilization, increased beneficial taxa, and SCFA production.

#### 3. Safety & Regulatory Check
- **No FDA or EFSA safety alerts, recalls, or hepatotoxicity reports** were found specifically for *Sparassis crispa* or *Sparassis latifolia*.
- Existing indexed safety context remains relevant: **`41443853`** (2025, *Shokuhin Eiseigaku Zasshi*) reported tyramine peaking at 132 μg/g in Japanese *hanabiratake* samples, warranting caution for MAOI users. Preclinical ergosterol dosing in `41948388` (2026) showed no signs of hepatic toxicity, and osteoblast activity in `38311133` (2024) remains *in vitro* only.

**Conclusion:** Existing **Tier 3** classification and claims remain accurate. Recommend `CONFIRMED` and adding the 4 newly verified PMIDs above to keep the record current.

```json
{
  "new_pmids": [
    "41272157",
    "40583786",
    "42486675",
    "42916530"
  ]
}
```