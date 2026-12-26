<!-- task_key=synthesis_dossier:cd38_BROAD_04267 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Wet-Lab Validation Dossier: TC-O-9311 (`cd38_BROAD_04267`)

**Candidate:** `TC-O-9311` (`BROAD_04267`) | **Target:** Human CD38 (`cd38`) | **Stage:** Preclinical (Repurposing / Off-Target Probe)
**Computational Support:** Consensus Docking = `-10.491 kcal/mol` | MD Verdict = `STABLE_BINDER` (Mean RMSD = `1.405 Å`)

---

## 1. Chemical Identity & Commercial Sourcing (<= 1 Week Delivery)

| Property | Verified Value | Source |
| :--- | :--- | :--- |
| **Primary Name / Synonyms** | TC-O-9311, TC-O 9311, TC-O9311 | PubChem / Vendor Catalogs |
| **CAS Registry Number** | `444932-31-4` | PubChem / Cayman |
| **PubChem CID** | `3376937` | PubChem |
| **Molecular Formula / MW** | $\text{C}_{20}\text{H}_{19}\text{N}_{3}\text{O}_{4}$ / `365.4 g/mol` (`365.38–365.39`) | PubChem / Selleckchem |
| **Canonical SMILES** | `COc1cc(OC)cc(C(=O)NNC(=O)Nc2cccc3ccccc23)c1` | Task / PubChem |
| **Physicochemicals** | `XLogP = 3.3`, Rotatable Bonds = `4` | PubChem |
| **Solubility** | DMSO: `~73–125 mg/mL` (`199–342 mM`, use fresh anhydrous DMSO); Water & Ethanol: `< 1 mg/mL` (insoluble) | MedChemExpress / Selleckchem |

### Off-the-Shelf Vendor Catalogs (No Custom Synthesis Required)
TC-O-9311 is an established, commercially stocked preclinical tool compound available for rapid procurement (typically `<= 1 week` standard courier delivery when in regional stock; confirm live lot availability and COA $\ge 98\%$ purity at purchase order):
- **MedChemExpress (MCE):** Catalog `#HY-101777`
- **Selleckchem:** Catalog `#S6976`
- **Tocris Bioscience / R&D Systems:** Cataloged orphan 7-TM (GPR139) agonist
- **Cayman Chemical / MedKoo Biosciences / Santa Cruz Biotechnology / Fisher Scientific:** Additional cataloged suppliers

---

## 2. Clinical PK, Exposure & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

- **Clinical & Literature Status:** `0` clinical trials (`clinical_trials_count = 0`), `0` PubMed hits linking TC-O-9311 to CD38 (`pubmed_novelty = []`), and `0` indexed clinical PK/safety records (`pubmed_pk_safety = []`). TC-O-9311 is strictly a **preclinical tool compound**; human PK, $t_{1/2}$, plasma protein binding ($f_u$), and unbound $C_{\max}$ are **not established**.
- **Known Primary Pharmacology (Major Selectivity Watchout):** TC-O-9311 is a potent, selective **GPR139 agonist** ($\text{EC}_{50} = 39\text{ nM}$ via intracellular $\text{Ca}^{2+}$ mobilization in CHO-K1 cells). GPR139 is an orphan GPCR predominantly expressed in the CNS (habenula, striatum, pituitary).
- **Preclinical Formulation & PK Constraints:** Because TC-O-9311 is practically insoluble in water (`< 1 mg/mL`), *in vivo* dosing requires oral gavage suspensions (e.g., CMC-Na at $\ge 5\text{ mg/mL}$) or DMSO/PEG/cyclodextrin/Tween co-solvents. Its lipophilicity (`XLogP = 3.3`) favors CNS penetration for GPR139 engagement.
- **Regimen Feasibility Assessment (Chronic vs. Pulse):**
  - **Cannot yet pass unbound $C_{\max} / \text{IC}_{50}$ gating** until experimental CD38 $\text{IC}_{50}$ and mouse/human $f_u$ are measured.
  - **Therapeutic Window Risk:** Because GPR139 is activated at `39 nM`, any chronic systemic regimen targeting CD38 will strongly engage central GPR139 unless CD38 potency is sub-`40 nM` or peripheral exposure is decoupled from brain penetration (e.g., via pulse dosing or medicinal chemistry optimization to polarize the scaffold and abolish GPR139 agonism).
  - **Decision Gate:** Proceed to *in vivo* PK/PD only if biochemical CD38 $\text{IC}_{50} \le 100\text{ nM}$ (ideally comparable to `78c`) and non-aggregating.

