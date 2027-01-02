<!-- task_key=supplement_red_team:puerarin_kudzu_isoflavone_c_glycoside | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

### Red-Team Review — `puerarin_kudzu_isoflavone_c_glycoside` (Proposed Tier 4)

**Verdict: `APPROVE` (retain Tier 4).** Every staged PMID resolves live on NCBI PubMed, the clinical framing is conservative and free of hype, and no fabricated claims or unsafe dosing recommendations were detected. Below are verification details plus minor omissions recommended for a follow-up edit.

#### 1. Live PubMed Verification of Staged PMIDs (6/6 Valid)
- **PMID `36076498`** (Kwok MK et al., 2022 Sep, *Biomed Pharmacother*) — **Accurate.** 2-way double-blind placebo-controlled crossover RCT in 217 Chinese men (18–50 y, no CVD), 90.2 mg/d oral puerarin vs placebo, 4-week washout. Primary outcome lipid profile was null (LDL mean diff `-0.02 mmol/L`; abstract prints 95% CI `-0.09 to -0.06`, an apparent sign typo rightly omitted in the staged entry). Exploratory fasting glucose: `-0.13 mmol/L` (95% CI `-0.25 to -0.008`). No differences in BP, testosterone, hs-CRP, PT, liver or renal function. Note: **PMID `37690802`** (*Hong Kong Med J*, 2023 Aug) is an abridged secondary publication of the same trial, not a second RCT.
- **PMID `34032731`** (Li W et al., 2021 May, *Medicine (Baltimore)*) — **Accurate with quality caveat.** Total n=51 (non-obese n=21; obese tx n=15; obese control n=15), Diane-35 + metformin 1.5 g/d ± oral puerarin 150 mg/d × 3 mo. Higher SHBG and SOD in puerarin arms; lower SBP, total cholesterol, and testosterone vs baseline in obese patients. **Quality flag:** the PubMed abstract erroneously says "premature ovarian failure (POF)" despite the PCOS title/conclusion and labels both obese arms "group 1". Flagging these editorial flaws further justifies Tier 4.
- **PMID `38879879`** (Li BY et al., 2024 Oct, *Clin Nutr ESPEN*, NCT05076058) — **Accurate.** Triple-blind RCT in 121 MRI-diagnosed NAFLD adults (112 completed), 24 weeks. Combined SPS tablets (3 tabs twice daily; per tablet ~23.0 mg silybin, 11.4 mg puerarin [~68.4 mg/d], 10.9 mg salvianolic acid). Primary LFC endpoints (absolute `-0.52%`, relative `-4.57%`) were non-significant (`p > 0.05`); secondary hs-CRP (`-6.76%`) and ALDH activity (`+18.1%`) reached `p < 0.05`. Puerarin is not isolated.
- **PMID `40391374`** (Fan H et al., 2025, *Front Pharmacol*, CRD42022371583) — **Accurate.** Meta-analysis of 29 RCTs (n=2,480) of **puerarin injection** (not oral) for CHF: LVEF MD `6.22` (95% CI `3.11–9.33`), total effectiveness RR `1.26` (95% CI `1.21–1.31`). Authors explicitly note suboptimal evidence quality and heterogeneity.
- **PMID `42287101`** (Yang P et al., 2026 Dec, *J Liposome Res*) — **Accurate.** Preclinical liposome formulation study confirming poor oral bioavailability from low solubility and permeability.
- **PMID `40099674`** (Lei Y et al., 2025 Dec, *Phytother Res*) — **Accurate.** Review concluding further work is needed to improve bioavailability and expand clinical application.

#### 2. Efficacy & Omitted Human Evidence
The staged entry does **not** overhype efficacy and properly qualifies `"only oral double-blind randomized trial read"` with `"lu"/"read"`. However, three additional verified human studies should be considered in an update:
- **PMID `30245282`** (Yang et al., 2018 Oct, *Clin Ther*, NCT02254655): Open-label RCT (n=119 active RA, 400 mg puerarin/d × 24 wk; route unstated in abstract). Tiny CIMT difference (`-0.003` vs `+0.019 mm`, `P < 0.001`) and HOMA-IR (`-0.40` vs `-0.05`, `P < 0.001`); authors note double-blind placebo-controlled trials are still required.
- **PMID `38777572`** (2024 Nov, *Gut*, ChiCTR1900022488): Translational study including a 1-week oral puerarin intervention in carotid plaque patients reducing *Prevotella copri* and plasma TMAO.
- **PMID `22578529`** (Penetar et al., 2012 Nov, *Drug Alcohol Depend*): Double-blind crossover pilot (n=10) using oral puerarin 1,200 mg/d × 1 week showing reduced beer intake (`2.4 ± 0.41` vs `3.5 ± 0.55` beers) — behavioral endpoint, non-aging, relevant only for short-term oral dose context.

None of these justify upgrading above Tier 4.

#### 3. Safety, LiverTox & Regulatory Upper Limits
The staged entry transparently notes EFSA/NIH limits and LiverTox were unchecked. Live checks show:
- **LiverTox (NCBI NBK547852):** No dedicated monograph for puerarin, kudzu, or *Pueraria*. Not an established DILI agent in LiverTox, which does not prove long-term hepatic safety.
- **EFSA ANS Panel (Oct 2015):** Covers kudzu root (*Pueraria lobata*) and puerarin among isolated isoflavones. **No formal Tolerable Upper Intake Level (UL)** or unified health-based guidance value was established. No harm was indicated for mammary, uterine, or thyroid endpoints in post-menopausal women at 35–150 mg/day (3–12 mo, some data to 30 mo); insufficient data for peri-menopausal women or history of hormone-sensitive cancers. Note EU **Novel Food Catalogue** scrutiny for certain *Pueraria lobata* extracts.
- **NIH ODS / U.S. UL:** No established UL for puerarin or isolated kudzu extracts.
- **Omitted safety signal — PMID `23661032`** (Chen et al., 2013 Jul, *Int J Hematol*): Case report of severe puerarin-induced **drug-induced immune hemolytic anemia (DIIHA)** with drug-dependent RBC antibodies. Add to `safety` (noting most ADR reports involve injectable formulations, yet molecular sensitization remains relevant).

#### 4. PK & Framing Check
Honest non-assertion of unverified human PK figures is appropriate. Keeping **Tier 4** is clinically sound; update `safety` and `human_evidence` in a future revision with the items above.