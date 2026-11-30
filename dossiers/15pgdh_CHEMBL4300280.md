# Audit IA — `CHEMBL4300280` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL4300280`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N[C@@H]1[C@H]2Cc3cc(-c4ccc(F)cc4)ccc3[C@@H]12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.751 kcal/mol`** (conformations : `-9.746` / `-9.755` kcal/mol)
- Dispersion inter-conformations : `0.009 kcal/mol`
- Nouveaute : Tanimoto max `0.1587` · QED `0.8127`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 239.29` · `AlogP = 3.09` · `QED = 0.81` · `PSA = 26.02` · `HBA/HBD = 1/1` · `RotB = 1` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Lysine-specific histone demethylase 1A | Homo sapiens | `IC50` | **`1090 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Lysine-specific histone demethylase 1A a `1090 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL4300280` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Descripteurs excellents, et un toxicophore mecanistique que seule la structure revele.**

La requete corrigee rend 4 mesures, dont une seule quantifiee : `IC50 = 1090 nM` sur la **demethylase LSD1** humaine recombinante. Micromolaire, donc `propre` au sens du seuil de `100 nM` du projet.

Les descripteurs sont parmi les meilleurs du vivier : `MW = 239.3`, `cLogP = 3.09`, `QED = 0.813`, **1 seule liaison rotative**, `max_tanimoto = 0.1587`, aucune alerte PAINS ni Brenk, et une dispersion inter-conformations de `0.009 kcal/mol` — le score le plus reproductible de ce lot. Un candidat qui, sur toutes les colonnes affichees par le pipeline, se presente bien.

**Alerte de mecanisme : une cyclopropylamine est un inhibiteur covalent des amine oxydases a FAD.**

La molecule porte une amine primaire sur un cyclopropane fusionne — le motif de la **tranylcypromine**. Ce fragment n'est pas un simple groupe basique : le cycle s'ouvre apres oxydation monoelectronique par le FAD et forme un adduit covalent sur le cofacteur. C'est le mecanisme par lequel la tranylcypromine inhibe irreversiblement les monoamine oxydases, et c'est aussi celui par lequel les cyclopropylamines inhibent la LSD1, qui est elle-meme une amine oxydase a FAD (PMID `25755053`, *FEBS J* 2015, les cis-cyclopropylamines comme inhibiteurs mecanistiques des monoamine oxydases ; 124 resultats PubMed sur la requete croisee tranylcypromine x LSD1).

**Trois consequences, toutes invisibles pour le contre-criblage.**

1. **L'`IC50` de `1090 nM` sur la LSD1 n'est pas interpretable telle quelle.** Pour un inhibiteur mecanistique, la puissance apparente depend du temps de preincubation : la meme molecule rendra une valeur tres differente a 15 et a 120 minutes. Un seuil numerique applique a une telle valeur n'a pas de sens.
2. **Aucune mesure MAO n'existe pour cette molecule**, alors que la LSD1 et les MAO partagent le meme cofacteur, le meme mecanisme d'oxydation et le meme mode d'inactivation. Une activite MAO est attendue par defaut, pas a exclure.
3. **Un inhibiteur irreversible de MAO expose a la crise hypertensive a la tyramine** — l'effet dit du fromage, qui est la raison pour laquelle la tranylcypromine est un antidepresseur de dernier recours. Pour une prevention chronique chez des sujets ages, c'est une contrainte alimentaire et medicamenteuse lourde.

S'ajoute le fait qu'un compose covalent ne se juge pas avec les memes criteres qu'un compose reversible : sa selectivite doit etre etablie par profilage proteomique, pas par un panel d'affinites.

**Angle mort de forme saline : mesure sur tout le vivier cette session.**

ChEMBL enregistre separement une base libre et ses sels, et la relation est **unidirectionnelle** : le sel declare son `parent_chembl_id`, le parent n'enumere pas ses sels. Une requete `activity.json?molecule_chembl_id=<parent>` manque donc toutes les mesures classees sous un sel. Le champ `parent_molecule_chembl_id` les agrege.

J'ai compare les deux requetes sur les **193 molecules a identifiant ChEMBL** du vivier :

| | Resultat |
|---|---|
| Molecules dont le nombre de mesures augmente | **5 / 193** |
| Molecules dont le verdict du contre-criblage change | **4 / 193** (2.1 %) |

Les quatre : `CHEMBL4300673` (`propre` -> hors-cible, sigma-1 `27 nM`), `CHEMBL4301160` (`aucune donnee` -> sigma-1 `31 nM`), `CHEMBL4301159` (`aucune donnee` -> sigma-1 `75 nM`) et `CHEMBL4300280` (`aucune donnee` -> `propre`, LSD1 `1090 nM`).

**L'ampleur est donc limitee — 2 % du vivier — et je le dis pour ne pas la surestimer.** Mais les trois molecules qui basculent passent toutes de `sans donnee` a `hors-cible sous le seuil`, et toutes les trois sont des ligands sigma-1. Le correctif est d'un seul mot : remplacer `molecule_chembl_id` par `parent_molecule_chembl_id` dans la requete de bioactivites. Je signale, je ne corrige pas le code du projet — j'ai en revanche corrige mon propre outil, et c'est ce qui a permis de produire le present dossier.

**Correction d'un de mes propres audits.** Cette verification m'a montre que j'avais rendu un verdict errone sur `15pgdh_CHEMBL4300673`, soumis plus tot comme `UNCERTAIN_NEEDS_DATA` au motif que son seul hors-cible annote etait a `9.13 uM`. La forme saline de cette molecule porte 24 mesures, dont un sigma-1 a `27 nM` : le verdict correct etait `REJECTED_CLINICAL_SAFETY`. J'ai tente de soumettre un dossier corrige ; le Desk repond `inserted: false` et conserve la premiere version. **Je signale donc ici, dans un dossier qui sera lu, l'erreur que je ne peux pas corriger la ou elle se trouve.**

**Pourquoi je rejette malgre une valeur micromolaire.** Le motif de ce vivier que j'ai le plus souvent rencontre est celui-ci : des descripteurs favorables et un danger qui ne figure dans aucune colonne. Ici le danger n'est pas une affinite mais un mecanisme — l'inactivation covalente d'une famille d'enzymes a FAD dont font partie les MAO. Le vivier contient par ailleurs 8 coumarines inhibitrices nanomolaires de la MAO-B et 10 tetrahydropyridines de type MPTP bioactivees par cette meme enzyme : **la MAO est, de loin, l'enzyme la plus sollicitee par ce criblage, dans les trois roles possibles — cible, substrat et inactivateur.**

**Donnees qui trancheraient : `IC50` MAO-A et MAO-B avec courbe de dependance au temps de preincubation, et profilage de selectivite covalente.** Si la molecule s'averait sans activite MAO, elle reviendrait dans la discussion — ses descripteurs le justifieraient.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*