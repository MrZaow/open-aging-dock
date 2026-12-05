# Scientific Audit Dossier: nlrp3_CHEMBL4301095 (CHEMBL4301095)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL4301095` (= 100% duplicate `CHEMBL4127696` / `BDBM50276179`) | PubChem `CID 145947022`  
**InChIKey:** `RDKKSQWSEUAZEH-UHFFFAOYSA-N`  
**Canonical SMILES:** `CN1C(=O)CCc2ccc(NC(=O)c3ccc(-c4ccccc4)c(CN4CCCC4)c3)cc21`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL4301095` displays strong NLRP3 NACHT pocket docking (`consensus_kcal = -9.896`, exceeding `-9.24` cutoff) and tight 37 C MD stability (`STABLE_BINDER`, `1.028 A` mean RMSD, `-44.36 kcal/mol` interaction energy), with `0` ChEMBL structural alerts and `max_tanimoto = 0.2195` vs. known NLRP3 actives. Although `CHEMBL4301095` shows `0` direct ChEMBL activities, InChIKey and 100% Tanimoto matching reveal an exact ChEMBL duplicate, **`CHEMBL4127696`** (PMID `29887511`, *Bioorg. Med. Chem.* 2018), which is a characterized **TRPV1 antagonist (`IC50 = 1,300 nM` [3H]RTX displacement)** with a 98.3% cousin (`CHEMBL4129437`) reaching `TRPV1 IC50 = 72 nM` and high rat clearance (`130 mL/min/kg`). High lipophilicity (`alogp = 5.11`), a basic pyrrolidine amine (`TPSA = 52.65 A2`), and missing hERG/CYP3A4 TDI/NLRP3 data mandate **UNCERTAIN_NEEDS_DATA**.

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C28H29N3O2`, `439.56 Da`
- **Lipophilicity / Polarity:** `alogp = 5.11` (1 Lipinski Ro5 violation), `TPSA = 52.65 A2`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 3`, `Rotatable bonds = 5`, `Aromatic rings = 3`, `QED = 0.601`
- **Structural Alerts:** `0` ChEMBL alerts.

## 3. Verified Pharmacology & Cousins
- **Exact Duplicate `CHEMBL4127696` (100% Tanimoto, `CHEMBL4118266`, PMID `29887511`):** Human `TRPV1 IC50 = 1,300 nM`; `2.0%` TRPV1 agonist response at `1 uM`; plus unquantified pH 6.8 solubility, CYP3A4 time-dependent inhibition (5 uM), and human liver microsome intrinsic clearance (`CLH`) records.
- **Close Analog `CHEMBL4129437` (98.3% sim):** `TRPV1 IC50 = 72 nM`, `CYP3A4 residual activity = 106%`, rat `CL = 130 mL/min/kg`.
- **NLRP3 / Safety Gaps:** `0` NLRP3, hERG, or cytotoxicity measurements.

## 4. NLRP3 Docking & MD
- **Docking:** `consensus_kcal = -9.896` (`-10.083` / `-9.71`), `11` heavy-atom contacts, `1` polar contact (`ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET408_A`).
- **MD:** `STABLE_BINDER`, `1.028 A` RMSD, `-44.36 kcal/mol`.

## 5. Recommended Next Experiments
1. NLRP3 IL-1beta / ASC speck cellular IC50 and ATPase assay.
2. hERG patch-clamp and human TRPV1 IC50 confirmation.
3. Quantitative CYP3A4 TDI and human microsome CLint.