<!-- task_key=evidence_refresh:otc:6_sialyllactose_6_sl:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

A live NCBI PubMed watch (2024–2026) and ClinicalTrials.gov check found **no new adult human efficacy RCTs, meta-analyses, retractions, or safety alerts** for isolated **6'-sialyllactose (6'-SL)** beyond the 8 already-indexed references. Existing Tier 3 placement (emerging/exploratory human evidence, limited adult aging data) remains appropriate.

### Search Scope
- Queries executed live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`): 35 hits for clinical/trial/adult/safety/aging terms (2024–2027) and 42 hits across all 2026–2027 records; targeted regulatory/corrigendum/safety query returned 10 hits.
- ClinicalTrials.gov API v2 returned 1 completed study (`NCT06570330`, primary completion 2024-12-06, updated 2026-04-24, no posted results), which tests a multi-HMO blend rather than isolated 6'-SL.

### Existing Core Evidence (Re-verified)
- **Healthy adult exercise RCT (`42280386`, *Nutrients*, May 2026):** 12-week double-blind trial in 19 recreationally active males (900 mg/d; 3 x 300 mg/d) during resistance training. No between-group differences in DXA body composition, 5RM strength, or anaerobic sprint capacity; exploratory shifts in aerobic/substrate parameters (higher relative peak VO2 and fat oxidation at week 6; lower VANT and VO2 at VANT at week 12; lower LDL/HDL and TC/HDL at week 6). Authors characterize results as hypothesis-generating.
- **GNE myopathy pilot RCTs (`39644669`, *Mol Genet Metab*, Jan 2025; `37852099`, *Biomed Pharmacother*, Dec 2023):** Small rare-disease trials (n=11 over 48 wk and n=20) showing biochemical resialylation/free sialic acid elevation, slowed posterior thigh MRI fat-fraction progression (p=0.0004 in `39644669`), and good tolerability apart from self-limited GI discomfort. Not generalizable to healthy aging.
- **Safety & regulatory (`34958861`, *Regul Toxicol Pharmacol*, Mar 2022; `41625160`, *EFSA J*, Jan 2026; `40821708`, *Toxicol Rep*, Dec 2025):** 12-week adult triple-blind RCT (6 g/d) showed no serious adverse events or lab toxicity vs placebo; EFSA NDA Panel confirmed safety of 6'-SL sodium salt produced by *E. coli* K-12 MG1655 INB-6SL_02 under authorized novel-food conditions of use; GLP rat 26-week NOAEL was 6,000 mg/kg bw/day.

### New Records Added (`new_pmids`)
1. **`42369239`** (*Toxicol Rep*, Jun 2026 — Published Erratum): Corrigendum to already-cited GLP toxicology study `40821708` (DOI 10.1016/j.toxrep.2025.102101). No retraction or safety warning appears in PubMed; only the correction pointer is present in XML, so the publisher erratum text merits routine editorial verification.
2. **`40780447`** (*Adv Nutr*, Sep 2025 — Narrative Review): Synthesizes 15 human studies confirming dose-dependent blood/urine appearance of orally ingested HMOs (including 6'-SL) in infants and adults, while noting kinetics, absorption rates, and metabolic fate remain unknown.
3. **`42898899`** (*Front Immunol*, 2026 — Review): Examines microbial and mammalian sialidases and sialylated oligosaccharides in intestinal homeostasis and inflammation.
4. **`42590791`** (*Biomol Biomed*, Aug 2026 — Narrative Review): Pre-fetched review of 18 infant/preclinical studies on HMOs, brain structure, and cognition; confirms neurodevelopmental literature remains infant- and animal-focused rather than adult longevity evidence.

### Screened Out (Non-Upgrading)
- **Maternal/milk trials:** `41220705` (2025, *Front Nutr*, n=20 lactating mothers; unaltered breast-milk 3'-SL/6'-SL after acute exercise) and `41865803` (Jun 2026, vitamin D and milk HMO production) — not oral 6'-SL supplementation.
- **2026 preclinical & ex vivo studies:** `42443109` (STZ mouse liver-muscle axis), `42754030` (neonatal mouse myelination/cognition), `42713904`/`42295114` (mouse constipation/depression models), `41685406` (mouse food allergy), `38399656`/`38668367` (SHIME/SIFR adult fecal fermentation), plus GNE review `40913063`.

### Watch Triggers for Future Upgrade
A tier revision would require adequately powered, peer-reviewed adult RCTs measuring validated aging, cardiometabolic, cognitive, gut-barrier, or muscle/function endpoints (or Phase 3 GNE myopathy data) with reproducible effect sizes.

```json
{
  "new_pmids": [
    "42369239",
    "40780447",
    "42898899",
    "42590791"
  ]
}
```