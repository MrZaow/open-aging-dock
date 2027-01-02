<!-- task_key=evidence_refresh:otc:squalene_shark_olive_or_amaranth_derived_lipid:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Evidence Refresh Verdict: CONFIRMED (Tier 4, OTC)

The existing **Tier 4** rating for oral OTC **squalene (shark, olive, or amaranth-derived lipid)** remains accurate as of January 2027. No replicated human longevity/geroprotection RCT, oral-supplement meta-analysis, or FDA/EFSA safety alert warrants revising the tier or core claims.

### 2. Baseline vs. Pre-Fetched Watch Screening
- **Current baseline PMIDs** anchor on older, small or acute/surrogate studies: `8739021` (1996, *J Clin Pharmacol*, n=102, 20 wk, 860 mg/day ± low-dose pravastatin in hypercholesterolemia), `19522983` (2009, *Clin Exp Dermatol*, n=40 women >50 y, 13.5–27 g/day for 90 days, skin procollagen/UV DNA markers with transient adverse effects), `10998465` (2000, *Atherosclerosis*, single-dose cholesterol synthesis in 16 males), and `10778871` (2000, *Metabolism*, postabsorptive squalene with stanol ester in 11 males).
- **Pre-fetched PubMed feed:** The automated recent query failed (`HTTP Error 429`), and all 6 pre-fetched records were off-target for oral OTC squalene: dermatophytosis/antifungal resistance (`43247958`, `43164933`), olive oil chemical profiling (`43138984`), parenteral **MF59** influenza vaccine adjuvants (`43093820`, `42998534`), and childhood FH biomarker screening (`42845053`).

### 3. Live PubMed Verification (2024–2026)
- **PMID `39804624` (2025 Jun, *J Med Food*, Systematic Review):** Evaluated 47 human studies (searched Feb 2023) on oral supplements for photoprotection, including squalene. Strongest evidence favored polyphenols, carotenoids, and *Polypodium leucotomos* rather than squalene; overall evidence remained constrained by small samples and short durations.
- **PMID `38402329` (2024 Feb, *Sci Rep*, `IRCT20200927048848N3`):** Open/standard-care-controlled RCT (n=602 hospitalized COVID-19 patients; 301/arm) testing pumpkin-seed-oil sublingual squalene microemulsion (5 drops q4h × 5 days + standard care vs. standard care alone). Reported higher 30-day post-discharge survival (94.7% vs. 81.4%, p<0.001) and lower re-hospitalization (19.3% vs. 46.8%, p<0.001). Although not retracted, it lacks a matched placebo in the abstract, reflects an acute inpatient infectious adjunct rather than chronic aging/OTC prevention, and remains un-replicated; it does not justify upgrading Tier 4.
- **PMID `42252014` (2026 Oct, *Food Chem Toxicol*):** RIFM fragrance ingredient safety assessment for squalene (CAS 111-02-4; abstract unavailable in PubMed XML). Topical/fragrance scope only, not an oral toxicity signal.
- **Excluded / preclinical context:** `42451184` (2026, *Nutrients*, fish-derived lipids RCT in endometriosis, n=46) did not specify squalene in its abstract. Recent mechanistic/animal papers—e.g., `42942341` (2026, *Life*, endothelial inflammation with tocotrienol-rich fraction) and `41695813` (2026, *Food Sci Biotechnol*, muscle atrophy in C2C12/mice)—do not shift human evidence.

### 4. Non-PubMed Watch Item & Safety Check
- **Non-PubMed 2026 trial:** Functional Food Center (`ffhdj.com`) journals reported an open-label 84-day trial (n=180 across 6 arms; 300/600/900 mg/day oral squalene) in stable ischemic heart disease claiming dose-dependent reductions in blood pressure, CRP, CK-MB, IMA, and Troponin I, plus higher ATP/NAD:NADH/CoQ10. Because it is **not PubMed-indexed**, open-label, and un-replicated, it is logged for future monitoring only—not as an upgrade trigger.
- **Safety / Regulatory:** No 2024–2026 FDA or EFSA bans, alerts, or new restrictions on oral squalene supplements were identified, and PubMed returned 0 hits (2020–2027) for `squalene[tiab] AND "lipoid pneumonia"[tiab]`. Existing high-dose oral tolerability caveats (`19522983`) remain appropriate.

### 5. Recommendation
Maintain **Tier 4** and append verified PMIDs `39804624`, `38402329`, and `42252014`. Re-evaluate if the 2026 IHD findings or comparable cardiometabolic/skin-aging hypotheses are replicated in PubMed-indexed, double-blind, placebo-controlled RCTs.

```json
{
  "new_pmids": [
    "39804624",
    "38402329",
    "42252014"
  ]
}
```