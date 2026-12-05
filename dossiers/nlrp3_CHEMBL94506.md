# Scientific Audit Dossier: nlrp3_CHEMBL94506 (CHEMBL94506)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL94506` | PubChem `CID 14969597`  
**Canonical SMILES:** `Cc1cc(-c2c(F)cc3c(=O)cc(C)n(C4CC4)c3c2F)cc(C)n1`  
**InChIKey:** `KJHSDGIRRSQGCB-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL94506` is a 1-cyclopropyl-6,8-difluoro-7-(2,6-dimethylpyridin-4-yl)-2-methylquinolin-4(1H)-one that docks cleanly into the human NLRP3 NACHT allosteric pocket (`-9.686 kcal/mol` consensus vs. `-9.24 kcal/mol` cutoff; `Δ = 0.045 kcal/mol` across `7ALV` and `7PZC`, `15` contacts / `3` polar) with low 2D similarity to known NLRP3 actives (`max_tanimoto = 0.2105`, `QED = 0.6831`). However, three critical gaps prevent advancement: (1) its **only** verified experimental record is **`EC50 = 16,000 nM` (`16 µM`) in a HeLa mammalian DNA topoisomerase II DNA-cleavage assay** (PMID `8410993`), from a series whose parent acids (`CHEMBL44657`, `CHEMBL43`) induce Topo II-mediated DNA cleavage (`720–810 nM`) and P388 leukemia cytotoxicity (`300 nM`); (2) **`md_verdict` is `null`** (no 37 °C OpenMM MD validation yet); and (3) high lipophilicity + low polarity (`alogp = 4.60`, `TPSA = 34.89 Å²`, `HBD = 0`) raises unassessed hERG and CNS risks with zero ADMET/NLRP3 data.

---

## 2. Physicochemical Profile & ADMET Risks
Verified from ChEMBL (`CHEMBL94506`):
- **Formula / MW:** `C20H18F2N2O`, `340.37 Da` (`max_phase = null`, Catalog)
- **Lipophilicity / Polarity:** `alogp = 4.60`, `TPSA = 34.89 Å²`, `HBD = 0`, `HBA = 3`, `Rotatable bonds = 2`, `Aromatic rings = 3`, `QED = 0.6831` (`0.68`), Ro5 violations = `0`
- **Structural Alerts:** None flagged in ChEMBL (`0` alerts).
- **ADMET Flags:** `alogp = 4.60` combined with `TPSA = 34.89 Å²` and `0` H-bond donors predicts high passive BBB permeability and elevated **hERG/CYP promiscuity risk**; no experimental hERG (`CHEMBL240`), CYP, or solubility data exist.

---

## 3. Verified Pharmacology & Genotoxicity Series Context (`ChEMBL` & `PubChem`)

### 3.1 Direct Bioactivity Data
- **Human DNA topoisomerase II (`CHEMBL2094255`, `TOP2A` `P11388` / `TOP2B` `Q02880`):** `EC50 = 16,000 nM` (`16 µM`, `pChEMBL = 4.80`) in a HeLa cell DNA-cleavage assay (`CHEMBL1126804`, PubChem `AID 211292`, PMID `8410993`, *J. Med. Chem.* 1993, DOI `10.1021/jm00071a010`).
- **Off-targets < 100 nM:** None verified directly (`1` total ChEMBL measurement); **NLRP3 (`CHEMBL1741208`) activity:** untested (`0` records).

### 3.2 Series Context (`CHEMBL1126804`) & Close Cousin
- **Closest ChEMBL neighbor (>= 70%):** `CHEMBL97638` (`73.1%` sim) was inactive up to `240,000 nM` (`EC50 > 240,000 nM`) in the same Topo II cleavage assay.
- **Parent fluoroquinolone series risk (`CHEMBL1126804`):** Related 3-carboxylic acid derivatives in the same paper—`CHEMBL43` (`Topo II EC50 = 720 nM`) and `CHEMBL44657` (`Topo II EC50 = 810 nM`, `P388 cytotoxicity IC50 = 300 nM` after 1 h exposure)—are potent mammalian Topo II poisons that induce double-strand DNA breaks. Although `CHEMBL94506` lacks the C3-carboxylate and is ~20-fold weaker (`16 µM`), retaining measurable DNA-cleavage activity requires **micronucleus / comet genotoxicity counter-screening** before any chronic aging/inflammaging use.

---

## 4. NLRP3 Docking & MD Status (`7ALV` / `7PZC`)
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-9.686 kcal/mol`** (`7ALV` 2.84 Å: `-9.708`, `7PZC` 3.9 Å: `-9.663`; `Δ = 0.045 kcal/mol`), beating NLRP3's `-9.24 kcal/mol` cutoff (`AUROC = 0.7192`, `EF10 = 1.97`).
- **Pocket Contacts (`15` contacts, `3` polar):** `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, ILE411_A, ILE574_A, LEU413_A, PHE575_A, PHE579_A` — core residues of the `7ALV` (`RM5` / MCC950-class) NACHT binding site.
- **MD Status:** **`null`** — GPU OpenMM 37 °C MD validation has not yet been executed.

---

## 5. Recommended Next Steps
1. Run 37 °C OpenMM MD validation to confirm binding stability (`md_verdict`).
2. Test human NLRP3 inflammasome IL-1β inhibition (e.g., THP-1/BMDM assay) alongside **in vitro micronucleus / γH2AX genotoxicity** and **hERG** counter-screens to clear the `16 µM` Topo II cleavage and `alogp = 4.60` risks.