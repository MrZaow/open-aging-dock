<!-- task_key=supplement_red_team:n_3_docosapentaenoic_acid_dpa_22_5n_3_concentrat | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Verdict: APPROVE (Tier 4 Confirmed — Editorial & Safety Revisions Recommended)

Tier 4 is appropriate for **n-3 Docosapentaenoic Acid (DPA, 22:5n-3) Concentrate**: human data are limited to short, small pharmacokinetic/metabolomic studies, with zero randomized clinical-outcome trials isolating pure DPA for aging or health endpoints. The staged copy is sober, avoids overhyped claims, and explicitly discloses that MAT9001 is a mixed drug and NHANES adjusted results were null. However, several **evidence, citation, and safety-limit gaps** should be fixed before publishing.

---

### 1. PMID & Reference Verification (NCBI PubMed `efetch.fcgi`)
All **7/7 staged PMIDs** exist and match the general claims:
- **PMID 31740197** (*Prostaglandins Leukot Essent Fatty Acids*, 2020 Jul): DB crossover, 12 healthy women, 1 g/day × 6 days pure EPA, DPA, or DHA vs olive oil. Verified: DPA increased both DPA and EPA in RBC phospholipids (and raised S1P, *P*=0.025; 15-deoxy-Δ12,14-PGA1, *P*=0.034). Note: abstract conclusions also mention metabolism into DHA, though RBC PL DHA did not show a 6-day significant rise.
- **PMID 41956323** (*Am J Clin Nutr*, 2026 Jun): Secondary analysis of a 28-day randomized crossover (6-week wash-in/washout), 12 adults aged 19–34 y. Verified plasma n-3 DPA half-life **6.4 ± 5.3 d** (wide SD) and turnover **6.0 ± 2.9 nmol/mL/d**. **Caveat to add**: tested mixed fish oil providing only **0.2 g/d n-3 DPA** (alongside 4.3 g/d DHA and 1.0 g/d EPA), not isolated DPA.
- **PMID 32142084** (*Food Funct*, 2020 Mar): Crossover in **10** healthy women (not 12), 1 g/d × 6 d pure EPA, DPA, or DHA vs olive oil; plasma CMPF rose 1.6–2.5-fold. Suggest noting *n*=10 explicitly.
- **PMID 33315722** (*Curr Opin Clin Nutr Metab Care*, 2021 Mar): Review summarizing **2 human studies** (1–2 g/d pure n-3 DPA) and 11 animal studies. Verified.
- **PMID 30716358** (*Biochimie*, 2019 Apr): Narrative review of n-3 DPA sources, SPMs, and drug development. **Citation defect**: listed in `pmids` and `refs`, yet never cited in body text.
- **PMID 28391875** (*J Clin Lipidol*, 2017): MAT9001 (investigational prescription EPA+DPA agent) vs EPA-EE, *n*=42, TG 200–400 mg/dL, open-label crossover (2×14 d, ≥35 d washout). Verified: TG **-33.2% vs -10.5%**. Missing trade-off: Apo A1 fell more with MAT9001 (**-15.3% vs -10.2%**, *P*=0.003); LDL-C and Apo B differences were non-significant.
- **PMID 39332744** (*J Nutr Biochem*, 2025 Jan): NHANES 2011–2014 (*n*=1,366 older adults). Unadjusted DSST OR 0.61 (0.38–0.97), **no association after multivariable adjustment** (staged text accurately rejects the authors' exploratory subgroup spin). **Citation defect**: `39332744` is in `pmids` and text but **missing from `refs`**.

---

### 2. Major Omission: Follow-Up MAT9001 Trial (ENHANCE-IT)
A live PubMed search identified **PMID 35232215** (*J Am Heart Assoc*, 2022 Mar 15; NCT04177680, **ENHANCE-IT**), which directly qualifies `28391875`. In this larger open-label 2-way crossover (*n*=100 enrolled, 94 analyzable; 2×28 d periods, ≥28 d washout; TG 150–499 mg/dL), MAT9001 (EPA+DPA free fatty acids) and EPA-EE were dosed **twice daily with meals** on a TLC diet:
- **Primary endpoint (TG)**: **-20.9% vs -18.3% (*P*=NS)** — the large TG gap seen in `28391875` vanished under meal-fed dosing (removing the ethyl-ester absorption penalty).
- **Lipoproteins/Apos**: No significant differences between treatments.
- **Secondary signals**: hs-CRP `-5.8%` vs `+8.5%` (*P*=0.034); plasma EPA (`+848%` vs `+692%`), DPA (`+177%` vs `+140%`), and total n-3 (`+205%` vs `+165%`) were higher (*P*<0.001), reflecting mixed FFA delivery rather than isolated DPA efficacy.

---

### 3. Safety Limits & LiverTox (Replacing Placeholders)
Both `safety_*` (*"memory, not verified"*) and `pk_liver_*` (*"LiverTox not consulted"*) contain placeholders that should be updated with verified guidance:
- **EFSA (2012 Scientific Opinion)**: Data were **insufficient to set a formal UL** for EPA, DHA, or DPA (alone or combined). Supplemental combined **EPA+DHA up to ~5 g/day** does not raise safety concerns (spontaneous bleeding, glucose control, immune function, lipid peroxidation) in adults; EPA alone up to **1.8 g/d** and DHA alone up to **1 g/d** (reaffirmed 2026 for DHA) are considered safe. **No standalone safe-intake threshold exists for isolated n-3 DPA.**
- **FDA / NIH ODS**: No official UL. FDA considers combined **EPA+DHA up to 3 g/day** generally recognized as safe (**≤2 g/day** from dietary supplements). Moderate omega-3 doses (3–6 g/d) show mild antiplatelet effects without excess clinically significant spontaneous bleeding in reviewed trials; monitoring INR/clotting with anticoagulants or antiplatelets (e.g., warfarin) remains prudent.
- **LiverTox (NBK547852)**: Omega-3 fatty acids (including fish oil) carry **Likelihood Score E** (*unlikely cause of clinically apparent liver injury*; metabolized via hepatic beta-oxidation). No dedicated standalone LiverTox monograph exists for purified n-3 DPA concentrates, and long-term pure-DPA safety data are absent.

---

### 4. Required Cleanup Before Publishing
1. Add `PMID 39332744` to `refs`; either cite or remove `PMID 30716358`.
2. Add **ENHANCE-IT (`PMID 35232215`)** alongside `28391875` so TG lowering is not overstated.
3. Clarify *n*=10 in `32142084`, the 0.2 g/d fish-oil DPA dose (and young cohort) in `41956323`, and Apo A1 decline in `28391875`.
4. Replace unverified bleeding/LiverTox placeholders with EFSA (2012), FDA/NIH ODS (3 g/d total, 2 g/d supplemental EPA+DHA; no isolated-DPA limit), and LiverTox Score E (class-level) caveats.