# Audit IA — `CHEMBL47240` sur `NLRP3`

- **Candidat** : `nlrp3_CHEMBL47240` (`CHEMBL47240`, `MW = 412.53`, `cLogP = 5.02`, `QED = 0.621`)
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage 3D
- Affinité consensus Vina : **`-10.196 kcal/mol`** (`7ALV = -9.753` / `7PZC = -10.639 kcal/mol`), Tanimoto max vs actifs NLRP3 `0.1569`, `10` contacts poche (`2` polaires dont `ARG578_A`).

## 2. Pharmacologie hors-cible vérifiée sur ChEMBL (session live)
Le filtre automatique n'avait pas bloqué cette molécule uniquement parce que le champ `standard_units` est `null` sur ses mesures ChEMBL (alors que l'identifiant identique `CHEMBL611393`, similarité `100 %`, comporte bien les unités `nM`) :
- **Delta-type opioid receptor (`CHEMBL269`)** : `Ki = 2.3 nM` (`pChEMBL = 8.64` sur `CHEMBL611393`)
- **Kappa-type opioid receptor (`CHEMBL3952`)** : `Ki = 36.0 nM` (`pChEMBL = 7.44`)
- **Mu-type opioid receptor (`CHEMBL270`)** : `Ki = 66.0 nM` (`pChEMBL = 7.18`)
- Cousins structuraux (`>= 76 %` Tanimoto, ex. `CHEMBL606795`) : actifs opioïdes jusqu'à `Ki = 0.71 nM`.

## 3. Conclusion
Hors-cible CNS opioïde nanomolaire (< 100 nM sur 3 sous-types) incompatible avec un candidat anti-inflammatoire périphérique de longévité. **Écarté.**
