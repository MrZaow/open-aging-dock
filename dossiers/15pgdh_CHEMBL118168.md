# Audit IA — `CHEMBL118168` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL118168`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1ccc(Nc2[nH]nc3c2CCCC3)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.913 kcal/mol`** (conformations : `-9.859` / `-9.968` kcal/mol)
- Dispersion inter-conformations : `0.109 kcal/mol`
- Nouveaute : Tanimoto max `0.25` · QED `0.8714`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 281.28` · `AlogP = 4.05` · `QED = 0.87` · `PSA = 40.71` · `HBA/HBD = 2/2` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mus musculus | Mus musculus | `IC50` | **`3400 nM`** |
| Dihydroorotate dehydrogenase (quinone), mitochondrial | Homo sapiens | `IC50` | **`6200 nM`** |
| Jurkat | Homo sapiens | `IC50` | **`31200 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Mus musculus a `3400 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL118168` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Inhibiteur faible de la dihydroorotate deshydrogenase — septieme enzyme a cofacteur nucleotidique ou flavinique touchee dans ce vivier.**

| Cible | Valeur |
|---|---|
| Dihydroorotate deshydrogenase (DHODH) humaine | `IC50 = 6200 nM` |
| Reaction lymphocytaire mixte, souris | `IC50 = 3400 nM` |
| Proliferation des cellules Jurkat | `IC50 = 31200 nM` |

Toutes micromolaires : `propre` pour le filtre. **Mais les trois mesures sont coherentes entre elles** — l'activite immunosuppressive en reaction lymphocytaire mixte (`3400 nM`) est du meme ordre que l'inhibition enzymatique, ce qui indique que le mecanisme cellulaire est bien celui-la. Ce n'est pas une touche isolee : c'est une pharmacologie faible mais reelle et attribuee.

**Pourquoi la cible merite d'etre relevee ici.** La DHODH est une **flavoenzyme** de la biosynthese de novo des pyrimidines, couplee a la chaine respiratoire mitochondriale par l'ubiquinone. C'est la cible du leflunomide et du teriflunomide, immunosuppresseurs. Deux consequences pour ce programme : une immunosuppression, meme faible, est mal venue en prevention chronique chez des sujets ages ; et l'inhibition de la DHODH perturbe indirectement la chaine respiratoire, dont la fonction est un critere d'efficacite en biologie du vieillissement.

**Nouvelle instance de la convergence vers les enzymes a cofacteur nucleotidique.** Ce vivier a deja livre des ligands des aldo-ceto-reductases a NADPH (`20` et `98 nM`), des amine oxydases a FAD — huit coumarines inhibitrices de la MAO-B entre `0.9` et `9.8 nM`, plus une cyclopropylamine inactivatrice de la LSD1 —, des tankyrases a NAD+, de la LDHA (testee negative) et de l'ACMSD dans la biosynthese du NAD+. **La 15-PGDH etant une deshydrogenase a NAD+ a repliement de Rossmann, l'amarrage contre sa poche enrichit mecaniquement en liants de sites a cofacteur nucleotidique.** C'est une hypothese verifiable : il suffirait de comparer les poses au sous-site adenine du NAD+.

**Descripteurs excellents.** `QED = 0.871` ; `MW = 281.3` ; `cLogP = 4.05` ; **2 contacts polaires sur 15** ; dispersion inter-conformations de `0.109 kcal/mol`. Aucune alerte PAINS. Structure : N-aryl-4,5,6,7-tetrahydroindazol-3-amine portant un trifluoromethylphenyle.

**Donnees requises : DHODH humaine sur enzyme purifiee avec controle d'ubiquinone, panel immunologique de base, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*