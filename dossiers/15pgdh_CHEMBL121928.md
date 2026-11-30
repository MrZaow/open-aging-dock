# Audit IA — `CHEMBL121928` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL121928`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `OC(c1ccccc1)c1ccc2ccccc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.957 kcal/mol`** (conformations : `-9.917` / `-9.996` kcal/mol)
- Dispersion inter-conformations : `0.079 kcal/mol`
- Nouveaute : Tanimoto max `0.1639` · QED `0.7121`
- Contacts de poche : `12` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 234.30` · `AlogP = 3.92` · `QED = 0.71` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`40000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `40000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL121928` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le plus faible des cinq naphtols du vivier mesures sur la 5-lipoxygenase — et le plus petit.**

| Mesure | Valeur | Essai |
|---|---|---|
| `IC50` | `40000 nM` | 5-lipoxygenase, preparation cytosolique brute |
| Inhibition | `16 %` | Oedeme auriculaire a l'acide arachidonique, souris |

La premiere est micromolaire, la seconde est un pourcentage sans `IC50` : le filtre conclut `propre`, et sur le fond il a raison — mais la seconde mesure est **une donnee in vivo qu'il ne voit pas**, et c'est la troisieme fois que je rencontre l'essai d'oedeme auriculaire dans ce projet sans qu'il soit jamais pris en compte.

**Ce que la serie apprend.** Les cinq naphtols du vivier mesures sur la 5-LOX s'echelonnent ainsi : `CHEMBL122929` (`24 nM`), `CHEMBL123604` (`140 nM`), `CHEMBL123458` (`180 nM`), `CHEMBL122335` (`7200 nM`), et celle-ci (`40000 nM`). **Un facteur 1 667 entre les extremes, pour une fourchette de score d'amarrage de `0.34 kcal/mol`** (`-10.296` a `-9.957`). Le classement est dans le bon ordre — ce qui merite d'etre note — mais l'amplitude n'a aucun rapport : `0.34 kcal/mol` correspondrait a un facteur 1.8, pas 1 667.

**Pourquoi celle-ci est la moins active : une lecture structure-activite coherente.** C'est la seule des cinq ou le groupe reliant les deux aromatiques est un **carbinol** (`-CH(OH)-`) et non un methylene, et surtout la seule ou le phenol libre a disparu — l'hydroxyle est sur le carbone benzylique, pas sur le noyau. Or c'est le phenol naphtalenique qui porte la chelation du fer et la reduction du radical lipidique. **La perte d'activite confirme le mecanisme propose pour la serie, et elle leve du meme coup l'alerte redox sur cette molecule-ci.**

**Elements favorables.** `MW = 234.3`, le plus leger du lot ; `cLogP = 3.92` ; **2 contacts polaires sur 12** ; dispersion inter-conformations de `0.079 kcal/mol`. Aucune alerte PAINS.

**Ce qui empeche un verdict favorable :** deux mesures seulement, aucun panel, et un alcool benzylique secondaire qui est un site de glucuronidation rapide — la molecule risque d'etre eliminee avant d'agir. **Donnees requises : stabilite microsomale, panel de base, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*