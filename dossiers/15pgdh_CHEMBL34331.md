# Audit IA — `CHEMBL34331` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL34331` (ChEMBL37 · `Catalog`)
- **SMILES** : `CC(C)=CCc1cc(C2CC(=O)c3ccc4c(c3O2)C=CC(C)(C)O4)ccc1O`
- **InChIKey** : `NEIURIYDQMKXIG-UHFFFAOYSA-N` · **PubChem CID** : `10340350`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.306 kcal/mol`** (`-10.557` / `-10.054` kcal/mol, dispersion `0.503 kcal/mol`).
- **Contacts de poche** : `13` contacts dont **`1` seul contact polaire** (`ALA140_A, GLN148_A, GLY184_A, LEU139_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, THR246_A, THR247_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.1798`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C25H26O4` / `390.48` | `390.5` |
| Lipophilie (`ALogP` / `XLogP`) | **`5.79`** (1 violation Ro5) | **`5.4`** |
| `TPSA` / `RotB` | `55.76 A^2` / `3` | `55.8 A^2` / `3` |
| `HBD / HBA` / `QED` | `1 / 4 / 0.67` | `1 / 4` |
| Produit naturel / Alertes | `natural_product = 1` (`NP = 2.57`) / **`3` alertes** : `flavanoid` (BMS), `isolated alkene` (Dundee), `Ketone` (MLSMR) | — |

## 3. Bioactivites et analogues proches (ChEMBL / PubChem live)

`CHEMBL34331` correspond au racemate de la **shinflavanone** (`CHEMBL590635`, similarite 2D `100%`).
- **Activites directes de `CHEMBL34331`** (PMID `10360751`, *Bioorg Med Chem Lett* 1999, `CHEMBL1131718`) : inhibition de la formation de lacunes de resorption osseuse par les osteoclastes (`IC50 = 0.7 ug/mL`, ~`1.8 uM` ; `78.1%` a `10 ug/mL`) accompagnee d'une **cytotoxicite directe sur cellules osteoclastiques (`CC50 = 16.8 ug/mL`, ~`43 uM`)**.
- **Activites de l'enantiomere `CHEMBL590635` (Shinflavanone)** :
  - **PTP1B humaine** (`CHEMBL335`) : **`IC50 = 5000.0 nM`** (`5.0 uM`, `pChEMBL 5.30`, `62.6%` d'inhibition a `10 uM`, `CHEMBL4052601`).
  - Antiproliferatif a `10 uM` (MTS 24 h) : `36.5%` (MCF7), `25.0%` (SW480), `16.9%` (HepG2), `11.3%` NO RAW264.7, `1.4x` Nrf2.
- **Analogue `CHEMBL2437376` (`72.7%` sim.)** : cytotoxicite **`IC50 = 9840.0 nM`** (`SW480`) et **`12930.0 nM`** (`MCF7`), `75%` d'inhibition de croissance MCF7 a `10 uM` (`CHEMBL4033705`), `50%` inhibition PTP1B a `10 uM`.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Bien qu'aucun hors-cible `<100 nM` ne soit documente, le profil presente plusieurs faiblesses critiques :
1. **Score potentiellement pilote par la lipophilie (`ALogP 5.79`)** dans une poche hydrophobe avec **`1` seul contact polaire** et sans validation MD.
2. **Polypharmacologie / alerte `flavanoid` (BMS)** : inhibition micromolaire de **PTP1B (`IC50 = 5 uM`)**, cytotoxicite osteoclastique (`CC50 = 16.8 ug/mL`) et cytotoxicite tumorale `~10-13 uM` sur analogue proche.
3. **Absence de stereochimie definie** (SMILES racemique d'un produit naturel prenyles) et aucune donnee sur `15-PGDH`.

**Recommandation** : Evaluer l'enantiomere pur (`SHINFLAVANONE`) en essai enzymatique `15-PGDH` avec contre-criblage PTP1B et viabilite cellulaire.