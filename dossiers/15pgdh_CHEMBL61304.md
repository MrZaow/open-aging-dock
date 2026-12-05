# Scientific Audit Dossier: 15pgdh_CHEMBL61304 (CHEMBL61304)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL61304` | PubChem `CID 15729905`  
**Chemical Class:** 1-(5-Fluoro-2-pyrimidinyl)-4-[4-(4-fluoronaphthalen-1-yl)butyl]piperazine  
**Canonical SMILES:** `Fc1cnc(N2CCN(CCCCc3ccc(F)c4ccccc34)CC2)nc1`  
**InChIKey:** `CREVRAFFOUPVBT-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL61304` shows strong computational engagement of 15-PGDH (`consensus = -10.514 kcal/mol` vs `-9.74 kcal/mol` pearl cutoff; `17` contacts, `4` polar; `STABLE_BINDER` OpenMM 37 °C MD with `0.928 Å` mean RMSD and `-49.40 kcal/mol` interaction energy; `QED = 0.6022`, `max_tanimoto = 0.1711`, achiral). However, ChEMBL reveals **only 4 bioactivity records** (`CHEMBL1127947`, *Bioorg. Med. Chem. Lett.* 1994), documenting sub-micromolar **CNS polypharmacology** at **Sigma-1 (`IC50 = 213 nM`)**, **5-HT1A (`IC50 = 414 nM`)**, and **5-HT2A (`IC50 = 590 nM`)** alongside very low polarity (`psa = 32.26 Å²`, high BBB permeability) and an arylpiperazine + butyl-naphthyl motif carrying classic **hERG** risk. With **zero** 15-PGDH or hERG/safety data, **UNCERTAIN_NEEDS_DATA** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL61304`) and PubChem (`CID 15729905`):
- **Formula / MW:** `C22H24F2N4`, `382.46 Da` (achiral, `0` stereocenters)
- **Lipophilicity / Polarity:** `alogp = 4.05`, `psa = 32.26 Å²` (high passive BBB penetration risk), `aromatic_rings = 3`
- **H-bond / Flexibility:** `HBD = 0`, `HBA = 4`, `Rotatable bonds = 6`, `0` Lipinski Ro5 violations, `QED = 0.60`
- **Structural Alerts:** `1` ChEMBL Dundee alert (`Aliphatic long chain` for the C4 butyl linker); `0` PAINS alerts.
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `mechanisms = []`, `0` ChEMBL `>=70%` analogs).

---

## 3. Verified Pharmacology, Off-Target & Series Analysis
- **Direct ChEMBL Bioactivity (`4` records, `CHEMBL1127947`, *Bioorg. Med. Chem. Lett.* 1994, "Synthesis and evaluation of n-substituted 1-(5-fluoro-2-pyrimidinyl)piperazine derivatives as potential anti-ischemic agents"):**
  - **Sigma non-opioid intracellular receptor 1 (`CHEMBL287`):** `IC50 = 213.0 nM`
  - **5-hydroxytryptamine receptor 1A (`CHEMBL273`):** `IC50 = 414.0 nM`
  - **5-hydroxytryptamine receptor 2A (`CHEMBL322`):** `IC50 = 590.0 nM`
  - **Rattus norvegicus (`CHEMBL376`):** `Protection = 100.0%` (in vivo anti-ischemic protection).
- **Translational / Geriatric Liabilities:**
  - Although no `<100 nM` off-targets are recorded, `213–590 nM` affinity across Sigma-1, 5-HT1A, and 5-HT2A combined with `TPSA = 32.26 Å²` creates significant CNS off-target risk in older adults (sedation, hypotension, serotonergic/psychotropic effects).
  - Basic tertiary piperazine amine + `alogp = 4.05` + fluoronaphthalene is a classic **hERG** channel liability motif; **0** hERG, CYP, or 15-PGDH records exist.

---

## 4. 15-PGDH Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.514 kcal/mol`** (`9PFL = -10.823 kcal/mol`, `9PFM = -10.205 kcal/mol`; spread `0.618 kcal/mol`), beating cutoff `-9.74 kcal/mol` (`AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacts (`17` total, `4` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`.
- **MD (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`0.928 Å`**, interaction energy = **`-49.40 kcal/mol`** (high conformational stability).

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** assay (`0.1–30 µM`).
2. **hERG patch-clamp (`IC50`)** and **Sigma-1 / 5-HT1A / 5-HT2A functional selectivity** panel.
3. If active on 15-PGDH, design **polar/peripherally restricted analogs** (increasing `TPSA > 75 Å²` and replacing the basic piperazine/butyl linker) to eliminate CNS and hERG liabilities.