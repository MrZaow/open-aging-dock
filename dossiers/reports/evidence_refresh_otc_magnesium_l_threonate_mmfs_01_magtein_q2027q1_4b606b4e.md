<!-- task_key=evidence_refresh:otc:magnesium_l_threonate_mmfs_01_magtein:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Scope & Verdict Rationale

**Verdict: `CONFIRMED` (Tier 2 unchanged).** A live NCBI PubMed search (`2024/01/01`–`2027/12/31`) returned 15 total records mentioning magnesium L-threonate, Magtein, or MMFS-01. All major standalone human RCTs (`41601871`, `39252819`) and the EFSA safety opinion (`38481468`) are already in `current_pmids`, along with the 2026 rat comparative study (`42084749`). No new standalone human MgT RCTs, meta-analyses, or safety alerts were identified.

### Newly Verified Human / Editorial PubMed Records (`new_pmids`)

- **PMID `42959782` (*Front Nutr*, 2026; DOI `10.3389/fnut.2026.2010644` — Published Erratum):** Formal correction to Lopresti & Smith (`41601871`, 2 g/day Magtein for 6 weeks, n=100). Clarifies that Section 2.7 erroneously wrote "one-tailed" critical p-value; all analyses were actually performed as two-tailed tests (`p <= 0.05`). Strictly a reporting fix—no calculated p-values, results, or conclusions changed.
- **PMID `40567408` (*Sleep Med X*, 2025 Dec, Vol 9, 100141; DOI `10.1016/j.sleepx.2025.100141` — Published Erratum):** Corrigendum to Hausenblas et al. (`39252819`, 1 g/day MgT for 21 days, n=80). Adds/updates disclosures regarding financial support from AIDP, Inc. (supplier of Magtein), author declarations, and retrospective clinical trial registration. It does not retract or alter reported outcome data, but reinforces a conservative Tier 2 rating given industry sponsorship and retrospective registration.
- **PMID `42829807` (*J Int Soc Sports Nutr*, 2026 Dec 30; DOI `10.1080/15502783.2026.2740227` — RCT):** 4-week factorial trial (1 wk baseline, 2 wks supplementation, 1 wk washout) in 103 healthy, physically active adults (mean age 34.8 ± 9.6 yrs). Arms were AM adaptogens (600 mg ashwagandha + 300 mg *Rhodiola rosea*, n=26), PM stack (2 g MgT delivering 145 mg elemental Mg + 200 mg L-theanine + 50 mg apigenin, n=25), AMPM combined (n=25), or placebo (n=27). Statistically significant benefits were reported for the AM arm—weekly perceived stress (`p = 0.034`), post-cessation positive affect (`p = 0.003`), subjective sleep-related impairment (`p = 0.032`), objective WASO (`p = 0.047`), and PSQI vs AMPM (`p < 0.001`)—not standalone PM supplementation. Multi-compound formulation and 14-day duration prevent isolating MgT efficacy or revising monotherapy claims.

### Preclinical Watch (Not Added to `new_pmids`)

- **PMID `41201547` (*Mol Neurobiol*, 2025 Nov 7; DOI `10.1007/s12035-025-05322-5`):** In a young-rat PTU-induced hypothyroidism model, MgT reduced hippocampal amyloid-β load under both euthyroid and hypothyroid conditions and increased hippocampal BDNF in euthyroid rats, without improving behavioral cognition or inflammatory markers in hypothyroid rats.
- All other 2024–2026 PubMed records outside `current_pmids` (`42025717`, `41985648`, `40234095`, `39260790`, `38488562`, `38604557`, `39253923`) are in-vitro/rodent studies or a general magnesium review and do not alter human evidence grading.

### Regulatory & Safety Check (2024–2026)

- **EU:** Building on EFSA opinion `38481468`, Commission Implementing Regulation (EU) 2024/2694 (Oct 17, 2024) authorized magnesium L-threonate as a Novel Food for adult food supplements (excluding pregnant and lactating women). Commission Delegated Regulation (EU) 2025/2225 (effective Nov 26, 2025) amended Annex II of Directive 2002/46/EC to formally permit it as a magnesium source in food supplements.
- **US FDA:** No safety alerts, warnings, or recalls identified for magnesium L-threonate / Magtein in 2024–2026.

### Recommendation

Retain **Tier 2** and existing clinical framing. Appending `42959782`, `40567408`, and `42829807` keeps the citation record complete for the two cited 2024–2025 RCTs' published errata and the latest 2026 MgT-containing human trial. Future upgrade would require larger, independently funded, longer-duration human RCTs with validated clinical or aging-biomarker endpoints.

```json
{
  "new_pmids": [
    "42959782",
    "40567408",
    "42829807"
  ]
}
```