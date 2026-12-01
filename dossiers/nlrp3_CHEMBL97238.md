# Audit IA — `CHEMBL97238` sur `NLRP3`

- **Candidat** : `nlrp3_CHEMBL97238` (`CHEMBL97238`, `MW = 472.37`, `cLogP = 3.62`, `TPSA = 114.14`, `QED = 0.646`)
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage 3D
- Affinité consensus Vina : **`-10.098 kcal/mol`** (`7ALV = -9.923` / `7PZC = -10.272 kcal/mol`), `12` contacts poche (`2` polaires dont `ARG578_A`).

## 2. Risques chimiques & hors-cibles vérifiés sur ChEMBL
1. **Inhibition puissante de la Dihydrofolate réductase (`DHFR`, `CHEMBL4564`)** : `Log 1/C = 8.33` (~`4.7 nM`, unité omise dans le filtre standard `nM`). Son analogue direct à `92.2 %` de similarité **`CHEMBL33697`** inhibe la DHFR à **`Ki = 1.02 nM` (`pChEMBL = 8.99`)** — activité antifolate / cytostatique majeure incompatible avec un usage chronique.
2. **Ogive électrophile covalente (`-S(=O)(=O)F`)** : le fluorure de sulfonyle arylique est un réactif SuFEx irréversible capable de modifier de manière non sélective les résidus tyrosine/lysine et d'induire des faux positifs en essai biochimique.

## 3. Conclusion
Hors-cible cytostatique nanomolaire (`DHFR`) + groupement covalent non spécifique `-SO2F`. **Écarté.**
