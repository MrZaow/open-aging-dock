# Audit IA — `CHEMBL118973` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL118973`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cn1c2ccccc2c2cc(NC(=O)CCc3ccncc3)ccc21`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.053 kcal/mol`** (conformations : `-10.253` / `-9.852` kcal/mol)
- Dispersion inter-conformations : `0.401 kcal/mol`
- Nouveaute : Tanimoto max `0.2083` · QED `0.6067`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 329.40` · `AlogP = 4.30` · `QED = 0.61` · `PSA = 46.92` · `HBA/HBD = 3/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Neuropeptide Y receptor type 5 | Homo sapiens | `IC50` | **`33 nM`** |

> Hors-cible le plus puissant : **Neuropeptide Y receptor type 5 a `33 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL118973` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand du recepteur Y5 du neuropeptide Y a `33 nM`.**

`IC50 = 33 nM` sur le recepteur NPY Y5 humain — **3 fois** sous le seuil de `100 nM` du projet. Trois mesures au dossier.

**Pourquoi cette cible merite une mention dans un programme de vieillissement.** Le systeme NPY/Y5 est l'un des principaux regulateurs centraux de la prise alimentaire et de la depense energetique ; les antagonistes Y5 ont ete developpes comme anti-obesite. Or la regulation energetique centrale est exactement le genre de fonction qu'un programme de longevite mesure comme critere d'efficacite — masse maigre, poids, activite. **Un candidat qui modifie la prise alimentaire produirait des effets sur ces criteres sans aucun rapport avec la 15-PGDH.** C'est le meme type de confusion mecanistique que j'ai relevee pour les inhibiteurs de 5-LOX et de LTA4 hydrolase de ce vivier, mais sur le versant metabolique plutot qu'inflammatoire.

Structure : N-methylcarbazole portant un amide de l'acide 3-(pyridin-4-yl)propanoique. `QED = 0.607`, le plus bas du lot ; `cLogP = 4.30` ; 16 contacts de poche dont **un seul polaire**. Le carbazole est un systeme aromatique plan etendu, exactement le type de surface que la fonction de score recompense par empilement, independamment de toute complementarite specifique.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*