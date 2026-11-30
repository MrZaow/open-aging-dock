# Audit IA — `CHEMBL112413` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL112413`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CN(C/C=C/c1ccccc1)C1CCN(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.422 kcal/mol`** (conformations : `-10.531` / `-10.313` kcal/mol)
- Dispersion inter-conformations : `0.218 kcal/mol`
- Nouveaute : Tanimoto max `0.1846` · QED `0.783`
- Contacts de poche : `18` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 436.55` · `AlogP = 4.30` · `QED = 0.78` · `PSA = 6.48` · `HBA/HBD = 2/0` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`2.6 nM`** |
| Serotonin 2 (5-HT2) receptor | Homo sapiens | `Ki` | **`840 nM`** |
| D(2) dopamine receptor | Homo sapiens | `IC50` | **`10000 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `2.6 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL112413` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma a `2.6 nM`.**

| Cible | Valeur |
|---|---|
| Recepteur sigma | `Ki = 2.6 nM` |
| 5-HT2 | `Ki = 840 nM` |
| D2 | `IC50 = 10000 nM` |

`2.6 nM` est **38 fois** sous le seuil de `100 nM` du projet. La selectivite sur 5-HT2 (facteur 323) et sur D2 (facteur 3846) montre qu'il ne s'agit pas d'une liaison aspecifique mais d'une reconnaissance sigma veritable.

Comme pour les autres entrees sigma de ce vivier, je signale que le radioligand employe, le [3H](+)-SKF-10047, ne separe pas sigma-1 de sigma-2 : la valeur est une affinite sigma globale. Cela ne change pas le verdict — les deux sous-types sont centraux — mais une dissociation sigma-1 / sigma-2 serait necessaire pour toute tentative d'optimisation.

Structure : N-methyl-N-cinnamyl-4-aminopiperidine N-benzylee. Les deux amines basiques, le styryle et les deux aromatiques en font un ligand sigma canonique — amine protonable flanquee de deux regions hydrophobes a distance fixe. `QED = 0.783`, 18 contacts de poche dont **un seul polaire**.

Je releve aussi, pour l'exactitude du dossier, que la masse donnee par ChEMBL (`436.55`) est celle de la forme saline enregistree et non celle de la base libre dessinee par le SMILES du candidat. Cela n'a pas d'incidence sur le verdict.

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*