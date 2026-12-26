<!-- task_key=synthesis_dossier:nlrp3_BROAD_04290 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis Dossier: Tecovirimat (`BROAD_04290`) for NLRP3 Inhibition

**Candidate ID:** `nlrp3_BROAD_04290` | **Target:** NLRP3 (`NACHT, LRR and PYD domains-containing protein 3`) | **Consensus Docking:** `-9.43 kcal/mol` (`md_verdict`: pending) | **Clinical Phase:** Launched (TPOXX) | **Source Queue:** `tier_c_promising_followup`

---

## 1. Chemical Identifiers & Commercial Sourcing (<= 1 Week Delivery)

* **Preferred Name / Synonyms:** Tecovirimat (ST-246, TPOXX)
* **ChEMBL IDs:** `CHEMBL1257073` (anhydrous, max phase 4.0, MW = `376.33 g/mol`); `CHEMBL5315121` (monohydrate, MW = `394.35 g/mol`)
* **CAS Numbers:** `869572-92-9` (anhydrous); `1162664-19-8` (monohydrate)
* **PubChem CID:** `16124688` (also indexed as `54714150` by stereoisomeric configuration)
* **Task SMILES:** `O=C(NN1C(=O)[C@@H]2[C@@H]3C=C[C@@H]([C@H]4C[C@@H]34)[C@@H]2C1=O)c1ccc(C(F)(F)F)cc1`
* **Off-the-Shelf Vendor Catalogs (standard 2–5 business day dispatch):**
  * **MedChemExpress (MCE):** `HY-14805` (Tecovirimat, anhydrous), `HY-14805A` (monohydrate), `HY-14805R` (reference standard)
  * **Selleckchem:** `S3380` (Tecovirimat / ST-246)
* **Sourcing Action:** Order 10–25 mg of `HY-14805` or `S3380` with COA/HPLC purity (>= 98%) and verify DMSO stock solubility (prepare 20–50 mM master stock in anhydrous DMSO; aliquot and store at -20 °C).

---

## 2. Clinical PK, Unbound Cmax & Translational Feasibility

### Human PK Benchmarks (FDA Label, Oral 600 mg BID Fed)
* **Standard Dosing:** `600 mg BID` orally within 30 minutes of a moderate-to-high fat meal (standard 14-day orthopoxvirus regimen; safety/PK evaluated up to 28 days in `NCT04971109`, plus `NCT02474589` and >120 kg cohort `NCT04392739`).
* **Steady-State Total $C_{\max}$:** `2,106 ng/mL` (CV 33%) in standard-weight adults, corresponding to **`5.60 µM`** (`2.106 mg/L ÷ 376.33 g/mol`). In adults >120 kg (`NCT04392739`), mean $C_{\max}$ is lower (`~1,300 ng/mL` = **`3.45 µM`**).
* **Plasma Protein Binding & Unbound $C_{\max,u}$:** `77.3%–82.2%` (~80% bound), giving unbound fraction $f_u \approx 0.18\text{–}0.23$ (`~0.20`). Thus, human unbound peak concentration is **$C_{\max,u} \approx 1.01\text{–}1.29\text{ }\mu\text{M}$** (`~1.12 µM` nominal; `~0.62–0.79 µM` in >120 kg).
* **Terminal Half-Life ($t_{1/2}$):** `~19.3–21 hours`, supporting BID/QD systemic coverage.

### Feasibility Check: Target Engagement & Regimen Strategy
* **Potency Gate:** Because $C_{\max,u}$ plateaus near `~1.0–1.3 µM`, direct NLRP3 `IC50` / `Ki` must be **`<= 0.3–1.0 µM`** to achieve meaningful (>50–80%) target engagement at clinical doses. An `IC50 > 5 µM` will not be covered by safe oral exposure without formulation/PK enhancement.
* **Chronic vs. Pulse Regimen:**
  * *Pulse (Higher Feasibility):* Clinical safety is well characterized for **14–28 days** (`NCT04971109`, `NCT02474589`; recent human mpox trials e.g. `PMID:42848952`, `PMID:42537781`, though `NCT06156566` terminated). An intermittent pulse schedule (e.g., 14-day anti-inflammaging cycles) leverages existing human safety data.
  * *Chronic Daily Dosing (Lower Feasibility Without New Tox):* Continuous (>28 days) administration lacks approved chronic toxicity/clinical safety datasets, and strict **food-effect dependence** (requiring a moderate/high-fat meal per dose) complicates chronic geriatric compliance.
