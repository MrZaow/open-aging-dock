<!-- task_key=synthesis_dossier:nnmt_NNMT_W1_02 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: `NNMT_W1_02` (`nnmt_NNMT_W1_02`)

**Target:** Nicotinamide N-methyltransferase (NNMT)  
**Candidate:** `NNMT_W1_02` | **IUPAC:** 6-chloro-2-(hydroxymethyl)-1H-indole-3-carboxamide  
**SMILES:** `NC(=O)c1c(CO)[nH]c2cc(Cl)ccc12` (`C10H9ClN2O2`, calculated MW: 224.64 g/mol)  
**Computational Status:** AI Design | Consensus Docking: `-9.397 kcal/mol` | MD Verdict: `null` (not run; `md_rmsd_mean_A: null`)

---

## 1. Sourcing & Catalog Verification (<= 1-Week Delivery Check)

| Item | Status / Identifier | Vendor / Sourcing Path | Delivery Window |
| :--- | :--- | :--- | :--- |
| **`NNMT_W1_02` (Test Article)** | **PubChem CID:** Not indexed (`CID: 0` on SMILES query)<br>**ChEMBL:** No exact/80%-similar match<br>**CAS:** No confirmed off-the-shelf catalog CAS | Absent from MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich, Enamine, and ChemBridge screening stock; only referenced as a specialty synthetic intermediate (e.g., AbovChem). | **> 1 week (Not stock-available)**. Requires **custom synthesis** (2–6 weeks, ~10–50 mg scale via Enamine/ChemBridge/CRO) or scaffold-hopping to in-stock 6-chloroindole-3-carboxamide analogs. |
| **JBSNF-000088 (Positive Control)** | **6-Methoxynicotinamide**<br>**CAS:** `7150-23-4`<br>**MW:** 152.15 g/mol | - **Cayman Chemical** (`29920`, >=98%): ~$62 / 250 mg<br>- **MedChemExpress** (`HY-112584`, >=99.8%): ~$55 / 10 mM x 1 mL; solid packs<br>- **Selleckchem** (`S6779`, ~99.99%): In stock | **<= 1 week** (ships within 24–48 h / overnight express). |

**Sourcing Recommendation:** Immediately procure **JBSNF-000088 (`CAS 7150-23-4`)** to validate the recombinant hNNMT assay plate (`Z'-factor >= 0.5`), while requesting a 2-step custom synthesis quote for `NNMT_W1_02` (e.g., from commercial 6-chloro-1H-indole-2-carboxylate / 3-carboxamide building blocks) and running a 200 ns MD simulation first if synthesis cost exceeds budget.

---

## 2. Clinical PK, Dose & Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility

- **Clinical & Preclinical Evidence Gap:** `clinical_trials_count: 0`, `pubmed_novelty: []`. `NNMT_W1_02` has no experimental PK, plasma protein binding ($f_{u,p}$), microsomal clearance, or $\text{IC}_{50}$ data.
- **Physicochemical & Liability Assessment:** Unlike positively charged quaternary methylquinolinium NNMT inhibitors (e.g., 5-amino-1MQ; PMID: `29155147`, PMCID: `PMC5826726`), `NNMT_W1_02` is a neutral, low-MW (224.64 g/mol) indole-3-carboxamide (3 HBD, 2 HBA) compatible with passive oral/membrane permeability and moderate-to-high unbound fraction. However, the 2-(hydroxymethyl) group is a primary metabolic liability susceptible to alcohol dehydrogenase oxidation (to aldehyde/carboxylic acid) and UGT/sulfotransferase Phase II conjugation.
- **Chronic vs. Pulse Regimen & Unbound $C_{\max}$ Gate:**
  - **Benchmark Reference:** Oral **JBSNF-000088** inhibits human NNMT at $\text{IC}_{50} \approx 1.8\ \mu\text{M}$ (mouse $\approx 5.0\ \mu\text{M}$; cellular U2OS $\approx 1.6\ \mu\text{M}$, 3T3-L1 $\approx 6.3\ \mu\text{M}$) and requires ~50 mg/kg PO in HFD mice to lower adipose 1-methylnicotinamide (1-MNA) and improve insulin sensitivity (Kannt et al., *Sci Rep* 2018, PMID: `29483571`, PMCID: `PMC5826917`; co-crystal PDB: `5YJF`).
  - **Regimen Selection:** For metabolic/aging indications (NAD+ preservation and adipose/hepatic 1-MNA suppression), a **chronic daily oral regimen** is required because endogenous 1-MNA rebounds rapidly once NNMT inhibition clears; pulse dosing is only relevant if repurposed for acute cytostatic/senolytic sensitization.
  - **Translational Go/No-Go Threshold:** To maintain unbound plasma exposure $C_{\max,u} \ge 1\text{–}3 \times \text{cellular IC}_{50}$ at a feasible chronic oral dose (target $\le 10\text{–}30\text{ mg/kg}$ preclinical; $\le 100\text{–}300\text{ mg}$ human QD/BID), `NNMT_W1_02` must achieve **biochemical $\text{IC}_{50} \le 0.5\text{–}1.0\ \mu\text{M}$** (superior to JBSNF-000088) and mouse hepatocyte $t_{1/2} \ge 30\text{ min}$. Compounds with $\text{IC}_{50} > 10\ \mu\text{M}$ or $C_{\max,u} / \text{IC}_{50} < 0.5$ should be deprioritized.

