<!-- task_key=supplement_red_team:epimedium_prenylflavonoid_extract_icariin_type_f | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

### Independent Red-Team Review: `epimedium_prenylflavonoid_extract_icariin_type_f`

**Verdict:** `REJECT` (staged copy requires targeted factual & regulatory corrections before publishing; **Tier 4** placement itself is appropriate — do not promote above Tier 4).

---

#### 1. PMID Verification (NCBI PubMed `efetch.fcgi` XML)
All **7/7 staged PMIDs** exist and match their cited authors, journals, and study types (`staged_pmids_invalid: []`):
- **`34352588`** — Yong 2021, *Phytomedicine* (RCT, n=58 postmenopausal women, 57.9 ± 8.9 y, 740 mg/day standardized EP extract × 6 wk, week-8 follow-up; BSAP higher p<0.05, TRAF6 trend p=0.068; no BMD/fracture endpoints; no hepatic/hematologic/renal changes).
- **`30522143`** — Teo 2019, *Planta Med* (single-dose PK RCT, n=30 healthy males, 370/740/1110 mg, 48-h sampling; well tolerated).
- **`41048931`** — Zhang 2025, *Front Med (Lausanne)* (10 RCTs, n=890; lumbar BMD SMD 1.15, 95% CI 0.61–1.70, p<0.0001; mild GI/skin allergy AEs).
- **`39624844`** — Li 2024, *Front Pharmacol* (6 RCTs, n=838; total flavonoids vs other TCM/Ca+vit D; lumbar BMD MD 0.03, 95% CI 0.01–0.04; femoral neck BMD MD 0.00, p=0.67; GRADE moderate–low).
- **`37544344`** — Qian 2024, *J Ethnopharmacol* (*E. koreanum* review, >379 compounds; flags potential hepatotoxicity of crude extracts).
- **`43133766`** — Liu 2026, *Nat Prod Res* (*Epimedii Folium* flavonoids review; flags liver injury with prolonged/high-dose exposure and formulation-dependent exposure shifts).
- **`40546602`** — Ledo 2025, *Cureus* (33-y-old male, online Epimedium supplement × 1 mo, hospitalized with 10-h severe muscle spasms, **elevated CK and creatinine**; resolved on cessation).

Additional pre-fetched PMIDs verified via PubMed XML: **`42019091`** (Peng 2026, *J Pharm Biomed Anal*, rat LC-MS/MS) and **`32918091`** (Rong 2020, *Arch Toxicol*, icaritin enterohepatic recycling).

---

#### 2. Required Corrections Before Re-Staging
1. **Substantive PK inaccuracy (`pk_liver_fr`/`pk_liver_en`):** Staged text claims *icariin, icariside I, and **icaritin*** were below detection limits after oral intake. That holds only for single-dose **Teo 2019 (`30522143`)**. In repeated-dose **Yong 2021 (`34352588`)** (740 mg/day × 6 wk), **icaritin was detected in serum** alongside desmethylicaritin and icariside II (only icariin and icariside I were undetectable). This distinction matters directly because **Peng 2026 (`42019091`)** identifies icaritin as having delayed Tmax, prolonged half-life (enterohepatic circulation), and the highest systemic exposure/accumulation potential among four potentially hepatotoxic prenylflavonoids, with dose-dependent signs of saturable glucuronidation.
2. **Missing reference & omitted renal signal (`40546602`):** `PMID 40546602` (Ledo 2025, *Cureus*) is listed in `pmids` and discussed in `safety_*` but **omitted from `refs`**. Furthermore, `safety_*` omits **elevated creatinine** and **hospitalization**, reporting only muscle spasms and elevated CK.
3. **Unresolved `"memory, not verified"` / `"unverified"` placeholders:** Public-facing copy should replace placeholders with verified regulatory findings:
   - **EFSA / EU:** No EFSA upper limit or TDI exists for *Epimedium* or icariin. *Epimedium* species appear in the **EFSA Compendium of Botanicals** (hazard identification, not safety approval). National assessments (e.g., Dutch RIVM) note insufficient human data on isolated icariin and QSAR genotoxicity alerts; several EU member states classify *Epimedium* extracts as unauthorized Novel Foods in supplements.
   - **NIH / ODS / NCCIH:** No official Tolerable Upper Intake Level (UL) or standardized dose guideline exists.
   - **LiverTox (NIDDK, NBK547852):** Assigns Horny Goat Weed (*Epimedium* species) **Likelihood Score E** (unlikely cause of clinically apparent liver injury historically), while noting confounding in multi-ingredient supplement DILI reports. Contrast this explicitly against recent TCM/review alerts (`37544344`, `43133766`, `42019091`) for crude, high-dose, or prolonged extracts so liver risk is neither overstated nor dismissed.
4. **Imprecise attribution & abstract quality flags:**
   - Neither Qian 2024 (`37544344`) nor Liu 2026 (`43133766`) abstracts explicitly use the term *"idiosyncratic"*; separate literature discusses IDILI mechanisms (e.g., NLRP3 inflammasome activation), so avoid attributing that word directly to those two abstracts.
   - Flag reporting anomalies in the Chinese meta-analyses: Zhang 2025 (`41048931`) reports metacarpal BMD MD 0.04 (95% CI 0.04–0.12 — lower bound equals point estimate), and Li 2024 (`39624844`) prints femoral neck BMD MD 0.00 (95% CI 0.01–0.02 — missing minus sign typo), while also noting Li 2024's GRADE rating (moderate–low) and comparator context.
   - Add concise drug-interaction framing: extensive intestinal glucuronidation and hepatocyte OATP uptake/biliary excretion as diglucuronide (`32918091`), potential CYP/transporter interactions, and gut-microbiota dependence (e.g., antibiotics).

---

#### 3. Clinical Framing & Tier Assessment
Efficacy framing is appropriately conservative with zero longevity overhype; **Tier 4** remains the right tier once the staged copy is corrected with the verified PK, case-report, LiverTox, and EFSA/NIH updates above.