<!-- task_key=generics_red_team:sitagliptin | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: REJECT (Revise & Resubmit as Tier 4 Rx)

The proposed **Tier 4** classification, `rx: true` flag, `category: "cardio"`, generic status (confirmed via late-2025/2026 FDA generic sitagliptin phosphate approvals and EMA bioequivalence framework), and **doctor-discussion framing** (no personal dosing advice) are sound. All three staged PMIDs exist and every statistic extracted from their abstracts is accurate. However, the staged copy should **not** be published as-is because it contains a **wrong publication year**, ships **unverified `(mémoire, non vérifié)` placeholders** in user-facing medical fields, and omits key FDA label warnings and hepatic/PK facts.

---

### 1. Live PubMed Verification of Staged PMIDs

| PMID | PubMed Metadata (verified via `esummary` / `efetch`) | Audit Result |
| :--- | :--- | :--- |
| **26052984** | *N Engl J Med* 2015 Jul 16; 373(3):232-42 (TECOS RCT) | **PASS.** n=14,671; median 3.0 y; primary composite 11.4% (839) vs 11.6% (851), HR 0.98 (95% CI 0.88-1.09, P<0.001 non-inferiority); HbA1c -0.29 pts (95% CI -0.32 to -0.27); HHF HR 1.00 (0.83-1.20, P=0.98); acute pancreatitis P=0.07; pancreatic cancer P=0.32. |
| **27742728** | *Diabetes Care* **2016 Dec**; 39(12):2304-2310 (TECOS eGFR) | **ERROR in `refs` label.** Staged entry cites **`Diabetes Care 2017`** instead of **`2016 Dec`**. Abstract stats verified: no clinically significant CV/CKD effect across eGFR stages (interaction P>0.44); constant eGFR offset -1.3 mL/min/1.73 m². |
| **35715946** | *Clin Cardiol* 2022 Jul; 45(7):794-801 (TIMI re-adjudication) | **PASS (minor label gap).** Re-adjudicated HHF HR 0.94 (95% CI 0.78-1.13, p=0.49); 4-trial DPP-4 meta-analysis (43,522 pts) HR 1.07 (95% CI 0.83-1.39), I²=62.07%. Ref label omits journal name `Clin Cardiol`. |

---

### 2. Required Fixes Before Publication

1. **Fix `refs` citation year (factual error):** Change `TECOS eGFR, Diabetes Care 2017 (PMID 27742728)` to `Diabetes Care 2016 (PMID 27742728)`, and add `Clin Cardiol` to the `35715946` ref label.
2. **Remove all `(mémoire, non vérifié)` placeholders and verify against FDA/EMA labeling:** Currently left in `safety_fr`, `safety_en`, `pk_liver_fr`, and `pk_liver_en`. Replace with verified prescribing-information statements:
   - **Contraindications:** History of serious hypersensitivity reaction to sitagliptin (e.g., anaphylaxis or angioedema).
   - **Missing Warnings & Precautions (FDA Januvia label):** Add **acute renal failure / worsening renal function** (postmarketing, sometimes requiring dialysis), **severe and disabling arthralgia** (DPP-4 class warning), **serious hypersensitivity including Stevens-Johnson syndrome**, and the **heart failure class warning** (risk/benefit assessment and symptom monitoring, while noting TECOS neutrality for sitagliptin itself). Retain confirmed acute pancreatitis (discontinue promptly if suspected), bullous pemphigoid, and hypoglycemia risk with insulin or sulfonylureas.
   - **Monitoring:** Keep baseline and periodic **eGFR/renal function** and **HbA1c**; add clinical monitoring for signs of pancreatitis, heart failure, severe joint pain, and severe skin/hypersensitivity reactions.
   - **PK & Liver (`pk_liver_fr`/`en`):** Replace `"mémoire, non vérifié"` and `"Pas de donnée hépatique lue"` with verified data: ~**79% excreted unchanged in urine** (active tubular secretion), minor metabolism via **CYP3A4 (minor CYP2C8)** (~16% trace metabolites), low protein binding (38%), t₁/₂ ~12.4 h, no adjustment in mild-to-moderate hepatic impairment (Child-Pugh 7-9), and **no clinical experience in severe hepatic impairment (Child-Pugh >9)**.
3. **Note prescriber-managed renal adjustment** conceptually in `dose_form` without giving personal dosing advice (eGFR <45 mL/min/1.73 m² requires prescriber dose reduction).
4. **Tighten aging/mortality evidence (recommended):** Replace `"Aucun résultat lu sur la mortalité toutes causes"` with explicit citation of verified abstracts:
   - **PMID 28057693** (*Diabetes Care* 2017 Apr, TECOS ≥75 y, n=2,004/14,351, median 2.9 y): neutral primary composite (HR 1.10; 95% CI 0.89-1.36), **death (HR 1.05; 95% CI 0.83-1.32)**, HHF (HR 0.99; 0.65-1.49), and severe hypoglycemia (HR 1.03; 0.62-1.71).
   - **PMID 41263251** (*Cochrane Database Syst Rev* 2025 Nov 20; 59 studies, n=27,893 with CKD + T2D): DPP-4 inhibitors show little or no effect vs placebo/standard care on CV death (RR 0.96; 95% CI 0.82-1.14; low certainty) or kidney failure (RR 1.09; 0.78-1.53; moderate certainty).
   - **PMID 37952525** (*Gerontology* 2024): *C. elegans* lifespan/healthspan extension (DAF-16/FOXO, SKN-1/NRF2, HSF-1) — strictly invertebrate preclinical data, insufficient to raise Tier 4.

---

### 3. Clinical Framing & Tier Check
- **Tier 4:** Appropriate — neutral human CV/mortality outcomes, no demonstrated human longevity benefit.
- **Safety / Rx framing:** Strict doctor-discussion framing present; no personal dosing instructions found; no changes needed to `rx: true` or `category: "cardio"`.