<!-- task_key=supplement_red_team:muscadine_grape_vitis_rotundifolia_seed_skin_pol | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Verdict: APPROVE (Tier 4 — minor editorial cleanup recommended)

Proposed **Tier 4** classification is scientifically appropriate for **Muscadine Grape (*Vitis rotundifolia*) Seed/Skin Polyphenol Extract**. Human evidence is sparse, predominantly null on primary clinical endpoints, and shows no demonstrated aging or longevity benefit. No efficacy overhype is present in the staged copy.

### 1. Staged PMID Audit (6/6 valid + 1 inline verified)
All six staged PMIDs and the unverified inline PMID resolve accurately on NCBI PubMed (`efetch`/`esummary`), with figures matching abstracts:

- **21504973** (2010, *J Am Coll Nutr*, RCT): Double-blind crossover, n=50 adults with CAD or ≥1 risk factor, 1,300 mg/day seed for 4 weeks (4-week washout). Primary vascular readout FMD was null (pre 5.2%±0.3% vs post 4.6%±0.3%, p=0.06; placebo 5.3%±0.4% vs 5.2%±0.4%, p=0.82; vs placebo **p=0.25**). *Minor omission:* point estimate nominally trended downward on muscadine. Resting brachial diameter increased (4.05±0.09 → 4.23±0.10 mm; vs placebo **p=0.026**), clinical relevance unknown. Other biomarkers unchanged.
- **40325900** (2025, *The Prostate*, Phase III, NCT03535675): 14-site RCT, n=59 (MPX n=29, placebo n=30), 4,000 mg/day MPX in BCRPC with *SOD2* Ala/Ala. PSA slope null (**p=0.49**); stopped for **futility**. No grade 3–4 drug-attributable AEs. Microbiome shifts (*Roseburia faecis*, *Akkermansia muciniphila*) occurred without alpha-diversity or clinical benefit.
- **33867481** (2021, *Am J Clin Oncol*, Phase I, NCT02583269): 3+3 dose escalation, n=23 heavily pretreated advanced solid-tumor patients (median age 72, 48% ECOG 2), 320–1,600 mg total phenolics/day BID. Possibly attributable grade ≥2 AEs at 4 weeks: fatigue (n=1), decreased lymphocyte count (n=1), constipation (n=2) incl. 1 DLT (grade 3 constipation); MTD not reached. **No partial responses**; exploratory QOL correlation (r=0.6, p=0.04 at 8 weeks).
- **21289251** (2011, *J Clin Endocrinol Metab*): n=10 healthy adults, 930-kcal HFHC meal. Acute postprandial effects used a resveratrol + muscadine polyphenol **blend**, not muscadine alone.
- **24966255** (2014, *BMJ Case Rep*): 73-year-old woman on warfarin, 2 months eating scuppernongs (quercetin-containing muscadine) linked to probable **supratherapeutic INR** elevation. Isolated case warranting caution with vitamin K antagonists.
- **17030113** (2006, *Nutrition*, RCT): 150 mL/day juice, wine, or dealcoholized wine for 28 days in healthy/T2D subjects; beverage matrix not transferable to capsule extracts.
- **36358490** (2022, *Antioxidants (Basel)* — *previously marked unverified in `profile_fr`*): **Verified live.** UHPLC-MS profiling of 17 phenolics across 4 commercial muscadine supplements found only ellagic and gallic acid in all 4 (catechin/catechin gallate undetectable in 2), with markedly disparate antioxidant activity in rat H9c2 cardiomyocytes.

### 2. Missed Human Trials Found on PubMed
- **29113986** (2018, *Clin Cancer Res*, Phase II multicenter RCT): n=125 randomized (112 evaluable), MPX pulverized muscadine skin 500 mg/day vs 4,000 mg/day vs placebo for 12 months in BCRPC. **Null primary endpoint**: PSADT change P=0.81 (0.9 vs 1.5 vs 0.9 months); no drug-related CTCAE grade 3–4 AEs. Exploratory *SOD2* Ala/Ala finding (n=27, +6.4 mo, P=0.02) subsequently **failed replication** in Phase III **40325900**. Also evaluated polyphenol pharmacokinetics in study design.
- **26012728** (2015, *The Prostate*, Phase I/II): n=14 BCRPC, MPX 500–4,000 mg/day (median follow-up 19.2 mo); mild grade 1 GI AEs (n=4), no DLTs, non-significant PSADT change (+5.3 mo, P=0.17).
- **42680335** (2026, *Food Res Int*, single-blind crossover RCT): n=17 healthy women >40, 300 mL/day dealcoholized muscadine **wine** (not extract) for 6 weeks; improved skin elasticity, TEWL, MMP-9, and AGEs. Note also **36990930** (2023, *J Geriatr Oncol*) is protocol-only (FOCUS, NCT04495751; no results found).

### 3. Safety, EFSA/NIH Limits & LiverTox Verification
- **EFSA / NIH ODS:** Neither agency establishes a Tolerable Upper Intake Level (UL) specifically for muscadine (*Vitis rotundifolia*), grape seed extract, or dietary polyphenols.
- **LiverTox (NCBI Bookshelf `NBK590485`, Grape Seed, updated 2023-03-20):** **Likelihood Score E** (*unlikely cause of clinically apparent liver injury*); grape seed/fruit/leaf extracts lack reliable reports of enzyme elevation or DILI and contain low hepatotoxic catechins (e.g., EGCG). Caveat: **no dedicated muscadine-specific LiverTox monograph** exists (low risk inferred by genus/class analogy).
- **Clinical dosing & interactions:** Human MPX studies tolerated up to 4,000 mg/day for 12 months without grade 3–4 drug-attributable AEs; MGE Phase I hit 1 grade 3 constipation DLT across 320–1,600 mg/day total phenolics. Main clinical flag remains warfarin INR interaction (**24966255**).

### 4. Recommended Editorial Fixes Before Publication
1. Remove raw `rx:false` from `profile_fr`/`profile_en` and replace unverified-memory tags with verified **36358490** (add to `pmids`/`refs`).
2. Add **29113986** and **26012728** to complete the prostate MPX evidence chain; note MPX is pulverized grape skin in 26012728/29113986 (vs "skin extract" phrasing in 40325900).
3. Update `safety` to cite absent EFSA/NIH ULs and LiverTox Grape Seed (`NBK590485`) score **E** (noting lack of a muscadine-specific monograph), plus grade 2 fatigue/lymphopenia in **33867481**.
4. Clarify nominal FMD decrease (5.2% → 4.6%, p=0.06) in **21504973** and remove unverified-memory phrasing in `pk_liver`.