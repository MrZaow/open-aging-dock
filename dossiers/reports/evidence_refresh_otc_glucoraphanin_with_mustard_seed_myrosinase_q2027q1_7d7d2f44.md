<!-- task_key=evidence_refresh:otc:glucoraphanin_with_mustard_seed_myrosinase:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh Summary

**Verdict:** `CONFIRMED` at **Tier 2** (OTC).

The pre-fetched recent PubMed query hit HTTP 429, so live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) queries were executed across 2024–2027 human clinical trials, systematic reviews, meta-analyses, and safety literature (covering glucoraphanin, sulforaphane, myrosinase, and mustard seed), supplemented by regulatory safety searches for FDA and EFSA alerts.

### Core Evidence Status (`current_pmids`)

- The anchor pharmacokinetic trial (**PMID 41692762**, *Sci Rep* 2026 Feb 15) is already in the corpus. In 16 healthy adults (randomized double-blind crossover), adding mustard-seed exogenous myrosinase to a glucoraphanin-rich broccoli seed extract (with ascorbic acid) approximately doubled sulforaphane bioavailability (39.8 ± 3.1% vs. 18.6 ± 3.1%) and tripled early 8-hour conversion (25.4 ± 2.7% vs. 8.0 ± 2.7%), while four gut microbial glucoraphanin-converting genes correlated with conversion efficiency (p < 0.0155).
- Existing foundational context in the corpus—including the 2018 mustard-seed cooked-broccoli trial (**PMID 29806738**), the 2025 *Nature Microbiology* prediabetes trial (**PMID 39929977**), and the 12-week thyroid safety RCT (**PMID 30735751**)—remains accurate and uncontradicted.

### Newly Verified 2025–2026 Evidence (Added to `new_pmids`)

Four newly verified human clinical records were identified outside `current_pmids`. Importantly, these evaluate glucoraphanin or sulforaphane broadly rather than specifically isolating mustard-seed myrosinase co-formulation, so they serve as downstream clinical and safety context rather than a basis to upgrade or downgrade the tier:

1. **PMID 41669080** (*Front Nutr*, 2026) — **42-month pilot RCT** (`n = 26` randomized; 10 glucoraphanin, 9 placebo completed, ages 63–90 with memory impairment). Oral glucoraphanin `30 mg/day` produced a significant group × time-point interaction on Memory Performance Index scores (p = 0.012) and better immediate/delayed free recall (p < 0.001, p = 0.012), with a marginal 42-month endpoint difference (p = 0.079) and no significant change in MCI conversion/reversion. No severe intervention-related adverse events were reported. Small pilot size precludes tier promotion.
2. **PMID 41754227** (*Nutrients*, 2026 Feb 23) — **Double-blind randomized crossover RCT** (`n = 15`). Two weeks of high-glucoraphanin broccoli powder (`320 μg`, reconstituted with hot water) showed no significant Time × Supplement interactions (p > 0.05) for strength, CK, soreness, range of motion, or swelling after eccentric exercise—underscoring sensitivity to low dose and thermal preparation method.
3. **PMID 40041932** (*Cancer Prev Res (Phila)*, 2025 Jun 2; NCT03232138) — **12-month Phase II RCT** in former smokers (`n = 37` completers, potential dose `95 μmol/day` sulforaphane). Bronchial histopathology was unchanged, but Ki-67 proliferation index decreased (−20% vs. +65% placebo, p = 0.014; 3+ positive Ki-67 −44% vs. +71%, p = 0.004), with greater bioavailability correlating with larger Ki-67 reductions (p for trend = 0.019). No severe adverse events occurred.
4. **PMID 41184790** (*BMC Psychiatry*, 2025 Nov 3) — **Systematic review & meta-analysis** (4 RCTs, `n = 369`) in schizophrenia. No significant PANSS total or positive symptom gains, modest 12-week negative-symptom improvement (MD = −1.06, p = 0.02; not sustained at latest follow-up), improved general psychopathology (MD = −1.5, p = 0.02), lower LDL/triglycerides/total cholesterol, and reduced discontinuation (RR = 0.68, p = 0.02).

### Additional Context & Safety Check

- Additional verified 2025–2026 records (not included in the 4-PMID cap) show a similar pattern: reduced Social Responsiveness Scale scores with no adverse-event increase in ASD (**PMID 41275316**, 6 RCTs, `n = 333`), and null liver-enzyme changes over 8 weeks in women with NAFLD (**PMID 42228225**, `n = 32`).
- No new FDA or EFSA safety alerts, recalls, or hepatotoxicity/thyroid warning signals were identified for glucoraphanin paired with mustard-seed myrosinase.

### Rationale for Tier Stability

Tier 2 accurately reflects strong human pharmacokinetic proof for mustard-seed myrosinase co-administration paired with modest, heterogeneous, pilot-scale downstream clinical outcomes and a reassuring safety profile across 12-to-42-month studies.

```json
{
  "new_pmids": [
    "41669080",
    "41754227",
    "40041932",
    "41184790"
  ]
}
```