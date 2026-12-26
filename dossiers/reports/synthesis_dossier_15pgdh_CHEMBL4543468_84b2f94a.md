<!-- task_key=synthesis_dossier:15pgdh_CHEMBL4543468 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis & Validation Dossier: `15pgdh_CHEMBL4543468`

## 1. Executive Summary & Candidate Identity
* **Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, UniProt `P15428`; reference PDB `2GDZ`, `8CVN`)
* **Candidate:** `CHEMBL4543468` | **PubChem CID:** `155510636`
* **InChIKey:** `KVKMLLGBBUEMJV-UHFFFAOYSA-N`
* **IUPAC Name:** `N-[2-(2-chlorophenyl)ethyl]-2-phenyl-1,3-thiazole-4-carboxamide`
* **Canonical SMILES:** `O=C(NCCc1ccccc1Cl)c1csc(-c2ccccc2)n1`
* **In Silico Docking / MD:** Consensus `-10.035 kcal/mol`; verdict `STABLE_BINDER` (mean MD RMSD `1.505 Å`)
* **Physicochemical Profile:** `C18H15ClN2OS`, MW `342.85` g/mol (`342.8` PubChem), XLogP `4.8` (ChEMBL ALogP `4.44`), HBD `1`, HBA `3`, Rotatable Bonds `5`, TPSA `70.2 Å²` (ChEMBL PSA `41.99 Å²`), QED `0.74`, Ro5 violations `0`.
* **Prior Bioactivity Context:** Literature compound from `CHEMBL4354811` (PMID `31556611`, *J. Med. Chem.* 2019, 62, 9299). No ChEMBL nM potency records (`chembl_total_nM_records: 0`); single reported cell-based assay (`CHEMBL4356096`) showed `54.1%` inhibition of HIF-1α (`CHEMBL4261`) transcriptional activity at `10 µM` in hypoxia-induced HCCLM3 cells.

---

## 2. CAS Verification & Commercial Vendor Sourcing
* **CAS Number Status:** **No CAS Registry Number** is indexed in PubChem (`pubchem_cas: []`), ChEMBL cross-references, or UniChem (`src_id 1`: `CHEMBL4543468`; `src_id 22`: `155510636`).
* **Off-the-Shelf Catalog Status (<= 1 week delivery):** PubChem `Chemical Vendors` returned `404 (PUGVIEW.NotFound)`, and no commercial SKUs (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich) are linked to `KVKMLLGBBUEMJV-UHFFFAOYSA-N` in public registries. **Direct <= 1-week catalog delivery is unverified.**
* **Actionable Procurement Plan:**
  1. **Direct Registry Check:** Screen `KVKMLLGBBUEMJV-UHFFFAOYSA-N` against EnamineStore, ChemSpace, MolPort, and Mcule before ordering synthesis.
  2. **1-Step Custom Amide Synthesis (est. 2–3 weeks):** Straightforward HATU/EDCI amide coupling from common stocked precursors—**2-phenyl-1,3-thiazole-4-carboxylic acid** + **2-(2-chlorophenyl)ethan-1-amine** (e.g., Enamine REAL/custom or WuXi AppTec; require `≥ 95%` purity by LC-MS and `1H-NMR`, 10–20 mg batch).
  3. **Reference Control Procurement (<= 1 week):** Order **SW033291** and/or **ML-148** from Cayman Chemical or MedChemExpress as plate calibration standards.

---

