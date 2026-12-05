# Scientific Audit Dossier: 15pgdh_CHEMBL61952 (CHEMBL61952)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL61952` | PubChem `CID 14459987`  
**Canonical SMILES:** `O=C(Nc1ccc(F)cc1)C1C(=O)N2c3ccccc3Oc3cccc1c32`  
**InChIKey:** `SWKDJILZEIQZET-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
Although `CHEMBL61952` shows strong ensemble docking (`-10.857 kcal/mol` vs. `-9.74 kcal/mol` cutoff) and MD stability (`STABLE_BINDER`, `2.197 Å` RMSD, `-36.27 kcal/mol`) in the 15-PGDH pocket, it is **mechanistically antagonistic to the 15-PGDH longevity target** and carries **two ChEMBL structural alerts**. Verified ChEMBL/PubChem bioactivities establish that `CHEMBL61952` is a cellular **dual Cyclooxygenase (`COX`, Prostaglandin G/H synthase `CHEMBL2095157`, `IC50 = 500 nM`) and 5-Lipoxygenase (`5-LOX`, `CHEMBL312`, `IC50 = 600 nM`) inhibitor** (Document `CHEMBL1125134`, PMID `2113951`). Because 15-PGDH inhibition is intended to *elevate* tissue `PGE2` (Palla et al., *Science* 2021), potent cellular `COX` inhibition (`500 nM`) directly blocks `PGH2/PGE2` biosynthesis while introducing chronic NSAID GI/renal safety liabilities, alongside **`Dundee: beta-keto/anhydride (id=72)`** and **`MLSMR: Dye 11 (id=1052)`** alerts.

---

## 2. Verified Off-Target Pharmacology & Mechanistic Antagonism (`ChEMBL` / `PubChem`)

### 2.1 Direct Cellular Off-Targets (`CHEMBL61952` / `CID 14459987`)
All records from `CHEMBL1125134` (PMID `2113951`, *J. Med. Chem.* 1990, DOI `10.1021/jm00169a035`):
- **Cyclooxygenase / Prostaglandin G/H synthase (`CHEMBL2095157`, `Rattus norvegicus` RBL-1 cells, UniProt `P35355`/`Q63921`, PubChem `AID 160880`):** **`IC50 = 500 nM`** (`pChEMBL = 6.30`).
- **5-Lipoxygenase (`CHEMBL312`, `Rattus norvegicus` RBL-1 cells, UniProt `P12527`, PubChem `AID 6824`):** **`IC50 = 600 nM`** (`pChEMBL = 6.22`).
- **In vivo rat foot edema (`CHEMBL376`, `AID 193937`):** Only `10%` inhibition at `33 mg/kg po`, indicating poor oral PK/exposure.

### 2.2 Close Cousins in `CHEMBL1125134` (>= 75% Tanimoto)
- `CHEMBL293617` (`75.5%` sim): `COX IC50 = 200 nM`, `5-LOX IC50 = 1,300 nM`.
- `CHEMBL62572` (`80.0%` sim): `COX IC50 = 700 nM`, `5-LOX IC50 = 900 nM`.
This confirms that dual `COX/5-LOX` inhibition is an intrinsic property of the `1,2-dihydro-1-oxopyrrolo[3,2,1-kl]phenoxazine-2-carboxamide` scaffold.

### 2.3 Why This Fails Clinical Safety & Longevity Rationale
1. **Pathway self-sabotage:** Blocking `15-PGDH` aims to spare endogenous `PGE2` from catabolism; inhibiting `COX` (`IC50 = 500 nM`) upstream shuts down `PGE2` production at its source.
2. **Chronic COX safety risk:** Chronic systemic `COX-1/COX-2` suppression causes gastrointestinal ulceration/bleeding, renal vasoconstriction, and cardiovascular risk—unacceptable in elderly longevity populations.
3. **Structural & chemical liabilities:** ChEMBL flags **`Dundee: beta-keto/anhydride (id=72)`** (an easily enolizable/epimerizable 1,3-dicarbonyl α-methine stereocenter) and **`MLSMR: Dye 11 (id=1052)`** (redox-active tricyclic phenoxazine chromophore), plus high lipophilicity (`alogp = 4.33`, `TPSA = 58.64 Å²`) with zero hERG/CYP/human 15-PGDH data.

---

## 3. Physicochemical, Docking & MD Summary
- **ChEMBL Properties:** `C21H13FN2O3`, MW `360.34 Da`, `alogp = 4.33`, `HBD = 1`, `HBA = 3`, `TPSA = 58.64 Å²`, `QED = 0.6921` (`0.69`), `max_phase = null` (Catalog).
- **Docking & MD (`9PFL` / `9PFM`):** Consensus **`-10.857 kcal/mol`** (`-11.002` / `-10.712`, `Δ = 0.290 kcal/mol`), `14` contacts / `4` polar (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`; note neither `NAD302_A` nor `SER138`/`TYR151` is in the top-10 list), OpenMM 37 °C MD `STABLE_BINDER` (`2.197 Å` RMSD, `-36.27 kcal/mol`).
- **Rejection Rationale:** Cellular `COX` (`500 nM`) and `5-LOX` (`600 nM`) inhibition directly antagonizes `PGE2` restoration while carrying NSAID toxicity and dual `beta-keto/anhydride` + `Dye 11` alerts.