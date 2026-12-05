# Scientific Audit Dossier: cd38_CHEMBL96483 (CHEMBL96483)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL96483` | PubChem `CID 44326552`  
**Chemical Class:** Tetrahydro-beta-carboline-6-carboxylic acid (`1-(naphthalen-1-ylmethyl)`-substituted)  
**Canonical SMILES:** `O=C(O)c1ccc2c(c1)C1CCNC(Cc3cccc4ccccc34)C1N2`  
**InChIKey:** `FPRFIUYLFZQUHW-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL96483` achieves a favorable consensus score on human CD38 (`-10.766 kcal/mol` vs `-10.48 kcal/mol` pearl cutoff), engages catalytic-pocket residues (`Trp125`, `Trp189`, `Glu146`, `Asp155`, `Thr221`, `NA7402_A`; `10` contacts, `3` polar), and holds a `STABLE_BINDER` OpenMM MD trajectory (`1.02 Å` mean RMSD, `-22.61 kcal/mol`; `QED = 0.6617`, `max_tanimoto = 0.1829`). However, live ChEMBL/PubMed audit reveals **only 1 bioactivity record** (`5-HT2B` `-Log KB < 7.5`, non-nM unit, from `CHEMBL1129044` / `PMID 8709108`), **zero** CD38 data, **zero** ADMET/hERG data, **unspecified stereochemistry** (`UHFFFAOYSA-N`, 4 stereoisomers), and `71.9%` structural cousins that are sub-nanomolar **5-HT2B / 5-HT2A / 5-HT2C** ligands (`CHEMBL1202891`, `CHEMBL96753`). Assigned **UNCERTAIN_NEEDS_DATA** pending CD38 enzymatic validation and serotonin receptor/hERG counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL96483`) and PubChem (`CID 44326552`):
- **Formula / MW:** `C23H22N2O2`, `358.44 Da`
- **Lipophilicity / Polarity:** `alogp = 4.02`, `psa = 61.36 Å²`, `aromatic_rings = 3`
- **H-bond / Flexibility:** `HBD = 3`, `HBA = 3`, `Rotatable bonds = 3`, `0` Lipinski Ro5 violations, `QED = 0.66`
- **Stereochemistry:** Racemic/diastereomeric mixture at the tetrahydro-beta-carboline stereocenters (`UHFFFAOYSA-N`, 4 stereoisomers).
- **Structural Alerts:** `0` ChEMBL alerts (`alerts = 0`), `max_phase = null`, `mechanisms = []`.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis
- **Direct ChEMBL Bioactivity (`1` record, `CHEMBL1129044` / `PMID 8709108`, Audia et al., *J. Med. Chem.* 1996):**
  - `5-hydroxytryptamine receptor 2B` (`CHEMBL323`): `-Log KB < 7.5` (rat stomach fundus contractile assay; `KB > 31.6 nM`). Non-nM unit (`-Log KB`), invisible to nM-only filters.
  - **0 CD38 records**, **0 hERG/CYP/safety records**.
- **Close Structural Cousins (`>=70%` Tanimoto in ChEMBL):**
  - `CHEMBL1202891` (`71.9%` similarity): **5-HT2B `-Log KB = 9.75`** (`KB = 0.18 nM`), **5-HT2A `Ki = 3.55 nM`** (`-Log KB = 8.07`), **5-HT2C `Ki = 2.09 nM`**.
  - `CHEMBL96753` (`71.9%` similarity): **5-HT2B `-Log KB = 9.16`** (`KB = 0.69 nM`).
- **Clinical / Geriatric Risk:** While the carboxylic acid on `CHEMBL96483` attenuates 5-HT2B potency (`-Log KB < 7.5`) and reduces passive BBB penetration, decarboxylation or residual 5-HT2A/2B/2C / serotonergic activity and basic secondary amine + naphthalene lipophilicity (`alogp = 4.02`) warrant explicit 5-HT2 and hERG profiling.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.766 kcal/mol`** (`4XJT = -11.315 kcal/mol`, `4XJS = -10.217 kcal/mol`; spread `1.098 kcal/mol`, with `4XJS` slightly above the `-10.48 kcal/mol` cutoff; `AUROC = 0.7128`, `EF10 = 2.46`).
- **Contacts (`10` total, `3` polar):** `ASP155_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, SER193_A, THR221_A, TRP125_A, TRP189_A, VAL185_A` (good coverage of Trp125/Trp189/Thr221/Glu146).
- **MD (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`1.020 Å`**, interaction energy = **`-22.61 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human CD38 enzymatic `IC50`** assay (NAD⁺ hydrolase/cyclase, `0.1–30 µM`).
2. **Human 5-HT2A / 5-HT2B / 5-HT2C radioligand & functional panel** plus **hERG** patch-clamp (`IC50`).
3. **Chiral resolution** of the 4 stereoisomers if CD38 inhibition is confirmed.