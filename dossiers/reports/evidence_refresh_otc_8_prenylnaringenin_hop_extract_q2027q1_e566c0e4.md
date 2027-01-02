<!-- task_key=evidence_refresh:otc:8_prenylnaringenin_hop_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Scope & Verification
The pre-fetched 2024–2026 PubMed query returned HTTP 429, so live NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were queried directly for `8-prenylnaringenin` / `8-PN`, `Humulus lupulus`, standardized hop extracts, menopause/bone outcomes, and safety terms (2024-01-01 to 2027-01-02), alongside verification of all 8 existing `current_pmids` (`37375599`, `16321485`, `20167461`, `34399063`, `32285669`, `25045111`, `39793946`, `31644179`). Web search was unavailable due to a transient quota limit (HTTP 429), so all findings below derive exclusively from verified NCBI PubMed records (no external EFSA/FDA registry updates are assumed).

### Verdict Rationale: CONFIRMED (Tier 3)
No new standalone 8-prenylnaringenin (8-PN) human RCT, Phase 3 trial, 8-PN-specific meta-analysis, or clinical safety alert (e.g., DILI/hepatotoxicity or endometrial case reports) appeared in PubMed during 2024–2026. The anchor human evidence therefore remains unchanged: small/pilot menopausal symptom RCTs (`16321485`, `20167461`), a soy+hop combination RCT (`34399063`), and one 48-week osteopenia RCT (`37375599`; n=100, total body BMD +1.8 ± 0.4% vs baseline, +1.0 ± 0.6% vs placebo, p=0.08, OR 2.41 ± 1.07 for ≥1% gain, p<0.05). Recent 2024–2026 hop RCTs indexed in PubMed evaluated different hop fractions or indications—xanthohumol (`42138225`, `41834265`, `38358253`), iso-alpha acids (`41793519`), or valerian–hops for occasional insomnia (`40462685`)—and do not shift 8-PN evidence above Tier 3.

### Newly Verified PubMed Records (`new_pmids`)
- **PMID `41807782` (*Arch Toxicol*, 2026 Jun):** Human microbiome-competent PBK model following up `39793946` (*Food Chem Toxicol*, 2025). Ex vivo fecal fermentation showed high isoxanthohumol (iXN) metabolizers reach ~2-fold higher internal 8-PN exposure than low metabolizers; Ishikawa cell alkaline phosphatase testing indicated predicted uterine exposures remain below endocrine-disruption concern levels ("elevated but sub-toxic"). Reassuring for exposure risk, while reinforcing interindividual gut-microbiota variability.
- **PMID `43082332` (*Clin Pract*, 2026 Nov 18):** LIBIRTY prospective, single-center, non-comparative observational study (n=33 postmenopausal women, aged 45–65, 12 weeks) of a multicomponent supplement containing hops (8-PN) plus *Cimicifuga* (Libicare® Meno). Cervantes short-form QoL decreased from 41.13 ± 20.2 to 33.70 ± 18.6 at week 12 (p=0.046; notable vasomotor subdomain improvement), mood VAS improved from 5.18 ± 2.7 to 3.30 ± 1.9 (p<0.001), and plasma vitamin D rose from 26.57 ± 8.22 to 32.75 ± 5.65 ng/mL, with no serious adverse events. Small, uncontrolled, and confounded by co-ingredients; does not warrant a tier upgrade.
- **PMID `39667420` (*Chem Biol Interact*, 2025 Jan 25):** OECD-standardized ER-α transactivation (HeLa-9903) and in vivo uterotrophic assay comparing prenylated and unprenylated flavonoids. Unlike 6-prenylnaringenin (which exhibited dual ER-α agonistic and antagonistic activity), 8-PN did not show antagonistic activity vs naringenin. Mechanistic context only.
- **PMID `38597376` (*Endocr Res*, 2024 Feb–May):** In vitro hepatoma study (HepG2, H4IIE) comparing 8-PN, tartrazine, and 17β-estradiol. All three caused cytotoxicity at high concentrations, inhibited proliferation (E2 strongest), and tended to increase micronuclei formation. Mechanistic caution against assuming natural estrogens are inherently benign at supra-physiological levels, though not a clinical human toxicity signal.

### Additional Contextual Literature (Not Added to `new_pmids`)
Broad phytoestrogen systematic review `41735208` (*Curr Med Chem*, 2026 Aug), iXN/8-PN microbiota review `42075987` (*Molecules*, 2026 Apr), and preclinical vascular/GPER mouse study `41571201` (*Biochem Pharmacol*, 2026 Apr) align with Tier 3 mechanistic plausibility without altering clinical certainty or safety classification.

### Bottom Line
Maintain **Tier 3**. Next review cycle should monitor for independent placebo-controlled 8-PN monotherapy RCTs (particularly bone or vasomotor endpoints stratified by gut-microbiota iXN-metabolizer phenotype) and cross-check EFSA/FDA regulatory notices once web search is available.

```json
{
  "new_pmids": [
    "41807782",
    "43082332",
    "39667420",
    "38597376"
  ]
}
```