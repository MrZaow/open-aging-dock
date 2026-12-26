<!-- task_key=synthesis_dossier:15pgdh_CHEMBL4435184 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Translational Wet-Lab Dossier: `15pgdh_CHEMBL4435184`

## 1. Candidate Summary & Verified Identifiers

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Target** | 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `15pgdh`) | Task / PDB `2GDZ` |
| **ChEMBL ID** | `CHEMBL4435184` | ChEMBL |
| **PubChem CID / SIDs** | CID `71725026` / SIDs `164170971`, `440110378`, `440736634`, `502355912` | PubChem |
| **Depositor Synonyms** | `KUC113711N`, `BDBM50528052`, `KSC-355-100-020` | PubChem |
| **CAS Number** | **None assigned / unregistered** (`pubchem_cas: []`) | PubChem |
| **IUPAC Name** | `[4-[2-(4-ethylphenoxy)ethyl]piperazin-1-yl]-(1H-indol-2-yl)methanone` | PubChem |
| **InChIKey** | `YFXKXPJODMVGSV-UHFFFAOYSA-N` | PubChem |
| **Canonical SMILES** | `CCc1ccc(OCCN2CCN(C(=O)c3cc4ccccc4[nH]3)CC2)cc1` | ChEMBL / Task |
| **Physicochemical Profile** | MW `377.5` g/mol, `XLogP = 4.1`, `TPSA = 48.6` Å², `HBD = 1`, `HBA = 3`, `RotBonds = 6` | PubChem |
| **In Silico Docking / MD** | Consensus `-10.745 kcal/mol`, `STABLE_BINDER`, MD RMSD `1.88` Å | Task |

---

## 2. Commercial Catalog Sourcing & `<= 1 Week` Delivery Assessment

### Candidate (`CHEMBL4435184`)
* **Catalog Availability Status:** **Not available off-the-shelf (`> 1 week` lead time).** PubChem PUG-View carries no `Chemical Vendors` section (`PUGVIEW.NotFound`), no CAS number is registered, and searches across MedChemExpress, Selleckchem, Cayman Chemical, Sigma-Aldrich, and ZINC20 using `YFXKXPJODMVGSV-UHFFFAOYSA-N`, `KUC113711N`, `KSC-355-100-020`, and `BDBM50528052` returned zero in-stock commercial listings.
* **Literature Origin:** Analog from the University of Kansas / NIH NCGC ML417 D3 dopamine receptor medicinal chemistry campaign (Moritz et al., *J. Med. Chem.* 2020, 63, 5526; DOI `10.1021/acs.jmedchem.0c00424`; PMID `32342685`; ChEMBL doc `CHEMBL4402608`).
* **Recommended Acquisition Routes:**
  1. **Academic / Archive Sample Request (Fastest non-synthetic option):** Request a 5–10 mg sample of `KUC113711N` / `KSC-355-100-020` from the University of Kansas Specialized Chemistry Center (correspondence via PMID `32342685`).
  2. **1-Step Custom Amide Synthesis (1–2 weeks via CRO or internal med-chem):** Direct amide coupling of commercially ubiquitous **1H-indole-2-carboxylic acid** with **1-[2-(4-ethylphenoxy)ethyl]piperazine** (e.g., HATU/DIPEA in DMF or EDC/HOBt) yields `CHEMBL4435184` in a single synthetic step (~1–2 weeks depending on building-block shipping).

### Reference Control (`SW033291`)
* **Verified Identity:** `SW033291` (`CAS 459147-39-8`, PubChem CID `3337839`, `CHEMBL4061483`).
* **Catalog Sourcing (`<= 1 week`):** **Readily available off-the-shelf** from **Cayman Chemical**, **Selleckchem**, **MedChemExpress (MCE)**, and **Sigma-Aldrich** with standard `<= 1 week` delivery.

---

## 3. Clinical PK / Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

* **Clinical & Preclinical PK Status:** **Zero clinical trials (`clinical_trials_count: 0`) and zero published PK/safety records (`pubmed_pk_safety: []`).** In `CHEMBL4402608` (PMID `32342685`), PK and toxicology profiling were performed on the optimized lead ML417 rather than `CHEMBL4435184`.
* **Verified Off-Target Pharmacology:**
  * **Human D3 Dopamine Receptor (`CHEMBL234`):** Agonist (`EC50 = 1,600 nM`, `pChEMBL = 5.80`, PathHunter $\beta$-arrestin recruitment assay `CHEMBL4406524`; `LE = 0.28`, `LLE = 2.23`).
  * **Human D2 Dopamine Receptor (`CHEMBL217`):** Inactive up to top tested concentration (`IC50 > 50,000 nM`).
  * **15-PGDH (`15pgdh`):** No experimental enzymatic potency yet (`-10.745 kcal/mol` computational prediction only).