---

## 3. Biochemical $\text{IC}_{50}$ / $K_i$ Wet-Lab Validation Protocol

### A. Primary Enzyme Assay (Adapted from Kannt et al., PMID: `29483571`)
- **Enzyme:** Recombinant full-length human NNMT (20–50 nM final; verify linear product formation over 30–60 min).
- **Assay Buffer:** `100 mM Tris-HCl (pH 7.5)`, `0.04% BSA`, `2 mM DTT`, `1% (v/v) final DMSO`.
- **Substrates:** *S*-adenosyl-L-methionine (**SAM**) and **nicotinamide (NA)** set at $1 \times K_m$ (random bireactant kinetics, PMID: `28121423`; confirm $K_m$ matrix prior to screening, typically ~10–25 $\mu\text{M}$ SAM and ~200–400 $\mu\text{M}$ NA).
- **Detection Readout:** Direct **LC-MS/MS quantification of 1-MNA** (gold standard, interference-free) or **MTase-Glo** (SAH-coupled luminescence). *(Note: Noncoupled quinolinium fluorescence per PMID: `28121423` monitors 1-methylquinolinium turnover and is unsuitable as a direct readout of `NNMT_W1_02` conversion unless running NA-competitive inhibition with quinoline substrate).*
- **Dose-Response & Mechanism ($K_i$):** 10-point, 3-fold serial dilution of `NNMT_W1_02` (`100 uM` to `5 nM`, triplicate) with 15 min enzyme pre-incubation at 25 °C before substrate initiation. For hits with $\text{IC}_{50} < 5\ \mu\text{M}$, repeat $\text{IC}_{50}$ at $0.3\times$, $1\times$, and $5\times$ $[NA]$ and $[SAM]$ to distinguish NA-competitive, SAM-competitive, or bisubstrate $K_i$, and check by LC-MS whether NNMT N-methylates `NNMT_W1_02` itself (slow-turnover substrate check, as seen with JBSNF-000088).
- **Controls & QC Gate:** Parallel **JBSNF-000088** (`CAS 7150-23-4`, expected hNNMT $\text{IC}_{50} \approx 1.8\ \mu\text{M}$) on every plate; `1% DMSO` vehicle (100% activity) and no-enzyme blank (0% activity). **Pass criterion:** `Z'-factor >= 0.5` (target >= 0.7), signal-to-background $\ge 3$, reference $\text{IC}_{50}$ within 2-fold of `1.8 uM`.

### B. Counter-Screens & Orthogonal Cellular Pitch
1. **Coupling-Enzyme / Interference Counter-Screen:** Test `NNMT_W1_02` up to `100 uM` against exogenous SAH standard in the absence of NNMT (if using MTase-Glo).
2. **Methyltransferase & NAD+ Salvage Selectivity:** Screen at `10 uM` and `30 uM` against related SAM-dependent methyltransferases (e.g., PNMT, COMT, GNMT) and NAMPT (per PMID: `29155147`) to confirm >10-fold selectivity over pan-SAM pocket binding.
3. **Cellular Target Engagement (U2OS / 3T3-L1 Adipocytes):** 24 h incubation (`0.1–30 uM` `NNMT_W1_02` vs. JBSNF-000088 control) followed by LC-MS/MS quantification of intracellular **1-MNA** reduction and **NAD+/SAM/SAH** preservation (benchmark: JBSNF-000088 cellular $\text{IC}_{50} \approx 1.6\ \mu\text{M}$ in U2OS, $\approx 6.3\ \mu\text{M}$ in 3T3-L1).

### Wet-Lab Pitch
> **Why run this now:** `NNMT_W1_02` scores `-9.397 kcal/mol` as an uncharged, low-MW indole-3-carboxamide that avoids the permanent cationic charge of quinolinium scaffolds (5-amino-1MQ). Before committing to multi-gram synthesis or mouse HFD studies, a lean 2-plate biochemical + LC-MS/MS validation against in-stock **JBSNF-000088 (`CAS 7150-23-4`)** will definitively answer within 1 assay day whether the 2-hydroxymethyl-6-chloroindole core achieves sub-micromolar hNNMT $K_i$ and selective 1-MNA suppression without off-target methyltransferase or metabolic liabilities.