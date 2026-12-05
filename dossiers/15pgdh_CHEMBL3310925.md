# Audit IA — `CHEMBL3310925` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL3310925` (ChEMBL37 · `Catalog`)
- **SMILES** : `N#Cc1cccc(Nc2cc3cc(NC(=O)N4CCCC4)ccc3[nH]c2=O)c1`
- **InChIKey** : `BRZWCURSKFUARD-UHFFFAOYSA-N` · **PubChem CID** : `118706901`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.287 kcal/mol`** (`-10.904` sur `9PFL` / **`-9.671` sur `9PFM`**).
- **Dispersion inter-conformations** : **`1.233 kcal/mol`** (conformation 2 juste en dessous du cutoff `-9.74 kcal/mol`).
- **Contacts de poche** : `14` contacts dont `2` polaires (`GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, THR246_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.2317`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C21H19N5O2` / `373.42` | `373.4` |
| Lipophilie (`ALogP` / `XLogP`) | `3.77` | `2.5` |
| `TPSA` / `RotB` | **`101.02 A^2`** / `3` | `97.3 A^2` / `3` |
| `HBD / HBA` / `QED` | `3 / 4 / 0.65` | `3 / 4` |
| Alertes structurales ChEMBL | **`0`** (PAINS/Dundee/BMS/MLSMR propres) | — |

La `TPSA` elevee (`101.02 A^2`) et la presence de `3` donneurs H limitent le passage de la barriere hemato-encephalique, ce qui est favorable pour une action peripherique sur `15-PGDH`, avec `0` alerte structurale et aucune violation Ro5.

## 3. Pharmacologie connue et analogues (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 118706901`) rattache cette 3-anilino-quinolin-2(1H)-one (`N-[3-(3-cyanoanilino)-2-oxo-1H-quinolin-6-yl]pyrrolidine-1-carboxamide`) a **PMID `24856302`** (*Bioorg Med Chem* 2014, `CHEMBL3351983` — *Synthesis and biological evaluation of substituted 3-anilino-quinolin-2(1H)-ones as PDK1 inhibitors*) :

- **PDK1 humaine (`PDPK1`, `CHEMBL2534`)** : inhibition faible de **`30.0%` a `10 uM`** (`AID 1178514`, substrat PDKtide).
- **Analogue proche `CHEMBL3310921` (`74.6%` sim.)** : inhibition de **`40.0%` a `10 uM`** sur `PDK1` (`CHEMBL2534`).

Aucune autre cible, aucune cytotoxicite ni aucun essai clinique ne sont documentes dans ChEMBL ou PubChem.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Le profil chimique est relativement propre (`0` alerte structurale, `TPSA 101 A^2`, faible inhibition PDK1 a `10 uM`, pas d'off-target `<100 nM` connu). Toutefois, le dossier reste insuffisant pour un statut `PROMISING_NOVEL` :
1. **Sensibilite conformationnelle et ancrage polaire modeste** : ecart de **`1.233 kcal/mol`** entre `9PFL` (`-10.904`) et `9PFM` (`-9.671`, hors cutoff `-9.74`), avec seulement **`2` contacts polaires** malgre `7` atomes polaires (`HBD 3 + HBA 4`).
2. **Absence de validation MD GPU et d'essai enzymatique `15-PGDH`**, ainsi qu'un profil kinase large non teste pour un echafaudage quinolone-uree issu de la chimie medicinale des inhibiteurs de kinases.

**Recommandation** : Executer une validation MD GPU sur les deux conformations et tester l'inhibition de `15-PGDH` avec un mini-panel kinases (dont PDK1).