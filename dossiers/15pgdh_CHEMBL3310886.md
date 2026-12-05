# Audit IA — `CHEMBL3310886` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL3310886` (ChEMBL37 · `Catalog`)
- **SMILES** : `O=C(c1ccccc1O)c1cc(-c2ccccc2)ccc1O`
- **InChIKey** : `WBDOHKCDPBLZOB-UHFFFAOYSA-N` · **PubChem CID** : `118706869`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.089 kcal/mol`** (**`-9.390` sur `9PFL`** / `-10.788` sur `9PFM`).
- **Dispersion inter-conformations** : **`1.398 kcal/mol`** (echec net de la conformation `9PFL` au cutoff `-9.74 kcal/mol`).
- **Contacts de poche** : `12` contacts dont `3` polaires (`GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.2241`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C19H14O3` / `290.32` | `290.3` |
| Lipophilie (`ALogP` / `XLogP`) | `4.00` | `4.7` |
| `TPSA` / `RotB` | `57.53 A^2` / `3` | `57.5 A^2` / `3` |
| `HBD / HBA` / `QED` | `2 / 3 / 0.72` | `2 / 3` |
| Alertes structurales ChEMBL | **`1` alerte** : `Ketone` (MLSMR, benzophenone) | — |

## 3. Pharmacologie connue : inhibiteur GSTA1 humain et cytotoxicite Caco2 (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 118706869`) identifie cette `2,2'-dihydroxybenzophenone` biphenylee dans **PMID `30542530`** (*Medchemcomm* 2018 — *Benzophenone: a ubiquitous scaffold in medicinal chemistry*) et **PMID `25002233`** (*Bioorg Med Chem* 2014, `CHEMBL3352649`) :

- **Glutathion S-transferase A1 humaine (`GSTA1`, `CHEMBL3409`)** : **`IC50 = 180.0 nM`** (`pChEMBL 6.75`, `AID 1956800`, **PMID `30542530`**), ainsi que `IC50 = 1770.0 nM`, **`Ki = 1470.0 nM`** (inhibition competitive, `AID 1182538`, **PMID `25002233`**) et `86.1%` d'inhibition a `25 uM`.
- **Cytotoxicite cellulaire humaine `Caco2` (MTT 48 h, `CHEMBL612558`)** : **`LC50 = 31360.0 nM`** (`31.36 uM`, `AID 1182537`, **PMID `25002233`**).

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

1. **Inhibition sub-micromolaire de `GSTA1` humaine (`IC50 = 180 nM`)** : GSTA1 est une enzyme majeure de detoxification hepatique/cellulaire (conjugaison du glutathion et elimination des peroxydes lipidiques), dont l'inhibition compromet la protection contre le stress oxydatif.
2. **Echafaudage benzophenone promiscueux** (decrit comme "ubiquitous scaffold" dans PMID `30542530`), cytotoxicite Caco2 (`LC50 = 31.4 uM`), et photoreactivite potentielle de l'alerte `Ketone`.
3. **Instabilite conformationnelle en amarrage (`1.398 kcal/mol` d'ecart)** avec `9PFL` a `-9.390 kcal/mol` (sous le cutoff `-9.74`), sans MD GPU ni donnee `15-PGDH`.

**Recommandation** : Ne pas prioriser sans validation MD et remplacement du pont benzophenone.