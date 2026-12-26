<!-- task_key=synthesis_dossier:nlrp3_CHEMBL4436056 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis Dossier: `CHEMBL4436056` (NLRP3)

**Candidate:** `nlrp3_CHEMBL4436056` | **ChEMBL:** `CHEMBL4436056` | **PubChem CID:** `155511578`  
**IUPAC:** `4-[3-(1-benzamidoethyl)-6,6-dimethyl-4-oxo-5,7-dihydroindazol-1-yl]benzamide`  
**InChIKey:** `POCTUQSAEGYQQP-UHFFFAOYSA-N` | **Formula / MW:** `C25H26N4O3` / `430.51 g/mol`  
**Canonical SMILES:** `CC(NC(=O)c1ccccc1)c1nn(-c2ccc(C(N)=O)cc2)c2c1C(=O)CC(C)(C)C2`  
**In Silico NLRP3 Profile:** Consensus docking `-9.639 kcal/mol` | MD verdict: `STABLE_BINDER` (`RMSD mean = 1.306 Å`)

---

## 1. Verified CAS & Commercial Vendor Sourcing (`<= 1 Week Delivery`)

* **CAS Registry Number:** **None assigned / unindexed** (`pubchem_cas: []`; no CAS found across PubChem Synonyms, UniChem, or literature searches for `CHEMBL4436056`, `CID 155511578`, or `POCTUQSAEGYQQP-UHFFFAOYSA-N`).
* **Off-the-Shelf Catalog Availability (`<= 1 week`):** **Not commercially stocked (Sourcing Gap).**
  * PubChem PUG-View `Chemical Vendors` returned `404 Not Found`.
  * UniChem (`POCTUQSAEGYQQP-UHFFFAOYSA-N`) maps exclusively to ChEMBL (`CHEMBL4436056`) and PubChem (`155511578`), with zero entries in ZINC15 or commercial vendor catalogs (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich, Enamine, MolPort).
* **Literature Origin & Custom Synthesis Route:**
  * `CHEMBL4436056` originates solely from Scala et al., *ACS Med. Chem. Lett.* 2019, 10(4), 398–401 (`PMID: 30996769`, `DOI: 10.1021/acsmedchemlett.8b00511`, ChEMBL document `CHEMBL4316641`).
  * Although tagged `phase: "Catalog"`, **1-week procurement is not feasible**. Advancing to wet-lab validation requires either:
    1. **Custom CRO synthesis** following the reported 3-step oxazolone route (sequential ring-opening of an oxazol-5-(4*H*)-one with a 1,3-diketone, cyclocondensation with hydrazine, and nitrile hydrolysis to the primary benzamide; typical lead time ~3–6 weeks). Note that the `1-benzamidoethyl` carbon is a stereocenter (`racemate` in ChEMBL/PubChem), so initial synthesis as the racemate (`5–10 mg`, `>=95%` HPLC/NMR) minimizes cost/time prior to chiral resolution.
    2. **Academic MTA request** to the originating authors (Scala / Piperno / Micale / Debyser).
* **Reference Inhibitor Sourcing (`<= 1 week` verified):** **MCC950** is stocked off-the-shelf for immediate benchmark testing:
  * **MCC950 (free acid):** `CAS 210826-40-7` (Selleckchem `S8930`, MedChemExpress `HY-12815`).
  * **MCC950 Sodium Salt:** `CAS 256373-96-3` (Selleckchem `S7809`, MedChemExpress `HY-12815A`).

---

## 2. Clinical PK/Dose & Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility

* **Clinical & PK Evidence Status:** **Pre-clinical / unprofiled.**
  * `clinical_trials_count = 0`, `max_phase = null`, `pubmed_pk_safety = []`, `pubmed_novelty = []`.
  * No human or animal PK parameters ($C_{\max}$, $t_{1/2}$, oral bioavailability $F$, $CL$, or plasma protein binding $f_u$) and no experimental NLRP3 $\text{IC}_{50}/K_i$ data exist.
* **Known Biological Activity & Safety Anchor (`CHEMBL4316641` / `PMID 30996769`):**
  * **Off-target / Antiviral Activity (`CHEMBL613758`):** Inhibits HIV-1 NL4.3 late reverse transcription in human HeLaP4 cells with `EC50 = 2,770 nM` (`2.77 µM`, `pChEMBL = 5.56`).
  * **Cellular Cytotoxicity (`CHEMBL388`):** MT4 cell `CC50 = 118,700 nM` (`118.7 µM`; reported `SI = 68` in the publication abstract), indicating low acute cytotoxicity up to high micromolar levels.
