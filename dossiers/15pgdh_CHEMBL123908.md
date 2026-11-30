# Audit IA — `CHEMBL123908` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123908`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(c1cc2cccc(O)c2[nH]1)N1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.351 kcal/mol`** (conformations : `-10.533` / `-10.168` kcal/mol)
- Dispersion inter-conformations : `0.365 kcal/mol`
- Nouveaute : Tanimoto max `0.2368` · QED `0.7613`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 334.42` · `AlogP = 3.97` · `QED = 0.76` · `PSA = 56.33` · `HBA/HBD = 2/2` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate NMDA receptor; GRIN1/GRIN2B | Homo sapiens | `IC50` | **`77 nM`** |
| Glutamate receptor ionotropic, NMDA 2B | Rattus norvegicus | `IC50` | **`165 nM`** |
| Glutamate [NMDA] receptor | Homo sapiens | `IC50` | **`380 nM`** |

> Hors-cible le plus puissant : **Glutamate NMDA receptor; GRIN1/GRIN2B a `77 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123908` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste NMDA NR2B a `77 nM`.**

| Essai | Espece | Valeur |
|---|---|---|
| GluN1/GluN2B, calcium intracellulaire | *Homo sapiens* | `IC50 = 77 nM` |
| NR2B, cellules neocorticales Wistar | *Rattus norvegicus* | `IC50 = 165 nM` |
| Deplacement de [3H]Ro-256981 | *Homo sapiens* | `IC50 = 380 nM` |

`77 nM` est sous le seuil de `100 nM`, et les trois mesures sont concordantes a un facteur 5 pres sur trois formats differents. Le radioligand Ro-256981 est l'antagoniste NR2B de reference : l'identification du site est sans ambiguite.

Structure : 4-hydroxy-indole-2-carboxamide porte par une **4-benzylpiperidine** — l'un des 26 porteurs de ce fragment dans le vivier (14 % des 183). Elle appartient a la meme sous-serie que `CHEMBL124873`, deja audite par le projet avec le verdict `UNCERTAIN_NEEDS_DATA` et la mention d'un NR2B a `16-39 nM`.

**Point a verser au bilan de la serie.** Le vivier contient desormais, a ma connaissance, au moins neuf molecules de la famille 4-benzylpiperidine dont la valeur NR2B est mesuree, et elles s'echelonnent de `9 nM` a `1100 nM`. Les scores d'amarrage correspondants tiennent dans une fourchette de `1.5 kcal/mol`. **La fonction de score ne separe pas, a l'interieur de cette serie, les molecules dangereuses des molecules acceptables** : seule la mesure le fait, et elle n'existe que pour une partie d'entre elles.

`QED = 0.761`, 14 contacts de poche dont **un seul polaire**.

**Rappel de contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. S'y ajoutent 17 coumarines (dont 8 inhibitrices nanomolaires de la MAO-B, 8 sur 8 testees) et 10 tetrahydropyridines de type MPTP.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*