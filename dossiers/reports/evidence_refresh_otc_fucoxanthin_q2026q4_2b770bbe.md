<!-- task_key=evidence_refresh:otc:fucoxanthin:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained — Q4 2026 watch)

A 90-day PubMed watch combining the pre-fetched Q4 2026 feed with targeted live NCBI Entrez (`esearch`/`esummary`/`efetch`) queries for 2024–2026 human RCTs, meta-analyses, and safety updates found **no isolated fucoxanthin monotherapy trial or regulatory reversal** sufficient to upgrade or downgrade Tier 3. Four verified human clinical/meta-analytic records not in `current_pmids` strengthen the evidence log while preserving the existing tier rationale.

#### Newly Verified Human Evidence (2024–2026)

1. **PMID `42966155` (*Phytomedicine*, Nov 2026 — Proof-of-concept RCT)** — 12-week randomized trial evaluating adjunctive oligo-fucoidan, fucoxanthin, and L-carnitine (FFL) in diabetic kidney disease patients on SGLT2 inhibitors (100%) and ACEIs/ARBs (85.5%; per-protocol `n = 55`, ITT `n = 63`). Baseline-adjusted robust ANCOVA showed a 39.40% greater UACR reduction vs control (PP GMR = 0.60; 95% CI: 0.40–0.90; p = 0.01; ITT 32.18%, GMR = 0.67; 95% CI: 0.48–0.93; p = 0.01), stable eGFR (PP GMR = 1.01, p = 0.74; ITT GMR = 1.01, p = 0.78), and lower LDL (GMR = 0.85; 95% CI: 0.76–0.95; p < 0.01; up to 24.28% in baseline dyslipidemia), with no serious adverse events or significant potassium elevations. *Limitation:* multi-ingredient formula and small proof-of-concept sample preclude attributing effects to fucoxanthin alone.
2. **PMID `41599863` (*Nutrients*, Jan 2026 — Double-blind RCT)** — 12-week trial (`n = 100`, 50/arm) testing CKDB-322 (*Lactiplantibacillus plantarum* Q180, 1.0 × 10⁹ CFU/d + *Phaeodactylum tricornutum*, 200 mg/d) in overweight adults (BMI 25–30 kg/m²). Reported statistically significant reductions vs placebo (p < 0.05) in DEXA body fat mass/percentage, CT abdominal fat area, triglycerides, and leptin, with no clinically significant adverse events or laboratory abnormalities. *Limitation:* combination probiotic/microalga intervention; fucoxanthin dose not stated in abstract.
3. **PMID `39327454` (*Eur J Clin Nutr*, Mar 2025 — Systematic Review & Meta-Analysis, PROSPERO CRD42021285084)** — Pooled 36 carotenoid RCTs (45 effect sizes; search through June 17, 2024). Overall carotenoids reduced FBG (MD = −4.54 mg/dL; 95% CI: −5.9 to −3.2; n = 45) and HbA1c (MD = −0.25%; 95% CI: −0.4 to −0.11; n = 22). In type 2 diabetes, **astaxanthin and fucoxanthin** combined reduced FBG by 4.36 mg/dL (95% CI: −6.13 to −2.6; n = 10). *Limitation:* certainty of evidence rated **very low** (small sample sizes, indirectness) and fucoxanthin is pooled with astaxanthin.
4. **PMID `39275314` (*Nutrients*, Sep 2024 — Double-blind RCT, NCT05759910)** — 12-week parallel-arm study (`n = 43` older adults, 64.3 ± 6.0 yr) comparing 1,100 mg/d *P. tricornutum* extract (8.8 mg/d fucoxanthin) vs placebo. Found signals (`p < 0.05` or tendencies `p < 0.10`) in word recall, picture recognition reaction time, Stroop color-word, choice reaction time, digit vigilance, insulin sensitivity, and perceived sleep quality, without negative blood-panel or side-effect findings. *Limitation:* small cohort and most cognitive changes were observed over time rather than between groups.

#### Other Pre-Fetched Q4 2026 Hits
Remaining pre-fetched records are non-clinical or off-target for tier movement: `43070814` (*Chem Biodivers*, Nov 2026; PRISMA review of *in vitro*/*in vivo* antihypertensive seaweed bioactives noting clinical trials remain needed), `43186415` (*Tissue Cell*, Dec 2026) and `43063836` (*Ecotoxicol Environ Saf*, Nov 2026) (preclinical toxin-attenuation models), plus formulation, biotechnology, simulation, or non-fucoxanthin items (`43171773`, `43024180`, `43104242`, `43217935`).

#### Safety & Regulatory Check
No new 2024–2026 fucoxanthin-specific clinical safety alert was identified in PubMed. The EFSA NDA novel food opinion on ethanolic *P. tricornutum* extract (`37448447`, Jul 2023) remains unchanged: safety at 437 mg/day was **not established** under Regulation (EU) 2015/2283 due to incomplete compositional/process data, lack of QPS status, adverse findings at the lowest tested dose (750 mg/kg bw/day LOAEL) in a 90-day rodent study, and low MoE / unaddressed phototoxicity concerns for pheophorbide A and pyropheophorbide A. Tier 3 remains accurate.

```json
{
  "new_pmids": [
    "42966155",
    "41599863",
    "39327454",
    "39275314"
  ]
}
```