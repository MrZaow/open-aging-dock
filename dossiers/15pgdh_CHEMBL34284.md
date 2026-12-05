# Audit IA — `CHEMBL34284` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL34284` (ChEMBL37 · `Catalog`)
- **SMILES** : `O=C(O)CCNC(=O)c1cccc(OCc2ccc3ccccc3c2)c1`
- **InChIKey** : `RCBWGPNOHDHXHM-UHFFFAOYSA-N` · **PubChem CID** : `44281128`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage et dynamique moleculaire (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.107 kcal/mol`** (`-10.410` / `-9.804` kcal/mol, dispersion `0.606 kcal/mol`).
- **Contacts de poche** : `17` contacts dont `4` polaires (`ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`).
- **MD GPU** : **`MARGINAL_BINDER`**, RMSD moyen **`4.011 A`**, energie d'interaction `-37.56 kcal/mol`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C21H19NO4` / `349.39` | `349.4` |
| Lipophilie (`ALogP` / `XLogP`) | `3.62` | `3.4` |
| `TPSA` / `RotB` | `75.63 A^2` / **`7`** | `75.6 A^2` / **`7`** |
| `HBD / HBA` / `QED` | `2 / 3 / 0.68` | `2 / 4` |
| Alertes structurales ChEMBL | **`0`** | — |

## 3. Pharmacologie connue et analogues (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 44281128`) rattache cet acide `3-[[3-(naphtalen-2-ylmethoxy)benzoyl]amino]propanoique` a **PMID `3090264`** (*J Med Chem* 1986, `CHEMBL1123502` — *Synthesis of [[(naphthalenylmethoxy)- and [[(quinolinylmethoxy)phenyl]amino]oxoalkanoic acid esters. A novel series of leukotriene D4 antagonists and 5-lipoxygenase inhibitors*) :

- **5-lipoxygenase (`ALOX5`, `CHEMBL312`, PMN de rat)** : **`50.0%` d'inhibition a `10 uM`** (`AID 7116`).
- **Bronchospasme induit par LTD4 (cobaye, `CHEMBL2094254`)** : `10.0%` d'inhibition a `50 mg/kg` (`AID 78031`).
- **Analogue ester `CHEMBL284824` (`79.6%` sim.)** : `IC50 = 29500 nM` (`29.5 uM`) sur 5-LOX et `<50%` a `10 uM` sur cyclooxygenase (`CHEMBL2095157`).

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Bien que le candidat presente `0` alerte ChEMBL, une tete acide beta-alanine favorable a la restriction peripherique et `4` contacts polaires dont `NAD302_A` et `ASN95_A`, l'element decisif est la dynamique moleculaire :
1. **Instabilite en MD GPU (`MARGINAL_BINDER`, RMSD moyen `4.011 A`)** : la flexibilite de la chaine (`7` liaisons rotatives entre l'ether benzylique et le beta-alaninate) entraine une derive importante du ligand dans la poche.
2. **Faible inhibition 5-LOX (`50%` a `10 uM`)** et absence de donnee experimentale `15-PGDH`.

**Recommandation** : Rigidifier le bras espaceur (`RotB <= 4`) avant tout test ou tester directement l'acide libre en essai `15-PGDH` comme point de depart de serie.