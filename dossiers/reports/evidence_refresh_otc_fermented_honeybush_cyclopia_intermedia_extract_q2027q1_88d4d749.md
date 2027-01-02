<!-- task_key=evidence_refresh:otc:fermented_honeybush_cyclopia_intermedia_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (2024–2026)

Because the pre-fetched PubMed query hit HTTP 429, live verification was performed on 2027-01-02 via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), the ClinicalTrials.gov v2 API, and targeted web regulatory searches.

- **Verdict:** **CONFIRMED** at **Tier 3**.
- **Search yield:** A broad title/abstract PubMed query (`"Cyclopia intermedia" OR "honeybush" OR "HU-018" OR "Cyclopia"`, 2024–2027) returned 28 PMIDs, of which 20 were false-positive congenital malformation ("cyclopia"/holoprosencephaly) case reports. A narrow botanical query (`"honeybush"[All Fields] OR "Cyclopia intermedia"[All Fields] OR "HU-018"[All Fields] OR "Cyclopia"[MeSH Terms]`) returned 7 records, plus 1 *C. subternata* formulation study captured by the broader query (8 relevant honeybush-genus articles total).
- **Clinical trial landscape:** An all-time PubMed RCT/placebo query returned only **1 study**: the already-indexed **PMID 29388846** (*J Cosmet Laser Ther*, Oct 2018; n = 120 Korean adults with crow's feet wrinkles; 400 mg/day or 800 mg/day HU-018 vs dextran placebo for 12 weeks; significant improvements in global wrinkle grade, hydration, elasticity, and TEWL; no adverse effects reported). ClinicalTrials.gov v2 returned **0 trials** for `"honeybush"` and **0 trials** for `"HU-018"` (all 10 `"Cyclopia"` hits were unrelated, e.g., minocycline or Cyclops® inhalation devices).

### Newly Verified Contextual PMIDs Added (2026)

None of the 2024–2026 publications test HU-018 directly in humans or alter its clinical tier; three high-signal 2026 publications are added as contextual references:

- **PMID 42583944** (Aug 2026, *J Food Sci*, Review): Reviews South African herbal teas (rooibos, honeybush, bush tea) on oxidative stress and mitochondrial dysfunction in T2DM, explicitly emphasizing that evidence remains limited by a lack of well-controlled human clinical trials.
- **PMID 43015241** (Nov 2026, *J Food Sci*): Evaluates phospholipid phytosome encapsulation of *Cyclopia subternata* (a related species, not fermented *C. intermedia*) in model beverages. Mangiferin, isomangiferin, and 3',5'-di-β-d-glucopyranosylphloretin degraded 80%–100% within 10 days at pH 7; simulated digestion bioaccessibility was comparable between free (70%–104%) and phytosomal (67%–99%) extracts.
- **PMID 41584696** (Jan 2026, *Chin Herb Med*, Review): Reports **0 proteomics** and **0 metabolomics** studies evaluating health benefits of *Cyclopia* spp. teas (versus 25 proteomics and 16 metabolomics studies for *Camellia sinensis*), underscoring the persistent mechanistic gap in humans.

### Other Screened 2024–2026 Records (Not Added)

- **PMID 43204807** (Dec 2026, *Crit Rev Food Sci Nutr*, Review): Preclinical RBL-2H3 mast-cell anti-allergic review; highlights oral digestion/absorption translation limits.
- **PMID 41316849** (Dec 2025, *J Food Sci*): Brewing-water pH/conductivity impact on sensory and phenolic profiles.
- **PMID 39139978** (Aug 2024, *Food Sci Nutr*): In vitro HepG2/HT-29 cancer cell autophagy study (*C. subternata* and *C. genistoides*).
- **PMID 38966058** (2024, *Biosci Microbiota Food Health*): Murine inhaled-antigen allergy model (*C. genistoides*, *C. subternata*).
- **PMID 38533569** (2024, *Am J Chin Med*, Review): Mangiferin metabolic-syndrome network-pharmacology review referencing *C. genistoides* only as a dietary source.

### Safety, Regulatory Status & Tier Rationale

No new EFSA bans/safety warnings, FDA warning letters, or clinical hepatotoxicity alerts specific to *Cyclopia intermedia* or HU-018 were identified through 2026. Existing preclinical caveats in the atlas remain appropriate—notably selective estrogen receptor subtype downregulation in ER-positive breast cancer cell lines (**PMID 36992834**, 2023) and rat hepatic enzyme modulation studies (**PMID 14690405**, **PMID 15036128**). Because human evidence remains anchored to a single non-replicated 12-week cosmetic-endpoint RCT (PMID 29388846) without new human trials, meta-analyses, or hard aging endpoints, **Tier 3** remains warranted.

```json
{
  "new_pmids": [
    "42583944",
    "43015241",
    "41584696"
  ]
}
```