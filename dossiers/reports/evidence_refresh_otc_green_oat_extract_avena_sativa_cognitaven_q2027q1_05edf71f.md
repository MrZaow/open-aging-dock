<!-- task_key=evidence_refresh:otc:green_oat_extract_avena_sativa_cognitaven:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Live Verification Status
Pre-fetched PubMed queries failed with HTTP 429, so this 90-day refresh executed targeted live queries against NCBI PubMed E-utilities (`esearch.fcgi` / `esummary.fcgi`), Europe PMC REST API, NCBI PMC full-text XML (`efetch.fcgi`), and ClinicalTrials.gov API v2 (as of 2027-01-02). Note: web search was rate-limited (HTTP 429) during this session, so off-PubMed regulatory notices (FDA/EFSA/RASFF web bulletins) were not separately browsed.

### Key Findings (2024–2026)

**1. New Human RCTs / Trials**
- **None beyond existing corpus.** No new 2025–2026 randomized controlled trials of `cognitaven®`, `Neuravena®`, or wild green oat herb extract were identified in PubMed or Europe PMC. The most recent human intervention and pharmacokinetic studies are already in `current_pmids`: Friling et al. 2024 (`PMID 38962436`, NCT04749017, Neuravena 900 mg/d for 8 weeks, n=145, wellness/stress/sleep during smoking reduction) and Armeni et al. 2025 (`PMID 40926245`, NCT05511077, n=21 crossover PK showing rapid elimination, T1/2 1.3–3.8 h).
- **ClinicalTrials.gov API v2** returned no newly posted or active trials specifically testing `cognitaven®`, `Neuravena®`, or `EFLA 955` beyond completed `NCT03689348` (last updated 2020-03-17; published as `PMID 32485993`).

**2. Systematic Reviews & Network Meta-Analyses**
- **PMID 41640686** (*Front Pharmacol*, 2025/epub Jan 2026; PROSPERO CDR420251032046): NMA of 25 RCTs (n=1,861 healthy older adults, 10 plant actives, search through Dec 31, 2024). Wild green oat (*Avena sativa* L.) was represented by a single trial (Wong et al. 2012, `PMID 22690320`, 1,500 mg/d for 12 weeks, n=37) and did not rank among top SUCRA interventions for learning/memory, executive function, language, or perceptual-motor outcomes; complex attention effects were broadly limited.
- **PMID 40213691** (*Front Pharmacol*, Mar 2025; INPLASY2024110007): NMA of 27 RCTs (n=2,334 healthy adults, 19 natural extracts, search through Sep 7, 2024). Wild green oat extract (WGOE) again relied solely on Wong et al. 2012 (note data-extraction discrepancy listing dose as 500/1,000 mg/d) and was not a top-ranked extract; no extract significantly outperformed placebo for attention.
- **PMID 38398799** (*Nutrients*, Feb 2024): Systematic review and meta-analysis of 24 polyphenol RCTs (N=2,336, BMI >=25 kg/m2, mean age >60 y). Pooled effect was significant for immediate retrieval but not delayed retrieval across polyphenols broadly; qualitatively noted enhanced delayed retrieval after acute green oat extract in Kennedy et al. 2017 (`PMID 26618715`).

**3. Preclinical Mechanistic Updates (No Tier Impact)**
- **PMID 40580879** (*Biomed Pharmacother*, Aug 2025): Brand-matched `cognitaven®` attenuated scopolamine-induced memory deficits in C57BL/6J mice (90, 180, 270 mg/kg/d orally for 14 d) and suppressed NO/NF-κB/MAPK signaling in LPS-stimulated BV-2 microglia while upregulating p-CREB, BDNF, and Nrf2/HO-1. Despite the title referencing MCI, evidence is strictly preclinical (in vitro + rodent).
- Additional non-aging/exploratory context verified in PubMed: mouse sleep-deprivation dry-eye model (`PMID 42758475`, Oct 2026) and an obesity/metabolic avenanthramide narrative review concluding no clinical trial has isolated avenanthramide-specific cardiometabolic outcomes (`PMID 42797048`, Sep 2026).

**4. Safety & Interactions**
- No human hepatotoxicity, DILI, allergy/anaphylaxis, or adverse-event safety alerts for green oat extract were found in PubMed (2023–2027).
- `PMID 39769055` (Dec 2024, *Int J Mol Sci*) reported *in vitro* inhibition of porcine liver esterase by avenanthramide B comparable to tamoxifen based on structural modeling; clinical human drug-interaction relevance remains unestablished.

### Verdict Rationale
**CONFIRMED (Tier 3).** Existing human evidence remains modest and heterogeneous (small acute and 4–12 week proprietary-extract RCTs), recent cognitive NMAs add no new trials beyond `PMID 22690320`, the new `cognitaven®` paper is preclinical only, and no new PubMed safety signals emerged.

```json
{
  "new_pmids": [
    "40580879",
    "41640686",
    "40213691",
    "38398799"
  ]
}
```