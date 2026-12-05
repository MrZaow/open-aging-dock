# Scientific Audit Dossier: 15pgdh_CHEMBL42679 (`CHEMBL42679`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL42679` | PubChem `CID 14570041` | Catalog (`max_phase = null`)  
**SMILES:** `O=C1CC(Cc2ccccc2)C(=O)N1OS(=O)(=O)c1ccc2ccccc2c1`  
**InChIKey:** `GYWSTFSOYNDFSY-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL42679` is a 3-benzyl-N-(2-naphthylsulfonyloxy)succinimide (`C21H17NO5S`, `395.44 Da`). Although it scores `-11.000 kcal/mol` by ensemble Vina docking (`9PFL` `-11.278`, `9PFM` `-10.722`), it fails structural-safety, pharmacological, and dynamic stability criteria: (1) it is a documented **covalent/mechanism-based irreversible suicide inactivator of human neutrophil (leukocyte) elastase** (`CHEMBL248`, `Kobs/[I] = 1,580 M⁻¹ s⁻¹`, PMID `2738894`); (2) it carries **three severe ChEMBL structural alerts** including a high-priority reactive `sulfonyl_heteroatom` (`BMS alert_id: 318`, priority 7), `phthalimide` (`Dundee alert_id: 133`, priority 4), and `Hetero_hetero` (`MLSMR alert_id: 1064`, priority 3); and (3) it exhibits unstable **`MARGINAL_BINDER`** behavior in 37 °C OpenMM MD (`RMSD = 3.386 Å`). Chronic preventive aging use of a reactive Lossen-type electrophilic protease-inactivating sulfonyloxysuccinimide is unacceptable.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL42679`):
- **Formula / MW:** `C21H17NO5S`, `395.44 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.08`, `PSA = 80.75 Å²`
- **H-bond / Flexibility:** `HBD = 0`, `HBA = 5`, `Rotatable bonds = 5`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6204` (ChEMBL `0.62`), `NP-likeness = -0.35`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`3` ChEMBL alerts):**
  1. `BMS` **`sulfonyl_heteroatom`** (`alert_id: 318`, priority `7`, SMARTS `[!#6;!#1;!#11;!#19]O(S(=O)(=O)(-[C,c]))`) — flags the chemically reactive `N-O-SO2-Ar` leaving group.
  2. `Dundee` **`phthalimide`** (`alert_id: 133`, priority `4`, SMARTS `[cR,CR]~C(=O)NC(=O)~[cR,CR]`) — cyclic imide electrophilic core.
  3. `MLSMR` **`Hetero_hetero`** (`alert_id: 1064`, priority `3`, SMARTS `*[N,S,O]-&!@[N,S,O][#6]`) — labile `N-O` single bond.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL42679` / `CID 14570041`)
- **Human Neutrophil Elastase (`CHEMBL248`, `Homo sapiens`, UniProt `P08246`):** Mechanism-based covalent inactivation `Kobs/[I] = 1,580.0 M⁻¹ s⁻¹` in assay `CHEMBL705710` / PubChem `AID 99444` (Groutas et al., *J. Med. Chem.* 1989, Document `CHEMBL1124533`, PMID `2738894`).
- **Mechanism of Reactivity:** Upon nucleophilic attack by serine-protease/hydrolase active-site residues on the succinimide carbonyl, the `N-O-SO2-(2-naphthyl)` moiety undergoes Lossen-type rearrangement to an electrophilic isocyanate, causing irreversible covalent modification.
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
Four close structural analogs from the same paper (`CHEMBL1124533`, PMID `2738894`) all exhibit nearly identical covalent human neutrophil elastase inactivation rates:
- `CHEMBL41509` (76.1% sim): `Kobs/[I] = 1,171.0 M⁻¹ s⁻¹`
- `CHEMBL40984` (73.5% sim): `Kobs/[I] = 1,110.0 M⁻¹ s⁻¹`
- `CHEMBL38667` (72.0% sim): `Kobs/[I] = 1,608.0 M⁻¹ s⁻¹`
- `CHEMBL42006` (72.0% sim): `Kobs/[I] = 1,648.0 M⁻¹ s⁻¹`

### 3.3 Clinical & Geriatric Safety Assessment
Reactive `N-(arylsulfonyloxy)succinimides` act as broad serine-hydrolase/protease acylating and isocyanate-generating suicide substrates (`alert_id: 318` priority 7). Nonspecific covalent modification of host proteins, off-target serine proteases (neutrophil elastase `CHEMBL248`), hydrolytic instability, and immunogenicity/haptenization risk preclude chronic geroprotective administration.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-11.000 kcal/mol`** (`9PFL`: `-11.278 kcal/mol`, `9PFM`: `-10.722 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`15` contacts, `1` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`MARGINAL_BINDER`**, high mean ligand RMSD **`3.386 Å`** (mean interaction energy `-35.91 kcal/mol`), indicating conformational drift within the 15-PGDH pocket.

---

## 5. Verdict Justification
**`REJECTED_CLINICAL_SAFETY`**: Irreversible covalent human neutrophil elastase inactivator (`Kobs/[I] = 1,580 M⁻¹ s⁻¹`, PMID `2738894`) with reactive `sulfonyl_heteroatom` (`BMS alert 318`, prio 7), `phthalimide` (`Dundee alert 133`), and `Hetero_hetero` (`MLSMR alert 1064`) liabilities plus `MARGINAL_BINDER` MD stability (`3.386 Å`). Not suitable for progression.