* **Novelty Note:** `pubmed_novelty` returned `0` hits; literature associates tecovirimat strictly with orthopoxvirus p37/F13 inhibition rather than direct host NLRP3 modulation, making biochemical confirmation high-value prior to MD (`md_verdict` currently `null`).

---

## 3. Biochemical & Cellular Wet-Lab Validation Protocol

### Phase A: Primary Biochemical NLRP3 ATPase Assay (IC50 / Ki)
* **Enzyme & Substrate:** Recombinant human full-length NLRP3 or NACHT-LRR construct (`20–50 nM`), ATP (`100–250 µM`, near $K_m$) using **ADP-Glo** luminescent ATPase readout.
* **Assay Buffer:** `20–50 mM Tris-HCl (pH 7.5)`, `150 mM NaCl`, `10 mM MgCl2`, `1 mM DTT`, `0.01% Tween-20`, `0.1% DMSO` final.
* **Reference Inhibitor:** **MCC950** (CRID3; NACHT Walker A/B inhibitor), 10-point 3-fold serial dilution (`10 µM` down to `0.5 nM`; `10 µM` saturating positive control for 100% inhibition).
* **Tecovirimat Titration:** 10-point 3-fold dilution from `100 µM` down to `5 nM` (n = 3 replicates/point). Pre-incubate compound + NLRP3 for `30 min` at room temperature before ATP addition; run `60–90 min` at 25–30 °C, then quench with ADP-Glo reagents.
* **QC Criteria:** Require plate **$Z'\text{-factor} \ge 0.5$** (target benchmark `0.6–0.85`), signal-to-background $\ge 3$, and Hill slope `0.8–1.5`. For $K_i$ determination on confirmed hits (`IC50 <= 5 µM`), repeat across 4–5 ATP concentrations (`25–500 µM`) to distinguish competitive vs. allosteric (MCC950-like) inhibition.

### Phase B: Secondary Cellular Inflammasome Assay (THP-1 IL-1β)
* **Setup:** Differentiate human **THP-1** monocytes (`~4 × 10^5 cells/mL`, 96-well) with `100–200 nM PMA` for `48–72 h`, wash and rest `24 h`.
* **Stimulation & Dosing:** Prime with `100 ng/mL LPS` (3–4 h), pre-treat with tecovirimat (`100 µM` to `5 nM`) vs. MCC950 (`10 µM` to `0.1 nM`; expected cellular `IC50 ≈ 7.5–15 nM`) for `30–45 min`, then activate with **Nigericin** (`5–10 µM`, 45–60 min) or **ATP** (`1–5 mM`, 30 min).
* **Readout:** Quantify supernatant mature **IL-1β** (HTRF, AlphaLISA, or ELISA) alongside parallel **CellTiter-Glo / LDH** cytotoxicity check.

### Phase C: Essential Counter-Screens
1. **Aggregation / Detergent Sensitivity:** Re-test ATPase `IC50` in presence vs. absence of `0.01% Triton X-100` (plus `0.1 mg/mL BSA`); >3-fold rightward shift indicates colloidal aggregation artifact.
2. **Assay Interference:** Run tecovirimat (`<= 100 µM`) against a fixed `ADP/ATP` standard without NLRP3 to exclude luciferase/ADP-Glo coupling inhibition.
3. **Inflammasome Selectivity (THP-1):** Counter-screen against **AIM2** (poly(dA:dT)) or **NLRC4** activation to confirm NLRP3-specific blockade rather than upstream NF-κB priming or caspase-1 toxicity.

### Decision Pitch & Go/No-Go Gate
* **GO (Advance to MD + Pulse Study):** Biochemical & THP-1 `IC50 <= 1.0 µM` (within human $C_{\max,u}$), $Z' \ge 0.5$, detergent-insensitive, >10× cytotoxicity margin, and selective over AIM2/NLRC4.
* **NO-GO (Deprioritize):** `IC50 > 5 µM`, Hill slope > 2.0 / detergent shift, or IL-1β reduction driven by macrophage cytotoxicity.