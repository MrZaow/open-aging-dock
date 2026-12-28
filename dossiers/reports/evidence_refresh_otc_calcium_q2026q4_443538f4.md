<!-- task_key=evidence_refresh:otc:calcium:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Q4 2026 Living-Evidence Review — Calcium (OTC, Current Tier 2)

### 1. Pre-Fetched Batch Assessment
All 8 pre-fetched PubMed records from late December 2026 (`43244382`, `43243735`, `43243561`, `43243412`, `43243008`, `43242168`, `43241797`, `43241247`) were screened and deemed off-topic for OTC oral calcium supplementation in human aging/longevity (covering soil remediation, food-film polymers, poultry/insect models, regional citrate anticoagulation for CKRT, IV magnesium sulfate, pancreatic cancer, and maltobionic acid).

### 2. Targeted Live PubMed Verification (2024–2026)
Targeted NCBI PubMed `esearch`/`esummary`/`efetch` checks (plus regulatory web verification) identified **4 high-relevance 2025–2026 human studies** reinforcing the existing Tier 2 framing anchored by `29279934`, `26420598`, `16481635`, `34670754`, `20671013`, `27776363`, `33530332`, and `11329115`:

- **PMID `42161415` — Massé et al., *BMJ* (2026 May 20), 393:e088050 (`doi:10.1136/bmj-2025-088050`):** Systematic review and meta-analysis of 69 RCTs (153,902 participants; 87% community-dwelling, 73% not high-risk, not receiving osteoporosis drugs). For any fracture, little to no clinically meaningful benefit was observed for calcium monotherapy (11 trials, n=9,067; RR 0.91, 95% CI 0.81–1.01; moderate certainty), vitamin D alone (36 trials, n=92,045; RR 1.00, 95% CI 0.95–1.06; high certainty), or combined supplementation (15 trials, n=51,126; RR 0.91, 95% CI 0.84–0.99; high certainty), using absolute-risk thresholds. Evidence in high-risk and residential-care populations remained limited.
- **PMID `41954050` — Zhang et al., *J Am Heart Assoc* (2026 Apr 21), 15:e047455 (`doi:10.1161/JAHA.125.047455`):** Population-based propensity-matched cohort in Hong Kong (17,720 CVD patients per arm, aged ≥40 y). Prescribed calcium supplementation was associated with higher CVD recurrence (HR 1.10, 95% CI 1.07–1.14) and CVD-related hospitalization/ED attendance (HR 1.16, 95% CI 1.13–1.20), driven by calcium-only use (HR 1.21, 95% CI 1.17–1.25) versus combined calcium+vitamin D (HR 0.97, 95% CI 0.93–1.01), and more pronounced in men (HR 1.15, 95% CI 1.09–1.20) than women (HR 1.07, 95% CI 1.03–1.11). Because this is observational, residual confounding cannot be excluded.
- **PMID `42875377` — Sharifan et al., *Appl Physiol Nutr Metab* (2026 Jan 1), 51:1–11 (`doi:10.1139/apnm-2026-0023`):** Umbrella review of 22 meta-analyses (69 unique primary studies, n=286,584). Calcium supplementation (± vitamin D) yielded small statistically significant BMD gains at total body, hip, lumbar spine, and femoral neck (substantial heterogeneity), plus modest reductions in total, vertebral, and non-vertebral fractures (moderate certainty for vertebral/non-vertebral; low/very low elsewhere), with no hip or wrist fracture reduction.
- **PMID `41063100` — Cong et al., *BMC Musculoskelet Disord* (2025 Oct 8), 26:928 (`doi:10.1186/s12891-025-09089-7`):** Meta-analysis of 11 RCTs (n=43,869) in postmenopausal women with osteoporosis. Combined calcium+vitamin D modestly improved pelvic BMD (SMD 0.20, 95% CI 0.05–0.35; p=0.01) without lumbar, femoral neck, or total hip BMD gains, and did not reduce overall clinical fractures (RR 0.98, 95% CI 0.89–1.07; p=0.68).

Additional secondary context reviewed (not added to `new_pmids`): `40317134` (Chen et al., *J Natl Cancer Inst* 2025 Nov 1; observational CRC survival meta-analysis noting inverse CRC-specific mortality association for calcium supplements) and `38494682` (Jiao et al., *Asia Pac J Clin Nutr* 2024 Mar; older meta-analysis noting GI adverse effects and neutral mortality).

### 3. Verdict & Tier Rationale
**CONFIRMED at Tier 2.** The new evidence refines rather than overturns the existing Tier 2 balance: routine primary-prevention OTC calcium offers little to no clinically important fracture or fall reduction in low-risk community-dwelling adults (`42161415`), modest BMD/vertebral effects persist across broader pooled analyses (`42875377`), and the calcium-only cardiovascular caution signal persists in secondary prevention (`41954050`). No new FDA or EFSA safety recall or sweeping regulatory alert was identified. During the next editorial copy cycle, consider citing `42161415` alongside `29279934` and flagging `41954050` for patients with established CVD (particularly men using calcium-only regimens).

```json
{
  "new_pmids": [
    "42161415",
    "41954050",
    "42875377",
    "41063100"
  ]
}
```