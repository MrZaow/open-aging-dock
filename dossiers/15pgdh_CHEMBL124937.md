# Audit IA — `CHEMBL124937` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL124937`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=c1cc(Nc2ccc3ccccc3c2)[nH]c(=O)[nH]1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.375 kcal/mol`** (conformations : `-10.369` / `-10.38` kcal/mol)
- Dispersion inter-conformations : `0.011 kcal/mol`
- Nouveaute : Tanimoto max `0.1493` · QED `0.6529`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 253.26` · `AlogP = 1.96` · `QED = 0.65` · `PSA = 77.75` · `HBA/HBD = 3/3` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 15 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `IC50` | **`1800 nM`** |
| DNA topoisomerase 3 | Bacillus subtilis (strain 168) | `Ki` | **`6800 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `1800 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL124937` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Cas rare dans ce vivier : une molecule reellement contre-criblee, et reellement negative.**

Quinze mesures au dossier ChEMBL, aucune sous le micromolaire. Les deux plus puissantes sont une methionine aminopeptidase de *Rickettsia prowazekii* a `1800 nM` (cible annotee `Unchecked`, identifiee par le descriptif d'essai) et une ADN topoisomerase III de *Bacillus subtilis* a `6800 nM`. **Les treize autres sont des essais antibacteriens, tous negatifs.**

**La difference avec la majorite de ce vivier est importante et merite d'etre dite.** La plupart des candidats classes `propre` le sont faute d'avoir ete testes. Celui-ci a ete passe dans un programme de criblage antibacterien, sur des cibles variees, et n'y a rien montre. Son absence d'activite est une information, pas une lacune. **Le contre-criblage du projet ne fait pas cette distinction : il rend le meme verdict `propre` pour une molecule testee quinze fois et pour une molecule jamais testee.** C'est, de tous les defauts que j'ai releves, celui qui coute le plus cher en candidats perdus plutot qu'en candidats dangereux.

**Descripteurs nettement favorables.** `cLogP = 1.96`, de loin le plus faible des soixante molecules que j'ai auditees dans ce vivier ; `MW = 253.3` ; `max_tanimoto = 0.1493`, donc structurellement eloigne des actifs 15-PGDH connus ; aucune alerte PAINS ; dispersion inter-conformations de `0.011 kcal/mol`, l'un des scores les plus reproductibles du jeu. **Deux contacts polaires**, ce qui est au-dessus de la mediane de ce vivier.

**Un argument structurel en sa faveur, que je pose comme hypothese a verifier.** La molecule est une 6-(naphtylamino)pyrimidine-2,4-dione. Le cycle pyrimidinedione est un heterocycle plan, riche en donneurs et accepteurs de liaison hydrogene, isostere du nicotinamide. Pour une deshydrogenase a NAD+ dont la poche doit reconnaitre precisement ce motif, c'est un point de depart plus rationnel que les amines lipophiles qui dominent le haut du classement. **Je signale que c'est une inference de ma part, fondee sur la topologie et non sur une mesure : rien dans les donnees disponibles ne montre que cette molecule touche la 15-PGDH.**

**Donnee requise, et elle est simple : un dosage enzymatique direct sur la 15-PGDH recombinante.** C'est l'un des deux ou trois candidats de ce vivier pour lesquels je recommanderais de depenser cet essai.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*