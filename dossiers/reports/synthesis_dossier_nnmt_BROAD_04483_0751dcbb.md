<!-- task_key=synthesis_dossier:nnmt_BROAD_04483 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis Dossier: Triflusal (`BROAD_04483`) for NNMT

## 1. Candidate Profile & Computational Rationale
- **Candidate:** Triflusal (`BROAD_04483` | PubChem CID `9458` | CAS `322-79-2`)
- **Structure & Physicochemical Properties:** `CC(=O)Oc1cc(C(F)(F)F)ccc1C(=O)O` | MW `248.15 g/mol` | XLogP `2.1` | Rotatable bonds `3`
- **Target:** Nicotinamide *N*-methyltransferase (`NNMT`)
- **In Silico Support:** Consensus docking score `-9.5 kcal/mol`, MD verdict `STABLE_BINDER`, mean MD RMSD `1.763 Å`.
- **Repurposing & Literature Context:** Launched oral antiplatelet agent (COX-1 / cAMP PDE inhibitor; pre-fetched safety/clinical PMIDs `40713212`, `34268366`, `33756460`, `33386256`, `29866011`). Pre-fetched PubMed novelty query returned `0` hits linking triflusal to NNMT. Notably, among 5 pre-fetched ClinicalTrials.gov records (`NCT02904109`, `NCT01174693`, `NCT01612273`, `NCT03243409`, `NCT00162799`), `NCT00162799` (Phase 2, Completed) evaluated triflusal in human obesity-associated insulin resistance—biologically aligned with NNMT's metabolic role.

---

## 2. Verified CAS & Commercial Vendor Sourcing (<= 1 Week Delivery)
Because triflusal is an *O*-acetyl salicylate prodrug that rapidly hydrolyzes in vivo and potentially at alkaline assay pH, **both parent triflusal and its active deacetylated metabolite HTB** should be sourced in parallel:

| Compound | Verified CAS | MW (g/mol) | Commercial Vendors & Catalog IDs |
| :--- | :--- | :--- | :--- |
| **Triflusal** (parent) | `322-79-2` | `248.15` | **MedChemExpress:** `HY-B0531` (research grade), `HY-B0531R` (analytical standard)<br>**Selleckchem:** `S3200`<br>**Cayman Chemical:** `30274` (alias UR 1501)<br>**Sigma-Aldrich (Merck):** `T2005000` (EP Reference Standard) & screening grades |
| **HTB** (2-hydroxy-4-trifluoromethylbenzoic acid, deacetylated metabolite) | `328-90-5` | `206.12` | **Sigma-Aldrich / Aldrich** (building block stock); also searchable via MCE / Cayman catalog networks |

*Sourcing note:* Order `HY-B0531` / `S3200` / `30274` as dry powder (10–50 mg) for <= 1 week domestic/regional fulfillment and prepare fresh anhydrous DMSO stocks immediately before assaying to prevent premature ester hydrolysis.

---

## 3. Clinical PK, Exposure & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

Triflusal undergoes rapid hepatic and systemic deacetylation into **HTB**, creating two distinct exposure profiles:

| Analyte | Clinical Oral Regimen | $t_{\max}$ | $t_{1/2}$ | Total $C_{\max}$ | Plasma Protein Binding ($f_u$) | Estimated Unbound $C_{\max,u}$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Triflusal** (parent) | 900 mg single dose (clinical range 300–900 mg/day) | `0.5–1.0 h` | `0.33–0.55 h` (~20–33 min) | `11.6–14 µg/mL` (`~46.7–56.4 µM`) | `~99%` ($f_u \approx 0.01$) | **`~0.47–0.56 µM`** |
| **HTB** (metabolite) | 900 mg single dose | `4–5 h` | `~34 h` (30–35+ h) | `93–110 µg/mL` (`~451–534 µM`) | `~99%` ($f_u \approx 0.01$) | **`~4.5–5.3 µM`** |
| **HTB** (steady state) | **600 mg once daily** (chronic) | `4–5 h` | `~34 h` | `153 ± 37–40 µg/mL` (`~742 µM` mean) | `~99%` ($f_u \approx 0.01$) | **`~7.4 µM`** (range ~5.5–9.4 µM) |

