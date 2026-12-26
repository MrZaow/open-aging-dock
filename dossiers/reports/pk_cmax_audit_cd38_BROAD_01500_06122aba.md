<!-- task_key=pk_cmax_audit:cd38_BROAD_01500 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Dolutegravir (`cd38_BROAD_01500`)

## 1. Candidate & Target Summary
- **Candidate:** Dolutegravir (`BROAD_01500`, PubChem CID `54726191`, CAS `1051375-16-6`, MW `419.4 g/mol`, XLogP `2.4`, Phase: `Launched` — Tivicay®)
- **Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`)
- **In Silico Docking / MD:** Consensus score `-10.712 kcal/mol`, `md_verdict: STABLE_BINDER`
- **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 2. Human Dosing, Bioavailability & Plasma Pharmacokinetics
Data verified against the US FDA Tivicay® prescribing information and clinical PK literature:

| Parameter | Value / Details | Source / Notes |
| :--- | :--- | :--- |
| **Standard Oral Regimen** | **50 mg once daily (QD)** (50 mg BID if documented/suspected INSTI resistance) | FDA Tivicay® label |
| **Oral Bioavailability (`%F`)** | **Not established** in humans | FDA label explicitly states absolute `%F` is not established |
| **Food Effect** | Low-/moderate-/high-fat meals increase `Cmax` by **+46% / +52% / +67%** and `AUC(0-inf)` by **+33% / +41% / +66%** | `Tmax` shifts from **2 h** (fasted) to **3–5 h** (fed) |
| **Total Steady-State `Cmax` (50 mg QD)** | **3.67 µg/mL** (`8.75 µM` / `8,751 nM`; CV ~20%; early-phase range `3.34–3.67 µg/mL` = `7.96–8.75 µM`) | FDA population PK (SPRING-1/SPRING-2) |
| **Total Steady-State `Cmin` (50 mg QD)** | **1.11 µg/mL** (`2.65 µM` / `2,647 nM`; range `0.83–1.11 µg/mL`) | FDA population PK |
| **Plasma Protein Binding (`fu`)** | **≥98.9% to ~99.3% bound** (`fu ≈ 0.007–0.011`), concentration-independent | FDA Tivicay® label |
| **Unbound Plasma `Cmax` (`Cmax,u`)** | **61.3–96.3 nM** (`0.061–0.096 µM`) at `3.67 µg/mL` (`55.7–87.6 nM` at `3.34 µg/mL`) | Calculated using MW `419.4` and `fu = 0.007–0.011` |
| **Unbound Plasma `Cmin` (`Cmin,u`)** | **18.5–29.1 nM** (`0.019–0.029 µM`) | Calculated at `1.11 µg/mL` |
| **Elimination Half-Life (`t1/2`)** | **~14 hours** | Steady state reached in ~5 days |

---

## 3. Blood–Brain Barrier (BBB) & CNS Penetration
- **CSF Penetration (ING116070, `PMID: 24944232`):** Total CSF-to-total plasma ratio is **~0.5% (0.3–0.6%)**, which mirrors the plasma unbound fraction (`fu ≈ 0.007–0.011`).
- **Absolute CSF Concentrations:** Median CSF dolutegravir was **18 ng/mL (`42.9 nM`, range 4–23 ng/mL)** at Week 2 and **13 ng/mL (`31.0 nM`, range 4–18 ng/mL)** at Week 16.
- **Interpretation:** Unbound dolutegravir equilibrates efficiently across the blood–CSF/BBB barrier by passive diffusion without severe efflux limitation relative to free plasma drug, though absolute free CNS exposure remains low nanomolar (`~31–43 nM`; see also `PMID: 43226873`).

---

## 4. Potency Comparison vs. Unbound Human Exposure
- **Theoretical Docking Ceiling vs. Realistic Repurposed Potency:** A consensus score of `-10.712 kcal/mol` converts thermodynamically ($\Delta G = RT \ln K_d$, 298 K) to an idealized $K_d \approx 14\text{ nM}$. At that extreme lower bound, `Cmax,u` (`61.3–96.3 nM`) would cover $K_d$ by ~4.4–6.9× and `Cmin,u` (`18.5–29.1 nM`) by ~1.3–2.1×.
- **Practical Exposure Bottleneck:** However, uncalibrated docking scores routinely overestimate experimental affinity by 1–3 orders of magnitude, and no biochemical CD38 enzymatic IC50 is established for dolutegravir. If realistic off-target CD38 inhibition requires sub-micromolar to low-micromolar concentrations (**0.2–10 µM**), **extreme plasma protein binding (`≥98.9%`) caps free plasma concentration below `100 nM` (`61–96 nM` peak, `19–29 nM` trough)**—roughly **2× to >100× insufficient** for reliable target engagement in vivo. Even at the maximum approved `50 mg BID` dose, `Cmax,u` remains near `~0.1–0.16 µM`.

---

## 5. ClinicalTrials.gov & Aging / CD38 Context
- **HIV / Long-Term Regimen Trials (Pre-fetched sample):** `NCT03547908` (Phase 3), `NCT05585307` (Phase 1), `NCT02370979` (Phase 4), `NCT03754803` (Observational), `NCT04487145` (Phase 4).
- **Aging, DDI & Immune Activation (`CD38`) Trials:**
  - `NCT03515772`: Elderly HIV DDI study evaluating cardiovascular co-medications in patients ≥60 years (dolutegravir lacks CYP450 inhibition).
  - `NCT04553081` & `NCT05699785`: Evaluate T-cell activation markers (**CD38/HLA-DR** on CD4+/CD8+ T cells, including ≥65y sub-analyses) on dolutegravir regimens. Note that `CD38` reductions in HIV cohorts (`PMID: 39709460`, `PMID: 42953116`, `PMID: 40880360`) reflect **indirect immune-activation relief via HIV viral suppression**, not direct enzymatic CD38 inhibition by dolutegravir.

---

## 6. Safety & Conclusion
- **Safety / DDI Profile:** Dolutegravir is well-tolerated chronically in HIV-1 (`50 mg QD`), with label precautions for hypersensitivity reactions, hepatotoxicity, weight/metabolic gain, OCT2/MATE1-mediated serum creatinine elevation, polyvalent cation chelation (`Mg/Al/Fe/Ca`), UGT1A1/CYP3A4 inducer DDIs (`PMID: 43231338`), and embryo-fetal neural tube risk.
- **Final Verdict (`PK_LOW_EXPOSURE`):** Although total plasma `Cmax` reaches `8.75 µM`, `≥98.9–99.3%` protein binding restricts unbound `Cmax` to **`61.3–96.3 nM`** (and CSF to `31–43 nM`). Without wet-lab confirmation of potent (`<50 nM`) CD38 enzymatic inhibition, systemic free exposure is too low for confident chronic target engagement.