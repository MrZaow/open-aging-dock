<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: MK-0557 (`nlrp3_BROAD_02802`)

## 1. Compound & Physicochemical Profile
- **Compound**: MK-0557 (`MK0557`, compound `21j`, `BROAD_02802`)
- **Identifiers**: PubChem CID `11491176` | ChEMBL `CHEMBL595573` | CAS `328232-95-7`, `935765-76-7`
- **Formula / MW**: `C22H19FN4O3` | `406.42 g/mol`
- **Physicochemical Properties**: `XLogP 2.6` (PubChem); `ALogP 3.60`, `LogD (pH 7.4) 3.2`, `PSA 86.11 Å²`, `HBD 1`, `HBA 6`, `3` rotatable bonds, `0` Lipinski Ro5 violations (ChEMBL).
- **Primary Mechanism**: Selective, brain-penetrant neuropeptide Y Y5 receptor (NPY5R) antagonist (`IC50 = 1.259–1.3 nM`, `Ki = 1.6 nM` at human NPY5R; PMIDs `19720539`, `20951033`, `22445286`).

---

## 2. Human Dosing Regimen & Pharmacokinetic Parameters

| Parameter | Value / Status | Evidence Source |
| :--- | :--- | :--- |
| **Regulatory Label (FDA/EMA)** | **None** (discontinued post-Phase 3; no approved product) | PMIDs `17011500`, `17426325`, `17712121` |
| **Standard Chronic Oral Dose** | **1 mg/day QD** (Phase 2/3 obesity, up to 52–104 weeks) | `NCT00092859`, `NCT00092872`, `NCT00533481`; PMID `17011500` |
| **Higher Oral Doses Tested** | **10 mg/day QD** (Phase 2 crossover); up to **25 mg/day** (dose-ranging/PET) | `NCT00482430`; PMID `17011500` (search summary) |
| **Human Oral Bioavailability (`%F`)** | **Not publicly disclosed** in open-access PubMed or labels | Merck Phase 1/2 PK unpublished |
| **Human Plasma `Cmax` (Total & Unbound)** | **Not publicly disclosed**; estimated ~`2–15 nM` unbound at `1 mg/day` *(inferred)* | Molar dose `2.46 µmol/day`; mouse occupancy `10–20 ng/mL` (`24.6–49.2 nM` total) |
| **Plasma Protein Binding (`fu`)** | **Not publicly disclosed** in human; rat CSF/plasma surrogate = `0.096` (~`10%`) | ChEMBL `CHEMBL1152582` / PMID `19720539` |
| **Human Half-Life (`t1/2`)** | **Not publicly disclosed**; supports **QD dosing** (>90–98% brain PET occupancy at 24 h) | PMID `17011500`; rat hepatocyte `CL = 9.0 mL/min/kg` (PMID `19720539`) |
| **BBB / CNS Penetration** | **High / Verified in human & rat**: >90–98% human brain NPY5R PET occupancy (`[11C]MK-0233` at `1–1.25 mg/day`); rat 10 mg/kg PO (2 h): plasma `1.59 µM`, brain `2.15 nmol/g` (`Kp = 1.35`), CSF `0.152 µM` (`CSF/plasma = 0.096`); low P-gp efflux (`1.05` human MDR1) | PMIDs `17011500`, `19720539`; ChEMBL `CHEMBL1152582` |

### PK Exposure Analysis
At the chronic Phase 3 dose of **1 mg/day** (`2.46 µmol/day`), MK-0557 achieved >90–98% brain NPY5R occupancy at 24 h trough because its NPY5R affinity is ~`1.3–1.6 nM`. Preclinical mouse brain occupancy occurred at total plasma concentrations of **`10–20 ng/mL`** (`24.6–49.2 nM` total; ~`2.4–4.7 nM` unbound assuming `fu ≈ 0.096` from rat CSF/plasma partitioning). Thus, while human `Cmax` and `%F` remain proprietary/unpublished, chronic `1 mg/day` dosing only needs—and likely generates—**low single-digit nanomolar unbound exposure** (scaling to roughly tens of nanomolar unbound at the `10 mg/day` dose in `NCT00482430`).

---

## 3. Target Potency Comparison (NLRP3) & ClinicalTrials.gov Audit
- **NLRP3 Docking & Experimental Potency**: Consensus docking on NLRP3 yielded `-10.189 kcal/mol` (`STABLE_BINDER`), but **no experimental NLRP3 binding or inflammasome inhibition IC50 exists** in ChEMBL (`CHEMBL595573`) or PubMed. In EUbOPEN PDSP/GPCR off-target screening (`CHEMBL5442219`), `10 µM` showed `73.22%` inhibition at DRD3 and `49.53%` at C5AR1, indicating micromolar-range secondary pharmacology rather than sub-nanomolar promiscuity.
- **Exposure vs. Potency Gap**: Typical repurposed docking hits (`-10.2 kcal/mol`) exhibit experimental `IC50` values in the `~100 nM to >1 µM` range—roughly **20× to >200× above** the estimated low-nM unbound plasma/CNS concentration at `1 mg/day` QD. Moreover, quantitative human `Cmax`, `%F`, and `fu` are unverified in public literature.
- **ClinicalTrials.gov Audit (`5` completed trials, none posting results, none aging-specific)**:
  - `NCT00092859` (Phase 3, `0557-011`, `n=1500`, ≥18 yrs, Obesity, 2-year)
  - `NCT00092872` (Phase 3, `0557-012`, `n=359`, 18–65 yrs, Obesity post-VLCD, 1-year; PMID `17426325`)
  - `NCT00533481` (Phase 2, `0557-015`, `n=497`, 18–65 yrs, Obesity w/ sibutramine or orlistat; PMID `17712121`)
  - `NCT00533598` (Phase 2, `0557-006`, 21–65 yrs, Obesity)
  - `NCT00482430` (Phase 2, `0557-027`, `n=50`, 21–55 yrs, Schizophrenia cognitive impairment, `10 mg QD` crossover)
- **Safety Profile**: Well tolerated across 52-week Phase 3 trials at `1 mg/day` with no serious drug-related adverse events reported (PMIDs `17011500`, `17426325`, `17712121`), ruling out `PK_SAFETY_BLOCK`.

---

## 4. Verdict: `PK_LOW_EXPOSURE`
Although MK-0557 is orally active, crosses the BBB efficiently (`CSF/plasma = 0.096`, >90–98% brain PET occupancy at `1 mg/day`), and was safe over 52 weeks, **quantitative human `Cmax`, `%F`, and `fu` are unpublished** and the standard chronic `1 mg/day` (`2.46 µmol/day`) regimen is calibrated to a `~1.3–1.6 nM` NPY5R target (inferred unbound levels `~2–15 nM`). Without verified sub-10 nM NLRP3 potency or validated multi-fold higher dosing (`≥10–25 mg/day`) with published human PK, systemic/CNS unbound exposure is insufficient for typical NLRP3 repurposing (`PK_LOW_EXPOSURE`).