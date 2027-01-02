<!-- task_key=generics_red_team:glimepiride | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — `glimepiride` (proposed Tier 4, `rx: true`)

### Verdict: **REJECT** *(reject staged draft for revision; **retain Tier 4 / Rx**)*
The Tier 4 classification, `rx: true` flag, absence of personal dosing instructions, and all 4 cited PMIDs are valid. However, the staged text is **not publication-ready** because `safety` and `pk_liver` still carry unresolved `mémoire, non vérifié` / `memory, not verified` placeholders, omit several critical US FDA label warnings and drug interactions, and have minor trial-reporting precision gaps.

---

### 1. PMID & Outcome Verification (live NCBI PubMed XML `efetch.fcgi`)
All 4 staged PMIDs resolve accurately to their stated trials and journals:
- **PMID 31536101** — *CAROLINA* (JAMA 2019, NCT01243424): 6042 randomized, 6033 treated/analyzed, median 6.3 yrs; linagliptin 5 mg (n=3023) vs glimepiride 1–4 mg (n=3010). Primary 3P-MACE: 356 (11.8%) vs 362 (12.0%), HR **0.98 (95.47% CI 0.84–1.14)**; P<0.001 noninferiority, P=0.76 superiority. ≥1 hypoglycemic AE: 320 (10.6%) linagliptin vs 1132 (37.7%) glimepiride (HR 0.23, 95% CI 0.21–0.26).
  - *Minor fix:* Specify **95.47% CI** and state HR direction (**linagliptin vs glimepiride**).
- **PMID 36129996** — *GRADE glycemic outcomes* (NEJM 2022, NCT01794143): 5047 participants on metformin, **mean** 5.0 yrs. Confirmed HbA1c ≥7.0% (per 100 participant-years): glargine 26.5, liraglutide 26.1, glimepiride 30.4, sitagliptin 38.1 (global P<0.001). Severe hypoglycemia: 2.2% glimepiride vs 1.3% glargine, 1.0% liraglutide, 0.7% sitagliptin.
  - *Minor fix:* Specify **mean** (not ambiguous) follow-up of 5.0 years.
- **PMID 36129997** — *GRADE microvascular & CV outcomes* (NEJM 2022, NCT01794143): No material difference in MACE (overall 1.0/100 participant-years), heart failure hospitalization (0.4), CV death (0.3), or all-cause death (0.6).
  - *Optional nuance:* Aggregate "any cardiovascular disease" rates were 1.9 (glargine), 1.9 (glimepiride), 1.4 (liraglutide), 2.0 (sitagliptin); HR vs the other 3 combined was 1.1 (95% CI 0.9–1.4) for glimepiride vs 0.7 (0.6–0.9) for liraglutide.
- **PMID 9742976** — *UKPDS 33* (Lancet 1998): 3867 newly diagnosed T2D; chlorpropamide, glibenclamide, glipizide, or insulin vs diet over 10 yrs. Any diabetes-related endpoint −12% (95% CI 1–21%, p=0.029), microvascular −25% (7–40%, p=0.0099), all-cause mortality −6% (−10 to 20%, p=0.44). Weight gain: mean 2.9 kg intensive vs conventional (chlorpropamide 2.6 kg, glibenclamide 1.7 kg). Correctly notes glimepiride was not tested.

No human aging, lifespan, or healthspan trial exists (PubMed search for `glimepiride AND (longevity OR aging OR lifespan OR healthspan OR "all-cause mortality")` returned 67 T2D/safety/utilization records, zero longevity trials).

---

### 2. Clinical Framing & Dosing Check
- **Pass:** Strict doctor-discussion framing (`verdict`, `dose_form`), explicit disclaimer that trial regimens (1–4 mg in CAROLINA) are not personal dosing advice, `rx: true`.
- **Minor taxonomy note:** `category: "cardio"` is acceptable only if no `"metabolic"` / `"diabetes"` category exists; otherwise recategorize.

---

### 3. Blocking Gaps in `safety` and `pk_liver` (verified via OpenFDA SPL `0003458f-352a-46fa-9d99-230daa76ae29`, eff. 2024-11-13, & EU SmPC §4.3)
1. **Unresolved draft markers:** Remove all `(mémoire, non vérifié)` / `(memory, not verified)` text from `safety_fr/en` and `pk_liver_fr/en` and replace with sourced facts:
   - **US FDA Contraindications (§4):** Hypersensitivity to glimepiride/ingredients or sulfonamide derivatives. Type 1 diabetes and diabetic ketoacidosis are *Limitations of Use* (§1), not effective.
   - **EU/EMA SmPC Contraindications (§4.3):** Adds insulin-dependent (type 1) diabetes, diabetic coma, ketoacidosis, severe renal disorders, and severe hepatic disorders.
2. **Missing critical warnings in `safety_fr/en`:**
   - **G6PD deficiency** → hemolytic anemia risk (§5.3; consider non-sulfonylurea).
   - **Severe drug interactions:** **oral miconazole** (severe hypoglycemia, §7.2); **CYP2C9 inhibitors/inducers** (e.g., fluconazole increases exposure, §7.3); **colesevelam** reduces absorption (administer ≥4 h prior, §7.4).
   - **Severe hypersensitivity:** anaphylaxis, angioedema, Stevens-Johnson syndrome (§5.2).
   - **Functional hypoglycemia hazard:** impaired concentration/reaction (driving, operating machinery), unconsciousness, convulsions, death (§5.1); hypoglycemia harder to recognize in older adults (§8.5).
   - **Pregnancy/pediatrics:** crosses placenta / neonatal hypoglycemia (stop ≥2 weeks before delivery, §8.1); not recommended in pediatrics (§8.4).
3. **Incomplete `pk_liver_fr/en`:** Replace placeholder with verified PK:
   - Complete oxidative metabolism primarily via **CYP2C9** → **M1** (animal activity ~1/3 of parent; human relevance unclear) → cytosolic enzymes → **M2** (inactive).
   - Excretion: **~60% urine** (80–90% M1+M2, no unchanged parent drug), **~40% feces**.
   - **Renal impairment:** CLcr <20 mL/min yields **2.3× M1 AUC** and **8.6× M2 AUC** (§12.3); conservative start/monitoring required (§8.6).
   - **Hepatic impairment:** PK **not adequately evaluated** (§12.3), though EU SmPC contraindicates severe hepatic failure due to hypoglycemia risk.
4. **Monitoring additions:** Keep HbA1c, glucose, eGFR, and liver enzymes; add **structured self-monitoring of blood glucose** (especially during titration, illness, or CYP2C9/drug changes) and **hemolysis/CBC vigilance** if G6PD deficiency is suspected.

### Required Revisions Before Approval
1. Replace all `(mémoire, non vérifié)` / `(memory, not verified)` lines using FDA SPL + EMA SmPC above and add official label URL(s) to `refs`.
2. Add G6PD hemolytic anemia, miconazole/CYP2C9/colesevelam interactions, SJS/anaphylaxis, driving/machinery, and pregnancy/pediatric notes.
3. Clarify CAROLINA 95.47% CI direction, GRADE mean 5.0-year follow-up, and (optionally) GRADE any-CVD difference vs liraglutide.