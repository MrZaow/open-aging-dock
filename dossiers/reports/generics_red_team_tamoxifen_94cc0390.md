<!-- task_key=generics_red_team:tamoxifen | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Verdict: `REJECT` (as staged — keep Tier 4 & `rx: true`, revise before publication)

Tamoxifen belongs at Tier 4 (no human longevity evidence; high-risk Rx oncology drug), and the staged doctor-discussion framing is appropriate. However, the entry cannot be published as staged because it contains **6 literal unverified placeholders** (`"mémoire, non vérifié"` / `"from memory, not verified"`) across its safety and PK sections, omits boxed-warning/monitoring/CYP2D6 items, and contains a cohort-scope slip for ATLAS mortality.

### 1. Verification of Staged PMIDs (live NCBI PubMed `efetch.fcgi`)
- **PMID `9747868` (NSABP P-1, 1998) — Valid.** Confirms N=13,388 (placebo 6,707; tamoxifen 20 mg/d 6,681; 5 yrs), -49% invasive breast cancer (43.4 vs 22.0/1,000 through 69 mo; P<.00001), -50% non-invasive (P<.002), no IHD change, fewer hip/radius/spine fractures, and elevated stroke/PE/DVT (more frequent ≥50 yrs). *Omissions:* ER+ reduction was 69% with no ER- effect; endometrial cancer **RR 2.53** (95% CI 1.35–4.97, predominantly ≥50 yrs, all stage I, no endometrial deaths) is omitted from `safety_fr/en`.
- **PMID `21802721` (EBCTCG, 2011) — Valid.** Confirms 20 trials (n=21,457), ~5 yrs tamoxifen vs none (~80% compliance), and ER+ (n=10,645) breast cancer mortality reduced ~1/3 over 15 yrs (RR 0.71, 0.66, 0.68). *Omissions:* little/no effect in ER-negative disease; small absolute increases in thromboembolic and uterine cancer mortality only >55 yrs.
- **PMID `23219286` (ATLAS, 2013) — Valid, with scope error.** PE RR 1.87 (95% CI 1.13–3.07; 0.2% mortality both arms) and endometrial cancer RR 1.74 (95% CI 1.30–2.34; yrs 5–14: 3.1% [0.4% death] vs 1.6% [0.2% death]) match. **Fix required:** the staged text cites 12,894 women immediately before BC mortality 12.2% vs 15.0% (yrs 5–14); 12,894 is the overall safety cohort, whereas 12.2% vs 15.0% (2.8% abs. reduction) applies specifically to **ER+ women (n=6,846)**. Also note stroke RR 1.06 (NS), IHD RR 0.76 (p=0.02), and non-BC mortality without recurrence RR 0.99 (p=0.84).

### 2. Longevity Evidence & Additional Verified Context
- **No longevity trials / no ITP lifespan data:** Zero human healthy-aging/longevity RCTs were found (the single PubMed search hit for tamoxifen + longevity + trial was a bone-health review, `30991355`), and tamoxifen is not an NIA ITP lifespan-extending agent (unlike 17α-estradiol in male mice). Thus `DOWNGRADE_TIER_2` / `DOWNGRADE_TIER_3` would be inappropriate.
- **Extra verified PMIDs relevant to aging/safety:**
  - `43157149` (*Front Aging* 2026; n=3,738 matched ER+ survivors ≥50, tamoxifen vs AI): tamoxifen had less decline in weight (q=0.001) and total protein (q=0.030; albumin q=0.058), but overall LDL rise (β=+2.17 mg/dL/yr, p=0.034, q=0.143) and exploratory rises in LDL (ages 60–69, β=+5.32, p=0.010) and SBP (ages 50–59, β=+1.61 mmHg/yr, p=0.046).
  - `43195201` (2026 Korean cohort, 4,581 matched pairs): >6 yr vs 2–6 yr tamoxifen did not increase cholecystectomy risk (2.88% vs 2.82%; HR 1.034, p=0.790).
  - `43202580` (FAERS Oct 2003–Jun 2025): disproportionate reporting signal for optic neuropathy among 9 agents including tamoxifen.
  - `30991355` (*J Endocrinol* 2019): tamoxifen causes bone loss in **premenopausal** women (especially with ovarian suppression) vs BMD preservation in postmenopausal women (fracture risk inconclusive).

### 3. Critical Blockers: Placeholders, Safety, Monitoring & PK
1. **Unverified draft text (blocker):** Remove all 6 literal `"mémoire, non vérifié"` / `"from memory, not verified"` tags in `safety_fr/en` and `pk_liver_fr/en` (triggered by HTTP 429 during staging).
2. **Boxed Warning & contraindications (FDA/DailyMed, EU SmPC):** Add boxed-warning context (**uterine sarcoma** + endometrial adenocarcinoma, stroke, PE). Specify hypersensitivity; for risk reduction/DCIS: **prior DVT/PE** and **concomitant coumarin/warfarin therapy**; **pregnancy** (contraindicated in EU/CA SmPC; embryo-fetal toxicity warning in FDA label with pregnancy check and non-hormonal contraception). Avoid concomitant aromatase inhibitors; note elevated VTE with chemotherapy.
3. **Hepatic, lipid & ocular warnings:** Rare severe hepatotoxicity (**fatty liver, cholestasis, hepatitis, hepatic necrosis**, some fatal); rare severe **hypertriglyceridemia/pancreatitis**; **cataracts/retinopathy** (SmPC) + optic neuropathy signal (`43202580`).
4. **Monitoring missing from draft:** Add **CBC/platelets**, **coagulation/INR** (if warfarin co-used in cancer settings), **serum calcium** (early bone-metastases hypercalcemia), **annual gynecological exams** + prompt workup for abnormal bleeding, and eye exam for visual symptoms.
5. **PK & CYP2D6 (`29385237`, CPIC 2018; FDA/DailyMed):** Prodrug converted via CYP3A4/CYP2C9/**CYP2D6** to 4-hydroxytamoxifen and **endoxifen**. Avoid **strong CYP2D6 inhibitors** (paroxetine, fluoxetine, bupropion, quinidine); CYP2D6 poor/intermediate metabolizers yield lower endoxifen. Terminal half-life: **~5–7 days** (parent), **~14 days** (N-desmethyltamoxifen).

### 4. Framing & Taxonomy
- **Doctor-discussion framing: PASS** (`rx: true`, no personal dosing advice, explicit physician-only wording).
- **Minor check:** Verify whether `category: "cells"` is the intended bucket for a SERM/oncology agent.

**Action to approve on re-review:** Keep Tier 4 & `rx: true`, remove all 6 unverified placeholders, insert verified safety/monitoring/PK text (adding `29385237` and optionally `43157149`, `43202580`, `30991355`), and correct the ATLAS ER+ (n=6,846) and P-1 endometrial RR 2.53 details.