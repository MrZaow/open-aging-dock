<!-- task_key=synthesis_dossier:nnmt_NNMT_W1_04 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Synthesis & Translational Wet-Lab Dossier: `NNMT_W1_04`

**Target:** Nicotinamide N-methyltransferase (NNMT) (`target_id: nnmt`)  
**Candidate ID:** `nnmt_NNMT_W1_04` (`NNMT_W1_04`)  
**SMILES:** `COc1ccc2c(C(=O)N)c(C)[nH]c2c1`  
**IUPAC Name:** 6-methoxy-2-methyl-1H-indole-3-carboxamide  
**Molecular Formula / MW:** $\text{C}_{11}\text{H}_{12}\text{N}_2\text{O}_2$ / $204.23\text{ g/mol}$  
**Stage / Queue:** `AI Design` (`tier_c_promising_followup`)  
**In Silico Consensus Score:** `-8.736 kcal/mol` (`md_verdict: null`, `md_rmsd_mean_A: null` — MD stability not yet executed)

---

## 1. Verified CAS / PubChem & Vendor Catalog Sourcing (`<= 1 week` Assessment)

* **Public Registry Status:**
  * **PubChem:** Exact SMILES query returned `CID: [0]` (not indexed in PubChem).
  * **ChEMBL:** Substructure/similarity search ($\ge 95\%$ Tanimoto) returned `0` matches.
  * **CAS Number:** **No standalone CAS registry number** is assigned or publicly indexed for `6-methoxy-2-methyl-1H-indole-3-carboxamide`.
* **Off-the-Shelf (`<= 1 week`) Availability Gap:** `NNMT_W1_04` is **not** stocked as an off-the-shelf catalog compound at MedChemExpress, Selleckchem, Cayman Chemical, or Sigma-Aldrich. Therefore, `<= 1 week` direct delivery of the final target compound is **not feasible** without prior custom synthesis.
* **Actionable Sourcing Plan (Precursor Procurement in `<= 1 week` + Rapid Custom Synthesis):**
  1. **Immediate Precursor Sourcing (`<= 1 week` commercial stock):**
     * **6-Methoxy-2-methyl-1H-indole** — **`CAS 1968-13-4`** (Sigma-Aldrich / Merck; core indole scaffold).
     * **6-Methoxy-2-methyl-1H-indole-3-carbaldehyde** — **`CAS 4147-43-7`** (CymitQuimica / building-block suppliers; C3-functionalized precursor).
  2. **On-Demand Custom Synthesis (est. 2–4 weeks):** Engage **Enamine**, **BLD Pharm**, **Fluorochem**, **Apollo Scientific**, or **Molport** for 1–2 step synthesis from `CAS 1968-13-4` (C3-acylation/ammonolysis via trichloroacetyl chloride or chlorosulfonyl isocyanate) or `CAS 4147-43-7` (oxidative amidation / nitrile-to-amide route), targeting $\ge 10\text{–}25\text{ mg}$ at $\ge 95\%$ LC-MS/NMR purity.
  3. **Immediate (`<= 1 week`) Reference Control Procurement** *(unblocks assay setup in parallel)*:
     * **JBSNF-000088** (6-methoxynicotinamide) — **`CAS 7150-23-4`**: **MedChemExpress** (`HY-112584`), **Selleckchem** (`S6779`), **Cayman Chemical** (`29920`).
     * **5-Amino-1MQ** (5-amino-1-methylquinolinium) — **`CAS 42464-96-0`** (iodide salt; cation `CAS 685079-15-6`): **MedChemExpress** (`HY-131042`, listed as `NNMTi`), **Sigma-Aldrich**.

---

## 2. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

* **Evidence Baseline:** `0` clinical trials (`clinical_trials_count: 0`), `0` PubMed novelty/PK/safety hits, and no experimentally measured $\text{IC}_{50}$, $f_{u,p}$, $\text{CL}_{\text{int}}$, or *in vivo* PK for `NNMT_W1_04`.
* **Comparator Benchmarking:**
  * **JBSNF-000088 (`CAS 7150-23-4`):** Orally active nicotinamide-mimetic NNMT inhibitor (MW $152.15\text{ g/mol}$; biochemical hNNMT $\text{IC}_{50} \approx 1.8\ \mu\text{M}$). `NNMT_W1_04` shares the primary carboxamide + 6-methoxy pharmacophore on a larger, neutral 2-methylindole core (MW $204.23\text{ g/mol}$).
  * **5-Amino-1MQ (`CAS 42464-96-0`):** Biochemical hNNMT $\text{IC}_{50} \approx 1.2\text{–}2.1\ \mu\text{M}$; reported rodent oral bioavailability varies from $\sim 15\%\text{–}38\%$ in rats to $\sim 3.5\%$ in certain mouse studies, with $t_{1/2} \approx 3.8\text{–}6.9\text{ h}$ and distribution to adipose, liver, and muscle.