---

## 3. Biochemical $\text{IC}_{50}$ / $K_i$ Wet-Lab Validation Protocol & Test Pitch

### Wet-Lab Pitch vs. Reference Inhibitor (`78c`)
TC-O-9311 displays a strong predicted binding score (`-10.491 kcal/mol`) and low MD RMSD (`1.405 Å`, `STABLE_BINDER`) against CD38, with zero prior CD38 literature (`novelty = high`). Purchasing `5–10 mg` off-the-shelf (`HY-101777` or `S6976`) enables a low-cost, 1-plate fluorometric head-to-head screen against the gold-standard small-molecule CD38 inhibitor **78c** (**PMID: 25828863**, **PMID: 29719225**; human CD38 $\text{IC}_{50} \approx 7.3\text{ nM}$, mouse CD38 $\text{IC}_{50} \approx 1.9\text{ nM}$).

### Step-by-Step Assay Plan (Fluorescence-Based, Adapted from PMID: 30112426)

1. **Enzyme & Positive Control:**
   - **Enzyme:** Recombinant human CD38 ectodomain (run parallel mouse CD38 check only for validated hits prior to murine PK/PD).
   - **Reference Inhibitor:** **78c** (10-point dose-response; expected hCD38 $\text{IC}_{50} \approx 7.3\text{ nM}$).
   - **Vehicle Control:** Matched final DMSO ($\le 1.0\%\text{ v/v}$, prepared from fresh anhydrous DMSO stocks at `10–20 mM` to prevent precipitation).
2. **Primary Dual-Substrate Readout (PMID: 30112426):**
   - **Hydrolase (NADase) Assay:** **$1,N^6$-etheno-NAD ($\varepsilon$-NAD)** fluorogenic substrate in standard CD38 assay buffer (per PMID: 30112426).
   - **Cyclase / Base-Exchange Assay:** **$\text{NGD}^+$ (nicotinamide guanine dinucleotide)** fluorogenic substrate (conversion to fluorescent cGDPR) to confirm inhibition across both catalytic activities and rule out optical/substrate artifacts.
3. **Dose-Response & Plate QC:**
   - Test TC-O-9311 in technical triplicates across a 10-point 3-fold serial dilution (e.g., `30 µM` down to `1.5 nM`, keeping top concentration $\le 30\text{–}50\text{ }\mu\text{M}$ to avoid aqueous precipitation).
   - Pre-incubate enzyme + compound (`15 min` at room temperature or `37 °C`), initiate with substrate, and monitor initial linear reaction velocity ($v_0$) continuously in 96- or 384-well black plates.
   - **Acceptance Criteria:** Assay window $\text{S/B} \ge 5$, plate $Z'\text{-factor} \ge 0.5$ (target $\ge 0.7$), and **78c** $\text{IC}_{50}$ within 3-fold of `7.3 nM`.
4. **Hit Follow-Up, $K_i$ & Mandatory Counter-Screens:**
   - **Mechanism & $K_i$ Determination (if $\text{IC}_{50} < 5\text{ }\mu\text{M}$):** Vary $[\varepsilon\text{-NAD}]$ / $[\text{NGD}^+]$ across $0.25\times$ to $4\times K_m$ at 5 fixed inhibitor concentrations to fit competitive/non-competitive/mixed $K_i$, plus time-dependent pre-incubation (`0` vs. `60 min`) to check slow-binding behavior.
   - **Colloidal Aggregation Counter-Screen (Critical):** Given poor water solubility (`< 1 mg/mL`) and `XLogP = 3.3`, re-test $\text{IC}_{50}$ in the presence vs. absence of non-ionic detergent (`0.01%–0.02% Triton X-100`) and inspect dynamic light scattering (DLS) at top concentrations; discard if $\text{IC}_{50}$ shifts $>3$-fold with detergent.
   - **Primary-Target Selectivity Counter-Screen:** Confirm whether CD38 potency separates from **GPR139** agonism (`EC50 = 39 nM`) before advancing to cellular NAD+ rescue or *in vivo* studies.