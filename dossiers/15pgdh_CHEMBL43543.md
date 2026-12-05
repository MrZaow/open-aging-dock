# Audit IA — `CHEMBL43543` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL43543` (ChEMBL37 · `Catalog`)
- **SMILES** : `O=C(O)c1ccc(OCCCC2c3ccccc3-c3ccccc32)cc1`
- **InChIKey** : `HXPAIYGJHWKBPW-UHFFFAOYSA-N` · **PubChem CID** : `10427608`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.294 kcal/mol`** (`-10.004` / `-10.585` kcal/mol, dispersion `0.581 kcal/mol`).
- **Contacts de poche** : `15` contacts dont `2` polaires (`ALA140_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A, SER138_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.3051`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C23H20O3` / `344.41` | `344.4` |
| Lipophilie (`ALogP` / `XLogP`) | **`5.36`** (1 violation Ro5) | **`5.2`** |
| `TPSA` / `RotB` | `46.53 A^2` / `6` | `46.5 A^2` / `6` |
| `HBD / HBA` / `QED` | `1 / 2 / 0.61` | `1 / 3` |
| Alertes structurales ChEMBL | **`1` alerte** : `Aliphatic long chain` (Dundee) | — |

La presence d'un acide carboxylique (`-COOH`, `TPSA 46.53 A^2`) favorise une restriction peripherique (limitation du passage BHE), coherente avec une cible musculaire/tissulaire peripherique, mais la fonction fluorene + chaine butoxy (`-OCCCC-`) porte la lipophilie a `ALogP 5.36`.

## 3. Bioactivites et analogues proches (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 10427608`) rattache `CHEMBL43543` (acide `4-[4-(9H-fluoren-9-yl)butoxy]benzoique`) a **PMID `7752189`** (*J Med Chem* 1995, `CHEMBL1128354` — *Fluorenylalkanoic and benzoic acids as novel inhibitors of cell adhesion processes in leukocytes*) :

- Inhibition de l'adhesion des neutrophiles induite par **TNF-alpha** (`CHEMBL372`) : **`IC50 = 15600.0 nM`** (`15.6 uM`, `pChEMBL 4.81`, `AID 91169`).
- Activation des granulocytes polymorphonucleaires (IFN-gamma HUVEC) : **`IC50 = 23200.0 nM`** (`23.2 uM`, `AID 84820`).
- Inhibition de l'adhesion induite par **PAF** : **`IC50 = 36400.0 nM`** (`36.4 uM`, `AID 91168`).
- Cytotoxicite cellulaire (`ADMET`) : **`LD50 = 281.0 uM`** (granulocytes PMN, `AID 160506`) et **`LD50 > 1000.0 uM`** (cellules endotheliales, `AID 67830`).

Les analogues directs de la meme serie — `CHEMBL42505` (`91.7%` sim., chaine pentoxy : `IC50 = 5.2-7.5 uM`, `LD50 = 113 uM` PMN), `CHEMBL43420` (`89.2%` sim., chaine hexoxy : `IC50 = 7.1-11.7 uM`) et `CHEMBL47195` (`88.9%` sim., chaine propoxy : `IC50 = 14.0 uM`) — montrent un profil similaire a faible toxicite endotheliale mais sans activite `<5 uM`.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Aucun hors-cible puissant (`<100 nM`) ni cytotoxicite marquee n'est documente, et la tete acide benzoique s'accorde avec une exposition peripherique. Neanmoins :
1. **Lipophilie elevee (`ALogP 5.36`) et alerte `Aliphatic long chain`** (espaceur flexible `-OCCCC-` a `6` liaisons rotatives) pouvant biaiser le score Vina et reduire la solubilite aqueuse / stabilite metabolique (oxydation CYP sur le fluorene).
2. **Faible ancrage polaire (`2` contacts polaires sur `15`)**, dispersion inter-conformations de `0.581 kcal/mol`, et absence de MD GPU ou de mesure experimentale sur `15-PGDH`.

**Recommandation** : Validation MD explicite et essai enzymatique `15-PGDH`, avec optimisation eventuelle pour abaisser `ALogP < 3.5` (remplacement du fluorene/linker butoxy).