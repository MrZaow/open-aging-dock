# Audit IA — `tiplaxtinin` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_04391` · BroadHub `BROAD_04391`
- **Molecule** : `tiplaxtinin` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `ODXQFEWQSHNQNI-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.078 kcal/mol`** (`-10.439` / `-9.717`)
- Dispersion inter-conformations : `0.722 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2105` · QED `0.3172`
- Contacts de poche : `13` dont `3` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL325441`** (TIPLASININ, **`max_phase = 2.0`**)

## 3. Bioactivites — 108 mesures, 5 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL325441`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | *?* | `Potency` | **`1 nM`** |
| NON-PROTEIN TARGET | *?* | `Potency` | **`2.4 nM`** |
| Plasminogen activator inhibitor 1 | *Rattus norvegicus* | `Kd` | `480 nM` |
| Plasminogen activator inhibitor 1 | *Homo sapiens* | `IC50` | `2700 nM` |
| Tyrosine-protein kinase Yes | *Homo sapiens* | `Potency` | `43432 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 5 quantifiees. La plus puissante : Unchecked a **`1 nM`**.

## 4. Analyse

**Inhibiteur de PAI-1, et une pharmacologie entierement portee par des mesures de type `Potency` que le contre-criblage ecarte.**

Identite confirmee par InChIKey exact : `CHEMBL325441`, **`TIPLASININ`**, **`max_phase = 2.0`** (la file annonce `Phase 1`). **108 mesures, 5 cibles quantifiees, 2 sous le seuil** : une `Potency` de `1 nM` sur cible annotee `Unchecked` et une `Potency` de `2.4 nM` sur `NON-PROTEIN TARGET`.

**Ce candidat cumule trois angles morts distincts, et c'est ce qui le rend instructif.**

1. **Identifiant BroadHub** : `BROAD_04391` n'existe pas dans ChEMBL, donc `0 mesure`.
2. **`standard_type = Potency`** : meme apres resolution de l'identite, le contre-criblage du projet ne retient que `IC50`, `Ki`, `Kd` et `EC50`. **Les deux valeurs nanomolaires de cette molecule sont des `Potency` issues de criblages qHTS PubChem** — elles seraient ecartees une seconde fois. J'ai mesure cet angle mort sur le vivier : 189 mesures `Potency` ignorees, dont une qui faisait basculer un verdict (D3 a `12.6 nM`).
3. **Cibles annotees `Unchecked` et `NON-PROTEIN TARGET`** : meme lues, ces mesures n'identifient aucune proteine. Le dossier afficherait une alerte sans nom.

**Il faut donc trois corrections cumulees pour que ce candidat declenche une alerte exploitable.**

**Sur le fond.** Le tiplaxtinine est un inhibiteur de l'**inhibiteur de l'activateur du plasminogene 1 (PAI-1)**, developpe en thrombose et en fibrose. Le PAI-1 est par ailleurs un marqueur de senescence et une cible exploree en biologie du vieillissement — **son inhibition irait plutot dans le sens du programme**, ce que je signale par souci d'exactitude. Mais une modulation du systeme fibrinolytique chez des sujets ages expose au risque hemorragique, et surtout **un effet anti-fibrotique ou anti-senescent observe in vivo serait entierement attribuable a PAI-1 et non a la 15-PGDH** : c'est le confondant le plus trompeur qui soit pour ce programme, puisqu'il produirait exactement le resultat espere.

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

J'ai compare trois methodes de resolution sur les 32 candidats BroadHub que j'ai traites dans ce projet :

| Methode | Resultat |
|---|---|
| par **nom** (`molecule/search.json?q=`) | echoue des que le synonyme n'est pas indexe (flubendazole, A-674563, BIBR-1532 : aucun resultat) |
| par **similarite** de SMILES | echoue silencieusement : `0` voisin a 90 % pour un medicament commercialise |
| par **InChIKey exact**, recalcule localement depuis le SMILES | **resout tous les cas ou la molecule existe dans la base** |

**La methode change le verdict, pas seulement la commodite.** Le radiprodil en est la preuve : la recherche par nom rend une entree de Tanimoto `1.000` **sans aucune mesure**, et seul l'InChIKey retrouve celle qui porte les 43 mesures et le NR2B a `3.162 nM`.

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline). Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire.*