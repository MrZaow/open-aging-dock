<!-- task_key=synthesis_dossier:nlrp3_CHEMBL13638 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Wet-Lab Dossier: `nlrp3_CHEMBL13638`

## 1. Candidate Identity & Structural Profile
- **Candidate ID:** `nlrp3_CHEMBL13638` (`source_queue`: `tier_c_promising_followup`, `phase`: `Catalog`)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`)
- **Identifiers:** ChEMBL `CHEMBL13638` | PubChem CID `11036845` | InChIKey `QNTKYCSCAPMCNS-UHFFFAOYSA-N` | ChemSpider `9212019` | MolGenie `190014028674` | Thomson Pharma `01311828`
- **IUPAC Name:** `1-(3-cyanophenyl)-3-[3-[(3-cyanophenyl)carbamoylamino]cyclohexyl]urea`
- **SMILES:** `N#Cc1cccc(NC(=O)NC2CCCC(NC(=O)Nc3cccc(C#N)c3)C2)c1`
- **Formula / MW:** `C22H22N6O2` / `402.46` g/mol (PubChem: `402.4`)
- **Physicochemical Descriptors:** XLogP `2.4` (ChEMBL ALogP `3.68`), TPSA `129.84` Å², HBD `4`, HBA `4`, Rotatable Bonds `4`, Aromatic Rings `2`, Lipinski Ro5 Violations `0`, QED `0.62`.
- **In Silico Scoring:** Consensus docking `-9.356` kcal/mol; MD verdict `STABLE_BINDER` (mean RMSD `2.654` Å).
- **Prior Bioactivity Context:** Zero NLRP3 records in ChEMBL (`chembl_total_nM_records = 0`). The sole ChEMBL entry (`activity_id: 846336`, assay `CHEMBL665736`) reports `22.0%` inhibition at 10 µM against *Rattus norvegicus* peptidyl-prolyl cis-trans isomerase A (cyclophilin A, `CHEMBL2780`) in *J. Med. Chem.* 2003, 46, 1112 (PMID `12646018`, DOI `10.1021/jm020409u`).

---

## 2. CAS Verification & Commercial Sourcing (<= 1 Week Delivery Check)
- **CAS & Catalog Gap Identified:** Live queries across PubChem (PUG View `CAS` and `Chemical Vendors` headings), ChEMBL (`molecule_synonyms` / `cross_references`), UniChem, and web indexers found **no assigned CAS Registry Number** and **no verified off-the-shelf stock listing** at major tool-compound vendors (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich).
- **<= 1 Week Delivery Verdict:** **Not available as a verified <= 1 week off-the-shelf catalog order.** Although tagged `phase: Catalog` in the queue metadata, acquisition requires **on-demand synthesis** (estimated 2–4 weeks via custom CRO/building-block synthesis such as Enamine, WuXi, or in-house).
- **1-Step Synthetic Route & Stereochemical Note:** Because `CHEMBL13638` is a symmetric 1,3-bis-urea, it can be prepared in **one step** by reacting **1,3-diaminocyclohexane** (1.0 equiv) with **3-cyanophenyl isocyanate** (2.1 equiv) in anhydrous DCM/THF at room temperature.
  - *Action item before synthesis:* The SMILES lacks stereochemical descriptors at C1 and C3 of the cyclohexane ring. Synthesize/separate **cis-1,3** (meso) and **trans-1,3** (racemic/enantiopure) diastereomers individually using isomer-pure 1,3-diaminocyclohexane starting materials, as ring conformation strongly dictates bis-urea vector geometry.

---

## 3. Clinical PK/Dose & Unbound `Cmax` vs. `IC50` Feasibility
- **Prior PK / Clinical Data:** None (`clinical_trials_count = 0`, `pubmed_pk_safety = []`).
- **ADME & Exposure Risk Assessment:**
  - *Favorable:* Moderate MW (`402.46`) and lipophilicity (XLogP `2.4`), low rotatable bond count (`4`), `0` Ro5 violations.
  - *Primary Liabilities:* High TPSA (`129.84` Å²) combined with **4 H-bond donors** (two urea motifs) predicts poor passive membrane permeability, P-gp efflux susceptibility, limited CNS penetration, low aqueous kinetic solubility (strong intermolecular urea H-bonding), and likely high plasma protein binding (`fu` typically < 0.05 for diaryl/aryl-alkyl ureas).
