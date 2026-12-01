# Audit IA — `KB-SRC-4` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02380` · BroadHub `BROAD_02380`
- **Molecule** : `KB-SRC-4` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `UHIZYQVRKSWIFO-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-11.012 kcal/mol`** (`-11.483` / `-10.541`)
- Dispersion inter-conformations : `0.942 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1698` · QED `0.2456`
- Contacts de poche : `11` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2408776`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 16 mesures, 4 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL2408776`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tyrosine-protein kinase Lck | *Homo sapiens* | `Ki` | **`44 nM`** |
| Unchecked | *?* | `Ki` | **`44 nM`** |
| Tyrosine-protein kinase Fgr | *Homo sapiens* | `Kd` | `240 nM` |
| Tyrosine-protein kinase Yes | *Homo sapiens* | `Kd` | `720 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 4 quantifiees. La plus puissante : Tyrosine-protein kinase Lck a **`44 nM`**.

## 4. Analyse

**La molecule la mieux classee de tout le vivier — `-11.012 kcal/mol` sur 401 composes — est aussi l'une des moins caracterisees : 16 mesures dans ChEMBL et zero article dans PubMed.**

Identite confirmee par InChIKey exact : `CHEMBL2408776` (entree **sans nom enregistre ni phase**). Une recherche PubMed sur `KB-SRC-4` ne rend **aucun article** : ce composant n'a pas de litterature primaire sous ce nom.

**16 mesures, 4 cibles quantifiees, 2 sous `100 nM`** : **Lck, `Ki = 44 nM`**, une cible `Unchecked` a `44 nM` (vraisemblablement la meme mesure non annotee), puis Fgr a `240 nM` et Yes a `720 nM`. C'est le profil d'un **liant faible et peu selectif de la famille Src**, teste sur quatre kinases seulement.

**Pourquoi `UNCERTAIN_NEEDS_DATA` et non un rejet.** La Lck a `44 nM` est sous le seuil du projet et compte : c'est la kinase proximale du recepteur des lymphocytes T (1 987 articles croisent Lck et lymphocyte T), et son inhibition est immunosuppressive. **Mais `44 nM` est une puissance modeste, mesuree une seule fois, sur un compose dont trois cibles seulement ont ete testees au-dela.** Rejeter sur cette base serait disproportionne ; declarer le candidat prometteur le serait tout autant.

**Ce que ce cas revele du classement.** **Le premier du classement d'amarrage sur 401 molecules est le candidat sur lequel on sait le moins de choses.** Ce n'est pas une coincidence : un score d'amarrage recompense la complementarite geometrique avec une poche, et rien dans ce score ne depend du volume de donnees experimentales. **Les molecules les mieux classees seront donc systematiquement sur-representees en composes exotiques et peu documentes** — ceux pour lesquels un contre-criblage ChEMBL, meme corrige de tous les angles morts que j'ai signales, ne peut rien dire. **Le silence de la base n'est pas une preuve de proprete, et le classement devrait le faire apparaitre explicitement** : je recommande d'afficher, a cote de chaque score, le nombre de mesures disponibles, pour que `0 mesure parce que jamais teste` ne se confonde pas avec `0 mesure parce que propre`.

**Donnees necessaires.** Un panel de selectivite kinase elargi ; une mesure de liaison directe a NLRP3 ; et un essai de viabilite sur macrophages, indispensable compte tenu de l'activite sur la famille Src.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles). **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique, cytostatique ou anti-inflammatoire par une autre voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*