* **Physicochemical & Regimen Feasibility (Chronic vs. Pulse):**
  * **Drug-likeness:** `XLogP 2.9` (`ALogP 3.62`), `TPSA 107.08 Å²`, `HBD 2`, `HBA 4–5`, `5` rotatable bonds, `0` Lipinski Ro5 violations, `QED 0.64`. Oral absorption is plausible, though two amide moieties and the dihydroindazolone scaffold require microsomal/hepatocyte stability and plasma protein binding ($f_u$) profiling.
  * **Unbound $C_{\max}$ vs $\text{IC}_{50}$ Gate:** Because neither unbound $C_{\max}$ nor NLRP3 $\text{IC}_{50}$ is measured, exposure feasibility cannot yet be closed. Crucially, to separate NLRP3 pharmacology from the known `2.77 µM` cellular HIV-RT activity, NLRP3 potency should reach **sub-100 nM** (`>25–30x` margin) for a **chronic** geroprotective regimen. Until Tier 1 ADME (microsomal $t_{1/2}$, PAMPA/Caco-2, PPB $f_u$) and mouse PK confirm $C_{\max,u} > \text{IC}_{90}$, **pulse/intermittent dosing** is preferable over chronic daily exposure if high transient peaks are needed.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

### A. Primary Biochemical Assay: NLRP3 NACHT ATPase (384-Well ADP-Glo™)
* **Enzyme:** Purified recombinant human NLRP3 (full-length or NACHT-domain construct, Sf9/HEK293-expressed).
* **Substrate:** Ultra-pure ATP (`10–50 µM`, titrated near/below apparent $K_m$).
* **Assay Buffer:** `20–50 mM` Tris-HCl (pH 7.5), `50–100 mM` NaCl, `1–5 mM` $\text{MgCl}_2$, `1 mM` DTT, `0.01–0.1%` Tween-20 or BSA (`<= 1%` final DMSO).
* **Reference Control:** **MCC950** (`CAS 210826-40-7` / `256373-96-3`; cellular NLRP3 $\text{IC}_{50} \approx 7.5\text{ nM}$ in mouse BMDMs, `8.1 nM` in human HMDMs).
  * **Positive Control (100% inhibition):** Saturating MCC950 (`1–10 µM`) or no-enzyme blank.
  * **Negative Control (0% inhibition):** DMSO vehicle + active NLRP3 + ATP.
* **Procedure:**
  1. Dispense `5 µL` recombinant NLRP3 into 384-well white low-volume plates.
  2. Add `100 nL` serially diluted `CHEMBL4436056` (e.g., 10-point 3-fold series from `100 µM` to `~5 nM`) and MCC950 control via acoustic dispensing.
  3. Pre-incubate `15–30 min` (`22 °C` or `37 °C`) to allow NACHT engagement.
  4. Initiate with `5 µL` ATP; incubate `30–60 min` at `37 °C`.
  5. Quench with `10 µL` ADP-Glo Reagent (`40 min`), add `20 µL` Kinase Detection Reagent (`30–60 min`), and read luminescence.
* **Quantification & QC:**
  * Fit 4-parameter logistic curves for $\text{IC}_{50}$. Determine mechanism and $K_i$ via an ATP-concentration matrix (`0.25x` to `5x` $K_m$) using Cheng-Prusoff ($K_i = \text{IC}_{50}/(1 + [\text{ATP}]/K_m)$) if ATP-competitive.
  * **QC Gate:** Require **$Z' \ge 0.5$** ($Z' = 1 - 3(\sigma_{\text{pos}} + \sigma_{\text{neg}})/|\mu_{\text{pos}} - \mu_{\text{neg}}|$).

### B. Essential Counter-Screens & Orthogonal Confirmation
1. **Luciferase / ADP-Glo Interference Counter-Screen:** Incubate compound with exogenous ADP + detection reagents (no NLRP3) to exclude assay-artifact false positives.
2. **Inflammasome Specificity & Cytotoxicity (Cellular Orthogonal):** Test LPS-primed human HMDMs/THP-1 cells stimulated with **nigericin** (NLRP3) vs **poly(dA:dT)** (AIM2) and **flagellin** (NLRC4) for IL-1β inhibition and LDH release, benchmarking directly against MCC950.

### C. Wet-Lab Test Pitch
`CHEMBL4436056` is a clean, Ro5-compliant (`QED 0.64`, low MT4 cytotoxicity `CC50 118.7 µM`) dihydroindazolone-benzamide scaffold that exhibits strong predicted NLRP3 binding (`-9.639 kcal/mol`) and high MD complex stability (`1.306 Å` RMSD), offering a chemically distinct alternative to diarylsulfonylurea NLRP3 inhibitors like MCC950. Because it is not commercially stocked, we recommend gating investment on a small (`5–10 mg`) custom synthesis of the racemate via the 3-step `PMID 30996769` route, followed by a single-plate 384-well NLRP3 ADP-Glo ATPase run vs MCC950 (`Z' >= 0.5`, go/no-go biochemical $\text{IC}_{50} < 1\text{ }\mu\text{M}$) before funding chiral separation or ADME/PK.