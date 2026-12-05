# Audit IA — `CHEMBL58774` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL58774` (ChEMBL37 · `Catalog`)
- **SMILES** : `FC(F)(F)c1cc(CC[C@H]2OCCN[C@@H]2c2ccccc2)cc(C(F)(F)F)c1`
- **InChIKey** : `SRIOHIXTSHGWLJ-QZTJIDSGSA-N` · **PubChem CID** : `44299829`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage et dynamique moleculaire (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.292 kcal/mol`** (`-9.959` / `-10.625` kcal/mol, dispersion `0.666 kcal/mol`).
- **Contacts de poche** : `12` contacts dont `5` polaires (`ALA140_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, PHE185_A, SER138_A, SER248_A, THR246_A`).
- **MD GPU** : **`MARGINAL_BINDER`**, RMSD moyen **`3.616 A`**, energie d'interaction **`-19.73 kcal/mol`**.
- **Nouveaute** : Tanimoto max `0.1688` vs actifs 15-PGDH connus.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C20H19F6NO` / `403.37` | `403.4` |
| Lipophilie (`ALogP` / `XLogP`) | **`5.39`** (1 violation Ro5) | **`5.1`** |
| `TPSA` / `RotB` | **`21.26 A^2`** / `4` | **`21.3 A^2`** / `4` |
| `HBD / HBA` / `QED` | `1 / 2 / 0.69` | `1 / 8` |
| Alertes structurales ChEMBL | **`0`** | — |

La combinaison d'une lipophilie elevee (`ALogP 5.39`), d'une amine secondaire cyclique (morpholine) et d'une **`TPSA` tres basse (`21.26 A^2`)** confere un fort profil de penetration SNC/tissu adipeux et un risque de liaison non specifique / blocage hERG classique des amines amphiphiles basiques.

## 3. Pharmacologie connue et analogues (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 44299829`) identifie ce derive `(2R,3R)-2-[2-(3,5-bis-trifluoromethylphenyl)ethyl]-3-phenyl-morpholine` dans `CHEMBL1127943` (*Bioorg Med Chem Lett* 1994, DOI `10.1016/S0960-894X(01)80534-5`, *Morpholine-based substance P antagonists: assessment of the 3-point binding model*) :

- **Recepteur humain de la Substance-P / NK1 (`TACR1`, `CHEMBL249`)** : **`IC50 = 1130.0 nM`** (`1.13 uM`, `pChEMBL 5.95`, deplacement `[125I]-Substance P` en cellules CHO, `AID 208274`).
- **Diastereoisomere `CHEMBL292237` (similarite `100%` 2D)** : **`IC50 = 1530.0 nM`** (`1.53 uM`, `pChEMBL 5.82`) sur le recepteur humain Substance-P / NK1 (`CHEMBL249`).

Aucune donnee sur `15-PGDH` ni essai clinique n'est repertorie.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Malgre l'absence d'alerte structurale ChEMBL et `5` contacts polaires en amarrage statique, la convergence de trois signaux defavorables empeche de retenir ce candidat comme hit prioritaire :
1. **Instabilite en dynamique moleculaire GPU** : `MARGINAL_BINDER` avec un RMSD eleve de **`3.616 A`** et une energie d'interaction faible (**`-19.73 kcal/mol`**), refutant la stabilite de la pose statique.
2. **Lipophilie excessive et faible `TPSA` (`ALogP 5.39`, `TPSA 21.26 A^2`)** : profil typiquement SNC/lipophile peu adapte a une cible peripherique (`15-PGDH`) et a risque d'accumulation/hERG.
3. **Activite hors-cible humaine sur le recepteur NK1 (`IC50 = 1.13 uM`)** et absence de donnees experimentales `15-PGDH`.

**Recommandation** : Ne pas prioriser sans analogue polaire (`TPSA > 60 A^2`, `ALogP < 3.5`) ni preuve enzymatique directe sur `15-PGDH`.