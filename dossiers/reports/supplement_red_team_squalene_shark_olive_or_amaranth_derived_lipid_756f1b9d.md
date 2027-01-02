<!-- task_key=supplement_red_team:squalene_shark_olive_or_amaranth_derived_lipid | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `APPROVE` (Tier 4 Confirmed — Editorial Amendments Recommended)

Tier 4 placement is scientifically appropriate for **Squalene (shark, olive or amaranth-derived lipid)**. No human aging outcome data exist, the staged entry avoids overhyping efficacy, and all 4 staged PMIDs passed live NCBI PubMed (`esummary.fcgi` + `efetch.fcgi`) verification. However, because the staging pipeline hit PubMed HTTP 429 during expansion, two important **contradictory human lipid studies** and several **safety/regulatory clarifications** are missing and should be incorporated before public release.

---

### 1. Live PMID Verification (4/4 Staged Valid)

| PMID | First Author / Journal / Date | Verification Notes vs. Staged Copy |
| :--- | :--- | :--- |
| **8739021** | Chan P, *J Clin Pharmacol*, 1996 May | Valid. Randomized, double-blind, placebo-controlled (8-wk placebo lead-in, 20-wk treatment, N=102 elderly; 100 completed). Pravastatin 10 mg outperformed squalene 860 mg on TC, LDL-C, TG, HDL-C; combination outperformed either alone. Mild/transient AEs in all groups, no myopathy. **Nuance:** Abstract does *not* quantify the squalene-monotherapy vs. placebo effect size (% delta or p-value). |
| **19522983** | Cho S, *Clin Exp Dermatol*, 2009 Jun | Valid. 40 women >50 yr (37 completed), 13.5 g/d vs. 27 g/d for 90 days; no placebo arm in abstract. Loose stools: 35% (low-dose) and 55% (high-dose). High-dose reduced wrinkles (P<0.05); low-dose raised type I procollagen mRNA & MED; UV-induced thymine dimers/apoptosis fell in both. Authors judged risk-benefit ratio too high. **Omitted nuance:** Pigmentation *increased* significantly in both groups; extreme lipid loads (13.5–27 g/d) do not generalize to typical OTC capsules. |
| **10998465** | Relas H, *Atherosclerosis*, 2000 Oct | Valid. 16 men (22–79 yr), two fat meals ±500 mg squalene. Postprandial rises in plasma, chylomicrons, VLDL, IDL; fasting mainly LDL/HDL. Lathosterol/campesterol rose at 9–12 h (VLDL bottom) and 12 h (chylomicrons/VLDL); VLDL lanosterol/campesterol rose at 12 h, indicating enhanced cholesterol synthesis. |
| **10778871** | Relas H, *Metabolism*, 2000 Apr | Valid. 11 men. Stanol esters cut VLDL squalene peak by 23% (P<0.05), plasma incremental AUC by 22% (P<0.01), and VLDL incremental AUC by 32% (P<0.01). |

---

### 2. Missing Contradictory Evidence (Live-Verified via NCBI PubMed)

Because the entry is categorized under **`cardio`**, omitting unfavorable human lipid data creates selection bias:

- **Miettinen TA, *Am J Clin Nutr*, 1994 Feb — PMID `8310985`** (verified live via `esummary`/`efetch`): Adding **1 g/day squalene** to rapeseed oil for 9 weeks caused net *increases* in total cholesterol (**+12%**), VLDL-C (**+34%**), IDL-C (**+28%**), LDL-C (**+12%**), serum squalene (5×), precursor sterols (up to +60%), and LDL apoB (+14%), likely via LDL-receptor down-regulation. Dropping to **0.5 g/day** for 6 weeks normalized serum sterols. *PK update:* Fecal squalene accounted for **15% of dietary intake**, partially addressing the staged `pk_liver` gap (exact systemic bioavailability/first-pass clearance still unquantified).
- **Dus-Zuchowska M, *Nutrients*, 2019 Dec 16 — PMID `31888234`** (verified live via `esummary`/`efetch`): Randomized double-blind crossover trial in overweight/obese adults comparing 20 mL/d squalene-rich amaranth oil (AmO) vs. rapeseed oil (RaO). AmO raised TC (Δ +5.52 ± 35 vs. −8.43 ± 17.65 mg/dL, p=0.002) and LDL-C (Δ +4.43 ± 34.96 vs. −7.55 ± 16.41 mg/dL, p=0.002) without improving hsCRP, ADMA, sP-selectin, or sVCAM-1. Authors cautioned AmO vs. RaO may *increase* CV risk. *(Note: whole oil, not isolated squalene; exact mg squalene not stated in abstract.)*

---

### 3. Safety, Regulatory & Upper-Limit Check

- **EFSA / NIH ODS limits:** Replace "not verified" with accurate regulatory status: **no Tolerable Upper Intake Level (UL) or DRI** has been established by EFSA (squalene is a non-essential triterpenoid hydrocarbon, distinct from mineral oil hydrocarbons MOSH/MOAH) or by the NIH Office of Dietary Supplements (no dedicated monograph).
- **LiverTox / hepatotoxicity:** No established isolated-squalene hepatotoxicity monograph was confirmed in search results; however, isolated case reports of acute toxic hepatitis exist for commercial **shark liver oil** preparations (not clearly attributable to purified squalene).
- **Omitted clinical risk — Exogenous lipoid pneumonia (ELP):** Oral ingestion of liquid shark liver oil / squalene carries a documented risk of aspiration-induced ELP, especially in older adults or patients with dysphagia/esophageal motility disorders.
- **Marine contaminant & sourcing risk:** Shark liver oil can bioaccumulate environmental pollutants (heavy metals, dioxins, DL-PCBs); EFSA applies contaminant limits to marine oils, and deep-sea shark sourcing raises sustainability concerns relative to olive/amaranth alternatives.

---

### 4. Recommended Copy Adjustments Before Publish
1. Add `8310985` (and note `31888234` with whole-oil caveat) to `verdict`, `human_evidence`, `pmids`, and `refs`.
2. Clarify in `human_evidence` that Chan 1996's abstract omits the quantitative squalene-monotherapy vs. placebo delta, and that Cho 2009 had 37/40 completers and increased pigmentation.
3. Update `pk_liver` with fecal squalene excretion of 15% from `8310985`.
4. Update `safety` with EFSA/NIH no-UL status, rare crude shark-oil liver reports, aspiration-related lipoid pneumonia risk, and marine-oil contaminant screening.