* **Feasibility Assessment (Chronic vs. Pulse Regimen):**
  * **Potency-to-Exposure Margin:** A docking score of `-8.736 kcal/mol` without MD validation (`md_verdict: null`) does not guarantee sub-micromolar inhibition. To achieve translational feasibility without excessive pill burden, `NNMT_W1_04` must demonstrate biochemical hNNMT $\text{IC}_{50} \le 1.0\ \mu\text{M}$ (ideally $\le 0.3\ \mu\text{M}$) and maintain unbound plasma $C_{\max,u} = C_{\max,\text{total}} \times f_{u,p} \ge 1\text{–}3\times$ cellular $\text{IC}_{50}$ for 1-MNA suppression.
  * **Metabolic Liability:** The 6-methoxy-2-methylindole motif carries a classic soft spot for hepatic CYP-mediated **6-O-demethylation** (followed by Phase II glucuronidation/sulfation) and benzylic C2-methyl oxidation, which may limit oral $t_{1/2}$ and $C_{\max,u}$. Unlike permanently charged quinolinium `5-amino-1MQ`, neutral `NNMT_W1_04` should exhibit passive transcellular permeability, but requires Tier-1 ADME profiling (mouse/human liver microsomes, plasma $f_{u,p}$, kinetic solubility, Caco-2/PAMPA) immediately after biochemical confirmation.
  * **Regimen Selection:** **Chronic daily dosing** is favored over a **pulse regimen**. NNMT inhibition restores $\text{NAD}^+$ salvage flux and lowers 1-methylnicotinamide (1-MNA) via reversible competitive occupancy; a fragment-sized reversible indole ($\text{MW } 204.23$) is unlikely to display prolonged residence time or durable hit-and-run efficacy under intermittent pulse dosing.

---

## 3. Biochemical $\text{IC}_{50}$/$K_i$ Assay Protocol & Wet-Lab Pitch

### Assay Setup (384-Well Homogeneous Primary + LC-MS/MS Orthogonal)
* **Enzyme:** Recombinant human NNMT (`hNNMT`, *E. coli* or insect cell, $>90\%$ purity), titrated to linear initial-velocity window.
* **Substrates / Cofactor:**
  * Methyl donor: **S-adenosylmethionine (SAM)** at $1\times K_m$ for $\text{IC}_{50}$ curves (varied across $0.25\text{–}4\times K_m$ for $K_i$ and competitive vs. uncompetitive mechanism determination).
  * Methyl acceptor: **Nicotinamide (NAM)** at $1\times K_m$ (preferred over quinoline surrogates for physiological relevance).
* **Assay Buffer:** $20\text{–}50\text{ mM}$ Tris-HCl or HEPES ($\text{pH } 7.4\text{–}7.5$), $50\text{ mM}$ NaCl or KCl, $1\text{ mM}$ DTT, $0.01\%\text{–}0.1\%$ Tween-20 (or Triton X-100), final DMSO $\le 1\%$.
* **Reaction Workflow ($10\text{–}20\ \mu\text{L}$ low-volume 384-well plate):**
  1. Dispense 10-point 3-fold serial dilutions of `NNMT_W1_04`, **JBSNF-000088**, and **5-amino-1MQ** (top concentration $100\ \mu\text{M}$).
  2. Add `hNNMT` in assay buffer and pre-incubate $15\text{–}30\text{ min}$ at $20\text{–}25\,^\circ\text{C}$.
  3. Initiate with SAM + NAM substrate mix; incubate $30\text{–}60\text{ min}$ at $20\text{–}25\,^\circ\text{C}$ under initial-velocity linearity.
* **Detection & QC Metrics:**
  * **Primary Readout:** Homogeneous **S-adenosylhomocysteine (SAH)** quantification via TR-FRET (e.g., AptaFluor SAH) or luminescence (MTase-Glo).
  * **Controls:** Max activity = DMSO vehicle ($0\%$ inhibition); Min activity ($100\%$ inhibition) = saturating **Sinefungin** or excess **5-amino-1MQ**.
  * **QC Threshold:** Require plate **$Z'\text{-factor} > 0.7$** (target $0.70\text{–}0.85$); fit 4-parameter logistic (4PL) $\text{IC}_{50}$ and Hill slope.
* **Counter-Screens & Orthogonal Confirmation:**
  1. **LC-MS/MS Orthogonal Assay:** Quench reaction with ice-cold acetonitrile + internal standard and directly quantify **1-MNA** and **SAH** to rule out indole optical/FRET interference.
  2. **Detergent-Sensitivity Check:** Compare $\text{IC}_{50}$ at $0.01\%$ vs. $0.1\%$ Tween-20 to exclude colloidal aggregation.
  3. **Selectivity Panel:** Counter-screen against **HNMT** (histamine N-methyltransferase) and **COMT** (catechol-O-methyltransferase) at $10\ \mu\text{M}$ / $50\ \mu\text{M}$ (matching the 5-amino-1MQ selectivity benchmark).

### Wet-Lab Test Pitch & Go/No-Go Gate
Before investing in custom synthesis of `NNMT_W1_04`, run a quick MD check (`md_verdict` currently `null`) to verify binding-pose stability against the `NNMT` nicotinamide pocket. If MD confirms pose stability ($\text{RMSD} < 2.0\ \text{\AA}$), procure `CAS 1968-13-4` / `CAS 4147-43-7` for 1–2 step synthesis and benchmark `NNMT_W1_04` head-to-head against **JBSNF-000088** ($\text{IC}_{50} \approx 1.8\ \mu\text{M}$) and **5-amino-1MQ** ($\text{IC}_{50} \approx 1.2\text{–}2.1\ \mu\text{M}$). **Advance to Tier-1 ADME/cellular 1-MNA assays only if** orthogonal LC-MS/MS confirms hNNMT $\text{IC}_{50} \le 1.5\ \mu\text{M}$, Hill slope $0.8\text{–}1.5$, and $>10$-fold selectivity over HNMT and COMT.