# Audit IA — `CHEMBL101751` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL101751`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(NCc1ccc(OC(F)(F)F)cc1)Nc1cccc2cnccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.046 kcal/mol`** (conformations : `-10.369` / `-9.723` kcal/mol)
- Dispersion inter-conformations : `0.646 kcal/mol`
- Nouveaute : Tanimoto max `0.1795` · QED `0.7214`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 361.32` · `AlogP = 4.46` · `QED = 0.72` · `PSA = 63.25` · `HBA/HBD = 3/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Transient receptor potential cation channel subfamily V member 1 | Homo sapiens | `Ki` | **`1.3 nM`** |

> Hors-cible le plus puissant : **Transient receptor potential cation channel subfamily V member 1 a `1.3 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL101751` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand TRPV1 a `1.3 nM`.**

`Ki = 1.3 nM` sur le canal TRPV1 humain (recepteur vanilloide) exprime en cellules HEK293. C'est **77 fois** sous le seuil de `100 nM` du projet.

Structure : uree disubstituee reliant une isoquinoline a un 4-(trifluoromethoxy)benzyle. L'uree aryle-aralkyle est le pharmacophore canonique des antagonistes TRPV1 de seconde generation, et la puissance observee est celle d'une serie optimisee.

**Pourquoi cette classe est disqualifiante pour une prevention chronique, independamment du seuil.** Les antagonistes TRPV1 ont connu un echec clinique caracteristique et bien documente : ils provoquent une **hyperthermie** — le TRPV1 participe a la thermoregulation centrale — et ils **abolissent la perception de la chaleur nocive**, exposant les patients a des brulures qu'ils ne sentent pas. Ces deux effets sont des effets a la cible, donc non contournables par optimisation de selectivite. Chez des sujets ages, dont la thermoregulation est deja alteree, une activite TRPV1 a `1.3 nM` est inenvisageable.

Je note que ce candidat affiche **3 contacts polaires sur 15**, au-dessus de la mediane du vivier, et `QED = 0.721` : le mode de liaison propose est plus credible que la moyenne de ce jeu. Cela ne change rien au verdict — mais cela illustre, une fois de plus, que la qualite de la pose et la securite du candidat sont deux informations sans rapport l'une avec l'autre.

Deux mesures seulement au dossier, donc aucun panel : hERG, CYP et cytotoxicite restent inconnus. Pour un compose a `cLogP = 4.46` portant un groupe trifluoromethoxy, ce serait a mesurer si la serie devait etre poursuivie — ce que je ne recommande pas.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*