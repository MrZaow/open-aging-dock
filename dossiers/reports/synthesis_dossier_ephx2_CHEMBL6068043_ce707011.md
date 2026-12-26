<!-- task_key=synthesis_dossier:ephx2_CHEMBL6068043 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: Balinatunfib (`CHEMBL6068043`) for sEH / EPHX2

## 1. Candidate Profile & Repurposing Hypothesis
* **Candidate:** Balinatunfib (`SAR441566`, `CHEMBL6068043`, PubChem CID `132042903`)
* **Target:** Soluble epoxide hydrolase (`sEH / EPHX2`)
* **Canonical Mechanism:** Oral soluble TNFα trimer modulator preventing TNFR1 heterotrimerization while sparing TNFR2 (Sanofi).
* **In Silico Rationale:** Consensus docking score **`-11.402 kcal/mol`**; MD verdict **`STABLE_BINDER`** (mean RMSD **`2.095 Å`**).
* **Novelty Gap:** `0` ChEMBL nanomolar bioactivity records and `0` PubMed publications linking balinatunfib to `EPHX2` / sEH—making direct biochemical validation the critical gating experiment.

---

## 2. Verified Identity & Commercial Sourcing (<= 1 Week Delivery)
* **CAS Registry Number:** `2248726-53-4`
* **Formula / MW:** $\text{C}_{27}\text{H}_{24}\text{F}_2\text{N}_6\text{O}_2$ / `502.52 g/mol` (`XLogP`: `2.7`, rotatable bonds: `4`)
* **Canonical / Isomeric SMILES:** `CN1C(=O)c2cccc(OC(F)F)c2[C@H]2C[C@@H]1c1nc3ccc(-c4cnc(C5(N)CCC5)nc4)cc3n12`
* **Commercial RUO Vendors (10 mg – 50 mg dry powder, confirm regional stock for <= 1-week courier dispatch):**
  * **MedChemExpress (MCE):** Catalog **`HY-160412`** (Balinatunfib / SAR-441566).
  * **Selleckchem:** Listed as Balinatunfib (`SAR441566`, CAS `2248726-53-4`).
* **Incoming QC & Stock Prep:** Verify Certificate of Analysis (>= 98% HPLC purity, LC-MS `[M+H]+` = 503.2, 1H-NMR). Dissolve in anhydrous DMSO to `10 mM` stock, aliquot, and store at `-20 °C` (protected from moisture/light).

---

## 3. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility
Clinical pharmacology from First-in-Human SAD (5–600 mg) and 14-day MAD (100–300 mg BID/QD) studies in healthy adults (**PMID `40159671`**, `PMC12166256`) and a 4-week Phase 1b psoriasis pilot (**PMID `41671079`**) establishes human exposure limits:

| Dosing Regimen (MAD Day 14) | Total $C_{\max}$ (ng/mL / **nM**) | Total $C_{\text{trough}}$ (ng/mL / **nM**) | Total $C_{\text{av}}$ (ng/mL / **nM**) | $t_{1/2,z}$ (h) |
| :--- | :--- | :--- | :--- | :--- |
| **100 mg QD (fasted)** | `161 ± 49.2` (**320 nM**) | `37.2 ± 11.5` (**74 nM**) | `72.9 ± 19.6` (**145 nM**) | `30.3` |
| **100 mg BID (fed)** | `189 ± 86.3` (**376 nM**) | `136 ± 70.8` (**271 nM**) | `155 ± 74.4` (**308 nM**) | `23.8` |
| **200 mg BID (fed)** | `547 ± 193` (**1,089 nM**) | `383 ± 163` (**762 nM**) | `448 ± 167` (**892 nM**) | `24.1` |
| **300 mg BID (fed)** | `982 ± 261` (**1,954 nM**) | `676 ± 215` (**1,345 nM**) | `806 ± 221` (**1,604 nM**) | `21.7` |

* **Additional Clinical Context:**
  * **Food Effect & Accumulation:** No clinically relevant food effect (fed/fasted $C_{\max}$ GMR `1.14`); steady state reached in `5–6 days` ($R_{\text{ac}}$ `2.52–5.46`). Supra-proportional exposure below `180 mg`, attenuating at `>= 180 mg`.
  * **Safety & Trial Status:** Single doses up to `600 mg` and 14-day BID up to `300 mg` were well tolerated; in the 4-week psoriasis pilot (`200 mg`, N=26 active), no severe/serious TEAEs occurred (most frequent: dysgeusia `61.5%`, nausea `19.2%`). Phase 1 cardiac repolarization (`NCT07272629`) is `COMPLETED`; Phase 2 IBD extension (`NCT07222189`) was `TERMINATED` citing a *"Business decision"* (not safety).
  * **Unbound Fraction ($f_u$) & Feasibility Assessment:** Exact human $f_u$ is not numerically reported in `PMC12166256` (qualitatively described as *"high fraction unbound"* with high $V_z/F$ `1,030–2,700 L`). Using conservative $f_u$ bounds of `0.1–0.5`, steady-state unbound $C_{\max}$ at `200–300 mg BID` would span roughly `~100–980 nM` (and unbound $C_{\text{trough}}$ `~75–670 nM`).
  * **Chronic vs. Pulse Regimen Verdict:** Because $t_{1/2,z}$ is `22–30 h` with flat BID peak-to-trough fluctuation (`~46%`), **chronic QD/BID dosing** is pharmacologically favored over pulse dosing—**provided** measured `EPHX2` $\text{IC}_{50} \le 100\text{–}300\text{ nM}$. Note that canonical sTNFα binding ($K_D \approx 15.1\text{ nM}$, human whole-blood CD11b $\text{IC}_{50} \approx 35\text{ nM}$, `>95%` target occupancy at `>=100 mg QD`) will be fully engaged at all clinical doses; thus `EPHX2` $\text{IC}_{50} > 1\ \mu\text{M}$ would render systemic sEH inhibition sub-therapeutic at tolerated oral exposures.

