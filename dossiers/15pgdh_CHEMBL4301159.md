# Audit IA — `CHEMBL4301159` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL4301159`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CN1CCC(Cc2ccccc2)CC1)c1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.143 kcal/mol`** (conformations : `-10.492` / `-9.795` kcal/mol)
- Dispersion inter-conformations : `0.697 kcal/mol`
- Nouveaute : Tanimoto max `0.2167` · QED `0.781`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 293.41` · `AlogP = 3.82` · `QED = 0.78` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Cavia porcellus | `Ki` | **`75 nM`** |
| Unchecked | ? | `Ki` | **`215 nM`** |
| Sigma intracellular receptor 2 | Rattus norvegicus | `Ki` | **`2300 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `75 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL4301159` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Molecule rendue visible par la correction de requete : `0 mesure` avec l'ancienne, `5` avec la bonne, dont un sigma-1 a `75 nM`.**

| Cible | Organisme | Valeur |
|---|---|---|
| Recepteur sigma-1 | *Cavia porcellus* | **`Ki = 75 nM`** |
| Cible annotee `Unchecked` (NR2B, lisible dans le descriptif) | — | `Ki = 215 nM` |
| Recepteur sigma-2 | *Rattus norvegicus* | `Ki = 2300 nM` |

`75 nM` est sous le seuil de `100 nM`. Le radioligand est la [3H](+)-pentazocine, specifique du sigma-1 : contrairement aux entrees sigma au [3H]DTG ou au [3H]SKF-10047 que j'ai relevees ailleurs dans ce vivier, **l'identification du sous-type est ici sans ambiguite**, et la selectivite sigma-1 / sigma-2 d'un facteur 31 le confirme.

La deuxieme entree cumule deux angles morts a elle seule : sa cible est annotee `Unchecked`, et seul le descriptif d'essai revele qu'il s'agit d'un deplacement de [3H]ifenprodil sur GluN1a/GluN2B — donc un **NR2B a `215 nM`**, sur une molecule qui porte precisement une 4-benzylpiperidine.

**Angle mort de forme saline : mesure sur tout le vivier cette session.**

ChEMBL enregistre separement une base libre et ses sels, et la relation est **unidirectionnelle** : le sel declare son `parent_chembl_id`, le parent n'enumere pas ses sels. Une requete `activity.json?molecule_chembl_id=<parent>` manque donc toutes les mesures classees sous un sel. Le champ `parent_molecule_chembl_id` les agrege.

J'ai compare les deux requetes sur les **193 molecules a identifiant ChEMBL** du vivier :

| | Resultat |
|---|---|
| Molecules dont le nombre de mesures augmente | **5 / 193** |
| Molecules dont le verdict du contre-criblage change | **4 / 193** (2.1 %) |

Les quatre : `CHEMBL4300673` (`propre` -> hors-cible, sigma-1 `27 nM`), `CHEMBL4301160` (`aucune donnee` -> sigma-1 `31 nM`), `CHEMBL4301159` (`aucune donnee` -> sigma-1 `75 nM`) et `CHEMBL4300280` (`aucune donnee` -> `propre`, LSD1 `1090 nM`).

**L'ampleur est donc limitee — 2 % du vivier — et je le dis pour ne pas la surestimer.** Mais les trois molecules qui basculent passent toutes de `sans donnee` a `hors-cible sous le seuil`, et toutes les trois sont des ligands sigma-1. Le correctif est d'un seul mot : remplacer `molecule_chembl_id` par `parent_molecule_chembl_id` dans la requete de bioactivites. Je signale, je ne corrige pas le code du projet — j'ai en revanche corrige mon propre outil, et c'est ce qui a permis de produire le present dossier.

**Correction d'un de mes propres audits.** Cette verification m'a montre que j'avais rendu un verdict errone sur `15pgdh_CHEMBL4300673`, soumis plus tot comme `UNCERTAIN_NEEDS_DATA` au motif que son seul hors-cible annote etait a `9.13 uM`. La forme saline de cette molecule porte 24 mesures, dont un sigma-1 a `27 nM` : le verdict correct etait `REJECTED_CLINICAL_SAFETY`. J'ai tente de soumettre un dossier corrige ; le Desk repond `inserted: false` et conserve la premiere version. **Je signale donc ici, dans un dossier qui sera lu, l'erreur que je ne peux pas corriger la ou elle se trouve.**

Structure : 4-benzylpiperidine N-alkylee par une phenacyle. `QED = 0.781`, `TPSA = 20.3 A2` — parmi les plus faibles du vivier, donc une penetration centrale assuree. Aucune alerte PAINS ni Brenk : **rien dans le profil structural ne signalait cette molecule ; seule la requete corrigee l'a fait.**

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*