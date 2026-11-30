# Audit IA — `CHEMBL118943` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL118943`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC1=C2CCc3cc(OCc4cccc(Cl)c4)ccc3N2CCC1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.248 kcal/mol`** (conformations : `-10.471` / `-10.025` kcal/mol)
- Dispersion inter-conformations : `0.446 kcal/mol`
- Nouveaute : Tanimoto max `0.2632` · QED `0.7841`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 353.85` · `AlogP = 4.92` · `QED = 0.78` · `PSA = 29.54` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 3-oxo-5-alpha-steroid 4-dehydrogenase 1 | Homo sapiens | `IC50` | **`93 nM`** |

> Hors-cible le plus puissant : **3-oxo-5-alpha-steroid 4-dehydrogenase 1 a `93 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL118943` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de la 5-alpha-reductase de type 1 a `93 nM` — et quatrieme valeur du vivier a se loger juste sous le seuil.**

`IC50 = 93 nM` sur la 5-alpha-reductase humaine recombinante de type 1 (enzyme `3-oxo-5-alpha-steroid 4-dehydrogenase 1`). La valeur passe sous le seuil de `100 nM` **de 7 %**. C'est la quatrieme fois dans ces lots qu'une mesure se situe a moins de 10 % de la limite — apres `98 nM` (NR2B), `98 nM` (AKR1B1) et `101 nM` (5-HT2). Qu'un seuil binaire tranche aussi souvent dans la marge d'erreur des essais est en soi un resultat sur la regle, et non sur les molecules.

**Ici le verdict ne depend pas du seuil.** La 5-alpha-reductase convertit la testosterone en dihydrotestosterone. Son inhibition chronique est la pharmacologie du finasteride et du dutasteride, avec un profil d'effets connus : baisse de la libido, troubles de l'erection, gynecomastie, et chez le sujet age une **perte de masse musculaire et de densite osseuse**.

Ce dernier point est decisif pour ce programme precis. L'inhibition de la 15-PGDH est poursuivie pour **restaurer la masse et la force musculaires du sujet age** (PMID `33303683`, *Science* 2021). Reduire la signalisation androgenique agit exactement en sens inverse. **Ce n'est pas seulement un effet indesirable : c'est l'annulation de l'effet recherche.** C'est le troisieme conflit mecanistique direct que je releve dans ce projet, apres l'inhibition de c-MET (recepteur de l'HGF, signal d'activation des cellules satellites) et l'inhibition de CDK2 (blocage de la proliferation de ces memes cellules).

Structure : benzoquinolinone tricyclique portant un ether 3-chlorobenzylique — inhibiteur **non steroidien** de la 5-AR, donc sans l'alerte structurale qu'aurait declenchee un 4-azasteroide. `QED = 0.784`, `cLogP = 4.92`.

**Rappel de contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. S'y ajoutent 17 coumarines (dont 8 inhibitrices nanomolaires de la MAO-B, 8 sur 8 testees) et 10 tetrahydropyridines de type MPTP.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*