<!-- task_key=synthesis_dossier:ephx2_CHEMBL3317853 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: `ephx2_CHEMBL3317853`

## 1. Candidate Summary & Verified Identifiers
- **Candidate ID:** `ephx2_CHEMBL3317853` (`source_queue`: `tier_c_promising_followup`)
- **Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`)
- **Computational Prior:** Consensus docking `-11.13 kcal/mol` (`md_verdict`: `null`, `md_rmsd_mean_A`: `null`)
- **Identifiers:**
  - **ChEMBL:** `CHEMBL3317853` (`pref_name`: `null`, `max_phase`: `null`)
  - **PubChem CID:** `49852187`
  - **BindingDB:** `BDBM50050535` (UniChem `src_id: 31` -> `50050535`)
  - **Academic / Screening Synonyms:** `KUC108593N`, `KSC-19-197`
  - **IUPAC-like Name:** *N*-(3-(3-methylbenzamido)phenyl)-4-(trifluoromethyl)benzamide
  - **SMILES:** `Cc1cccc(C(=O)Nc2cccc(NC(=O)c3ccc(C(F)(F)F)cc3)c2)c1`
  - **InChIKey:** `MZGFSZQYZLQRNF-UHFFFAOYSA-N`
  - **Formula / MW:** `C22H17F3N2O2` / `398.38 g/mol`
  - **Physicochemical Profile:** `ALogP = 5.52` (PubChem `XLogP = 4.8`), `TPSA = 58.20 Å²`, `HBD = 2`, `HBA = 2`, `Rotatable bonds = 4`, `Aromatic rings = 3`, `QED = 0.61`, `Ro5 violations = 1`

---

## 2. Deliverable 1: CAS & Commercial Vendor Sourcing (<= 1 Week Gate)
- **CAS Registry Number:** **None verified.** No CAS number was returned in PubChem (`pubchem_cas: []`), ChEMBL (`molecule_synonyms: []`, `cross_references: []`), or UniChem.
- **Commercial Catalog Availability (<= 1 Week Delivery):** **Not confirmed in standard catalogs.** Cross-referencing `MZGFSZQYZLQRNF-UHFFFAOYSA-N` via EBI UniChem returned only ChEMBL (`CHEMBL3317853`), PubChem (`49852187`), and BindingDB (`50050535`)—with no verified listings in MedChemExpress, Selleckchem, Cayman Chemical, Sigma-Aldrich, EnamineStore, MolPort, Mcule, or ZINC. *(Note: direct PubChem PUG View vendor scraping returned HTTP 429 rate-limiting, so unindexed distributor stock cannot be ruled out or claimed.)*
- **Provenance & Acquisition Plan:**
  - `CHEMBL3317853` (`KSC-19-197` / `KUC108593N`) originates from a University of Kansas / MLSCN bis-amide series published in *Bioorg. Med. Chem. Lett.* 2014 (`PMID: 25017033`, `DOI: 10.1016/j.bmcl.2014.06.032`, ChEMBL document `CHEMBL3351482`).
  - **Fail-fast Sourcing Recommendation:** Because <= 1 week off-the-shelf catalog delivery is **not available**, either (a) request a sample of `KSC-19-197` / `KUC108593N` from the originating academic collection, or (b) execute a **2-step amide-coupling synthesis** (mono-Boc-1,3-phenylenediamine + 4-(trifluoromethyl)benzoyl chloride -> Boc deprotection -> 3-methylbenzoyl chloride coupling; ~3–5 days in-house or ~2–3 weeks via CRO custom synthesis). Do not advance to MD or in vivo without first acquiring solid material (target >= 5 mg, >= 95% purity by LC-MS/NMR).

---

## 3. Deliverable 2: Clinical PK / Dose & Unbound Cmax vs IC50 Feasibility
- **Known Experimental Bioactivity & Clinical Status:**
  - **Zero experimental EPHX2/sEH activity data** exist in ChEMBL or PubMed for `CHEMBL3317853`.
  - The only curated ChEMBL records (`PMID: 25017033`) are off-target counter-screen/SAR entries in CHO cells (thallium flux): human **TASK-1 (`CHEMBL2321613`)** `20.2%` inhibition at `3 µM` (`IC50 > 3000 nM`, `CHEMBL3367859`/`CHEMBL3367860`) and human **TASK-3 (`CHEMBL2321614`)** `IC50 > 30000 nM` (`CHEMBL3367861`).
  - **Clinical Trials / Human PK:** `clinical_trials_count = 0`, `max_phase = null`. No human PK, oral bioavailability ($F$), clearance, or unbound plasma fraction ($f_{u,p}$) data exist.
- **Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility & Regimen Assessment:**
  - **Clinical Benchmark Bar:** Clinical sEH inhibitors require picomolar-to-low-nanomolar potency for sustained target engagement under once-daily (QD) dosing—e.g., **GSK2256294** (recombinant human sEH $\text{IC}_{50} \approx 27\text{ pM}$, cellular $\text{IC}_{50} \approx 0.66\text{ nM}$; 2–20 mg oral QD, $t_{1/2} = 25\text{–}43\text{ h}$, achieving ~42%–99.8% enzyme inhibition) and **EC5026** (pM–low nM slow-tight binding inhibitor; Phase Ia/Ib 0.5–24 mg QD, $T_{\max} \approx 2\text{–}3\text{ h}$).
  - **Liability of `CHEMBL3317853`:** With high lipophilicity (`ALogP = 5.52`), 3 aromatic rings, and a neutral bis-amide core lacking a canonical urea transition-state mimic, `CHEMBL3317853` is predicted to exhibit **low aqueous solubility** and **high plasma protein binding** (very low $f_{u,p}$), compressing achievable unbound $C_{\max,u}$ in plasma.
  - **Chronic vs Pulse Regimen Verdict:** sEH modulation (preserving anti-inflammatory/cytoprotective EETs) relies on **chronic sustained target coverage (QD)** rather than pulse dosing. A pulse regimen is unlikely to be effective unless slow off-rate/tight-binding kinetics are demonstrated.
  - **Translational Gate:** `CHEMBL3317853` is only PK-feasible as a starting scaffold if wet-lab biochemical $\text{IC}_{50} \le 50\text{ nM}$ (ideally $< 10\text{ nM}$). If $\text{IC}_{50} > 100\text{ nM}$, unbound $C_{\max}$ coverage in vivo will be unviable without SAR optimization to lower `ALogP` and improve solubility.

---

## 4. Deliverable 3: Biochemical IC50 / Ki Assay Protocol & Wet-Lab Pitch
**Pitch:** Validate whether the `-11.13 kcal/mol` docking hit `CHEMBL3317853` (`KSC-19-197`) translates into genuine biochemical inhibition of human sEH (`EPHX2`) versus benchmark urea inhibitors (**TPPU** / **AUDA**), while rigorously filtering lipophilic aggregation (`ALogP = 5.52`) and optical artifacts.

### Assay Parameters
- **Enzyme:** Recombinant human sEH (`EPHX2`, 0.5–2 nM final concentration, adjusted for linear progress curves over 15–30 min).
- **Substrate:** Fluorogenic **PHOME** [(3-phenyl-oxiranyl)-acetic acid cyano-(6-methoxy-naphthalen-2-yl)-methyl ester], `50 µM` final ($\lambda_{\text{ex}} = 330\text{–}360\text{ nm}$, $\lambda_{\text{em}} = 460\text{–}465\text{ nm}$).
- **Assay Buffer:** `25 mM Bis-Tris-HCl (pH 7.0)`, `0.1 mg/mL BSA` (stabilizes sEH and prevents plate adsorption), plus `0.01% Triton X-100` (surfactant control against colloidal aggregation), final `1% DMSO`.
- **Positive Controls (Reference Inhibitors):** **TPPU** (human sEH $\text{IC}_{50} \approx 3.7\text{ nM}$) and/or **AUDA** ($\text{IC}_{50} \approx 4\text{ nM}$), 10-point 3-fold serial dilutions.
- **Test Compound Format:** `CHEMBL3317853` 10-point 3-fold serial dilution (`30 µM` top concentration down to `1.5 nM`, or `100 µM` if solubility permits); 15–30 min enzyme+inhibitor pre-incubation at 25–30 °C prior to PHOME addition.
- **Quality Control ($Z'$-Factor):** Require plate **$Z'$-factor $\ge 0.7$** (validated PHOME hsEH HTS window: $Z' \approx 0.7\text{–}0.8$) and `S/B >= 5`.

### Mechanism ($K_i$) & Counter-Screens
1. **$K_i$ & Tight-Binding Follow-up (if $\text{IC}_{50} < 1\text{ }\mu\text{M}$):** Measure initial velocities across a PHOME concentration matrix (`0.25x` to `4x Km`) and test 0 min vs 30 min pre-incubation to establish competitive vs mixed inhibition $K_i$ (using Morrison equation if $\text{IC}_{50} < 5\times [E]_0$).
2. **Detergent Aggregation Control:** Re-run $\text{IC}_{50}$ with and without `0.01% Triton X-100` to rule out non-specific colloidal inhibition driven by `ALogP = 5.52`.
3. **Optical Quenching Control:** Incubate compound with 6-methoxynaphthaldehyde product (no enzyme) to rule out fluorescence quenching/inner-filter effects at 330–360 / 460–465 nm.
4. **Orthogonal LC-MS/MS Confirmation:** Confirm inhibition of native **14,15-EET -> 14,15-DHET** hydrolysis to eliminate PHOME esterase/cyanohydrin artifacts.
5. **Selectivity Counter-Screen:** Check `EPHX1` (microsomal epoxide hydrolase) and confirm retention of low activity against `TASK-1` (`KCNK3`, previously `IC50 > 3 µM`).

**Go / No-Go Decision:** Advance to MD stability + microsomal/solubility ADME and SAR polarity optimization only if `CHEMBL3317853` achieves detergent-insensitive sEH $\text{IC}_{50} < 100\text{ nM}$ and orthogonal `14,15-EET` confirmation; deprioritize if $\text{IC}_{50} > 1\text{ }\mu\text{M}$ (given >250-fold potency gap vs TPPU/AUDA and lack of off-the-shelf vendor stock).