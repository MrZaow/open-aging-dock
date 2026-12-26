<!-- task_key=synthesis_dossier:maob_CHEMBL118660 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Translational Wet-Lab Dossier: `maob_CHEMBL118660`

## 1. Candidate Identity & Computational Prioritization
* **Candidate / Target:** `maob_CHEMBL118660` against **Monoamine oxidase B (MAO-B)** (`maob`)
* **Queue / Phase:** `tier_c_promising_followup` | Phase: `Catalog`
* **Verified Identifiers:**
  * **ChEMBL ID:** `CHEMBL118660`
  * **PubChem CID:** `2981363` (`Chemical Vendors` flag: `true`)
  * **BindingDB ID:** `BDBM50052935`
  * **InChIKey:** `YNDPBCATUFBWKN-UHFFFAOYSA-N`
  * **IUPAC Name:** `2-chloro-N-[4-(3,4-dihydro-2H-quinoline-1-carbonyl)phenyl]benzamide`
  * **SMILES:** `O=C(Nc1ccc(C(=O)N2CCCc3ccccc32)cc1)c1ccccc1Cl`
* **Physicochemical Profile (PubChem):** MW `390.9 g/mol` | `XLogP` `4.8` | `TPSA` `49.4 Å²` | HBD `1` | HBA `2` | Rotatable bonds `3`
* **In Silico Docking / MD Status:** Consensus docking score **`-12.29 kcal/mol`**; MD validation **`null`** (`md_verdict: null`, `md_rmsd_mean_A: null`). *(Note: Run a 50–100 ns MD simulation on MAO-B in parallel with procurement, or gate MD on primary biochemical IC50 confirmation.)*

---

## 2. CAS Verification & Commercial Vendor Sourcing (<= 1 Week Delivery)
* **CAS Number Status:** **No public CAS Registry Number** is assigned or indexed for `CID 2981363` (`pubchem_cas: []`; absent from PubChem Synonyms). Do **not** filter vendor searches by CAS.
* **Commercial Availability:** PubChem PUG-View confirms `Chemical Vendors: true` for `CID 2981363`, meaning the compound is indexed by PubChem-linked screening compound suppliers (typical library aggregators/vendors such as **MolPort**, **Enamine**, **ChemBridge**, and **Vitas-M**). Major catalog reagent suppliers (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich) do not show a verified public CAS-linked listing in the retrieved metadata.
* **Procurement Action Plan:**
  1. **Search by InChIKey (`YNDPBCATUFBWKN-UHFFFAOYSA-N`) or SMILES** on **MolPort**, **EnamineStore**, and **eMolecules** to verify in-stock dry powder (`5–10 mg`, **>= 95% purity by LC-MS/1H-NMR**).
  2. **Delivery Gate (<= 1 week):** Select only an **in-stock EU/US vial** with <= 5–7 business day shipping. If only make-on-demand (2–4 weeks) is available, either pivot to an in-stock structural analog or execute a 2-step amide synthesis from inexpensive commercial building blocks (1,2,3,4-tetrahydroquinoline + 4-aminobenzoic acid derivative + 2-chlorobenzoyl chloride).

---

## 3. Clinical PK / Dose & Unbound $C_{\max}$ vs Target $\text{IC}_{50}$ Feasibility
* **Clinical & Literature Evidence Gap:**
  * `clinical_trials_count: 0`, `pubmed_novelty: []`, `pubmed_pk_safety: []`.
  * ChEMBL REST API returned `HTTP 500` / timeout and BindingDB REST returned `404` during lookup, so **no verified experimental MAO-B $\text{IC}_{50}$/$K_i$, human dose, or $C_{\max}$ data exist** in the verified record. `CHEMBL118660` must be treated strictly as an unvalidated **virtual screening / library hit**.
* **PK & Exposure Feasibility Assessment (from Verified Physicochemical Descriptors):**
  * **BBB Potential:** MW `390.9`, TPSA `49.4 Å²`, and HBD `1` fall well inside standard CNS MPO / passive BBB permeability space for brain MAO-B engagement.
  * **Solubility & Free-Fraction Liability:** `XLogP = 4.8` indicates high lipophilicity, predicting poor kinetic aqueous solubility, high plasma protein / brain tissue binding (low unbound fraction $f_u$, typically $< 1\text{–}3\%$), and potentially high CYP-mediated microsomal clearance ($CL_{\text{int}}$). Additionally, enzymatic amide hydrolysis of the benzanilide could liberate an aniline motif (requiring early Ames / reactive-metabolite screening if progressed).
