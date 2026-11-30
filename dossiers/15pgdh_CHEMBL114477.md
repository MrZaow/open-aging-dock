# Audit IA — `CHEMBL114477` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL114477`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1cccc(N2CCN(CCCCc3ccccc3)CC2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.852 kcal/mol`** (conformations : `-9.747` / `-9.957` kcal/mol)
- Dispersion inter-conformations : `0.210 kcal/mol`
- Nouveaute : Tanimoto max `0.3134` · QED `0.678`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 362.44` · `AlogP = 4.85` · `QED = 0.68` · `PSA = 6.48` · `HBA/HBD = 2/0` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`5.4 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `5.4 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL114477` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma a `5.4 nM`.**

`Ki = 5.4 nM` sur le recepteur sigma (membranes de cerveau de cobaye, deplacement de [3H]DTG) — **18 fois** sous le seuil de `100 nM` du projet. Unique mesure au dossier.

Comme pour les autres entrees sigma de ce vivier, je signale que le radioligand employe, le **[3H]DTG, ne distingue pas sigma-1 de sigma-2** : la valeur est une affinite sigma globale. Cela ne change pas le verdict — les deux sous-types sont centraux — mais cela determine ce qu'il faudrait mesurer pour l'infirmer.

Structure : **arylpiperazine** portant un 3-(trifluoromethyl)phenyle, N-alkylee par une chaine phenylbutyle. C'est le pharmacophore sigma canonique dans sa forme la plus pure : azote protonable encadre par deux regions hydrophobes a distance fixe. Le vivier compte 9 arylpiperazines ; celle-ci est la plus depouillee, et elle est a `5.4 nM`. **Comme pour les coumarines, les tetrahydropyridines et les benzylpiperidines de ce vivier, la puissance est portee par le chassis et non par les substituants.**

Aucun panel n'existe : hERG, CYP, cytotoxicite et selectivite sigma-1/sigma-2 sont tous inconnus. Pour un compose a `cLogP = 4.85` portant deux azotes basiques, le hERG serait a mesurer en priorite si la serie devait etre poursuivie — ce que je ne recommande pas.

`max_tanimoto = 0.3134` ; 17 contacts de poche dont **un seul polaire**.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*