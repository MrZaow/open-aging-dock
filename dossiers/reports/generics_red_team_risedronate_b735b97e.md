<!-- task_key=generics_red_team:risedronate | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `APPROVE` (Tier 1 Rx — Fragility Fracture Prevention Only)

Independent audit completed (reviewer distinct from `agent-57cc8c`). All 5 staged PMIDs resolve cleanly on NCBI PubMed, every headline figure matches the published abstracts verbatim, and clinical framing strictly defers prescribing, dosing, and monitoring to a physician with no direct longevity overclaim. Approval applies specifically to Tier 1 hard-endpoint **fragility fracture prevention in postmenopausal osteoporosis**—not general anti-aging or all-cause mortality reduction. Minor pre-publication edits are recommended below to eliminate `(memory, unverified)` placeholders and tighten safety/label accuracy.

### 1. PubMed & Evidence Verification
- **PMID `10527181` (Harris 1999, *JAMA*, VERT-NA)** — **Verified.** n=2,458 ambulatory postmenopausal women <85 yr with ≥1 vertebral fracture, 3 yr (5 mg/d vs placebo; 2.5 mg/d stopped at 1 yr), calcium 1,000 mg/d + vitamin D up to 500 IU/d if low. New vertebral fractures: −41% (95% CI 18–58%; 11.3% vs 16.3%; P=.003). Nonvertebral fractures: −39% (95% CI 6–61%; 5.2% vs 8.4%; P=.02). Safety including GI was similar to placebo. *Red-team nuance:* high attrition (450 placebo and 489 on 5 mg/d completed 3 yr).
- **PMID `10663363` (Reginster 2000, *Osteoporos Int*, VERT-MN)** — **Verified.** n=1,226 postmenopausal women with ≥2 prevalent vertebral fractures, 3 yr. New vertebral fractures: −49% (p<0.001). GI/AE profile similar to control. *Omitted nuance:* nonvertebral fracture reduction was −33% and borderline non-significant (p=0.06).
- **PMID `11172164` (McClung 2001, *N Engl J Med*, HIP)** — **Verified.** n=5,445 (70–79 yr, confirmed osteoporosis) + n=3,886 (≥80 yr, primarily nonskeletal risk factors). Overall hip fracture: 2.8% vs 3.9% (RR 0.7; 95% CI 0.6–0.9; P=0.02). *Recommend adding exact subgroup split:* 70–79 yr confirmed osteoporosis 1.9% vs 3.2% (RR 0.6; 95% CI 0.4–0.9; P=0.009) vs ≥80 yr nonskeletal risk cohort 4.2% vs 5.1% (P=0.35).
- **PMID `12202466` (Cranney 2002, *Endocr Rev*)** — **Verified.** 8 RCTs (≥1 yr). Pooled RR (≥2.5 mg): vertebral 0.64 (95% CI 0.54–0.77), nonvertebral 0.73 (95% CI 0.61–0.87). *Omitted limitation:* loss to follow-up >20% in most trials and >35% in the largest study.
- **PMID `32813950` (Black 2020, *N Engl J Med*)** — **Verified.** Kaiser Permanente cohort (n=196,129 women ≥50 yr, 277 adjudicated atypical femur fractures [AFF]). Multivariable HR vs <3 mo: 8.86 (95% CI 2.79–28.20) at 3 to <5 yr and 43.51 (95% CI 13.70–138.15) at ≥8 yr; rapid decline after stopping. Correctly tagged as a *class* bisphosphonate cohort. *Recommend adding:* Asian vs White HR 4.84 (95% CI 3.57–6.56); 3-yr benefit-risk modeled 149 hip fractures prevented vs 2 AFF in Whites, vs 91 prevented vs 8 AFF in Asians.

### 2. Longevity / Mortality Reality Check
The draft appropriately states there is no evidence of a broader longevity effect. Live PubMed verification reinforces this:
- **PMID `31424486` (Cummings 2019, *JAMA Intern Med*)**: 38 RCTs (n=101,642) found no significant mortality reduction for osteoporosis drugs overall (RR 0.98; 95% CI 0.91–1.05; I²=0%) or bisphosphonates (21 RCTs, RR 0.95; 95% CI 0.86–1.04), concluding bisphosphonates should only be recommended to reduce fracture risk.
- **PMID `43013305` (*JAMA Netw Open*, 2026)**: Cohort (n=15,099) found similar all-cause mortality for N-bisphosphonates vs denosumab (women ITT HR 0.98; 95% CI 0.87–1.10; men HR 1.09; 95% CI 0.93–1.25), with higher refracture risk after N-BP (women ITT HR 1.14; 95% CI 1.05–1.26; men HR 1.21; 95% CI 1.03–1.42).

### 3. Safety, Contraindications, PK & Monitoring
The `safety` and `pk_liver` fields honestly flag `(memory, unverified)` items due to an earlier PubMed 429 error. Cross-checking the FDA Actonel prescribing label and PubMed (`34535843`) confirms and sharpens them:
- **Contraindications (FDA label):** hypersensitivity, pre-existing hypocalcemia, inability to stand or sit upright for ≥30 min; esophageal abnormalities delaying emptying (stricture/achalasia) appear in warnings/prior labels.
- **Renal cutoff:** **not recommended if CrCl <30 mL/min** (renal clearance falls ~70% at CrCl ~30 mL/min); no adjustment needed at CrCl ≥30 mL/min.
- **PK / hepatic:** poor oral bioavailability (~0.63% for 30 mg tablet per FDA label; `<0.63%` BCS class III in PMID `34535843`), food/cations impair absorption, ~60% absorbed dose distributes to bone (terminal bone half-life ~480 h), excreted unchanged renally, no systemic hepatic metabolism (hepatic dose adjustment unlikely needed).
- **Blood-test & clinical monitoring to add:** serum calcium (correct hypocalcemia before starting), 25-OH vitamin D, creatinine/eGFR (CrCl), baseline dental check/hygiene counseling (rare ONJ risk), and periodic risk-benefit reassessment (~3–5 yr) given AFF duration risk.

### 4. Framing & Schema Checks
- **Doctor-discussion framing:** Strong; `rx: true`, no self-medication, no personal dosing. Note in `dose_form` that `5 mg/day` reflects the historical VERT/HIP trials (weekly/monthly regimens exist clinically—doctor-directed).
- **Category flag:** `category: "muscle"` should be checked against the atlas taxonomy; risedronate acts on bone resorption (osteoclasts), not skeletal muscle.
- **Minor nuance:** Efficacy cited applies to postmenopausal women with established/confirmed osteoporosis; do not extrapolate to men, premenopausal adults, or healthy longevity seekers.