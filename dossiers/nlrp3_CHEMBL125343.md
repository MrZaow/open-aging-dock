# Audit IA — `CHEMBL125343` sur `NLRP3`

- **Candidat** : `nlrp3_CHEMBL125343` (`CHEMBL125343`, `MW = 475.65`, `cLogP = 5.19`, `TPSA = 54.45`, `QED = 0.611`)
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage 3D
- Affinité consensus Vina : **`-10.069 kcal/mol`** (`7ALV = -10.273` / `7PZC = -9.865 kcal/mol`), Tanimoto max vs actifs `NLRP3` `0.1667`, `11` contacts poche dont **`ARG578_A`, `ASP662_A`, `SER626_A`, `TYR632_A`** (`2` contacts polaires).
- **MD GPU** : non validée à ce jour.

## 2. Profil chimique & bioactivités ChEMBL
- `0` alerte `PAINS` et `0` alerte `BRENK`. Le groupement sulfonamide est tertiaire (non ionisable, pas de risque classique d'inhibition d'anhydrase carbonique).
- `3` mesures ChEMBL uniquement, toutes très faibles/micromolaires : **Oxytocin receptor (`CHEMBL3996`) `IC50 = 10 000 nM` (`10 µM`)** et **Vasopressin receptor (`CHEMBL2096622`) `IC50 = 100 000 nM` (`100 µM`)**. Aucun cousin ChEMBL `>= 70 %` n'affiche d'activité `< 100 nM`.
- `0` publication directe sur PubMed (`CHEMBL125343`).

## 3. Réserves honnêtes
- Appartient au même châssis sulfonamide spiro-tricyclique que `nlrp3_CHEMBL125406` (lui aussi `UNCERTAIN_NEEDS_DATA`), avec une forte lipophilie (`cLogP = 5.19`, faible `TPSA = 54.45`) posant un risque de faible solubilité aqueuse et d'agrégation colloïdale.
- Validation **MD GPU `310 K` requise** et réduction de lipophilie souhaitable avant de conclure.
