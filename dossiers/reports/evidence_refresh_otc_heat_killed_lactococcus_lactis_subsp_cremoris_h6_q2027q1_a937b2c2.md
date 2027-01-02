<!-- task_key=evidence_refresh:otc:heat_killed_lactococcus_lactis_subsp_cremoris_h6:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Heat-Killed *Lactococcus lactis* subsp. *cremoris* H61 (OTC)

**Verdict: `CONFIRMED` (Tier 3 retained)**

Because the pre-fetched PubMed batch returned HTTP 429, NCBI Entrez (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) was queried live using `"H61"` combined with taxonomic (`Lactococcus`, `cremoris`) and functional terms (`probiotic`, `postbiotic`, `heat-killed`, `lactic acid`, `fermented`, `skin`, `iron`, `runners`, `anemia`, `ferritin`, `aging`), alongside web checks for 2024–2026 FDA/EFSA safety alerts or recalls.

#### 1. New Human Clinical Trials & Reviews (2024–2026)
- **No new H61-specific human RCTs** were indexed on PubMed during 2024–2026 beyond the existing RCTs already in `current_pmids` (`35956320`, 2022 *Nutrients* iron-status RCT in young women; `25022690`, 2014 *J Dairy Sci* fermented-milk skin RCT in young women).
- **PMID `39920867`** (2025 Feb 7, *BMC Nutr*, doi:10.1186/s40795-025-01015-3) — Systematic review & meta-analysis of 29 RCTs (literature cutoff Jan 31, 2023; 14 in women of reproductive age [WRA], 15 in children). Lists heat-killed H61 among major interventions alongside galacto-oligosaccharide (GOS), inulin, *Lactobacillus plantarum* 299v, *L. reuteri*, and *L. acidophilus*. Pooled WRA estimates (heterogeneous, not H61-specific): little/no effect on hemoglobin (5 studies); low-certainty increase in fractional iron absorption (+0.74%, 95% CI -0.11 to 1.38, p=0.02; 8 studies, n=335); moderate-certainty ferritin increase (+2.45 ng/mL, 95% CI 0.61–4.3, p=0.009; 6 studies, n=320); no significant effects in children. Authors highlight *Lp299v* and GOS rather than H61.
- **PMID `41829987`** (2026 Mar 2, *Nutrients*, doi:10.3390/nu18050817) — Strain-centered review evaluating 33 cosmeceutical strains. Identifies *L. lactis* subsp. *cremoris* H61 as 1 of only 3 strains (with *Limosilactobacillus reuteri* DSM 17938 and *Weizmannia coagulans* MTCC 5856) with reproducible evidence of psychobiotic potential alongside skin properties, while concluding current evidence does not support direct mood modulation via topical cosmeceuticals.

#### 2. New Preclinical & Mechanistic Evidence (2024–2026)
- **PMID `41266659`** (2025 Nov 20, *Sci Rep*, doi:10.1038/s41598-025-24717-x) — Female rat study (indexed under updated taxonomy *Lactococcus cremoris* H61). Long-term H61 increased open-field center time and mitigated serum corticosterone elevation under 8-week environmental chronic mild stress (ECMS).
- **PMID `39408975`** (2024 Oct 3, *Int J Mol Sci*, doi:10.3390/ijms251910648) — Zebrafish larva assay comparing 24 heat-killed lactic acid bacteria. H61 showed the strongest indirect antioxidant protection against hydrogen peroxide and tert-butyl hydroperoxide (>6 h pretreatment), acting independently of Keap1-Nrf2 in Nrf2-knockout zebrafish and not mitigating paraquat/arsenite superoxide toxicity.
- *Additional verified 2025 preclinical record (outside the 4-PMID cap)*: **PMID `40487593`** (2025 Jun, *IBRO Neurosci Rep*, doi:10.1016/j.ibneur.2025.05.002) reported *L. cremoris* H61 potentially alleviated environmental restraint-induced immobility in the forced swim test in rats.
- *False positive excluded*: **PMID `39786630`** (2025 *Appl Biochem Biotechnol*) matched "H61" only as a hydrogen atom label in phytol.

#### 3. Regulatory & Safety Status
- Targeted 2024–2026 searches identified **no FDA/EFSA safety alerts, product recalls, or adverse-event warnings** specific to strain H61.
- Already-cited **PMID `42440763`** (2026 Jul, *EFSA J*, doi:10.2903/j.efsa.2026.10155; QPS Update 24) assessed *Lactococcus cremoris* for the first time as a newly separated species (formerly a subspecies within QPS species *Lactococcus lactis*) and **recommended *L. cremoris* for the QPS list**. Existing case reports (`34261634`, `36997999`) involve live *L. lactis* opportunistic infections rather than heat-killed H61.

#### 4. Tier Rationale & Watch Note
Evidence remains predominantly small, strain-specific human trials (skin hydration, iron status) plus preclinical aging, stress, and antioxidant work, with no new 2024–2026 H61-only human RCTs or clinical aging endpoints. **Tier 3 remains appropriate.** Future automated searches should include the alias `"Lactococcus cremoris" H61` to capture the taxonomic split seen in 2025–2026 papers.

```json
{
  "new_pmids": [
    "39920867",
    "41829987",
    "41266659",
    "39408975"
  ]
}
```