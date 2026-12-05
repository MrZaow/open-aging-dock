# Audit IA — `CHEMBL58486` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL58486` (ChEMBL37 · `Catalog`)
- **SMILES** : `Cc1cc(-c2cc(-c3ccccc3)cc(N(C)CC(C)C)n2)ccc1O`
- **InChIKey** : `BFQHXILWHBWRRV-UHFFFAOYSA-N` · **PubChem CID** : `135987662`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.259 kcal/mol`** (`-9.744` sur `9PFL` / `-10.775` sur `9PFM`).
- **Dispersion inter-conformations** : **`1.031 kcal/mol`** (`9PFL` a `-9.744` est juste a la limite du cutoff `-9.74 kcal/mol`).
- **Contacts de poche** : `15` contacts dont **`1` seul contact polaire** (`GLN147_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A, PRO144_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.1918`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C23H26N2O` / `346.47` | `346.5` |
| Lipophilie (`ALogP` / `XLogP`) | **`5.52`** (1 violation Ro5) | **`5.9`** |
| `TPSA` / `RotB` | **`36.36 A^2`** / `5` | **`36.4 A^2`** / `5` |
| `HBD / HBA` / `QED` | `1 / 3 / 0.66` | `1 / 3` |
| Alertes structurales ChEMBL | **`0`** | — |

## 3. Pharmacologie connue : ligand des recepteurs oestrogenes (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json` et cousins) et PubChem (`CID 135987662`) identifie cette `2-amino-4,6-diarylpyridine` dans **PMID `11459665`** (*Bioorg Med Chem Lett* 2001, `CHEMBL1133877` — *2-Amino-4,6-diarylpyridines as novel ligands for the estrogen receptor*) :

- **Recepteur humain des oestrogenes alpha (`ERalpha / ESR1`, `CHEMBL206`)** : **`Ki = 210.0 nM`** (`pChEMBL 6.68`, deplacement `[3H]-17beta-estradiol` par SPA, `AID 70345`).
- **Recepteur humain des oestrogenes beta (`ERbeta / ESR2`, `CHEMBL242`)** : **`Ki = 660.0 nM`** (`pChEMBL 6.18`, `AID 70656`).
- **Analogues de serie** : `CHEMBL59184` (`73.5%` sim., `Ki = 380 nM` ERalpha / `1120 nM` ERbeta) et `CHEMBL59552` (`74.5%` sim., `Ki = 620 nM` ERalpha / `1260 nM` ERbeta).

Aucune activite `15-PGDH` ni essai clinique n'est repertorie.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Trois faiblesses majeures s'opposent a la promotion de ce candidat :
1. **Liaison sub-micromolaire aux recepteurs nucleaires oestrogenes humains (`ERalpha Ki = 210 nM`, `ERbeta Ki = 660 nM`)** : risque de perturbation endocrinienne (prolifération endometriale/mammaire, thrombose, effets hormonaux systemiques) inacceptable sans selectivite massive.
2. **Score d'amarrage probablement tire par la lipophilie (`ALogP 5.52` / `XLogP 5.9`, `TPSA 36.4 A^2`)** avec **`1` seul contact polaire** sur `15` et un ecart inter-conformations de `1.031 kcal/mol` (`9PFL` juste au seuil `-9.744`).
3. **Absence de MD GPU et de donnee enzymatique `15-PGDH`**.

**Recommandation** : Ne pas prioriser sauf demonstration d'activite `15-PGDH` et perte complete d'affinite `ERalpha/ERbeta`.