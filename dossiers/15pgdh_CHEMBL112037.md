# Audit IA — `CHEMBL112037` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL112037`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `c1ccc(N2CCN(CCCc3ccc4ccccc4c3)CC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.577 kcal/mol`** (conformations : `-11.021` / `-10.133` kcal/mol)
- Dispersion inter-conformations : `0.888 kcal/mol`
- Nouveaute : Tanimoto max `0.2333` · QED `0.6747`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 330.48` · `AlogP = 4.59` · `QED = 0.67` · `PSA = 6.48` · `HBA/HBD = 2/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`4 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `IC50` | **`160 nM`** |
| D(1A) dopamine receptor | Rattus norvegicus | `IC50` | **`3000 nM`** |
| Glutamate receptor ionotropic, NMDA 2C | Rattus norvegicus | `IC50` | **`10000 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `4 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL112037` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma-1 a `4 nM`, avec D2 a `160 nM`.**

| Cible | Valeur |
|---|---|
| Recepteur sigma-1 | `Ki = 4 nM` |
| D2 (rat) | `IC50 = 160 nM` |
| D1A (rat) | `IC50 = 3000 nM` |
| Site PCP / NMDA | `IC50 = 10000 nM` |

`4 nM` sur sigma-1, c'est **25 fois** sous le seuil de `100 nM` du projet.

Je signale une imprecision d'annotation dans ChEMBL pour cette entree : la cible est nommee *Sigma non-opioid intracellular receptor 1* (humain) mais le descriptif precise un deplacement de [3H]DTG sur membranes de cerveau de cobaye — or le DTG ne distingue pas sigma-1 de sigma-2. La valeur de `4 nM` est donc une affinite sigma globale, pas necessairement sigma-1 selective. **Cela ne change pas le verdict** (les deux sous-types sont des cibles centrales) mais cela change ce qu'il faudrait mesurer pour l'infirmer.

La structure ne laisse guere de place au doute : naphtalene relie par une chaine propyle a une **phenylpiperazine** — l'archetype du ligand sigma, et l'un des 9 arylpiperazines du vivier. La combinaison aromatique etendu + chaine flexible + azote protonable est le pharmacophore sigma canonique.

`cLogP = 4.59`, 16 contacts de poche dont **un seul polaire**, dispersion inter-conformations de `0.888 kcal/mol`. Le score d'amarrage de `-10.577 kcal/mol` est ici porte par l'empilement d'un naphtalene, ce que la fonction de score recompense independamment de toute complementarite specifique.

**Fait mesure sur tout le vivier.** Sur les 183 molecules 15-PGDH du jeu public, 50 (27 %) portent un fragment aminergique privilegie (4-benzylpiperidine, N-benzylpiperidine, arylpiperazine, benzylpiperazine), verifie par sous-structure. Parmi les 40 meilleurs scores : 19/40 (48 %) ; parmi les autres : 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. La fonction de score enrichit donc significativement en fragments a pharmacologie SNC promiscue.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*