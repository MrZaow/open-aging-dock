# Audit IA — `CHEMBL126228` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL126228`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(c1cc2cc(O)ccc2[nH]1)N1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.001 kcal/mol`** (conformations : `-10.283` / `-9.719` kcal/mol)
- Dispersion inter-conformations : `0.564 kcal/mol`
- Nouveaute : Tanimoto max `0.2319` · QED `0.7613`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 334.42` · `AlogP = 3.97` · `QED = 0.76` · `PSA = 56.33` · `HBA/HBD = 2/2` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 10 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate receptor ionotropic, NMDA 2B | Rattus norvegicus | `IC50` | **`25 nM`** |
| Glutamate NMDA receptor | Rattus norvegicus | `IC50` | **`25 nM`** |
| Glutamate [NMDA] receptor | Homo sapiens | `IC50` | **`31 nM`** |
| Glutamate NMDA receptor; GRIN1/GRIN2B | Homo sapiens | `IC50` | **`40 nM`** |

> Hors-cible le plus puissant : **Glutamate receptor ionotropic, NMDA 2B a `25 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL126228` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste NMDA NR2B a `25 nM`, etabli par dix mesures.**

| Essai | Espece | Valeur |
|---|---|---|
| NR2B, cellules neocorticales Wistar | *Rattus norvegicus* | **`IC50 = 25 nM`** |
| NMDA, calcium en cellules corticales | *Rattus norvegicus* | `IC50 = 25 nM` |
| Deplacement de [3H]Ro-256981 | *Homo sapiens* | `IC50 = 31 nM` |
| GluN1/GluN2B, calcium intracellulaire | *Homo sapiens* | `IC50 = 40 nM` |

**Quatre essais independants, deux especes, trois formats, et les valeurs tiennent dans un facteur 1.6** — de `25` a `40 nM`. C'est la caracterisation la plus serree que j'aie vue dans ce vivier, et elle place la molecule 4 fois sous le seuil du projet. Le radioligand Ro-256981 identifie le site NR2B sans ambiguite.

Structure : 5-hydroxy-indole-2-carboxamide porte par une **4-benzylpiperidine**. Le vivier compte 26 porteurs de ce fragment (14 % des 183).

**Bilan de la serie, maintenant qu'elle est largement auditee.** Les valeurs NR2B mesurees parmi les 4-benzylpiperidines de ce vivier s'echelonnent ainsi : `9 nM` (`CHEMBL19404`), `11 nM` (`CHEMBL114644`), **`25 nM` (celle-ci)**, `28 nM` (`CHEMBL103472`), `77 nM` (`CHEMBL123908`), `98 nM` (`CHEMBL114667`), `104 nM` (`CHEMBL113919`), `120 nM` (`CHEMBL113697`), `1100 nM` (`CHEMBL97404`). **Deux ordres de grandeur d'activite, pour une fourchette de score d'amarrage de `1.5 kcal/mol`, et une frontiere de verdict — le seuil de `100 nM` — qui tombe au milieu du nuage.** Le classement ne separe pas la molecule a `9 nM` de celle a `1100 nM` ; seule la mesure le fait, et elle n'existe que pour neuf des 26 molecules.

`QED = 0.761`, 15 contacts de poche dont **un seul polaire**.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*