### Translational Regimen Feasibility (Chronic vs. Pulse)
1. **Parent-only activity scenario (low feasibility unless covalent):** At standard 300–600 mg/day regimens, unbound parent triflusal $C_{\max,u}$ is `< 0.4 µM` (`~0.47–0.56 µM` even at 900 mg) with a ~20–33 min half-life. Reversible inhibition by parent alone would require $\text{IC}_{50} \le 0.3\text{–}0.5\ \mu\text{M}$ and would only suit a **pulse** or covalent acetylation mechanism (similar to aspirin on COX-1).
2. **HTB-driven or dual-activity scenario (high feasibility under chronic dosing):** Because HTB accumulates to steady-state unbound $C_{\max,ss,u} \approx 7.4\ \mu\text{M}$ with $t_{1/2} \approx 34\text{ h}$, a **chronic daily regimen (300–600 mg/day)** can sustain target engagement if HTB (or triflusal + HTB) inhibits NNMT with $\text{IC}_{50} \le 1\text{–}5\ \mu\text{M}$ (in the potency range of benchmarks `5-amino-1MQ` at `~1.2 µM` and `JBSNF-000088` at `1.8 µM`).
3. **Safety gate:** Chronic antiplatelet COX-1 inhibition increases bleeding risk in older adults; any repurposing beyond benchmark validation must incorporate bleeding liability stratification.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Validation Pitch

### Primary Assay Configuration
- **Enzyme:** Recombinant human NNMT (10–25 nM, within linear initial-velocity window <10% substrate conversion).
- **Substrates:** Nicotinamide (`NAM`, reported $K_m \approx 7\text{–}350\ \mu\text{M}$, typically ~20–44 µM in optimized assays; test at $1\times K_m$, e.g., `25–50 µM`) + *S*-adenosyl-L-methionine (`SAM`, reported $K_m \approx 1.5\text{–}25\ \mu\text{M}$; test near $K_m$, e.g., `5–10 µM`).
- **Buffer & Stability Control (Critical Modification):** Standard NNMT buffers use `5–50 mM Tris-HCl, pH 8.6, 1 mM DTT`, which accelerates ester hydrolysis of triflusal to HTB. Run side-by-side at **physiological `pH 7.4–7.5` (`25 mM Tris-HCl` or `HEPES`, `1 mM DTT`, `0.01% Tween-20`)** and standard `pH 8.6`, with LC-MS stability verification over 30–60 min. Keep `BSA <= 0.01%` (or detergent-only) because triflusal/HTB are ~99% albumin-bound.
- **Detection Format & Assay Quality:**
  - **HTS / Dose-Response:** `MTase-Glo` (luminescent SAH readout) or `AptaFluor SAH` (TR-FRET direct SAH aptamer), both validated for NNMT with **$Z'$-factor $\ge 0.70$**.
  - **Orthogonal Confirmation:** Direct **LC-MS/MS** quantitation of `1-methylnicotinamide (1-MNA)` and `SAH` (plus triflusal/HTB ratio).
- **Reference Control Inhibitors:**
  - **JBSNF-000088** (6-methoxynicotinamide; human NNMT $\text{IC}_{50} = 1.8\ \mu\text{M}$).
  - **5-amino-1MQ** (human NNMT $\text{IC}_{50} \approx 1.2\ \mu\text{M}$).

### Experimental Execution & $K_i$ / Counter-Screen Plan
1. **10-Point Dose-Response ($\text{IC}_{50}$):** Test **triflusal (`322-79-2`)** and **HTB (`328-90-5`)** in parallel (0.005–100 µM, 3-fold dilutions, 1% DMSO) at 0 min and 30 min pre-incubation to detect time-dependent covalent acetylation vs. reversible binding.
2. **Modality & $K_i$ Determination:** For any hit with $\text{IC}_{50} \le 20\ \mu\text{M}$, run a $5 \times 5$ substrate matrix varying `NAM` ($0.25\text{–}4\times K_m$) at fixed `SAM` and `SAM` ($0.25\text{–}4\times K_m$) at fixed `NAM`, plus rapid 100-fold jump-dilution to assess reversibility.
3. **Counter-Screens:**
   - **Coupling/Artifact Screen:** Enzyme-free SAH spike-in in `MTase-Glo` / `AptaFluor` to exclude luciferase/TR-FRET interference.
   - **Aggregation Check:** Detergent titration (`0.01%` vs. `0.1%` Triton X-100) and DLS at 50–100 µM.
   - **Methyltransferase Selectivity Panel:** `COMT`, `PNMT`, `GNMT`, `DNMT1`, `PRMT3` at $10\times \text{IC}_{50}$.

### Go / No-Go Pitch
- **Go:** Direct NNMT $\text{IC}_{50} \le 5\ \mu\text{M}$ for HTB (matching steady-state $C_{\max,ss,u} \approx 7.4\ \mu\text{M}$) or $\le 0.5\ \mu\text{M}$ / confirmed covalent inactivation for parent triflusal, clean counter-screen, and >10-fold selectivity over off-target methyltransferases $\to$ advance to cellular 1-MNA/NAD+ target engagement.
- **No-Go:** $\text{IC}_{50} > 25\ \mu\text{M}$ for both triflusal and HTB (or loss of activity at pH 7.4 / 0.1% detergent) $\to$ deprioritize due to insufficient clinical unbound exposure margin.