# Audit IA — `CHEMBL113293` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL113293`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1cccc(N2CCN(CCc3ccccc3)CC2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.764 kcal/mol`** (conformations : `-10.002` / `-9.527` kcal/mol)
- Dispersion inter-conformations : `0.475 kcal/mol`
- Nouveaute : Tanimoto max `0.3281` · QED `0.8315`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 334.38` · `AlogP = 4.07` · `QED = 0.83` · `PSA = 6.48` · `HBA/HBD = 2/0` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`7.5 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `7.5 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL113293` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma a `7.5 nM`.**

`Ki = 7.5 nM` sur le recepteur sigma (membranes de cerveau de cobaye, deplacement de [3H]DTG) — **13 fois** sous le seuil de `100 nM` du projet.

Comme pour les autres entrees sigma de ce vivier, je signale que le **[3H]DTG ne distingue pas sigma-1 de sigma-2** : la valeur est une affinite sigma globale.

**Une relation structure-activite nette a l'interieur du vivier.** Cette molecule et `CHEMBL114477`, auditee dans le lot precedent, sont deux homologues de la meme serie : arylpiperazine portant un 3-(trifluoromethyl)phenyle, N-alkylee par une chaine aralkyle.

| Molecule | Chaine | sigma | Score |
|---|---|---|---|
| `CHEMBL113293` (celle-ci) | phenethyle (2 carbones) | **`7.5 nM`** | `-9.764` |
| `CHEMBL114477` | phenylbutyle (4 carbones) | `5.4 nM` | `-9.852` |

**Deux carbones de difference, un facteur 1.4 sur l'affinite, `0.088 kcal/mol` d'ecart au score.** Les deux sont a rejeter, et le classement les separe de l'epaisseur du trait.

Le vivier compte 9 arylpiperazines. Celles qui ont ete mesurees sur sigma y sont nanomolaires ; les autres n'ont pas ete testees. **C'est le quatrieme fragment de ce vivier dont la pharmacologie hors-cible est entierement predite par le chassis** — apres les coumarines (8 testees, 8 nanomolaires sur MAO-B), les N-benzylpiperidines (3 testees, 3 nanomolaires sur AChE) et les tetrahydropyridines (8 mesurees, 8 dopaminergiques ou sigma).

`QED = 0.832`, `max_tanimoto = 0.3281` — la valeur la plus elevee du lot, donc la molecule la moins `nouvelle` au sens du projet. 15 contacts de poche dont **un seul polaire**.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*