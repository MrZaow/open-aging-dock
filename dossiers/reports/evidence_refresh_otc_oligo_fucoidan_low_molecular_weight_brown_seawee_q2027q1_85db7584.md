<!-- task_key=evidence_refresh:otc:oligo_fucoidan_low_molecular_weight_brown_seawee:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Refresh Summary (90-Day Watch)

**Candidate:** Oligo-Fucoidan (low-molecular-weight brown seaweed fucoidan) — OTC  
**Current Tier:** Tier 4 → **CONFIRMED**

The anchor 2026 gerontology RCT (`PMID 41124892`, *Arch Gerontol Geriatr*, Jan 2026) is already indexed in `current_pmids` (12-week, double-blind, placebo-controlled, 3-arm trial in n = 60 adults aged ≥60 years showing improved grip strength [p < 0.001, r = 0.82; 64.7% > MCID] and 6MWT distance [p < 0.001; 47.1% > MDC], no significant muscle mass gain, calf circumference decline only in placebo [p = 0.012], and no reported adverse events).

Live NCBI `efetch.fcgi` XML verification confirmed four additional 2025–2026 records not yet in `current_pmids`:

- **PMID 42966155 (*Phytomedicine*, Nov 25, 2026 — Proof-of-concept RCT):** 12-week adjunctive trial of a **multi-ingredient** standardized marine formula (**FFL**: oligo-fucoidan + fucoxanthin + L-carnitine) in diabetic kidney disease patients on SGLT2 inhibitors (100%) and ACEIs/ARBs (85.5%). Baseline-adjusted robust ANCOVA showed greater UACR reduction vs control (PP n = 55: 39.40%, GMR = 0.60, 95% CI 0.40–0.90, p = 0.01; ITT n = 63: 32.18%, GMR = 0.67, 95% CI 0.48–0.93, p = 0.01), stable eGFR (PP GMR = 1.01, p = 0.74; ITT GMR = 1.01, p = 0.78), and lower LDL (GMR = 0.85, 95% CI 0.76–0.95, p < 0.01; up to 24.28% reduction with baseline dyslipidemia), with no serious adverse events or significant potassium elevations. **Limitation:** Combination formulation prevents attributing efficacy to oligo-fucoidan alone.
- **PMID 40868223 (*Biomedicines*, Aug 13, 2025 — Pilot RCT):** Double-blind, placebo-controlled pilot trial in 16 women with uterine leiomyomas (n = 8/group; 4 g/day oligo-fucoidan vs placebo, 6 months). Reported a statistically significant reduction in fibroid number and improved quality-of-life domains (WHOQOL-BREF / MDQ), with no serious adverse events or clinically significant safety-lab changes. **Limitation:** Severely underpowered pilot (n = 16) in a gynecological rather than aging-endpoint indication.
- **PMID 41826384 (*Sci Rep*, Mar 13, 2026 — Single-arm exploratory study):** Non-randomized, open-label study of oligo-fucoidan (2.2 g/day, 12 weeks) plus standard care in n = 46 patients with chronic respiratory diseases under relatively low ambient PM₂.₅ (11.1 ± 4.0 to 14.7 ± 10.3 µg/m³). Descriptive biomarker profiling only (including lower IL-8 at later time points and positive PM₂.₅–serum mercury correlation); no causal inference possible without a control arm.
- **PMID 42470849 (*Cancer Treat Res Commun*, 2026 — Personal View / Review):** Evaluates oligo-fucoidan as an investigational oncology adjunct and emphasizes that mechanistic pathways remain preclinical while small RCTs in metastatic colorectal cancer and unresectable HCC still require larger validation for ORR, PFS, OS, treatment completion, relative dose intensity, standardized formulations, pharmacokinetics, drug–drug interactions, and safety surveillance.

### Safety, Regulatory & Surveillance Notes

- **FDA / EFSA alerts (2024–2026):** No FDA recalls, market withdrawals, or EFSA acute toxicity alerts specifically targeting oligo-fucoidan or low-molecular-weight fucoidan were identified. Routine seaweed-extract considerations remain unchanged: theoretical anticoagulant/antiplatelet interaction risk (heparin-like sulfated polysaccharide structure), residual iodine variability across extracts, and EU Novel Food (Regulation (EU) 2015/2283) compliance notifications for concentrated/isolated extracts.
- **Database note:** Both the pre-fetched recent query and follow-up `esearch`/`esummary` calls encountered NCBI HTTP 429 rate limits; direct `efetch.fcgi` XML retrieval succeeded for all 5 evaluated PMIDs (`42966155`, `42470849`, `41826384`, `40868223`, `41124892`).

### Rationale for CONFIRMED

None of the newly indexed 2025–2026 publications provides a large, independent, single-ingredient human RCT on hard aging outcomes, a definitive human meta-analysis, or an acute safety signal. Maintaining **Tier 4** while indexing these 4 PMIDs keeps the atlas aligned with current evidence.

```json
{
  "new_pmids": [
    "42966155",
    "40868223",
    "41826384",
    "42470849"
  ]
}
```