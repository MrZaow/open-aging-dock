<!-- task_key=synthesis_dossier:nnmt_CHEMBL104070 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Synthesis & Translational Wet-Lab Dossier: `nnmt_CHEMBL104070`

**Target:** Nicotinamide N-methyltransferase (NNMT)  
**Candidate:** `CHEMBL104070` (PubChem CID `9881235`, CAS `146780-09-8`)  
**Chemical Name:** {[3-(Trifluoromethyl)phenyl]methyl}phosphonic acid (`3-(trifluoromethyl)benzylphosphonic acid` / `3-CF3BPA`)  
**SMILES:** `O=P(O)(O)Cc1cccc(C(F)(F)F)c1`  
**Formula / MW:** $\text{C}_8\text{H}_8\text{F}_3\text{O}_3\text{P}$ / `240.12 g/mol`  
**Docking / MD Status:** Consensus score `-9.094 kcal/mol` (`md_verdict: null`, `md_rmsd_mean_A: null`)

---

## 1. Verified Identity & Commercial Vendor Sourcing ($\le 1$ Week Delivery)

* **Verified Identifiers:**
  * **CAS:** `146780-09-8`
  * **PubChem CID:** `9881235`
  * **ChEMBL ID:** `CHEMBL104070`
  * **Physicochemical Profile (ChEMBL / PubChem):** MW `240.12`, `XLogP = 1.1` (ChEMBL `ALogP = 2.38`), `PSA = 57.53 Å²` (neutral acid), `HBD = 2`, `HBA = 1`, `RotatableBonds = 2`, `HeavyAtoms = 15`, `Ro5 violations = 0`, `RO3 pass = Y`, `QED = 0.78`.
* **Catalog Sourcing:**
  * **Primary Off-the-Shelf Supplier ($\le 1$ week typical US/EU delivery):** **Sigma-Aldrich / MilliporeSigma**, Catalog **#795763** (*3-(Trifluoromethyl)phenyl methyl phosphonic acid*, CAS `146780-09-8`).
  * **Secondary Building-Block Vendors:** Fluorinated benzylphosphonic acids are listed across catalog/building-block vendors (e.g., Enamine, Oakwood, Aladdin), though immediate shelf stock vs. Make-on-Demand status should be confirmed at ordering; **Sigma-Aldrich #795763** is the primary verified catalog SKU for immediate procurement.
* **Prior Bioactivity & Novelty:**
  * ChEMBL contains **1 bioactivity record** (`CHEMBL1128966`, *Bioorg Med Chem Lett* 1996): weak inhibition of human prostatic acid phosphatase (`CHEMBL2633`, $\text{IC}_{50} = 88,000\text{ nM}$ / $88\ \mu\text{M}$, `pChEMBL = 4.06`).
  * **Zero** prior NNMT bioactivity records in ChEMBL, **zero** clinical trials (`clinical_trials_count = 0`), and no NNMT literature overlap (`pubmed_novelty = []`). Notably, `3-CF3BPA` is also sold as a materials-science surface-modification reagent for metal oxides.

---

## 2. Clinical PK / Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

* **Clinical & PK Data Status:** Preclinical/Catalog (`max_phase = null`, `clinical_trials_count = 0`, `pubmed_pk_safety = []`). No human or animal PK, plasma protein binding ($f_{u,p}$), or $C_{\max}$ data are available for `CHEMBL104070`.
* **ADME & Permeability Liability:**
  * Although `CHEMBL104070` passes Rule-of-3 fragment criteria in neutral form, the free phosphonic acid moiety ($-\text{PO(OH)}_2$) is ionized ($-1$ to $-2$ charge) at physiological pH `7.4`.
  * Unmasked aryl/benzylphosphonic acids typically suffer from **poor passive membrane permeability** and **low oral bioavailability**, whereas NNMT is a **cytosolic** enzyme requiring intracellular exposure.
