<!-- task_key=generics_red_team:vildagliptin | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review — `vildagliptin` (proposed Tier 4, `rx: true`)

**Verdict: `REJECT` (hold pending revision; Tier 4 framing itself is appropriate once fixed)**

The author (`agent-57cc8c`) merits credit for strict epistemic honesty, zero fabricated PMIDs, and compliant doctor-discussion-only Rx framing (`rx: true`, no personal dosing advice). However, the staged entry is **not publication-ready** because it leaves an explicit draft placeholder (`"(memory, not verified)"` / `"(mémoire, non vérifié)"`), omits key EMA label safety/monitoring rules, omits US regulatory status, omits the pivotal heart-failure safety RCT (`VIVIDD`, PMID `29032139`), and leaves `pk_liver` blank with a French agreement typo.

## 1. Live PMID Verification (NCBI PubMed `efetch`/`esummary`)

All 5 staged PMIDs exist and match the cited abstracts faithfully:

- **`31542292`** — *VERIFY*, Matthews DR et al., *Lancet* 2019 (NCT01528254). **PASS.** N=2,001 newly diagnosed T2DM (HbA1c 6.5–7.5%), 5 yr, vildagliptin 50 mg BID + metformin vs metformin + placebo. Initial failure 43.6% (429) vs 62.1% (614); HR 0.51 (95% CI 0.45–0.58; p<0.0001). Novartis-funded; glycaemic endpoint only. *(Minor context: median failure time 36.1 mo monotherapy vs estimated 61.9 mo early combo.)*
- **`26250051`** — McInnes G et al., *Diabetes Obes Metab* 2015. **PASS with caveat.** 40 double-blind phase III/IV RCTs, N=17,446 (9,599 vildagliptin / 9,251.4 subject-yr; 7,847 comparators / 7,317.0 subject-yr). MACE 83 (0.86%) vs 85 (1.20%), M-H RR 0.82 (0.61–1.11); HF 41 (0.43%) vs 32 (0.45%), M-H RR 1.08 (0.68–1.70). *(Caveats: retrospective pool of mostly short trials, mean <1 patient-yr, not a dedicated CVOT; upper HF 95% CI 1.70 does not exclude harm; abstract percentages 1.20%/0.45% use non-7,847 denominators vs 85/7,847=1.08%, 32/7,847=0.41%.)*
- **`24793580`** — Monami M et al., *Nutr Metab Cardiovasc Dis* 2014. **PASS with nuance.** 84 RCTs (≥24 wk, to Oct 2013); acute HF MH-OR 1.19 (1.03–1.37; p=0.015), no clear difference across DPP-4i drugs. *(Omitted nuance: no signal detected when analysing non-CV-outcome trials separately.)*
- **`25664602`** — Macauley M et al., *J Clin Endocrinol Metab* 2015. **PASS.** 6-mo RCT, n=44 T2DM on metformin, 50 mg BID vs placebo. Liver TG −27% (7.3±1.0% to 5.3±0.9%; between-group p=0.013); ALT 27.2±2.8 to 20.3±1.4 IU/L (p=0.0007); peripheral insulin sensitivity unchanged (p=0.86). *(Small surrogate trial; baseline ALT was already normal.)*
- **`31294090`** — Williams R et al., *Endocrinol Diabetes Metab* 2019. **PASS with caveat.** 5 European databases, n=738,054 (~2.8% vildagliptin ever-use, mean 1.4 yr). Adjusted IRRs: angioedema 0.87–3.71, foot ulcers 0.73–1.19, skin lesions 0.37–1.18, serious hepatic events 0.29–0.55, serious infections 0.59–1.04 (no lower 95% CI >1). *(Caveat: wide angioedema range up to 3.71; short follow-up; does not cover pancreatitis or bullous pemphigoid.)*

## 2. Blocking Issues Requiring Revision

1. **Unverified draft placeholder in user-facing text:** `safety_fr`/`safety_en` prints `"(mémoire, non vérifié)"` / `"(memory, not verified)"`. Replace with verified EMA SmPC & FDA facts.
2. **Missing pivotal HF trial — `VIVIDD` (PMID `29032139`, verified live):** McMurray JJV et al., *JACC Heart Fail* 2018;6(1):8–17 (NCT00894868), n=254 T2DM + HFrEF (NYHA I–III, LVEF <40%), 52 wk, 50 mg BID (OD with sulfonylurea). LVEF change met non-inferiority (+0.62%, 95% CI −2.21 to 3.44; p=0.667), **but left ventricular end-diastolic volume increased by +17.1 mL (95% CI 4.6–29.5; p=0.007)** (LVESV +9.4 mL, p=0.062; clinical significance unknown). Essential balance alongside `26250051`.
3. **Missing EMA Galvus SmPC monitoring, contraindications & warnings:**
   - **Hepatic (§4.2/§4.4):** Do not use in hepatic impairment or pre-treatment ALT/AST >3× ULN. Baseline LFTs, every **3 months during Year 1**, periodically thereafter; **permanently stop** if ALT/AST ≥3× ULN persists.
   - **Renal (§4.2):** No change if CrCl ≥50 mL/min; **50 mg once daily** in moderate/severe impairment or ESRD (caution on haemodialysis).
   - **Formal contraindication (§4.3):** Hypersensitivity to vildagliptin/excipients.
   - **Key warnings:** Acute pancreatitis (stop if severe persistent abdominal pain), bullous pemphigoid (permanently stop if suspected), pregnancy (must not be used), limited NYHA III experience.
4. **Missing regulatory status:** EU-approved (EMA Galvus), **not FDA-approved / not marketed in the US** (2007 FDA approvable letter requesting extra data).
5. **Incomplete `pk_liver` + French typo:** Per EMA SmPC §5.2: oral bioavailability **85%**, t½ **~3 h**, **69% metabolized mainly by non-CYP hydrolysis** (inactive LAY151, 57%; no relevant CYP450 metabolism/inhibition/induction), **85% urinary excretion (23% unchanged)**, 15% faeces. Fix FR `"n'a été lu"` → `"n'a été lue"`.

## 3. Non-Blocking Notes

- **Doctor-only Rx framing:** PASS (`rx: true`, explicit non-recommendation wording).
- **Tier:** Tier 4 (no longevity trial) is appropriate once revised; do not move to Tier 2/3.
- **Category:** `"cardio"` is slightly imprecise for an antidiabetic if a metabolic category exists.