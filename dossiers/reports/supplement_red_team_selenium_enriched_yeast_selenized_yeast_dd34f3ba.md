<!-- task_key=supplement_red_team:selenium_enriched_yeast_selenized_yeast | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: `selenium_enriched_yeast_selenized_yeast` (Proposed Tier 4)

## Verdict: `REJECT` (Draft Cleanup Required — Tier 4 Rating Endorsed)
All **8 staged PMIDs are valid** and the **Tier 4 conclusion** (no longevity, cancer, or CVD prevention benefit in replete adults; potential harm at high intake; deficiency-correction niche only) is well-calibrated with zero efficacy overhype. However, the staged entry is **not publication-ready**: it embeds raw `"mémoire, non vérifié"` / `"memory, not verified"` / `"source inaccessible"` placeholders in public FR/EN fields, omits verified EFSA/NIH/LiverTox/PK facts, drops 2 PMIDs from `refs`, and contains minor precision issues. Revise and resubmit keeping Tier 4.

## 1. Staged PMID Verification (NCBI PubMed `efetch.fcgi`)
All 8 PMIDs confirmed valid and aligned with cited claims:
- **PMID 8971064** (Clark 1996, NPC, *JAMA*): n=1,312, 200 µg/d Se vs placebo (4.5 y tx, 6.4 y follow-up). Primary skin cancer endpoints null (BCC RR 1.10 [0.95–1.28]; SCC RR 1.14 [0.93–1.39]). Unconfirmed secondary reductions in cancer mortality (RR 0.50 [0.31–0.80]) and incidence (RR 0.63 [0.47–0.85]); blinded phase stopped early.
- **PMID 17620655** (Stranges 2007, *Ann Intern Med*): n=1,202 diabetes-free NPC subjects, 200 µg/d, 7.7 y mean follow-up. Incident T2D: 58 vs 39 (HR 1.55 [1.03–2.33]); highest baseline Se tertile HR **2.70 (1.30–5.61)** (worth adding).
- **PMID 29376219** (Vinceti 2018, *Cochrane*): 83 studies (10 RCTs, 27,232 allocated). **Precision fix**: `27,232` is all 10 RCTs; the low-RoB cancer incidence result (RR 1.01 [0.93–1.10], high certainty) pooled **3 RCTs (n=19,475)**, and cancer mortality (RR 1.02 [0.80–1.30]) was **1 RCT (n=17,444)**. Also notes increased melanoma risk in low-RoB RCTs (omitted in draft), SELECT alopecia/dermatitis, high-grade prostate cancer at high baseline status, and slight T2D excess.
- **PMID 23440843** (Rees 2013, *Cochrane*): 12 RCTs (7 ≥3 mo), n=19,715. Null for all-cause mortality (RR 0.97 [0.88–1.08]), CVD mortality (RR 0.97 [0.79–1.2]), non-fatal CVD (RR 0.96 [0.89–1.04]), and all CVD events (RR 1.03 [0.95–1.11]); T2D RR 1.06 (0.97–1.15). SELECT alopecia RR 1.28 (1.01–1.62) and grade 1–2 dermatitis RR 1.17 (1.0–1.35).
- **PMID 29454039** (Rayman 2018, PRECISE, *Free Radic Biol Med*): n=491 (60–74 y), 100/200/300 µg/d Se-yeast vs placebo for 5 y + 10 y follow-up (6,871 person-years, 158 deaths). 300 µg/d all-cause mortality: HR 1.62 (0.66–3.96) at 5 y; **HR 1.59 (1.02–2.46)** full follow-up. Selenoprotein P plateau ~125 µg/L plasma Se.
- **PMID 30280459** (Stranges 2019, PRECISE HbA1c, *Diabetes Obes Metab*): n=491 (369 at 2 y), no HbA1c difference vs placebo at 2 y. **Minor unit fix**: abstract reports baseline plasma Se as **86.5 (16.3) ng/g**, not `µg/L` (plasma density ≈1.03 g/mL). The 6-mo values `152.6, 209.1, 253.7 µg/L` appear in published PRECISE dose-response literature, not inside `29454039`/`30280459` abstracts.
- **PMID 38714999** (Alehagen 2024, KiSel-10, *BMC Med*): n=414, 200 µg/d Se-yeast + 200 mg/d CoQ10 (48 mo), baseline mean plasma Se 67 µg/L; shifted fT3/rT3/fT4/TSH (all p=0.03), confounded by CoQ10. **Missing from `refs`.**
- **PMID 38215286** (Larsen 2024, *Eur Thyroid J*, NCT02013479): n=412 autoimmune thyroiditis on LT4 (332 completed), 200 µg/d Se-yeast, 12 mo. ThyPRO-39 28.8 vs 28.0 (P=0.602); TPOAb 1995 vs 2344 kIU/L (P=0.016). **Missing from `refs`.**

## 2. Verified Regulatory, Safety, LiverTox & PK Data (Replace Placeholders)
- **EFSA 2023 UL — PMID 36698500 (*EFSA J*)**: **255 µg/day** for adults (incl. pregnant/lactating), derived from alopecia LOAEL **330 µg/day** (SELECT) with UF 1.3; flags high-dose supplements and regular Brazil nut consumption as exceedance risks. Add `36698500` to `pmids` and `refs`.
- **NIH ODS**: Adult UL **400 mcg/day**. Selenosis signs: garlic breath, metallic taste, brittle/lost hair & nails, skin lesions, GI upset, fatigue, irritability, peripheral neuropathy, joint pain. Interaction: **cisplatin** can lower Se levels (clinical impact unclear).
- **LiverTox (NCBI Bookshelf, *Trace Elements and Metals*)**: No dedicated Se monograph; unlikely cause of clinically apparent liver injury at dietary or standard supplemental intakes.
- **Composition & PK**: Se-enriched yeast is predominantly L-selenomethionine. High GI absorption (>80–90%; ~1.5–2× inorganic selenite/selenate bioavailability), non-specific incorporation into tissue proteins creating a long-half-life pool, excreted primarily via urine (less via feces).

## 3. Pre-Fetched Recent Literature Triage
- **Human DPN trial** (`PMID 42631762` Bahari 2026, `PMID 41504164` Ghazisoltani 2025): Same small 8-week RCT (n=50, IRCT20131009014957N10) at 200 µg/d Se-yeast in T2DM with neuropathy; reports large HbA1c drop (aMD −1.20%, p<0.001) and FBS (−33.95 mg/dL, p=0.021) alongside non-significant between-group neuropathy symptom (−0.92 [−1.9, 0.10]) and PAB (−32.1 [−66.02, 1.87]) differences. Too small/short to alter Tier 4.
- **Pregnancy**: `PMID 43199692` notes heterogeneous data and a potential U-shaped link with gestational diabetes.
- **Excluded veterinary papers**: `42966122`, `42765094`, `42153328`, `41389542`, `39644870`, `43093961`, `42792241`, `41975998` are poultry/livestock/fish studies irrelevant to human aging.

## 4. Required Edits Before Approval
1. Remove all `(mémoire, non vérifié)` / `(memory, not verified)` / `source inaccessible` markers; insert verified EFSA 2023, NIH ODS, LiverTox, and PK text above.
2. Add `38714999`, `38215286`, and `36698500` to `refs` (and `36698500` to `pmids`).
3. Fix Cochrane 2018 subset wording (`n=19,475`, 3 low-RoB RCTs), note the melanoma signal (`29376219`) and top-tertile T2D HR 2.70 (`17620655`), and correct `86.5 ng/g` (`30280459`).