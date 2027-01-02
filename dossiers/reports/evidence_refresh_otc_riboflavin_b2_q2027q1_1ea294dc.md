<!-- task_key=evidence_refresh:otc:riboflavin_b2:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

A 90-day PubMed living-evidence refresh (screening the 8 pre-fetched 2026–2027 entries plus a live NCBI E-utilities search of 2024–2026 riboflavin RCTs, systematic reviews, and meta-analyses) and a regulatory safety check found **no evidence supporting a tier upgrade or downgrade** for oral OTC riboflavin (vitamin B2). Existing anchor PMIDs (`9484373`, `33779525`, `39404918`, `29629048`, `20974610`, `8604671`, `8843991`) accurately reflect its established role in migraine prophylaxis and saturable oral pharmacokinetics.

---

### Newly Verified High-Relevance Literature (added to `new_pmids`)

1. **Gut microbiome RCT in older adults — PMID `43211735`** (*Am J Clin Nutr*, 2026 Dec 18; DOI `10.1016/j.ajcnut.2026.101685`, NCT05803811). Double-blind, placebo-controlled 12-week trial in **N = 348 healthy older adults (50–70 y)** testing **colon-targeted** vitamin B2 (1.4, 10, or 75 mg/day) vs placebo. Relative abundance shifted mainly at 10 and 75 mg at weeks 4 and 12 (notably *Allochristensenella* lineage, p_adjusted ≤ 0.001; *Lachnospiraceae*-associated taxa vs baseline, p_adjusted ≤ 0.05). The 75 mg dose transiently increased fecal butyrate at week 4 vs placebo (p_adjusted ≤ 0.05), while overall microbial diversity was unchanged. Critically, the intervention was safe and well tolerated with **no between-group differences on clinical, inflammatory, oxidative stress, or GI endpoints**. Note: colon-targeted release differs pharmacokinetically from conventional OTC riboflavin absorbed proximally.
2. **Blood pressure Cochrane review — PMID `41123035`** (*Cochrane Database Syst Rev*, 2025 Oct 22; DOI `10.1002/14651858.CD015464.pub2`). Pooled 4 adult RCTs (374 total participants; 3 of 4 at overall high risk of bias; included *MTHFR* C677T subgroup analyses). Evidence was **very low-certainty** for systolic BP (MD −1.94 mmHg, 95% CI −5.74 to 1.86; P = 0.32; 3 studies, n = 320) and diastolic BP (MD −3.03 mmHg, 95% CI −5.97 to −0.09; P = 0.04; 2 studies, n = 271). Adverse events showed little to no difference (1 RCT, n = 54; 2 vs 1 events; low-certainty).
3. **Neurological mitochondrial systematic review — PMID `41720188`** (*J Nutr*, 2026 Jul; DOI `10.1016/j.tjnut.2026.101427`). Synthesized 23 studies (6 in vitro, 10 rodent, 7 clinical trials). Confirmed mechanistic flavin-cofactor modulation of redox and mitochondrial complex activity, but concluded human clinical regimens remain insufficiently defined for most neurological disorders, with clearer dosing established only for stroke and migraine (no effect in demyelinating disease).
4. **Inherited metabolic diseases (IMDs) efficacy & safety review — PMID `42046426`** (*J Inherit Metab Dis*, 2026 May; DOI `10.1002/jimd.70190`). Reviewed 381 articles across 33 IMDs; confirmed high response (>75%) in MADD type 3 (n = 536, 93.1%), RTD 2/3 (n = 94, 90.4%), ACAD9 (n = 29, 75.9%), and FAD transporter deficiency (n = 5, 100%), uncertain in complex I/II deficiency, and ineffective in MADD type 1. Adverse effects were infrequent and mild. These rare monogenic indications do not justify upgrading general-aging OTC tiering.

### Other Screened Records & Safety Watch

- **Confounded combination RCT — PMID `40507089`** (*Nutrients*, 2025 May 27; n = 43, 4 weeks): 100 mg vitamin B1 + 100 mg vitamin B2 reduced PSS, PSQI, and ESS scores vs placebo (p < 0.05) with no anxiety benefit; co-administration with B1 prevents attribution to riboflavin alone (not added to `new_pmids`).
- **Pre-fetched records excluded as off-scope**: `43254193` (*Leishmania* flavin derivatives), `43253760` (laying hens/melatonin), `43245272`/`43245271`/`43245265` (ophthalmic corneal cross-linking / keratitis), `43225523` (mosquito microbiota), and `43210197` (verteporfin PDT).
- **Regulatory/safety status (through 2026)**: No new FDA, EFSA, or NIH safety alerts or restrictions identified. Neither NIH nor EFSA has established a Tolerable Upper Intake Level (UL) for oral riboflavin, consistent with saturable intestinal absorption and rapid urinary excretion.

### Rationale for Retaining Tier 3

No standalone human RCT demonstrates longevity, healthspan, or systemic aging-biomarker benefit beyond established migraine prophylaxis and rare flavin-responsive IMDs. The landmark colon-targeted B2 RCT (`43211735`) is biologically interesting for gut microbiome modulation in 50–70 y adults but neutral on systemic clinical, inflammatory, and oxidative-stress outcomes, and the Cochrane review (`41123035`) downgrades cardiometabolic BP claims to very low certainty. Tier 3 remains accurate.

```json
{
  "new_pmids": [
    "43211735",
    "41123035",
    "41720188",
    "42046426"
  ]
}
```