* **Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility & Selectivity Gate:**
  * With `XLogP = 4.1`, `TPSA = 48.6` Å², and a basic tertiary piperazine nitrogen, `CHEMBL4435184` is predicted to exhibit high plasma protein binding (low $f_{u,p}$) and significant CNS penetration.
  * To achieve peripheral unbound $C_{\max} \ge 1\text{–}3\times \text{IC}_{50}$ at 15-PGDH without triggering central D3R agonism (`EC50 = 1,600 nM`), `CHEMBL4435184` must achieve a biochemical **15-PGDH $\text{IC}_{50} \le 50\text{–}160\text{ nM}$** ($\ge 10\text{–}30\times$ selectivity over D3R). Potency weaker than ~500 nM would leave negligible therapeutic window over dopaminergic signaling.
* **Regimen Feasibility (Pulse vs. Chronic):**
  * **Pulse regimen strongly preferred.** 15-PGDH inhibition raises local $\text{PGE}_2$ to drive tissue repair and stem-cell proliferation (Zhang et al., *Science* 2015, DOI `10.1126/science.aaa2340`). Intermittent/pulse dosing achieves regenerative $\text{PGE}_2$ peaks while avoiding risks of chronic systemic $\text{PGE}_2$ elevation and minimizing cumulative D3R off-target exposure.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Validation Pitch

### Assay Design (384-Well Kinetic/Endpoint NADH Fluorescence)
* **Enzyme:** Recombinant human `15-PGDH` (structural reference: **PDB `2GDZ`**; inhibitor-complex series reference: **PDB `9PFL`**).
* **Substrates:** Prostaglandin $\text{E}_2$ (**$\text{PGE}_2$**) + cofactor **$\text{NAD}^+$** (coupled oxidation of $\text{PGE}_2$ to 15-keto-$\text{PGE}_2$ with stoichiometric reduction of $\text{NAD}^+$ to fluorescent **$\text{NADH}$**).
* **Buffer & Detergent:** 50 mM Tris-HCl (pH 7.5–8.0) containing **0.01% Tween-20 or Triton X-100** (essential to suppress colloidal aggregation for `XLogP = 4.1`), 1% final DMSO, 25–30 °C.
* **Detection:** Fluorescence intensity of generated **$\text{NADH}$** at **$\text{Ex}/\text{Em} = 340\text{ nm} / 485\text{ nm}$** (or 445 nm).
* **Reference Positive Control:** **SW033291** (`CAS 459147-39-8`; literature recombinant `IC50` ~1.0–1.6 nM, apparent $K_i \approx 0.1\text{ nM}$, non-competitive/tight-binding vs. $\text{PGE}_2$). Run a 10-point curve (0.01 nM–1 µM) alongside `CHEMBL4435184` (10-point 3-fold dilution, 100 µM down to ~5 nM).
* **Assay Quality Target:** Literature qHTS 15-PGDH NADH fluorescence workflows achieve **$Z' > 0.6\text{–}0.7$** (vehicle 1% DMSO vs. 100 nM SW033291 complete-inhibition control).

### Mechanism ($K_i$) & Mandatory Counter-Screens
1. **Optical Interference Check (Indole Chromophore):** Measure `CHEMBL4435184` at 340/485 nm in enzyme-free buffer and $\text{NADH}$-spiked wells to rule out autofluorescence or inner-filter quenching.
2. **Aggregation Counter-Screen:** Repeat $\text{IC}_{50}$ at **0.1% Triton X-100** (10× detergent shift) and inspect Hill slope ($n_H \approx 1.0$).
3. **Mode-of-Inhibition ($K_i$ Matrix):** If primary $\text{IC}_{50} < 1\ \mu\text{M}$, run a $4 \times 6$ substrate matrix varying $[\text{PGE}_2]$ and $[\text{NAD}^+]$ around their $K_m$ values to distinguish competitive vs. non-competitive ($K_i$) binding.

### Go / No-Go Progression Pitch
* **Proceed to Tier 8 (MLM/hepatocyte $CL_{\text{int}}$, $f_{u,p}$, and cellular $\text{PGE}_2$ rescue):** Confirmed **15-PGDH $\text{IC}_{50} < 200\text{ nM}$** (target **$\le 50\text{ nM}$**) with clean detergent-insensitive $n_H \approx 1.0$ and $>10\times$ margin over D3R (`1,600 nM`).
* **Deprioritize / Scaffold-Hop:** $\text{IC}_{50} > 500\text{ nM}$ or Hill slope $> 2.0$ (insufficient D3R selectivity margin and high synthetic sourcing overhead).