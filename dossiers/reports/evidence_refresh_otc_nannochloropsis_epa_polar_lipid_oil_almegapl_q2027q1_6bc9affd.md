<!-- task_key=evidence_refresh:otc:nannochloropsis_epa_polar_lipid_oil_almegapl:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Evidence Refresh Summary (2024–2026 Watch)

**Verdict: CONFIRMED (Tier 3 retained)**

A targeted NCBI PubMed (`esearch`/`esummary`/`efetch`), ClinicalTrials.gov API v2, and web regulatory check conducted on 2027-01-02 identified **no newly published human RCT outcomes, meta-analyses, systematic reviews, or FDA/RASFF safety alerts or recalls** for AlmegaPL or *Nannochloropsis oculata* EPA-rich polar-lipid oil that warrant changing the current Tier 3 rating.

### Status of Already-Indexed Anchor Evidence
- **PMID 32585854** (*Nutrients*, 2020; doi:10.3390/nu12061869): Remains the sole published double-blind, randomized, placebo-controlled efficacy trial of AlmegaPL (n = 120 healthy adults, 1 g/day, 12 weeks). Increased Omega-3 Index (4.96 ± 0.90% to 5.75 ± 0.90%) and EPA (0.82 ± 0.37% to 1.27 ± 0.36%), lowering VLDL by 25% and total cholesterol versus placebo without raising LDL-C.
- **PMID 38379539** (*Front Nutr*, 2024; doi:10.3389/fnut.2024.1293909; NCT05267301): Already indexed in `current_pmids`. Open-label, single-arm Phase 4 post-market cohort (enrollment n = 250, 1000–1100 mg/day, 6 months) in generally healthy normolipidemic consumers (baseline TG 1.62 ± 0.60 mmol/L). Reported TG reductions of 8.0% at Month 3 (-0.13 ± 0.59 mmol/L, p < 0.001) and 14.2% at Month 6 (-0.23 ± 0.64 mmol/L, p < 0.001), plus TC -5.0%, non-HDL-C -5.5%, and remnant cholesterol -14.9% (-0.11 ± 0.29 mmol/L, p < 0.001), without LDL-C elevation. (Minor internal text discrepancy noted: the abstract's concluding sentence writes 14.9% for TG, whereas the Results report 14.2% for TG and 14.9% for RC.) Because this cohort lacked randomization and a placebo arm, it supports real-world consistency rather than a tier upgrade.
- **Preclinical safety & PK baseline**: PMIDs 23855409 (acute human crossover PK, n = 10), 25305242 (AlmegaPL 14-/90-day rat toxicology, NOAEL 2000 mg/kg/d; negative genotoxicity), 33690766 (*N. oculata* oil biosafety), and 37434788 (EFSA QPS update #18) remain consistent with the Tier 3 framing.

### Newly Verified Supporting PMIDs (Not in `current_pmids`)
- **PMID 40602521** (*Regul Toxicol Pharmacol*, Nov 2025; doi:10.1016/j.yrtph.2025.105901): Novel-food toxicology evaluation of *Nannochloropsis gaditana* oil — acute oral LD50 > 8.4 g/kg BW, negative genotoxicity panel (Ames, chromosomal aberrations, micronucleus), and NOAEL of 2.8 g/kg BW in both rat teratogenicity and 90-day subchronic toxicity studies. Provides supportive genus-level safety context, though the species (*N. gaditana*) differs from *N. oculata* (AlmegaPL).
- **PMID 41228467** (*Nutrients*, Oct 2025; doi:10.3390/nu17213397): Published study protocol and baseline cardiometabolic characterization of the RIO-Study (registered as NCT06538324). Per ClinicalTrials.gov API v2, NCT06538324 is a randomized, double-blind, placebo-controlled crossover trial (n = 40 enrolled; primary completion 2025-06-30; last update 2025-09-21; `hasResults: false`) testing 250 mg EPA/day versus high-oleic sunflower oil for 6 weeks on fasting TG (mg/dL). **No efficacy results are published or posted yet** — monitor on the next 90-day refresh.
- **PMID 40704302** (*Front Nutr*, 2025; doi:10.3389/fnut.2025.1573310): 15-day mouse study showing that LDGTS-rich *Nannochloropsis* microalgae oil co-administered with TAG-DHA (but neither alone nor krill oil) increased brain DHA uptake versus controls, hypothesized via LPC-like Mfsd2a transport. Preclinical only; does not alter human efficacy grading.
- **PMID 41590701** (*Mar Drugs*, Dec 2025; doi:10.3390/md24010004): Comparative HPTLC-GC-MS lipidomics across marine omega-3 sources confirming 60–80% of microalgal EPA occurs in glycolipids, versus >90% TAG in fish/*Schizochytrium* oils and ~70% PC-bound DHA in krill oils.

### Safety & Regulatory Watch
No 2024–2026 FDA or EU RASFF safety alerts, withdrawals, or recalls were identified for AlmegaPL or *Nannochloropsis* oil ingredients. Tier 3 remains appropriate pending peer-reviewed publication of NCT06538324 (RIO-Study) or larger independent RCTs evaluating hard cardiometabolic endpoints.

```json
{
  "new_pmids": [
    "40602521",
    "41228467",
    "40704302",
    "41590701"
  ]
}
```