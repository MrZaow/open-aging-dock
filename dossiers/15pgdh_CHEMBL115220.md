# Audit IA — `CHEMBL115220` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115220`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(Cc1ccc2ccccc2c1)Nc1cc(C2CC2)n[nH]1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.32 kcal/mol`** (conformations : `-10.582` / `-10.057` kcal/mol)
- Dispersion inter-conformations : `0.525 kcal/mol`
- Nouveaute : Tanimoto max `0.1831` · QED `0.771`
- Contacts de poche : `12` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.031 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 291.35` · `AlogP = 3.62` · `QED = 0.77` · `PSA = 57.78` · `HBA/HBD = 2/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 66 mesures ChEMBL, 43 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cyclin-dependent kinase 2/cyclin A | Homo sapiens | `IC50` | **`37 nM`** |
| Cyclin-dependent kinase 2 | Homo sapiens | `IC50` | **`37 nM`** |
| HCT-116 | Homo sapiens | `IC50` | **`73 nM`** |
| Cyclin-dependent kinase 2/cyclin E | Homo sapiens | `IC50` | **`92 nM`** |
| Cyclin-dependent kinase 5/CDK5 activator 1 | Homo sapiens | `IC50` | **`114 nM`** |
| Cyclin-dependent kinase 5 | Homo sapiens | `IC50` | **`114 nM`** |
| HT-29 | Homo sapiens | `IC50` | **`170 nM`** |
| Cyclin-dependent kinase 1/cyclin B | Homo sapiens | `IC50` | **`270 nM`** |
| Cyclin-dependent kinase 1 | Homo sapiens | `IC50` | **`279 nM`** |
| A2780 | Homo sapiens | `IC50` | **`286 nM`** |
| DU-145 | Homo sapiens | `IC50` | **`651 nM`** |
| Cyclin-dependent kinase 4/cyclin D1 | Homo sapiens | `IC50` | **`10000 nM`** |

*(+ 31 autres cibles moins puissantes)*

> Hors-cible le plus puissant : **Cyclin-dependent kinase 2/cyclin A a `37 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115220` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Un inhibiteur de CDK2 bien profile

ChEMBL, interroge cette session : **`66` mesures d'activite**, de loin le dossier le plus fourni de cette file. La plus puissante : **`Cyclin-dependent kinase 2/cyclin A`, `IC50 = 37 nM`** (Homo sapiens).

`37 nM` est sous le seuil de `100 nM` du projet : la regle `FAIL_KNOWN_OFFTARGET` s'applique. Ce n'est pas un compose de catalogue anonyme, c'est un **inhibiteur de kinase dependante des cyclines caracterise**, actif en cellules (`HCT-116`, `IC50 = 73 nM`).

### 2. Le mecanisme s'oppose frontalement a la regeneration musculaire

C'est le motif principal du rejet, et il est specifique a ce projet.

`CDK2`, associee aux cyclines E et A, commande le passage de la phase G1 a la phase S : **c'est l'interrupteur de l'entree en division cellulaire.**

Or la regeneration du muscle squelettique repose entierement sur une etape proliferative : les cellules satellites quiescentes doivent **sortir de quiescence, proliferer en myoblastes, puis fusionner**. Supprimer l'entree en phase S supprime cette expansion.

Administrer un inhibiteur de `CDK2` a `37 nM` dans le but de restaurer la masse musculaire revient donc a **bloquer precisement l'etape que l'on cherche a stimuler**. S'y ajoute, pour une administration chronique chez le sujet age, la toxicite attendue de tout antiproliferatif sur les tissus a renouvellement rapide : moelle osseuse, epithelium digestif, peau.

C'est le quatrieme compose de cette file dont la pharmacologie connue travaille contre l'objectif therapeutique, apres le `pexidartinib` (deplete les macrophages requis pour la reparation), l'`efatutazone` (oriente les progeniteurs vers l'adipogenese) et l'`EVP4593` (inhibe l'entree capacitive du calcium, dont la perte cause une myopathie).

### 3. Troisieme inhibiteur de kinase repere en haut de cette file

Avec `GSK2606414` (PERK) et `PIM-1-Inhibitor-2`, cela fait **trois inhibiteurs de kinases** identifies parmi les candidats les mieux classes.

J'avais avance l'hypothese que le site de `15-PGDH`, qui loge le cofacteur nucleotidique `NAD`, enrichit mecaniquement le classement en inhibiteurs competitifs de l'ATP — optimises, eux, pour reconnaitre une adenine. Trois cas ne demontrent pas une tendance, mais ils justifient la verification : **compter les motifs charniere connus (2-aminopyrimidine, aminopyridine, quinazoline, pyrrolopyrimidine) en fonction du rang**. Si l'enrichissement est reel, le filtre correspondant est trivial a poser en amont du criblage.

### 4. Descripteurs et pose

`cLogP = 3.62`, `TPSA = 57.78 A2`, `MW = 291.4`. Pose : `-10.32 kcal/mol`, `12` contacts dont `3` polaires, dynamique `STABLE_BINDER` a `RMSD 1.031 A` — la plus stable de cette vague. `max Tanimoto = 0.1831`.

La qualite de la pose n'est pas en cause. L'identite de la molecule l'est.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de `CDK2` a `37 nM`, sous le seuil du projet, documente par `66` mesures. Le blocage de l'entree en phase S supprime l'expansion des cellules satellites, c'est-a-dire l'etape meme de la regeneration musculaire visee.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*