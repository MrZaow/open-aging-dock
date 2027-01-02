<!-- task_key=evidence_refresh:otc:isomaltooligosaccharides_imo:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 4)

Because the pre-fetched PubMed call returned HTTP 429, all 7 existing PMIDs were verified via NCBI PubMed `esummary.fcgi`, recent 2024–2026 records were screened via Europe PMC (55 title/abstract hits from 2024-01-01 to 2027-01-02), and regulatory/trial updates were cross-checked via web search. Candidate new PMIDs were individually verified via NCBI `esummary.fcgi`.

### 1. Existing Evidence Base (Verified `current_pmids`)
- **Human trials (pre-2024):** `29510490` (*Nutrients* 2018 RCT: GI tolerance and glycemic response in healthy adults), `31409363` (*J Int Soc Sports Nutr* 2019 crossover pilot: whey + IMO bar), `35079895` (*Eur J Nutr* 2022 crossover RCT: ileal brake / slowly digestible carbohydrate), `36506824` (*Contemp Clin Trials Commun* 2022 single-arm: IMO fiber + hypocaloric high-protein diet), and `35919567` (*Prev Nutr Food Sci* 2022: FiberCreme in hyperlipidemia).
- **2024 baseline reviews/opinions:** `38322231` (*EFSA J* Feb 2024 NDA Panel opinion on extension of use as a novel food) and `38974594` (*Prev Nutr Food Sci* Jun 2024 narrative review on GI health and metabolic diseases).

### 2. Newly Verified 2024–2026 PubMed Additions (`new_pmids`, non-RCT)
No standalone peer-reviewed human RCTs or IMO-only systematic reviews/meta-analyses were published between 2024 and end of 2026. Four verified non-RCT papers provide contextual updates:
- **`41223440`** (*Int J Food Sci Nutr*, Dec 2025, Review): Broad synthesis of prebiotic classes—including IMO—covering microbial selectivity, SCFA fermentation, gut barrier, and metabolic context.
- **`41227744`** (*Foods*, Nov 2025, *in vitro*): 24 h anaerobic human healthy-donor fecal fermentation comparing IMO against arabinogalactan, pectin, inulin, and stachyose; IMO stimulated *Lachnospiraceae* and *Faecalibacterium* and enhanced butyrate production.
- **`43168913`** (*Front Microbiol*, 2026, *in vitro*): Fecal fermentation model using samples from IBD patients (active and remission phases) comparing IMO with lactulose, FOS, MOS, and XOS (*in vitro* assay only; not a clinical efficacy trial).
- **`42450520`** (*Foods*, Jul 2026, food-matrix eGI): Sucrose replacement with IMO vs FOS in cocoa-hazelnut spread reduced *estimated* glycemic index (eGI) from 51.39 to 41.94 (vs 50.71 to 39.90 for FOS) while better preserving texture and sensory quality at low-to-moderate substitution. This is not a human postprandial glucose RCT.

### 3. Screened & Excluded / Pipeline Watch
- **Excluded multi-ingredient RCT (`42158814`, *Int J Med Sci* 2026):** Evaluated a multi-ingredient prebiotic blend targeting *Akkermansia muciniphila* (70 randomized; n=25/group per-protocol). Full-text check showed IMO was only a sub-component inside fermented grape powder alongside FOS and other ingredients, so outcomes cannot be attributed to IMO.
- **Clinical pipeline watch (`NCT05556824`, MHS-1031):** Phase 2 trial of panosyl-isomaltooligosaccharide (ISOThrive Inc.) in PPI-incomplete-response NERD/GERD patients reported positive poster findings at ACG 2026 (Oct 2026 press announcement). Not yet peer-reviewed in PubMed, and evaluates a specific purified panosyl-IMO fraction rather than standard commercial OTC IMO syrups/powders.

### 4. Regulatory & Safety Watch
- No new safety alerts, withdrawals, or adverse-event signals were identified in 2024–2026.
- Following EFSA's Feb 2024 NDA opinion (`38322231`, concluding no safety concern; adult tolerability studied up to 120 g/day), the European Commission adopted **Commission Implementing Regulation (EU) 2025/97** (21 Jan 2025), amending Regulation (EU) 2017/2470 to extend authorized novel-food uses of IMO to additional food categories and food supplements for ages >10 years (with 5-year applicant data protection).

### 5. Rationale for Keeping Tier 4
Safety/regulatory acceptance is strengthened, but human efficacy evidence for generic OTC IMO has not crossed a tier threshold: no new isolated human RCTs, no IMO-specific meta-analysis, and persistent compositional heterogeneity (digestible mono-/disaccharides vs higher-DP α-1,6 oligomers). Reassess once peer-reviewed `NCT05556824` data or dedicated human glycemic/microbiome RCTs are published.

```json
{
  "new_pmids": [
    "41223440",
    "41227744",
    "43168913",
    "42450520"
  ]
}
```