# Audit IA — `CHEMBL3318661` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318661`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#Cc1cnn(C(=O)NCc2ccc(Oc3ccccc3)cc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.544 kcal/mol`** (conformations : `-10.481` / `-10.607` kcal/mol)
- Dispersion inter-conformations : `0.126 kcal/mol`
- Nouveaute : Tanimoto max `0.2222` · QED `0.8001`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD301_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.052 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 318.34` · `AlogP = 3.30` · `QED = 0.80` · `PSA = 79.94` · `HBA/HBD = 5/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`9.8 nM`** |

> Hors-cible le plus puissant : **Unchecked a `9.8 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318661` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'annotation agregee est inexploitable — la ligne brute ne l'est pas

Le tableau d'activites agrege de ChEMBL donne pour ce compose une seule valeur utilisable : **`Ki = 9.8 nM`**, rattachee a une cible libellee **`Unchecked`**. Telle quelle, cette ligne est invisible pour tout filtre automatique de hors-cible : il n'y a pas de nom de proteine a tester.

J'ai donc recupere la ligne d'activite brute, avec sa description d'essai. La voici :

> *Inhibition of recombinant rat FAAH deltaTM mutant expressed in Escherichia coli using 14C-labeled oleamide as substrate preincubated for 3 hrs followed by substrate addition and measured by TLC based Dixon-plot analysis*

La cible est **l'amide hydrolase des acides gras (`FAAH`)**, mesuree sur la forme recombinante deltaTM du rat avec l'oleamide marquee au carbone 14 comme substrat.

**`9.8 nM` est 10.2 fois sous le seuil de `100 nM` du projet.** La regle `FAIL_KNOWN_OFFTARGET` s'applique — mais elle ne pouvait pas se declencher, puisque l'information necessaire n'etait pas dans le champ que le filtre lit.

### 2. Le detail qui change la lecture : « preincubated for 3 hrs »

La description d'essai precise une **preincubation de trois heures** avant la mesure. C'est la signature methodologique d'un **inhibiteur dependant du temps**, c'est-a-dire covalent ou a liaison lente. On ne preincube pas trois heures pour mesurer un equilibre reversible.

Le chassis le confirme : le `SMILES` est `N#Cc1cnn(C(=O)NCc2ccc(Oc3ccccc3)cc2)c1`, un **N-acylpyrazole**. L'azote du pyrazole est un bon groupe partant, ce qui fait de cet amide un agent **carbamoylant** — exactement le mecanisme par lequel les inhibiteurs de `FAAH` modifient la serine catalytique de l'enzyme.

Consequence, identique a celle que j'ai signalee pour l'`URB597` dans cette meme file : **un score d'amarrage non covalent ne decrit pas ce compose.** La fonction de score evalue une liaison reversible que la molecule ne fait pas, et le risque reel n'est pas l'inertie mais la **modification covalente non selective des serine-hydrolases**.

### 3. Deuxieme inhibiteur de FAAH de la file

Avec l'`URB597` (`BROAD_04563`), cela fait **deux inhibiteurs de `FAAH` parmi les candidats de cette file**, tous deux a mecanisme covalent, tous deux arrivant avec un bon score d'amarrage.

Ce n'est pas un hasard : la `FAAH` et la `15-PGDH` traitent toutes deux des **lipides a longue chaine** et possedent donc des poches hydrophobes allongees de geometrie comparable. Une chimiotheque enrichie en inhibiteurs de `FAAH` produira mecaniquement des faux positifs sur `15-PGDH`.

Pour l'exploitation : un compose qui eleve l'anandamide produit des effets centraux (analgesie, sedation, effets sur l'humeur) qui constituent un facteur de confusion sur n'importe quel critere fonctionnel mesure chez l'animal age.

### 4. Ce que ce cas dit du contre-criblage

C'est le deuxieme cas de cette vague, et au moins le sixieme de la file, ou **l'information disqualifiante existe dans ChEMBL mais pas dans le champ agrege**. Ici elle etait dans `assay_description`, texte libre, accessible dans la meme reponse d'API que la valeur — aucune requete supplementaire n'est necessaire.

Recommandation concrete : quand `target_pref_name` vaut `Unchecked` ou est absent alors qu'une valeur quantifiee existe, **lire `assay_description`** plutot que d'ignorer la ligne. Une recherche de mots-cles sur ce champ aurait attrape ce composé.

### 5. Descripteurs et pose

`cLogP = 3.3`, `TPSA = 79.94 A2`, `MW = 318.3` — le profil physico-chimique le plus equilibre de cette vague, et de loin le moins lipophile des composes bien classes. Pose : `-10.544 kcal/mol`, `16` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.052 A`.

C'est un bon candidat sur tous les criteres calcules. Il est disqualifie par une donnee experimentale que le pipeline n'a pas lue.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de `FAAH` a `Ki = 9.8 nM`, 10.2 fois sous le seuil du projet, selon toute vraisemblance covalent (N-acylpyrazole, preincubation de 3 h). L'annotation ChEMBL agregee donnant la cible comme `Unchecked`, le filtre automatique ne pouvait pas le voir : l'information etait dans la description d'essai.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*