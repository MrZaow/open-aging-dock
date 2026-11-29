# Audit IA — `CHEMBL120127` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120127`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccccc1C(=O)c1ccc(Nc2ccc(F)cc2F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.814 kcal/mol`** (conformations : `-10.848` / `-10.78` kcal/mol)
- Dispersion inter-conformations : `0.068 kcal/mol`
- Nouveaute : Tanimoto max `0.2571` · QED `0.6687`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.619 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 339.34` · `AlogP = 4.95` · `QED = 0.67` · `PSA = 38.33` · `HBA/HBD = 3/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mitogen-activated protein kinase 14 | Mus musculus | `IC50` | **`38000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Mitogen-activated protein kinase 14 a `38000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120127` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Le seul candidat de cette vague sans annotation disqualifiante

ChEMBL, interroge cette session : `2` mesures, et la plus puissante est **`Mitogen-activated protein kinase 14`, `IC50 = 38000 nM`** (Mus musculus) — soit `38 microM`. C'est deux ordres de grandeur au-dessus du seuil de `100 nM` du projet : **cette molecule est essentiellement inactive sur son hors-cible annote.**

Aucune alerte `PAINS`, aucune alerte `Brenk` (catalogues RDKit passes ici). `0` publication PubMed sur l'identifiant.

Dans cette vague de six candidats, c'est le seul qui ne porte ni pharmacologie etablie, ni toxicophore. A ce titre il merite mieux qu'un rejet.

### 2. Mais le dossier est vide, et ce n'est pas la meme chose qu'etre propre

`2` mesures au total, c'est un compose de catalogue qui n'a jamais ete profile. L'absence de hors-cible annote reflete ici l'absence de criblage, pas une selectivite demontree. Je ne peux pas conclure a un profil propre a partir d'un dossier vide — c'est exactement l'erreur que la serie serotoninergique de cette meme file aurait fait commettre si l'on s'etait arrete au score de nouveaute.

### 3. Deux reserves techniques sur la pose

**La dynamique est la plus faible de la vague.** `RMSD` moyen de `2.619 A` a 310 K, contre `0.941` a `1.881 A` pour les cinq autres candidats auditees ici. Le verdict automatique reste `STABLE_BINDER`, mais `2.619 A` traduit un ligand qui bouge notablement dans le site : la pose amarree n'est pas necessairement celle qui est occupee.

**Le score est en partie lipophile.** `cLogP = 4.95`, `TPSA = 38.33 A2`, `2` contacts polaires sur `14`.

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


Avec `cLogP 4.95`, ce candidat est au-dessus de la mediane de lipophilie de la file : une part de son `-10.814 kcal/mol` est un artefact de desolvatation, pas une affinite.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`.** C'est la seule experience qui tranche, et elle n'a jamais ete faite sur ce compose. Le reste est du calcul.
2. **Panel de selectivite large**, precisement parce que le dossier ChEMBL est vide : il faut produire la donnee d'absence, pas la supposer.
3. **Solubilite aqueuse et liaison aux proteines plasmatiques**, imposees par `cLogP 4.95`.

Si le dosage enzymatique donne une activite sous le micromolaire, ce candidat devient le point de depart le plus propre de cette vague. Sinon il tombe, et le cout de l'avoir teste aura ete faible.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Aucune raison de rejeter : le seul hors-cible annote est a `38 microM`, et il n'y a aucune alerte structurale. Aucune raison de promouvoir non plus : `2 mesures` dans ChEMBL ne constituent pas un profil, la dynamique est la plus instable de la vague (`2.619 A`), et le score est en partie porte par la lipophilie. Un dosage enzymatique tranche.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*