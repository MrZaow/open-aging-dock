# Scientific Audit Dossier: cd38_CHEMBL47051 (`CHEMBL47051` / *N*-Fmoc-phenylalanine)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL47051` (racemic *N*-Fmoc-phenylalanine; enantiomers `CHEMBL348015` [L] & `CHEMBL357583` [D]) | Phase: `Catalog` (`ChEMBL37`)  
**SMILES:** `O=C(NC(Cc1ccccc1)C(=O)O)OCC1c2ccccc2-c2ccccc21` | **InChIKey:** `SJVFAHZPLIXNDH-UHFFFAOYSA-N` | **PubChem CID:** `100105`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL47051` is a `Catalog` small molecule (*N*-Fmoc-phenylalanine) that passes the CD38 AutoDock Vina cutoff (`-10.48 kcal/mol`) with a consensus score of **`-10.636 kcal/mol`** (`4XJT`: **`-11.119 kcal/mol`**, `4XJS`: **`-10.154 kcal/mol`**, spread `0.965 kcal/mol`) and achieves **`STABLE_BINDER`** status in molecular dynamics (**`md_rmsd_mean_A = 1.621 Å`**, **`md_interaction_kcal = -27.7 kcal/mol`**). Crucially, it engages core CD38 active-site residues (`GLU146_A`, `TRP125_A`, `TRP189_A`, `THR221_A`, `NA7402_A`). It exhibits clean physicochemical drug-likeness (`0` Ro5 violations, `QED = 0.664`, `0/570` active PubChem assays) and lacks potent human off-targets (`11.2–89.1 µM` only in `CHEMBL1201862` qHTS). However, **zero wet-lab CD38 enzymatic data**, **zero hERG/CYP/PK data**, and a **labile Fmoc-carbamate protecting-group motif** (`MLSMR:Long aliphatic chain` alert) preclude advancing it without biochemical validation and metabolic stability profiling.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL47051`) and PubChem (`CID 100105`):
- **Formula / MW:** `C24H21NO4` / `387.44 Da` (`29` heavy atoms; `max_tanimoto = 0.1458` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.664` (`0.66` ChEMBL weighted), `ALogP = 4.22` (`XLogP = 4.6`), `PSA = 75.63 Å²`, `HBD = 2`, `HBA = 3` (`4` in PubChem), `RTB = 6` (`7` in PubChem), `3` aromatic rings, `0` Ro5 violations, `np_likeness_score = -0.21`.
- **Structural Alerts (`1`):** `MLSMR:Long aliphatic chain` (`alert_id = 1040`, priority 3); `0` BMS, Dundee, Glaxo, or PAINS alerts.
- **Stereochemistry & Chemical Class:** `CHEMBL47051` is the flat/racemic representation of *N*-Fmoc-phenylalanine, a widely used peptide-synthesis building block and supramolecular hydrogelator (`42` PubMed articles on `"Fmoc-phenylalanine"`, e.g., `PMID 41837159`, `40829870`, `37417966`).

---

## 3. ChEMBL, PubChem, Cousins & Literature Evidence
- **Direct ChEMBL (`CHEMBL47051`, `5` rows, all `CHEMBL1201862` qHTS, no PMID):** Weak micromolar potencies only: `Gs alpha` (`CHEMBL4377`, `Potency = 11,220.2 nM`), `Menin/MLL` (`CHEMBL2093861`, `15,848.9 nM`), firefly luciferase (`CHEMBL5567`, `23,934.1 nM`), `APEX1` (`CHEMBL5619`, `37,685.8 nM`), and `DNA polymerase iota` (`CHEMBL5391`, `89,125.1 nM`).
- **PubChem (`CID 100105`):** **`0/570` active bioassays** (clean across broad HTS screening).
- **`>=70%` Structural Cousins (`20` in ChEMBL; top `8` inspected):**
  - `CHEMBL348015` (L-enantiomer, `sim = 100%`, `CID 978332`, `1` row): `IGFBP-5 Kd = 1,075,000 nM` (`1.08 mM`, `PMID 12477349`).
  - `CHEMBL357583` (D-enantiomer, `sim = 100%`, `CID 978331`, `8` rows): `14.1–14.2 µM` (`PMID 19110343`), `58 µM` (`PMID 7752189`), *E. coli* `SurA IC50 = 151.6 µM` (`PMID 30301675`), equine cholinesterase `IC50 = 320 µM` (`PMID 37364726`), `0/9` active PubChem assays.
  - `CHEMBL562672` (`sim = 86.4%`, `3` rows): `IC50 = 2,400–2,900 nM` (`PMID 19110343`).
  - `CHEMBL1365383` & `CHEMBL1411271` (`sim = 84.4%`, `16` and `10` rows): `2.2–89.1 µM` qHTS hits (`CHEMBL1201862`, including `HepG2 12,589.3 nM`, `SMAD3 11.2–12.6 µM`, `KAT2A 5.0 µM`).
  - `CHEMBL152324` (`sim = 76.0%`): `59.0%` proteasome MB1 inhibition (`PMID 27318981`).
- **ClinicalTrials.gov & PubMed:** `0` clinical trials; `0` PubMed hits for `"CHEMBL47051"`; `0` CD38 wet-lab or hERG/CYP ADME data.

---

## 4. CD38 Pocket Engagement & Experimental Next Steps
- **Docking & MD:** Consensus **`-10.636 kcal/mol`** (`10` contacts / `2` polar) engages `GLU146_A`, `TRP125_A`, `TRP189_A`, `THR221_A`, `SER186_A`, `SER220_A`, `SER224_A`, `LYS190_A`, `VAL225_A`, and `NA7402_A`. MD confirms **`STABLE_BINDER`** (`1.621 Å`, `-27.7 kcal/mol`).
- **Gating Gaps (`UNCERTAIN_NEEDS_DATA`):**
  1. **Direct CD38 NADase IC50** on purified human `CD38` (`CHEMBL4660`) testing both L- (`CHEMBL348015`) and D-enantiomers (`CHEMBL357583`), since the D-isomer may resist peptidase/esterase clearance.
  2. **Plasma & hepatocyte stability** to test whether the fluorenylmethyl carbamate (`Fmoc`) hydrolyzes rapidly in vivo.
  3. **hERG (`KCNH2`) and CYP panel** profiling (`0` data currently).