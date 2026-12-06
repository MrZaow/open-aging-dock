# Scientific Audit Dossier: nlrp3_AI_DES_bd4c1782 (`ETP-ISOX-03`)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `ETP-ISOX-03` (`AI_DES_bd4c1782`, de-novo AI analog of `ETP-46464`) | Phase: `AI Design` (`@MrZaow`)  
**SMILES:** `CC(C)(C#N)c1ccc(N2C(=O)OCc3ccc4ccc(-c5c(C)noc5C)cc4c32)cc1`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`ETP-ISOX-03` (`AI_DES_bd4c1782`) is a novel AI-designed small molecule (**`0` hits in ChEMBL at `>=70%` Tanimoto**, **`PubChem CID = 0`**) that clears the NLRP3 pearl affinity cutoff (`-9.24 kcal/mol`) with a Vina consensus score of **`-9.832 kcal/mol`** (`7ALV`: **`-10.154 kcal/mol`**, `7PZC`: **`-9.510 kcal/mol`**), making **`7` contacts (`1` polar)** in the NACHT pocket. Like its series siblings, `ETP-ISOX-03` deletes the pyrido-oxazinone hinge nitrogen of parent `ETP-46464` (`CHEMBL3334621`) and replaces the pendant quinoline with a **`3,5-dimethylisoxazol-4-yl`** ring, introducing an orthogonal biaryl dihedral twist that can improve crystal packing/solubility relative to an all-6-ring biaryl—while introducing a known **BET bromodomain (`BRD4`) acetyl-lysine mimetic pharmacophore** that requires off-target counter-screening. Because **`md_verdict = null` (MD pending)**, `QED = 0.3562` is low, polar contact count is minimal (`1`), and zero experimental data exist, **UNCERTAIN_NEEDS_DATA** is assigned.

---

## 2. Structural Novelty, Physicochemical Profile & Parent Comparison
Verified from ChEMBL similarity search, PubChem SMILES lookup, and `CHEMBL3334621` (`ETP-46464`) reference data:
- **Novelty:** `0` ChEMBL compounds at `>=70%` Tanimoto similarity (`sim70_count = 0`); `PubChem CID = 0` (uncatalogued virtual structure); `max_tanimoto = 0.1698` vs. `164` known NLRP3 actives.
- **Composition:** `33` heavy atoms (`27 C`, `3 N`, `3 O`), `4` aromatic rings (naphthalene core `2` + phenyl `1` + `3,5-dimethylisoxazole` `1`) plus saturated oxazinone ring, `QED = 0.3562` (lowest of the three `ETP-*` designs).
- **De-risking & Off-Target Note vs. `ETP-46464` (`CHEMBL3334621`):** Parent `ETP-46464` (`C30H22N4O2`, `MW = 470.53 Da`, `ALogP = 7.04`, `QED = 0.28`) is a sub-nanomolar/nanomolar PIKK inhibitor (`mTOR IC50 = 0.6 nM`, `ATR = 14.0 nM`, `ATM = 36.0 nM`, `DNA-PKcs = 36.0 nM`). `ETP-ISOX-03` removes both PIKK hinge `sp2` nitrogens via the de-aza naphthoxazinone core and `3,5-dimethylisoxazol-4-yl` substituent. While the ortho-dimethylated isoxazole breaks coplanarity with the naphthalene ring, `3,5-dimethylisoxazole` is a classic **BET bromodomain (`BRD4`) warhead**, warranting epigenetic off-target profiling alongside PIKK kinases.

---

## 3. NLRP3 Pocket Engagement & Computational Status
- **Docking (AutoDock Vina):** Consensus **`-9.832 kcal/mol`** (`7ALV`: `-10.154 kcal/mol`; `7PZC`: `-9.510 kcal/mol`, `Δ = 0.644 kcal/mol`).
- **Pocket Contacts (`7` contacts, `1` polar; mapped across 10 listed residues):** `ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `ASP662_A`, `GLU629_A`, `GLY226_A`, `ILE574_A`, `LEU628_A`, `PHE575_A`. Relies predominantly on hydrophobic packing (`1` polar contact vs. `3` in `ETP-DEAZA-01` and `ETP-OH-02`).
- **Molecular Dynamics:** **`md_verdict = null` (MD pending; no OpenMM RMSD or interaction energy yet).**

---

## 4. Recommended Next Experiments
1. **OpenMM MD simulation** on `7ALV` (`ADP702_A` cofactor) to test whether a pose with only `1` polar contact remains stably anchored in the NACHT pocket.
2. **Synthesis & NLRP3 cellular assay:** Measure IL-1beta/pyroptosis `IC50` in LPS + nigericin THP-1/BMDM macrophages (+/- MCC950) and kinetic aqueous solubility.
3. **Off-target counter-screening:** Evaluate **`mTOR`/`ATR`/`ATM`/`DNA-PKcs`** (confirming loss of `ETP-46464` PIKK activity) and **`BRD4` (BD1/BD2)** to rule out bromodomain off-target binding from the `3,5-dimethylisoxazole` motif.