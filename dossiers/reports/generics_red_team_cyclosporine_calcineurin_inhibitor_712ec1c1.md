<!-- task_key=generics_red_team:cyclosporine_calcineurin_inhibitor | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (copy revision required; keep Tier 4 / `rx: true`)

Note: This rejects the **staged text as written**, not the Tier 4 classification. Cyclosporine (`cyclosporine_calcineurin_inhibitor`) is unequivocally **Tier 4 (`rx: true`)** with no human longevity/healthy-ageing trial evidence. Because the upstream run hit NCBI HTTP 429 on supplemental searches, the draft honestly flagged unverified statements rather than fabricating citations — however, unverified first-person draft text and missing boxed warnings/contraindications cannot ship to the live atlas.

### 1. Verification of All 4 Staged PMIDs (NCBI PubMed `esummary`/`efetch`)
All 4 PMIDs exist and core figures match their abstracts:
- **PMID `18094377`** (*N Engl J Med* 2007;357(25):2562-75, Ekberg et al., ELITE-Symphony, NCT00231764): **Verified.** 1,645 renal-transplant recipients; standard-dose cyclosporine gave 25.8% biopsy-proven acute rejection (BPAR) and 89.3% allograft survival vs 12.3% and 94.2% with low-dose tacrolimus (also higher Cockcroft-Gault GFR: 65.4 vs 56.7-59.4 mL/min). *Minor accuracy fix:* `dose_form_fr/en` omits that low-dose cyclosporine (24.0% BPAR, 93.1% survival) and low-dose tacrolimus included **daclizumab induction**, whereas standard-dose cyclosporine had **no induction**.
- **PMID `25299636`** (*Am J Ther* 2016;23(3):e810-24, Liu et al.): **Verified.** 27 RCTs, 6,137 patients; tacrolimus reduced patient mortality, graft loss, acute rejection, and hypercholesterolemia vs cyclosporine, while increasing new-onset diabetes.
- **PMID `24628478`** (*Curr Med Res Opin* 2014;30(8):1473-87, epub 2014 Apr 3, Goring et al.): **Verified.** 28 tacrolimus-vs-cyclosporine RCTs and 3 belatacept-vs-cyclosporine RCTs; comparable patient/graft survival across all three agents, higher acute rejection with belatacept and cyclosporine vs tacrolimus, and significantly better GFR with belatacept vs cyclosporine. *Minor fix:* add journal name (`Curr Med Res Opin`) to `refs` label.
- **PMID `8651712`** (*Arch Dermatol* 1996;132(6):623-9, Grossman et al.): **Verified.** 122 psoriasis patients (3-76 months); discontinuation for side effects rose from 14% (±2.4%) at 12 mo to 41% (±6.7%) at 48 mo; >30% creatinine rise in 53 patients (median 23 mo); hypertension in 29 patients (median 53 mo). Baseline age >50 y (P=.04) and creatinine >100 µmol/L / 1.1 mg/dL (P=.02) predicted discontinuation.

**Longevity/healthy-ageing check:** PubMed and ClinicalTrials.gov show no human longevity or healthspan trial (`NCT00003838` is a hematologic cancer transplant study, the sole match for cyclosporine + longevity/aging terms).

### 2. Clinical Framing & Blocking Defects Requiring Revision
1. **Unverified draft copy in production fields (blocking):** `safety_fr/en` repeat `"(mémoire, non vérifié)"` / `"(from memory, not verified)"` 3× each, and `pk_liver_fr/en` open with `"Je n'ai pas lu de source..."` / `"No pharmacokinetic source was read..."` plus `"from memory (not verified)"`. Remove all first-person disclaimers and ground statements in verified sources.
2. **Missing FDA Boxed Warning elements (blocking):** Must explicitly state: (a) **experienced prescribers / equipped facilities only**; (b) **increased susceptibility to infections and risk of lymphomas/other malignancies (including skin cancer)**; and (c) **Sandimmune and Neoral (modified cyclosporine) are NOT bioequivalent** and cannot be switched interchangeably without physician supervision and TDM (PMID `22174986`).
3. **Missing explicit contraindications (blocking):** Currently only says "outside specialist prescription" (note FR *contre-indiqué* vs softer EN *not appropriate*). For non-transplant indications (e.g., psoriasis/RA), FDA labeling contraindicates cyclosporine with: **abnormal renal function, uncontrolled hypertension, malignancy (except non-melanoma skin cancer), uncontrolled infection, and concurrent PUVA/UVB or other immunosuppressants**; plus hypersensitivity to cyclosporine or excipients (e.g., Cremophor EL in IV Sandimmune).
4. **Incomplete monitoring & drug-interaction details:** Specify whole-blood **trough (C0) or C2** TDM, baseline/serial **serum creatinine, BUN, and blood pressure**, and avoiding **potassium-sparing diuretics** (hyperkalemia). Confirm lipids, glucose, and LFT/hepatotoxicity monitoring directly against the FDA DailyMed label during revision. Replace vague "many interactions" with sourced CYP3A4/P-gp classes (e.g., inhibitors: ketoconazole, macrolides, calcium channel blockers; inducers: rifampin, St. John's wort; absorption reducer: orlistat).

### 3. Doctor-Discussion Framing & Verified Sources for Revision
- **Dosing framing passes:** Zero personal dosing advice; clearly states trial regimens are descriptive and decisions belong to a specialist physician.
- **Additional live-verified PubMed PMIDs for revision:**
  - `29494057` (*StatPearls*, Cyclosporine overview: indications, toxicity, monitoring)
  - `22174986` (*J Transplant* 2011, brand vs generic exchange, narrow therapeutic range, TDM)
  - `19218475` (*Clin J Am Soc Nephrol* 2009, acute reversible and chronic irreversible CNI nephrotoxicity)
  - `31742659` (*Br J Pharmacol* 2020, St. John's wort CYP3A4/P-gp induction causing acute rejection on cyclosporine)

Re-submit after replacing unverified draft text with cited FDA-label and PubMed content; keep Tier 4 and `rx: true`.