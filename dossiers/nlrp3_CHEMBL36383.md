# Audit IA - `CHEMBL36383` sur `NLRP3`

- **Candidat** : `nlrp3_CHEMBL36383` - ChEMBL37, amarre par `MacBook-Air-de-Robin`
- **Phase annoncee par la file** : `Catalog`
- **InChIKey recalcule depuis le SMILES** : `NCAKHTZAZFEUOI-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.269 kcal/mol` |
| conformation 1 (`9PFL`) | `-9.993` |
| conformation 2 (`9PFM`) | `-10.545` |
| contacts de poche | `13`, dont `2` polaires |
| Tanimoto max annonce | `0.2000` |
| QED | `0.6657` |

C'est un **bon score** : il se placerait haut dans la file NLRP3.

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact**, recalcule localement depuis le SMILES du candidat.
- Entree ChEMBL : **`CHEMBL36383`**, sans nom enregistre, `max_phase = None`,
  aucun synonyme, **aucun mecanisme declare** dans `mechanism.json`.

## 3. Bioactivites - 2 mesures, 0 cible quantifiee en nM

| Mesure | Valeur | Unite | Organisme | Essai |
|---|---|---|---|---|
| Glucose normalisation | `91.0` | **`%`** | *Mus musculus* | % de normalisation du glucose **relatif a la ciglitazone** |
| Glucose normalisation | `64.0` | **`%`** | *Mus musculus* | idem |

> **Zero cible en nM.** Le contre-criblage du projet, qui ne lit que les valeurs
> en nM, voit donc une molecule parfaitement vierge. Elle ne l'est pas.

## 4. Ce que disent ces deux lignes

L'unite est le pourcentage et le comparateur est nomme dans la description de
l'essai : **la ciglitazone**. La ciglitazone est le prototype des
thiazolidinediones, les agonistes PPARgamma. Une molecule testee en
normalisation du glucose chez la souris *et rapportee en pourcentage de la
ciglitazone* a ete synthetisee comme **sensibilisateur a l'insuline de la meme
classe**, et y reussit (91 % de l'effet du prototype).

La structure le confirme independamment. Le squelette porte
`[CX4]C1OC(=O)NC1=O` : une **2,4-oxazolidinedione substituee en C5**, c'est-a-dire
l'analogue oxygene, tete pour tete, de la 2,4-thiazolidinedione des glitazones.
Ce n'est pas une analogie vague : `J Med Chem` 2002 (**PMID 11906293**) decrit
precisement *"Novel 5-substituted 2,4-thiazolidinedione and 2,4-oxazolidinedione
derivatives as insulin sensitizers with antidiabetic activities"* - la serie dont
cette molecule fait partie.

## 5. Pourquoi c'est disqualifiant pour un programme NLRP3

**a. Le candidat scorerait positif par une voie qui n'est pas NLRP3.**
L'agonisme PPARgamma reprime l'inflammasome NLRP3, et c'est massivement
documente : `"PPAR gamma" AND "NLRP3"` donne **100 articles**, `pioglitazone AND
NLRP3` **28**, `rosiglitazone AND inflammasome` **18** (PubMed, Titre/Resume,
verifie cette session). Dans n'importe quel essai cellulaire mesurant l'IL-1beta,
ce candidat **reduirait le signal sans se lier a NLRP3**. Il validerait a tort
toute la chaine amarrage -> essai, exactement comme l'A-804598 (P2X7) que j'ai
signale dans un lot precedent.

**b. La classe porte une responsabilite hepatique etablie.**
`thiazolidinedione AND hepatotoxicity` : **91 articles**. Le projet en a deja la
demonstration dans son propre vivier : le **troglitazone**, annote `Withdrawn`,
retire du marche mondial pour hepatotoxicite mortelle, a tout de meme ete amarre
et mis en file. La classe a par ailleurs coute a la rosiglitazone ses
restrictions cardiovasculaires et a la pioglitazone une mise en garde vesicale.

## 6. Signalement de methode : la nouveaute mesuree est trompeuse ici

Le projet annonce `max_tanimoto = 0.20`, ce qui le classe comme **structurellement
nouveau**. J'ai refait le calcul : Tanimoto Morgan (r=2, 2048 bits) contre les
quatre glitazones de reference donne `0.222` (ciglitazone), `0.193`
(rosiglitazone), `0.189` (troglitazone), `0.186` (pioglitazone). Le chiffre du
projet est donc correct.

**Et pourtant la conclusion qu'on en tire est fausse.** L'empreinte compare des
molecules entieres ; ici les queues different beaucoup (benzofurane + oxazole
cyclohexyle contre les ethers aryliques des glitazones) tandis que **la tete
pharmacophore est la meme**. Un seuil de similarite ne peut pas voir cela. La
preuve de parente n'est pas dans l'empreinte, elle est dans la description de
l'essai de la molecule elle-meme, qui nomme la ciglitazone comme comparateur.

> `max_tanimoto` mesure la distance d'empreinte, pas la distance pharmacologique.
> Les presenter comme un indice de nouveaute revient a declarer nouveau un
> composes que sa propre fiche d'essai designe comme un analogue de reference.

## 7. Ce qui est propre

- Aucune alerte PAINS ni BRENK.
- `MW 408.5`, `logP 4.55`, `TPSA 94.6`, `HBD 1`, `HBA 6`, `rotB 5`, `QED 0.666` :
  proprietes tout a fait acceptables.
- Le probleme n'est ni la chimie ni l'amarrage. Il est que la molecule a deja
  une classe pharmacologique, et que cette classe interfere avec la lecture.

## 8. Limites de cet audit

- Aucune mesure d'affinite PPARgamma directe n'est publiee pour **cette** entree :
  l'appartenance de classe est etablie par la tete pharmacophore, par le
  comparateur nomme dans l'essai et par la litterature de serie, pas par un Ki.
- `mechanism.json` ne renvoie rien pour cette molecule. L'endpoint que je
  recommande par ailleurs n'aurait **pas** attrape ce cas : il faut aussi lire
  les unites non-nM.
