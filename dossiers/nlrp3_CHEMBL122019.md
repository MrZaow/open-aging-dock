# Audit IA — `CHEMBL122019` sur `NLRP3`

- **Candidat** : `nlrp3_CHEMBL122019` (`CHEMBL122019`, `MW = 443.47`, `cLogP = 4.61`, `TPSA = 48.57`, `QED = 0.626`)
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage 3D
- Affinité consensus Vina : **`-10.082 kcal/mol`** (`7ALV = -10.511` / `7PZC = -9.654 kcal/mol`), `15` contacts poche (`4` polaires dont `ARG351_A`, `ARG578_A`, `GLU629_A`).

## 2. Pharmacologie hors-cible vérifiée sur ChEMBL
- **Substance-K receptor / NK2 (`CHEMBL4554`, *Rattus norvegicus*)** : **`Ki = 6.31 nM` (`pChEMBL = 8.20`)**, soit près de `16` fois sous le seuil critique de `100 nM`.
- Toute la série proche (`CHEMBL122169` `82.0 %` -> `3.98 nM`; `CHEMBL124208` `79.4 %` -> `1.26 nM`; `CHEMBL339311` -> `7.94 nM`) est dédiée au récepteur tachykinine NK2 avec passage BHE (`TPSA = 48.6`).

## 3. Conclusion
Pharmacologie hors-cible primaire à `6,31 nM` sur NK2 incompatible avec un candidat sélectif `NLRP3`. **Écarté.**
