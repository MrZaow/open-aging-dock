# Audit IA — `CHEMBL13745` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL13745`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(Cc1ccccc1)Nc1cccc(NC(=O)c2cc(Cl)cc(Cl)c2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.728 kcal/mol`** (conformations : `-11.115` / `-10.341` kcal/mol)
- Dispersion inter-conformations : `0.774 kcal/mol`
- Nouveaute : Tanimoto max `0.209` · QED `0.6014`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.656 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 399.28` · `AlogP = 5.43` · `QED = 0.60` · `PSA = 58.20` · `HBA/HBD = 2/2` · `RotB = 5` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL13745` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Aucune donnee exploitable : une seule mesure, et elle est exprimee en pourcentage.**

ChEMBL ne contient qu'une entree pour cette molecule : **44 % d'inhibition de l'activite rotamase de la cyclophiline A a 10 uM**. Le champ `standard_units` vaut `%`, donc le contre-criblage — qui ne retient que `IC50`/`Ki`/`Kd`/`EC50` en `nM` — ne la voit pas et conclut `propre`.

**C'est la septieme variete d'angle mort d'unite que je releve dans ce projet**, apres les cibles annotees `Unchecked`, les `ug/mL`, les `mg/kg`, les rapports sans unite, les valeurs censurees (`<10000 nM`) et les `Kd` dont le champ d'unite est vide. Toutes ont la meme consequence : le compose ressort sans alerte.

Sur le fond, 44 % a 10 uM est une activite faible et ne constitue pas en soi une objection de securite. La cyclophiline A est par ailleurs une cible interessante du vieillissement. Mais une seule mesure faible sur une cible unique ne caracterise rien.

**Alerte structurale.** Bis-anilide portant un noyau 3,5-dichlorobenzamide, `cLogP = 5.43` (au-dela de la limite de Lipinski), `QED = 0.601`, 15 contacts de poche dont **un seul polaire**. Les anilides secondaires dihalogenees sont des liants proteiques non specifiques frequents, et la molecule n'a aucune publication PubMed a son nom.

Verdict `UNCERTAIN` : l'absence de donnee n'est pas une absence de risque. **Donnees requises : panel de selectivite de base (hERG, CYP, cytotoxicite), solubilite cinetique, et liaison aux proteines plasmatiques compte tenu du cLogP.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*