* **Chronic vs. Pulse Regimen & Go/No-Go Threshold:**
  * Because `CHEMBL118660` lacks a covalent propargylamine warhead, it is expected to act as a **reversible non-covalent inhibitor** (requiring **chronic daily dosing** to maintain steady-state MAO-B occupancy, rather than pulse dosing which relies on irreversible FAD adduct formation).
  * **Feasibility Gate:** Given expected high protein binding (`XLogP 4.8`), achieving unbound brain $C_{\max,u} \ge \text{IC}_{50}$ at realistic oral doses requires a biochemical hMAO-B **$\text{IC}_{50} \le 100\text{ nM}$** (ideally $< 20\text{ nM}$) alongside kinetic solubility $\ge 10\text{–}20\ \mu\text{M}$ at $\text{pH } 7.4$.

---

## 4. Biochemical $\text{IC}_{50}$ / $K_i$ Assay Protocol & Wet-Lab Validation Pitch

### A. Primary Screen: hMAO-B Amplex Red Fluorogenic Assay (96- or 384-Well)
* **Enzyme:** Human recombinant MAO-B (baculovirus-infected insect cell microsomes).
* **Substrate:** $p$-Tyramine (near $K_m$, typically $\sim 1\text{ mM}$ or pre-determined batch $K_m$) or benzylamine hydrochloride.
* **Assay Buffer:** $50\text{ mM}$ sodium phosphate buffer, $\text{pH } 7.4$; final **DMSO $\le 1\%\text{ v/v}$** across all wells. *(Given `XLogP 4.8`, run a parallel UV/nephelometry solubility check across the dilution series up to $30\ \mu\text{M}$ to exclude compound precipitation/aggregation artifacts.)*
* **Detection Mix:** Amplex Red ($100\text{–}200\ \mu\text{M}$) + Horseradish Peroxidase (HRP, $1\text{–}2\text{ U/mL}$); read resorufin fluorescence at **$\lambda_{\text{ex}} = 535\text{ nm}$ / $\lambda_{\text{em}} = 587\text{ nm}$** kinetically every 1–2 min for 30–60 min at $25^\circ\text{C}$ within the linear velocity window.
* **Format & Controls:**
  * 8-to-11 point 1:3 or half-log serial dilution of `CHEMBL118660` (e.g., $30\ \mu\text{M}$ top concentration), $n = 2\text{–}3$ technical replicates per point.
  * **Pre-incubation:** $15\text{–}30\text{ min}$ at $25^\circ\text{C}$ before substrate addition (also compare $0\text{ min}$ vs $30\text{ min}$ pre-incubation to test time-dependent inhibition).
  * **Reference Inhibitors:** **Safinamide** (reversible selective MAO-B comparator — primary benchmark) and **Selegiline** or **Rasagiline** (irreversible covalent positive controls).
  * **QC Gate:** Plate **$Z'$-factor $\ge 0.70$** (`1 - 3*(sigma_p + sigma_n)/|mu_p - mu_n|`), 4PL Hill curve fit for $\text{IC}_{50}$.

### B. Orthogonal Assay & Selectivity Counter-Screen
1. **Orthogonal Kynuramine Confirmation:** To rule out HRP/Amplex Red optical or redox interference, confirm active hits using **kynuramine** ($\sim 50\ \mu\text{M}$ for hMAO-B) monitoring 4-hydroxyquinoline formation ($\lambda_{\text{ex}} = 310\text{ nm}$ / $\lambda_{\text{em}} = 380\text{ nm}$, or $A_{316}$).
2. **$K_i$ & Mode-of-Inhibition:** For compounds with $\text{IC}_{50} \le 1\ \mu\text{M}$, run substrate titration across 4–5 substrate concentrations bracketing $K_m$ at 4 inhibitor concentrations to determine $K_i$ and confirm competitive/non-competitive reversibility (jump-dilution recovery).
3. **hMAO-A Counter-Screen:** Run identical Amplex Red / kynuramine ($\sim 80\ \mu\text{M}$) protocol on **hMAO-A** with **clorgyline** as positive control.
   * **Selectivity Gate:** Require **$\text{IC}_{50,\text{MAO-A}} / \text{IC}_{50,\text{MAO-B}} \ge 50\text{–}100\times$** to minimize peripheral tyramine pressor ("cheese effect") and serotonergic risk.

### C. Wet-Lab Pitch & Advancement Criteria
* **Pitch:** Validate `CHEMBL118660` (consensus docking `-12.29 kcal/mol`) in a low-cost, single-plate dual hMAO-B / hMAO-A assay directly benchmarked against **safinamide** to establish whether this neutral, non-covalent tetrahydroquinoline-benzamide chemotype delivers sub-micromolar reversible MAO-B potency and clean MAO-A selectivity.
* **Go/No-Go:** **Advance** to MD stability (`md_verdict`), kinetic solubility, human/mouse hepatocyte $CL_{\text{int}}$, and $f_u$ only if hMAO-B **$\text{IC}_{50} \le 1\ \mu\text{M}$** (target $\le 100\text{ nM}$ for PK viability), orthogonal kynuramine confirmation passes, and MAO-A selectivity is $\ge 50\times$. Otherwise **drop** without further chemistry investment.