## 3. Clinical PK / Dose & Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility
* **Clinical / Preclinical PK Gap:** `clinical_trials_count: 0`, `pubmed_pk_safety: []`, and `max_phase: null`. No experimental human/rodent PK, plasma protein binding ($f_{u,p}$), microsomal intrinsic clearance ($CL_{\text{int}}$), or safety margins exist for `CHEMBL4543468`.
* **Exposure & Lipophilicity Risks:** With XLogP `4.8` and 3 aromatic rings, `CHEMBL4543468` carries elevated lipophilicity, predicting high plasma protein binding (expected low $f_{u,p}$), moderate-to-poor kinetic solubility, and potential CYP/metabolic liability on the phenethyl linker and unsubstituted phenyl ring.
* **Go/No-Go Potency Threshold:** To achieve unbound target engagement ($C_{\max,u} \ge 3\text{–}10 \times \text{IC}_{50}$) at feasible oral exposures and maintain a $\ge 100$-fold selectivity window over the known `10 µM` HIF-1α off-target activity (`54.1%` inhibition in `CHEMBL4356096`), `CHEMBL4543468` requires a biochemical 15-PGDH **$\text{IC}_{50} \le 50\text{–}100\text{ nM}$** (benchmarking against tight-binding **SW033291**, $K_{i,\text{app}} \approx 0.10\text{ nM}$).
* **Regimen Selection (Pulse vs. Chronic):** If biochemical potency is confirmed, an **intermittent / pulse regimen** is strongly favored over chronic continuous dosing to capture transient $\text{PGE}_2$-driven tissue regeneration while minimizing prolonged $\text{PGE}_2$ pathway exposure and off-target HIF-1α suppression. Follow-up ADME triage (mouse/human hepatocyte $CL_{\text{int}}$, equilibrium dialysis $f_{u,p}$, kinetic solubility) is gated on $\text{IC}_{50} < 1\text{ µM}$.

---

## 4. Biochemical $\text{IC}_{50} / K_i$ Wet-Lab Validation Protocol
* **Enzyme:** Recombinant human 15-PGDH (UniProt `P15428`), `3–5 nM` final concentration (supports Morrison tight-binding fit if potency reaches low nanomolar).
* **Substrate & Cofactor:** $\text{PGE}_2$ (`10–20 µM` for $\text{IC}_{50}$ screen; `1.25–40 µM` matrix for $K_i$ / mode-of-inhibition determination) + $\text{NAD}^+$ (`150–250 µM`).
* **Buffer & Vehicle:** `50 mM Tris-HCl` (`pH 7.5`), `0.01–0.05% Tween-20` (essential to suppress colloidal aggregation given XLogP `4.8`), `1 mM DTT`, final DMSO `≤ 1%`.
* **Assay Format & Readout:**
  * 384-well black low-binding plate; 15 min pre-incubation of enzyme + compound before $\text{PGE}_2$/$\text{NAD}^+$ addition.
  * 10-point 3-fold dilution series (`10 µM` to `0.5 nM`, technical triplicates).
  * Kinetic fluorescence readout of $\text{NADH}$ production ($\lambda_{\text{ex}} = 340\text{ nm}$, $\lambda_{\text{em}} = 445\text{ nm}$; or `340 nm` absorbance) over initial linear velocity ($v_i / v_0$).
* **Reference Controls & Quality Metrics:**
  * Positive controls: **SW033291** ($K_{i,\text{app}} \approx 0.10\text{ nM}$, non-competitive vs $\text{PGE}_2$) and/or **ML-148** ($\text{IC}_{50} \approx 11\text{ nM}$).
  * Plate QC target: **$Z'$-factor $> 0.7$** (vehicle max-signal vs no-enzyme or saturating inhibitor baseline). Fit 4-parameter $\text{IC}_{50}$ (or Morrison equation if $\text{IC}_{50} < 20\text{ nM}$).
* **Mandatory Counter-Screens:**
  1. **Detergent Shift Test:** Compare $\text{IC}_{50}$ at `0.01%` vs `0.05%` Tween-20 to rule out non-specific aggregators.
  2. **$\text{NADH}$ Optical Interference:** Compound + `NADH` fluorescence control (`340/445 nm`) without enzyme.
  3. **SDR Selectivity & HIF-1α Gate:** Counter-screen against an off-target SDR enzyme (e.g., 11$\beta$-HSD1 or CBR1) and verify $\ge 100\times$ margin vs `10 µM` HIF-1α inhibition.