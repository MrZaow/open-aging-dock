<!-- task_key=evidence_refresh:otc:gnetin_c_melinjo_seed_stilbenoid:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Refresh Scope & Live Verification
Because the pre-fetched 2024–2026 PubMed query encountered HTTP 429, a direct live NCBI PubMed refresh (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) was run for `("gnetin C" OR "gnetin-C" OR "melinjo" OR "Gnetum gnemon")` published `2024-01-01` to `2027-12-31`, alongside a broader `gnemonoside` / `gnetin` / `Gnetum[MeSH]` clinical/safety query, a ClinicalTrials.gov API v2 query, and a targeted web search for FDA/EFSA/hepatotoxicity alerts.

- **PubMed (2024–2026):** 19 total records returned (including existing review PMID `40077738`).
- **Broader human/safety query (2024–2026):** 4 records (`43121127` TNBC stilbene EMT review, `43093456` gnetol review — excluded as distinct monomer, `40077738` already indexed, and `39468096` in silico docking).
- **ClinicalTrials.gov v2:** 0 registered studies matching `gnetin`, `melinjo`, or `Gnetum gnemon`.

### 2. New Human RCTs, Meta-Analyses & Safety Alerts
- **Human RCTs / Meta-analyses:** None published in 2024–2026. The human evidence base remains anchored to the existing small/early trials already in the atlas: `24454499` (2013 RCT, serum uric acid in nonobese Japanese males), `24495149` (2014 human PK and safety of oral melinjo seed extract [MSE] powder), `31234376` (2019 RCT, immunomodulatory/metabolic changes after Gnetin C), and `32152335` (2020 RCT, adiponectin multimerization).
- **Safety & Regulatory Alerts:** No new human hepatotoxicity signals, adverse-event case reports involving oral Gnetin C/MSE, or restrictive FDA/EFSA safety alerts were identified. Existing indexed preclinical safety (`24602829`) and warfarin/anticoagulant interaction caution (`26947597`, mouse model with trans-resveratrol) remain unchanged. (PubMed `41393138` is an unrelated case report of ileal perforation from a sharp plant stem.)

### 3. Notable New Preclinical Additions (2024–2026)
Four new preclinical PMIDs (not in `current_pmids`) warrant indexing for completeness:
- **`41290813`** (*Sci Rep*, 2025 Nov 25): In high-fat diet (HFD) mice, isolated Gnetin C improved body weight and fasting glucose via dual adipose–hepatic effects — up-regulating the PPARγ–DsbA-L axis to boost adiponectin multimerization and modulating hepatic Sirt1/FGF21 signaling. Mechanistically reinforces prior human adiponectin findings (`32152335`) and NAFLD mouse data (`37764672`).
- **`38611022`** (*Cancers (Basel)*, 2024 Mar 29): In transgenic `R26MTA1; Ptenf/f` advanced prostate cancer mice, daily i.p. Gnetin C (7 mg/kg bw, 12 weeks) was tolerated without signs of toxicity and attenuated MTA1/mTOR signaling, proliferation, and angiogenesis.
- **`40393106`** (*Biochem Biophys Res Commun*, 2025 Jul 12): In darolutamide-resistant 22Rv1 prostate cancer cells (in vitro), Gnetin C downregulated NMNAT2, causing intracellular NAD+ depletion plus mitochondrial and glycolytic disruption, sensitizing resistant cells to darolutamide.
- **`39245578`** (*Exp Anim*, 2025 Jan 10): Dietary 1% (w/v) MSE prevented HFD-induced weight gain and NREM sleep/wake fragmentation in obese mice.

### 4. Tier Assessment
**CONFIRMED at Tier 3.** Consistent with existing review `40077738` (*Nutrients*, 2025 Feb 28), human evidence still consists of early tolerability/PK data and small short-term RCTs, with no newly published confirmatory human RCTs or meta-analyses in 2024–2026 to justify an upgrade, and no safety alerts warranting a downgrade. The new `40393106` finding is strictly in vitro oncology data, not a human toxicity signal. All 8 existing PMIDs were live-verified via NCBI `esummary.fcgi`.

```json
{
  "new_pmids": [
    "41290813",
    "38611022",
    "40393106",
    "39245578"
  ]
}
```