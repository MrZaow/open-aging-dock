<!-- task_key=supplement_red_team:oligo_fucoidan_low_molecular_weight_brown_seawee | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

### Red-Team Review — `oligo_fucoidan_low_molecular_weight_brown_seawee` (Proposed Tier 4)

**Verdict: `APPROVE` (retain at Tier 4; apply verified safety/PK/reference edits before public display)**
*Note: Do NOT upgrade to Tier 2 or Tier 3. The staged Tier 4 placement ("insufficient human evidence") is scientifically accurate and conservatively framed, with zero hallucinated PMIDs or overhyped efficacy claims.*

---

#### 1. Live PubMed Verification (8/8 Staged PMIDs Confirmed)
All 8 staged PMIDs were retrieved live via NCBI `efetch.fcgi` XML and cross-checked against title, sample size, endpoints, funding, and COI:

| PMID | Year / Journal | Verified Trial Summary vs. Staged Entry | Red-Team Flag |
| :--- | :--- | :--- | :--- |
| **41124892** | 2026 *Arch Gerontol Geriatr* | Double-blind RCT, n=60 (≥60 y, 12 wk, 3 arms: Oligo-Fucoidan, Oligo-Fucoidan+BCAA+Vit D, placebo). Grip *p*<0.001 (*r*=0.82; 64.7% > MCID), 6MWT *p*<0.001 (47.1% > MDC), no muscle mass gain (placebo calf circumference dropped *p*=0.012), 0 AEs. Partial funding/supply: Hi-Q Marine Biotech. | **Dose omitted** in abstract (accurately noted). `64.7%` / `47.1%` imply *n*=17/arm analyzed (unexplained attrition from ~20/arm); unusually large *r*=0.82 without mass gain warrants independent replication; abstract does not separate monotherapy vs. BCAA+Vit D clearly. |
| **28430159** | 2017 *Mar Drugs* | mCRC RCT, 60 eligible / 54 enrolled (28 vs 26), DCR 92.8% vs 69.2% (*p*=0.026) at 11.5 mo median follow-up; OS, PFS, ORR, AEs, QOL NS. No COI declared. | Accurate. No hard survival endpoint shown. |
| **37822243** | 2023 *Integr Cancer Ther* (NCT04342949) | Locally advanced rectal cancer + CCRT, n=87 (44 vs 43). PWB improved at 2 & 3 mo (both *p*<0.0125), **FACT-C NS** (all *p*>0.0125), rash/itching & fatigue lower (*p*<0.05), *Parabacteroides* up. No COI declared. | Accurate. Primary/composite FACT-C null. |
| **36307493** | 2022 *Sci Rep* | Asthma RCT, n=20. FEV1/FVC pr up (*p*=0.046), IL-8 down, WBC down (*p*=0.038), creatinine down (wk 12 *p*=0.012, wk 24 *p*=0.008), CD3+CD4+/CD8+ shifted. | Accurate; tiny pilot sample (*n*=20). |
| **39645105** | 2025 *Int J Biol Macromol* | Prediabetes RCT, n=70 Chinese adults, **1000 mg/d fucoidan** × 12 wk. Lower GSP rise, lower TNF-α, IL-6, LPS (*p*<0.05), *Megamonas*/*Blautia* up, *Klebsiella* down. | Accurate, though tests unspecified fucoidan rather than confirmed Oligo-Fucoidan. |
| **30312135** | 2019 *J Altern Complement Med* (ACTRN12614000495628) | Obese nondiabetic RCT, 500 mg ×2/d × 90 d, ITT n=35 vs 37. **Primary HOMA null** (0 vs -0.1, *p*=0.73); no difference in any secondary cardiometabolic outcome (incl. LFTs, CBC, lipids, HbA1c, BP, weight). Funded by Marinova Pty. Ltd. | Strong null anchor; accurately cited. |
| **24611906** | 2014 *J Med Food* | Overweight/obese RCT, n=25 (13 at 500 mg/d vs 12 placebo) × 3 mo. DBP 71.7→67.8 mmHg (*p*<0.05), LDL-C 3.1→2.7 mmol/L (*p*<0.01), **insulin 60.6→78.6 pmol/L, HOMA-β 35.0→50.6, and HOMA-IR 1.9→2.6 increased/worsened** (all *p*<0.05). | Accurate. Missing from `refs[]`. |
| **24005608** | 2013 *J Nutr* | Elderly Japanese >60 y, n=70, Mekabu fucoidan 300 mg/d × 4 wk pre-influenza vaccine. Higher titers vs all 3 strains; B/Brisbane/60/2008 GMT ratio 2.4 vs 1.7 (met EU licensure criteria); NK activity trend *p*=0.08. | Accurate minor gap: state `n=70`, `>60 y`, and `Mekabu` source. Missing from `refs[]`. |

---

#### 2. Independent Verification of Safety, Upper Limits, LiverTox & PK
The staged entry candidly leaves several items as `"mémoire, non vérifié"`. Replace those placeholders with these verified findings before publishing:

- **EFSA / EU Novel Food Limits:** No standalone EFSA Tolerable Upper Intake Level (UL) exists for fucoidan itself. However, under Commission Implementing Regulation **(EU) 2017/2470** (EU Union List of Novel Foods), fucoidan extracts from ***Fucus vesiculosus*** and ***Undaria pinnatifida*** are capped at **250 mg/day** in food supplements for the general population (mandatory source labelling). Trial doses of **300–1000 mg/day** exceed this cap, and enzymatic low-MW Oligo-Fucoidan (*Laminaria/Saccharina japonica*) differs in species and molecular weight from those two authorized extracts. EFSA's adult **iodine UL is 600 µg/day** (relevant to brown-seaweed contaminants).
- **LiverTox & Hepatic Safety:** No standalone LiverTox (`NBK547852`) monograph for fucoidan was returned on targeted search; NCBI literature focuses on preclinical hepatoprotection, and the 90-day RCT (**PMID 30312135**) measured LFTs with no adverse signal vs placebo. Long-term hepatic safety and heavy-metal/iodine quality control remain under-characterized.
- **Anticoagulation (Verified Live — PMID 19696660, 2009 *Blood Coagul Fibrinolysis*):** Single-blind pilot (n=20: 3 g/d of 75% fucoidan vs guar gum × 12 d) showed prominent *in vitro* anticoagulation, with modest *in vivo* shifts: aPTT **28.41→34.01 s** (*p*=0.01), TT 18.62→17.55 s (*p*=0.04), AT-III 113.5%→117% (*p*=0.03). Authors concluded oral hemostatic effect was "not obvious" due to low absorption; however, low-MW Oligo-Fucoidan absorption is not ruled out, so peri-operative/anticoagulant caution remains prudent.
- **Oral Bioavailability / PK (Verified Live — PMID 29332904, 2017 *J Nutr Sci Vitaminol*):** Urinary fucoidan was detected in several human volunteers after oral *Cladosiphon okamuranus* intake (citing prior serum/urine detection of purified fucoidan), confirming trace/partial oral absorption.
- **External Consistency Check (PMID 42806726, 2026 *Food Funct*; PMID 37010790, 2023 *Drug Deliv Transl Res*):** A 2026 PRISMA systematic review (3 RCTs + 2 open-label cancer trials, 2–24 wk) independently confirms good short-term tolerability alongside modest, inconsistent, non-replicated clinical signals and substantial extract heterogeneity.

---

#### 3. Required Pre-Publication Editorial Fixes
1. Replace `"mémoire, non vérifié"` in `safety_fr/en` and `pk_liver_fr/en` with the verified EU 2017/2470 **250 mg/day** cap, iodine **600 µg/day** UL, LiverTox absence note, and PMIDs **19696660** / **29332904** / **42806726**.
2. Clarify species/MW heterogeneity in the framing (not all 8 trials used *Laminaria japonica* Oligo-Fucoidan).
3. Add missing entries **PMID 24611906** and **PMID 24005608** to `refs[]` (currently 6 of 8 `pmids`).
4. Note the implied attrition (`64.7%` / `47.1%` suggests ~17/arm analyzed) and missing dose in **PMID 41124892**.