---

## 4. Biochemical $\text{IC}_{50}$ / $K_i$ Assay Protocol & Wet-Lab Pitch
**Pitch:** Test `HY-160412` directly in a 96/384-well recombinant human sEH fluorogenic hydrolysis assay (`PHOME`) alongside benchmark urea inhibitors (`t-AUCB` / `AUDA`) in a single 2-day run (`<$1,000` reagent cost) to obtain definitive `Go/No-Go` potency before any cellular or in vivo work.

### Assay Setup (Primary Fluorogenic Screen)
* **Enzyme:** Recombinant human full-length sEH (`EPHX2`), `0.5–2 nM` final (titrate to maintain linear initial velocity over `10–15 min`, `<10%` substrate conversion).
* **Substrate:** `PHOME` (cyano(6-methoxy-naphthalen-2-yl)methyl trans-[(3-phenyloxiran-2-yl)methyl] carbonate), `50 µM` final (near $K_m$, `1%` v/v final DMSO).
* **Buffer:** `25 mM Bis-Tris/HCl (pH 7.0)` containing `0.1 mg/mL BSA` (or `0.01% Triton X-100`) to prevent non-specific protein/compound aggregation; perform at `25–30 °C`.
* **Compound Format:** 10-point, 3-fold serial dilution of Balinatunfib (`10 µM` top concentration down to `0.5 nM`, `n=3` replicates, `1%` DMSO matched). Pre-incubate enzyme + inhibitor `10–15 min` before `PHOME` addition to capture slow-binding kinetics.
* **Readout:** Kinetic fluorescence of released 6-methoxy-2-naphthaldehyde ($\lambda_{\text{ex}} = 330\text{ nm}$, $\lambda_{\text{em}} = 465\text{ nm}$) every `30–60 s` for `15 min`.

### Controls, QC & Orthogonal Confirmation
* **Positive Reference Inhibitors:** **`t-AUCB`** (expected human sEH $\text{IC}_{50} \approx 1.3\text{ nM}$) and/or **`AUDA`** (classic nanomolar control); vehicle control (`1% DMSO`, 0% inhibition); no-enzyme substrate blank (100% inhibition floor).
* **Assay QC Gate:** Require **`Z'-factor >= 0.5`** (target `>0.7`), `S/B > 5`, and `t-AUCB` $\text{IC}_{50}$ within 3-fold of literature (`~1–4 nM`).
* **Mechanistic & Orthogonal Follow-up (if $\text{IC}_{50} \le 1\ \mu\text{M}$):**
  1. **Mode of Inhibition ($K_i$):** Measure initial velocities across 4 `PHOME` concentrations (`6.25–100 µM`) at 5 inhibitor concentrations; check detergent sensitivity (`0.01%` vs `0.1% Triton X-100`) and time-dependence (`0` vs `30 min` pre-incubation) to rule out colloidal aggregation.
  2. **Orthogonal Native Substrate Assay:** Confirm inhibition of `14,15-EET` hydrolysis to `14,15-DHET` via LC-MS/MS (`1 µM` substrate) to eliminate fluorogenic-substrate artifacts.
  3. **Domain Counter-Screen:** Assay the N-terminal sEH lipid phosphatase domain (e.g., `AttoPhos` or `pNPP` substrate) to verify C-terminal epoxide hydrolase selectivity.

### Decision Gate
* **GO ($\text{IC}_{50} \le 200\text{ nM}$, detergent-insensitive, `14,15-EET` confirmed):** Advance to cellular EET/DHET ratio stabilization in primary human macrophages/endothelial cells and evaluate dual TNFR1 + sEH synergy.
* **NO-GO ($\text{IC}_{50} > 1\ \mu\text{M}$):** Exposure at tolerated clinical doses (`<=300 mg BID`) is insufficient for chronic sEH target engagement; deprioritize or pivot to scaffold SAR around the `4-(1-aminocyclobutyl)pyrimidin-2-yl` / lactam core.