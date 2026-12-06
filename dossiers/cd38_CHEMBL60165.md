# Scientific Audit Dossier: cd38_CHEMBL60165 (CHEMBL60165)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)
**Candidate:** `cd38_CHEMBL60165` (`CHEMBL60165`) | PubChem `CID 44304131`
**SMILES:** `O=C(NC1=NN=CC1)C1C(=O)N2c3ccccc3Cc3cccc1c32`
**InChIKey:** `PNMIMCVHZJJGBT-UHFFFAOYSA-N`
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL60165` is a Catalog tricyclic pyrrolo-acridinone beta-keto-carboxamide that passes the CD38 pearl cutoff (`-10.48 kcal/mol`) only in aggregate (`consensus = -10.639 kcal/mol`), driven by `conf1 = -11.506 kcal/mol` while `conf2 = -9.773 kcal/mol` fails the cutoff (**`1.733 kcal/mol` spread**). Although drug-like by bulk descriptors (`MW = 330.35`, `ALogP = 2.26`, `QED = 0.8146`, `0` Ro5 violations), it carries **`2` ChEMBL structural alerts** (`Dundee: beta-keto/anhydride` and `MLSMR: Dye 11`), inhibits rat **COX (`IC50 = 6,200 nM`)** and **5-LOX (`IC50 = 20,000 nM`)** (`PMID 2113951`), has **`0` ChEMBL cousins >=70%**, **`md_verdict = null`**, and **zero** CD38, hERG, CYP, or human cytotoxicity data. **UNCERTAIN_NEEDS_DATA** is assigned pending CD38 enzymatic validation, MD stability, and reactivity/COX/hERG profiling.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL60165`) and PubChem (`CID 44304131`):
- **Formula / MW:** `C19H14N4O2` / `330.35 Da`
- **Lipophilicity / Polarity:** `ALogP = 2.26` (PubChem `XLogP = 1.6`), `PSA = 74.13 A^2`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 1` (PubChem `2`), `Aromatic rings = 2`
- **Drug-likeness:** `0` Ro5 violations, `QED = 0.81` (input `0.8146`), `NP-likeness = -0.35`
- **Development Status:** Catalog (`max_phase = null`, `0` clinical trials in ClinicalTrials.gov)
- **Structural Alerts (`2`):**
  1. `alert_id: 72` (**Dundee**, priority 4): `beta-keto/anhydride` (`[C,c](=O)[CX4,CR0X3,O][C,c](=O)`) on the enolizable 1,3-dicarbonyl beta-keto-amide core, raising electrophilic/hydrolytic/tautomeric interference concerns.
  2. `alert_id: 1052` (**MLSMR**, priority 3): `Dye 11` (`*=,:[#6]C([#6]=,:*)[#6]=,:*`).

---

## 3. Verified Pharmacology, Off-Target & Literature Profile
Only `2` ChEMBL bioactivity records and `3` PubChem bioassays (`2/3` active) exist, all from Mylari et al. (*J. Med. Chem.* 1990, 33:2019, `CHEMBL1125134`, `PMID 2113951` — *1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity*):
- **Cyclooxygenase / Prostaglandin G/H synthase (`CHEMBL2095157`, rat RBL-1 cells, `AID 160880`):** **`IC50 = 6,200.0 nM`** (`6.2 uM`, `pChEMBL = 5.21`).
- **5-Lipoxygenase / ALOX5 (`CHEMBL312`, rat RBL-1 cells, `AID 6824`):** **`IC50 = 20,000.0 nM`** (`20.0 uM`, `pChEMBL = 4.70`).
- **Close Cousins (`>=70%` ChEMBL):** `0` molecules returned at `>=70%` Tanimoto similarity.
- **Safety / ADMET Gaps:** Zero experimental records for human **hERG (`CHEMBL240`)**, CYP450 enzymes, plasma/microsomal stability, Ames mutagenicity, or human cell cytotoxicity. Chronic COX inhibition in elderly populations carries established GI, renal, and cardiovascular liabilities if potency on human COX-1/2 is sub-micromolar or reaches therapeutic exposure.
- **CD38 Evidence:** `0` ChEMBL/PubChem CD38 records and `0` literature links to CD38.

---

## 4. CD38 Docking & Pocket Engagement
- **AutoDock Vina Consensus:** **`-10.639 kcal/mol`** (`conf1 = -11.506` on `4XJT`, `conf2 = -9.773 kcal/mol` on `4XJS`). The **large `1.733 kcal/mol` conformational divergence** (`conf2` sits `0.707 kcal/mol` worse than the `-10.48 kcal/mol` cutoff) indicates sensitivity to receptor side-chain/cofactor geometry.
- **Pocket Contacts (`7` contacts, `2` polar):** `ASP155_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, SER220_A, SER224_A, THR221_A, TRP125_A, TRP189_A`. Engages canonical NAD+ pocket anchors (`TRP125_A`, `TRP189_A`, `THR221_A`, `GLU146_A`, `ASP155_A`, `NA7402_A`), though with only `2` polar interactions and absent `GLU226_A`.
- **Molecular Dynamics:** Not yet run (`md_verdict = null`).

---

## 5. Recommended Next Experiments
1. Test recombinant human CD38 NAD+ hydrolase/cyclase `IC50` with detergent/DTT controls to exclude beta-keto-amide aggregation or thiol reactivity.
2. Run 37 °C OpenMM MD to evaluate pose retention given the `1.733 kcal/mol` Vina spread.
3. Counter-screen human `COX-1/COX-2`, `hERG`, and HepG2 viability/glutathione adduct formation.