- **Regimen Feasibility vs. Target `IC50`:**
  - Reference NLRP3 inhibitor **MCC950** displays cellular `IC50` ~`7.5–15` nM in macrophages.
  - **Chronic Oral Regimen:** Requires cellular `IC50 <= 50–100` nM and sustained unbound `Cmax,u >= 3–10× IC50` (`>= 150–1,000` nM) with low clearance. Given `TPSA = 129.84` Å² and `HBD = 4`, achieving sufficient oral `Cmax,u` for chronic systemic dosing is **low-probability without SAR optimization** (e.g., N-methylation of one urea NH, bioisosteric replacement, or solubilizing prodrug/formulation).
  - **Pulse / Intermittent Regimen:** More plausible if acute `Cmax,u / IC50 >= 3–5` is achieved transiently and downstream inflammasome pathway recovery is slow, or for local/ex vivo proof-of-concept. **Go/No-Go Gate:** Measure biochemical `IC50`, cellular `IC50`, kinetic solubility (PBS pH 7.4), MDCK/Caco-2 `Papp`, and mouse/human hepatocyte `CLint` before any in vivo PK study.

---

## 4. Biochemical `IC50` / `Ki` Assay Protocol & Wet-Lab Pitch

### A. Primary Biochemical Assay: Recombinant NLRP3 ATPase Inhibition (ADP-Glo / Malachite Green)
- **Enzyme:** Recombinant human NLRP3 (full-length MBP-NLRP3 or NACHT-LRR construct, `50–100` nM).
- **Substrate:** Ultra-pure ATP (`50–250` µM, titrated across `0.5×`, `1×`, and `5× Km` to determine mechanism and Cheng-Prusoff `Ki`).
- **Assay Buffer:** `25` mM Tris-HCl or HEPES (pH `7.4`), `150` mM NaCl, `10` mM MgCl2, `1` mM TCEP, **`0.01%` Tween-20 or Brij-35** (essential to prevent bis-urea colloidal aggregation), `1%` final DMSO.
- **Compound Titration:** 10-point, 3-fold serial dilution of `CHEMBL13638` (`30` µM top concentration down to `1.5` nM), 30 min pre-incubation with enzyme at 25 °C before ATP addition; 60 min reaction at 25–30 °C.
- **Readout:** ADP-Glo luminescence or Malachite Green phosphate absorbance (`620` nm).
- **Positive Control Reference:** **MCC950** (`10` µM down to `0.05` nM; `1–10` µM MCC950 defines 100% inhibition control).
- **Assay QC:** Accept plates only when **`Z'-factor >= 0.5`**, S/B >= 3, and MCC950 `IC50` falls within historical lab range.

### B. Orthogonal Direct-Binding & Mechanism Confirmation
- **TR-FRET / Fluorescence Polarization (FP) Displacement:** Measure displacement of a fluorescent MCC950-analog tracer from tagged recombinant NLRP3 NACHT domain (Eu-anti-tag donor + fluorophore tracer) to directly verify NACHT pocket engagement and derive `Ki`.
- **SPR (Optional Follow-Up):** Immobilize biotinylated NLRP3 NACHT on a streptavidin sensor chip to quantify `KD`, `kon`, and `koff` without ATPase turnover confounding.

### C. Cellular Validation & Counter-Screens (Tiered Gate)
1. **Cellular Inflammasome Assay:** LPS-primed human THP-1 macrophages or primary PBMCs stimulated with nigericin; measure IL-1β/IL-18 release (HTRF/ELISA) + CellTiter-Glo/LDH viability vs. **MCC950** (`IC50` ~`7.5–15` nM).
2. **Aggregation & Assay Interference Control:** Re-run biochemical `IC50` at `0.05%` Triton X-100 and in enzyme-free ADP-Glo detection wells; include DLS/nephelometry solubility check at `10–30` µM.
3. **Inflammasome Selectivity Counter-Screen:** NLRC4 (flagellin) and AIM2 (poly(dA:dT)) activation in THP-1 cells to confirm NLRP3 specificity.
4. **Known Chemotype Off-Target Check:** Human Cyclophilin A (CypA/PPIA) PPIase assay (addressing the 22% rat CypA inhibition at 10 µM in PMID `12646018`).

### D. Wet-Lab Pitch Summary
`CHEMBL13638` (`-9.356` kcal/mol; MD `STABLE_BINDER`, `2.654` Å RMSD) represents an unpatented-context bis-urea scaffold orthogonal to the MCC950 diarylsulfonylurea core, purchasable via simple 1-step synthesis from 1,3-diaminocyclohexane and 3-cyanophenyl isocyanate. A single 384-well NLRP3 ATPase + TR-FRET displacement + THP-1 IL-1β cascade against MCC950 rapidly de-risks true target engagement vs. urea aggregation before investing in HBD/TPSA reduction SAR.