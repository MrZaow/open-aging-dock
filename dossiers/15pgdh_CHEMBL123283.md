# Audit IA — `CHEMBL123283` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123283`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cc(C)c2ccc(Cc3ccccc3)c(O)c2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-11.095 kcal/mol`** (conformations : `-11.28` / `-10.911` kcal/mol)
- Dispersion inter-conformations : `0.369 kcal/mol`
- Nouveaute : Tanimoto max `0.1846` · QED `0.7061`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.335 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 262.35` · `AlogP = 4.75` · `QED = 0.71` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`62 nM`** |

> Hors-cible le plus puissant : **Polyunsaturated fatty acid 5-lipoxygenase a `62 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123283` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'activite annotee tombe sous le seuil du projet

ChEMBL, interroge cette session, donne une seule activite quantifiee : **`5-lipoxygenase`, `IC50 = 62 nM`** (Rattus norvegicus). C'est sous la barre des `100 nM` que le projet retient comme disqualifiante pour un hors-cible, donc la regle documentee `FAIL_KNOWN_OFFTARGET` s'applique directement.

Mais le vrai probleme n'est pas le seuil. Il est que **cette activite-la, sur cette cible-la, est inexploitable.**

### 2. Le hors-cible et la cible sont sur la meme voie metabolique

`15-PGDH` degrade la `PGE2`. L'inhiber fait monter la `PGE2` tissulaire : c'est tout le mecanisme therapeutique vise.

La `5-lipoxygenase` consomme l'acide arachidonique pour produire les leucotrienes. L'inhiber **detourne le flux d'arachidonate vers la voie COX**, donc fait egalement monter la `PGE2`.

Les deux activites de cette molecule poussent la `PGE2` dans le meme sens, par deux voies differentes. Dans une experience de regeneration musculaire, un resultat positif serait **structurellement ininterpretable** : impossible de dire s'il vient de l'inhibition de `15-PGDH` ou du detournement du flux par la `5-LOX`. Ce n'est pas un effet indesirable peripherique, c'est un facteur de confusion place exactement sur la variable mesuree.

Un controle permettrait de trancher — un inhibiteur de `5-LOX` seul, sans activite `15-PGDH` — mais cela revient a admettre que cette molecule n'est pas un outil de validation de cible.

### 3. Le score d'amarrage est le plus eleve de la file, et c'est suspect

`-11.095 kcal/mol` : **premiere molecule de la file.** Or ses descripteurs, calcules ici, sont ceux d'un corps gras : `cLogP = 4.75`, `TPSA = 20.23 A2`, `MW = 262.4`, un seul donneur de liaison hydrogene, `2` contacts polaires sur `15`.

### Mesure commune : le classement d'amarrage est anti-polaire

Avant d'entrer dans le cas particulier, une mesure faite sur **l'ensemble des 40 molecules de la file d'audit**, descripteurs RDKit calcules pendant cette session, correlation de Spearman entre la qualite d'amarrage (`-consensus_kcal`) et chaque descripteur :

| Variable | rho |
|---|---|
| Surface polaire topologique (`TPSA`) | **`-0.390`** |
| Nombre de contacts polaires dans la pose | **`-0.402`** |
| Lipophilie calculee (`cLogP`) | `+0.249` |
| Nombre total de contacts | `+0.060` |

Deux choses a en tirer, et elles comptent pour interpreter n'importe quel score de cette file :

1. **Le nombre de contacts n'explique rien** (`rho = +0.060`, soit zero). Le classement n'est donc pas porte par la complementarite de forme.
2. **La polarite est penalisee**, deux fois : par la surface polaire de la molecule (`-0.390`) et par le nombre de liaisons polaires effectivement formees dans la pose (`-0.402`). Plus une molecule fait de liaisons hydrogene dans le site, plus son score se degrade.

C'est la signature classique d'une fonction de score qui sous-estime le cout de desolvatation : enfouir une surface apolaire ne coute presque rien au score, enfouir un donneur de liaison hydrogene coute cher en realite et pas assez dans le calcul. `26/40` molecules de la file ont un `cLogP > 4`.

Consequence pratique : **le haut de ce classement selectionne de la graisse, pas de la reconnaissance moleculaire.** Et le candidat que j'ai juge le plus prometteur de toute la file au tour precedent, `AI_PERI_07` (`TPSA = 104.97`), n'arrive qu'en **15e position sur 40** — le classement travaille contre les molecules les plus plausibles.


Ce candidat est l'illustration la plus nette du phenomene : il est premier du classement en etant un naphtol benzyle quasiment sans surface polaire.

### 4. Nouveaute : correcte, mais sans portee

`max Tanimoto = 0.1846` contre les actifs `15-PGDH` connus. Comme pour la serie serotoninergique auditee precedemment, cette nouveaute est mesuree **par rapport a la cible** : une molecule optimisee pour la `5-LOX` est evidemment loin des inhibiteurs de `15-PGDH`. Le filtre est franchi sans que la molecule soit neuve au sens pharmacologique.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Hors-cible `5-LOX` a `62 nM`, sous le seuil du projet, et surtout place sur la meme voie eicosanoide que la cible — ce qui rend tout resultat positif ininterpretable. Le score d'amarrage record s'explique par la lipophilie, pas par la complementarite.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*