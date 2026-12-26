<!-- task_key=pk_cmax_audit:cd38_BROAD_01542 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics & Safety Audit: Duvelisib (`cd38_BROAD_01542`)

## 1. Candidate & Target Context
- **Candidate:** Duvelisib (Copiktra / IPI-145; `BROAD_01542`), CAS `1201438-56-3`, PubChem CID `50905713`, ChEMBL `CHEMBL3039502`, MW `416.87 g/mol` (PubChem `416.9`), XLogP `4.1`.
- **Evaluated Aging Target:** CD38 (`cd38`, ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1); computational consensus score `-10.599 kcal/mol` (`STABLE_BINDER`).
- **Approved Mechanism:** Potent oral dual PI3K-δ / PI3K-γ inhibitor (`CHEMBL3130` PI3Kδ IC50 `<0.5–27 nM`; `CHEMBL3267` PI3Kγ IC50 `2.0–27 nM`; `CHEMBL3145` PI3Kβ IC50 `85 nM`; `CHEMBL4005` PI3Kα IC50 `1,602 nM`).

## 2. Human Pharmacokinetics (FDA Copiktra USPI / EMA EPAR)
| Parameter | Verified Value | Source / Notes |
| :--- | :--- | :--- |
| **Approved Oral Regimen** | **25 mg PO BID** (with or without food) | FDA USPI §2.1 (28-day cycles; reduce to 15 mg BID for toxicity/CYP3A4i) |
| **Oral Bioavailability (`%F`)** | **42%** | Single 25 mg oral dose in healthy volunteers (FDA USPI §12.3; EMA EPAR) |
| **Time to Peak (`Tmax`)** | **1–2 hours** (median) | High-fat meal lowers `Cmax` ~37%, `AUC` ~6% |
| **Total Steady-State `Cmax`** | **1.5 µg/mL** (`CV 64%`) = **`3.60 µM` (`3,598 nM`)** | 25 mg BID in patients; `AUCss = 7.9 µg·h/mL` (`CV 77%`) |
| **Plasma Protein Binding (`fu`)** | **>98%** (`fu < 0.02`) | FDA USPI §12.3 (EMA EPAR reports >95%); blood-to-plasma ratio `0.5` |
| **Unbound `Cmax,u`** | **`< 30 ng/mL` (`< 72 nM` / `< 0.072 µM`)** | Calculated from `3,598 nM × (< 0.02)` |
| **Elimination Half-Life (`t1/2`)** | **4.7 hours** (`CV 57%`) | `CL/F = 4.2 L/h`, `Vss/F = 28.5 L`; CYP3A4 metabolism; 79% fecal |
| **BBB / CNS Penetration** | **Poor / Restricted** | In vitro **P-gp and BCRP substrate** (USPI §12.3); CNS disease excluded in trials |

## 3. Target Exposure vs. Potency & ClinicalTrials.gov
- **Potency Comparison:** Neither ChEMBL (`CHEMBL3039502`) nor PubMed/EuropePMC reports any experimentally validated biochemical IC50 for duvelisib against CD38. Even if docking (`-10.599 kcal/mol`) translated optimistically to ~10–50 nM affinity, unbound human `Cmax` (`< 72 nM` with a `4.7 h` half-life and poor CNS penetration) provides minimal peripheral exposure margin and negligible brain/CSF exposure, while fully saturating on-target PI3K-δ/γ (`IC50 0.5–27 nM`).
- **ClinicalTrials.gov Audit:** `60` total trials register duvelisib as an intervention (all in hematologic/solid oncology, e.g., `NCT02049515`, `NCT03534323`, `NCT05508659`; corroborated by Phase 1/2 PK/clinical publications PMID `32613313`, `38886623`, `41886642`). Querying `aging OR senescence OR CD38` returns **`0` trials**.

## 4. Safety & Verdict Rationale: `PK_SAFETY_BLOCK`
Duvelisib carries an explicit **FDA Boxed Warning** for **Treatment-Related Mortality and Serious Toxicities**:
- **Treatment-related mortality:** **15%** of Copiktra-treated patients.
- **Fatal and/or serious infections:** **31%** (requires mandatory *Pneumocystis jirovecii* pneumonia [PJP] prophylaxis until CD4+ >200 cells/µL and CMV monitoring/antiviral consideration).
- **Fatal and/or serious diarrhea or colitis:** **18%**.
- **Fatal and/or serious cutaneous reactions:** **5%**; **pneumonitis:** **5%**.

Because therapeutic plasma levels already maximally engage immunosuppressive PI3K-δ/γ signaling—producing life-threatening infectious, gastrointestinal, cutaneous, and pulmonary toxicities incompatible with chronic geroprotective or non-oncology CD38 modulation—and because unbound `Cmax` (`< 72 nM`) and BBB permeability are restrictive, duvelisib receives **`PK_SAFETY_BLOCK`**.