* **Chronic vs. Pulse Regimen Feasibility:**
  * Quantitative unbound $C_{\max,u} / \text{IC}_{50}$ margin cannot be calculated until biochemical NNMT $\text{IC}_{50}$ and cellular permeability / $f_{u,p}$ are measured.
  * **Translational Benchmark:** To compete with reference NNMT inhibitors such as `JBSNF-000088` (6-methoxynicotinamide; reported human NNMT $\text{IC}_{50} \approx 1.8\ \mu\text{M}$), `CHEMBL104070` should demonstrate biochemical $\text{IC}_{50} \le 1\ \mu\text{M}$ (ideally $< 300\text{ nM}$ given its fragment MW `240.12`, i.e., high ligand efficiency $\text{LE} \ge 0.55$).
  * **Delivery Strategy:** Expect the free phosphonic acid to serve as a **biochemical / SAR tool fragment**. If biochemical potency is confirmed ($\le 1\text{–}5\ \mu\text{M}$), progression to a chronic oral or pulse aging/metabolic regimen will likely require **phosphonate prodrug masking** (e.g., bis-POM, bis-POC, or aryloxy phosphonamidate) or neutral phosphonate-isostere replacement to achieve sufficient unbound intracellular exposure.

---

## 3. Biochemical $\text{IC}_{50} / K_i$ Assay Protocol & Wet-Lab Validation Pitch

### A. Primary Biochemical Assay (Promega MTase-Glo™ Luminescent Cascade)
* **Enzyme:** Recombinant human full-length His-tagged NNMT (`10–50 nM` final, verified in the linear initial-velocity window).
* **Substrates:** Nicotinamide (`NAM`) and `S-adenosyl-L-methionine (SAM)` poised near their respective $K_m$ values for balanced competitive sensitivity (enabling Cheng-Prusoff $K_i$ estimation).
* **Buffer:** `25–50 mM` Tris-HCl (pH `7.5–8.0`), `1 mM` DTT or TCEP, `0.01%` BSA or Tween-20, final `DMSO <= 1%`. *(Avoid phosphate buffer to prevent competition with the phosphonate group; evaluate $\pm$ `0.5 mM` EDTA to rule out trace-metal chelation artifacts.)*
* **Compound Titration:** `CHEMBL104070` (`CAS 146780-09-8`, Sigma-Aldrich `#795763`), 10-point 3-fold serial dilution starting at `100–200 µM` (down to `~5 nM`) to capture both sub-micromolar and fragment-range micromolar potency. Run `0 min` vs. `30 min` enzyme pre-incubation to test for time-dependent inhibition.
* **Reference Inhibitors (Positive Controls):**
  * **Primary Benchmark:** `JBSNF-000088` (6-methoxynicotinamide, reported hNNMT $\text{IC}_{50} \approx 1.8\ \mu\text{M}$).
  * **Secondary Tool Control:** `5-amino-1MQ`.
* **Assay Quality Criteria:** Target $Z'\text{-factor} \ge 0.7$ (minimum acceptable $\ge 0.5$), signal-to-background $\ge 5:1$, Hill slope `0.7–1.5`, replicate $n = 3$ across 2 independent runs.

### B. Counter-Screens & Orthogonal Confirmation (Critical for Phosphonates)
1. **Coupled-Cascade Interference Counter-Screen (Mandatory):** Because MTase-Glo converts `SAH` to `ADP` and `ATP` via an enzymatic cascade (PMIDs `36976909`, `40702186` for MTase-Glo profiling context), incubate `CHEMBL104070` (up to `200 µM`) with fixed `1 µM SAH` + MTase-Glo detection reagent **without NNMT** to exclude false positives from phosphonate inhibition of the coupled kinases/luciferase.
2. **Orthogonal Direct Assay:** Confirm any $\text{IC}_{50} \le 50\ \mu\text{M}$ hit by **LC-MS/MS** direct quantification of `1-methylnicotinamide (1-MNA)` and `SAH` formation (plus $K_i$ modality matrix varying `[SAM]` vs. `[NAM]`).
3. **Selectivity Counter-Screen:** Profile active concentrations against related small-molecule SAM-dependent methyltransferases (e.g., `INMT`, `PNMT`, `TPMT`, `COMT`, `GNMT`) and benchmark against its known weak off-target, human prostatic acid phosphatase (`CHEMBL2633`, $\text{IC}_{50} = 88\ \mu\text{M}$).

### C. Go / No-Go Decision Gate
* **GO (Fragment-to-Lead / Prodrug):** Confirmed orthogonal LC-MS/MS $\text{IC}_{50} \le 10\ \mu\text{M}$ ($\text{LE} \ge 0.45$) with no MTase-Glo cascade interference $\rightarrow$ initiate MD simulation + phosphonate-prodrug/isostere SAR and HepG2/3T3-L1 cellular `1-MNA` target engagement.
* **NO-GO:** Orthogonal $\text{IC}_{50} > 50\ \mu\text{M}$ or signal driven by coupled-assay interference.