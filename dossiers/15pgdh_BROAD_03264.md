# Audit IA — `paroxetine` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_03264` · BroadHub `BROAD_03264`
- **Molecule** : `paroxetine` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `AHOUBRCZNHFOSL-YOEHRIQHSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.918 kcal/mol`** (`-9.966` / `-9.871`)
- Dispersion inter-conformations : `0.095 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2667` · QED `0.9339`
- Contacts de poche : `15` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL490`** (PAROXETINE, **`max_phase = 4.0`**)

## 3. Bioactivites — 1000 mesures, 87 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL490`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sodium-dependent serotonin transporter | *Homo sapiens* | `Ki` | **`0.04 nM`** |
| Sodium-dependent serotonin transporter | *Rattus norvegicus* | `Ki` | **`0.05 nM`** |
| Unchecked | *?* | `Ki` | **`0.31 nM`** |
| Sodium-dependent serotonin transporter | *Mus musculus* | `Ki` | **`0.44 nM`** |
| Rattus norvegicus | *Rattus norvegicus* | `IC50` | **`6.43 nM`** |
| DNA repair nuclease/redox regulator APEX1 | *Homo sapiens* | `Potency` | **`17.8 nM`** |
| Sodium-dependent noradrenaline transporter | *Mus musculus* | `Ki` | **`20 nM`** |
| Norepinephrine transporter | *Rattus norvegicus* | `Ki` | **`33 nM`** |
| Muscarinic acetylcholine receptor M4 | *Homo sapiens* | `Ki` | **`34 nM`** |
| Muscarinic acetylcholine receptor M1 | *Homo sapiens* | `Ki` | **`35 nM`** |
| Muscarinic acetylcholine receptor M3 | *Homo sapiens* | `Ki` | **`38 nM`** |
| Sodium-dependent noradrenaline transporter | *Homo sapiens* | `Kd` | **`40 nM`** |
| Transporter | *Rattus norvegicus* | `Ki` | **`59 nM`** |
| Muscarinic acetylcholine receptor M5 | *Homo sapiens* | `Ki` | **`89 nM`** |

> **15 cible(s) sous le seuil de `100 nM` du projet** sur 87 quantifiees. La plus puissante : Sodium-dependent serotonin transporter a **`0.04 nM`**.

## 4. Analyse

**Le hors-cible le plus puissant de tous les candidats BroadHub que j'ai traites : `Ki = 0.04 nM`, soit 40 picomolaires.**

Identite confirmee par InChIKey exact : `CHEMBL490`, **`PAROXETINE`**, **`max_phase = 4.0`** — antidepresseur approuve de longue date. **1 000 mesures, 87 cibles quantifiees, 15 sous `100 nM`** :

| Cible | Valeur |
|---|---|
| Transporteur de la serotonine (SERT) | **`Ki = 0.04 nM`** |
| Transporteur de la noradrenaline | **`Ki = 20 nM`** |
| **Recepteur muscarinique M4** | **`Ki = 34 nM`** |
| **Recepteur muscarinique M1** | **`Ki = 35 nM`** |
| **Recepteur muscarinique M3** | **`Ki = 38 nM`** |
| Recepteur muscarinique M5 | **`Ki = 89 nM`** |
| Transporteur de la dopamine | **`Ki = 98 nM`** |

**Trois raisons de rejeter, cumulatives.**

**1. Le SERT a `0.04 nM`.** Le candidat est un ISRS a pleine dose pharmacologique. Toute administration produirait un effet psychotrope majeur, un syndrome de sevrage a l'arret (la paroxetine est l'ISRS au sevrage le plus difficile, du fait de sa demi-vie courte et de sa cinetique non lineaire), et un risque de syndrome serotoninergique en association.

**2. La charge anticholinergique.** Quatre recepteurs muscariniques sous `100 nM` : la paroxetine est le seul ISRS a affinite muscarinique significative (108 articles croisent paroxetine et effets anticholinergiques). **Dans la population visee par un programme de longevite — des sujets ages — la charge anticholinergique est un facteur de risque etabli de declin cognitif, de chutes et de delire** (366 articles). C'est exactement la population ou ce profil est le plus dangereux.

**3. Un conflit direct avec le critere d'efficacite.** L'inhibition chronique du SERT est associee a une **baisse de densite minerale osseuse et a un sur-risque fracturaire** (246 articles). Dans un programme dont le critere est la fragilite du sujet age, ce n'est pas un effet indesirable lointain : c'est une aggravation de la mesure d'interet.

**Un point methodologique.** La paroxetine est aussi un inhibiteur documente de la **GRK2** (76 articles) et un inhibiteur puissant du **CYP2D6** (312 articles), ce dernier point rendant toute co-administration risquee. **Aucune de ces proprietes n'apparait dans le profil nanomolaire** : elles s'ajoutent aux 15 cibles deja sous le seuil.

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline).

**Un raffinement que ce lot a rendu necessaire.** Sur le troglitazone, la cle complete ne rend **rien** : le SMILES du candidat declare un stereocentre que l'entree ChEMBL laisse indefini, et les deux cles divergent sur leur deuxieme bloc (`…-NTKDMRAZSA-N` contre `…-UHFFFAOYSA-N`) alors qu'il s'agit du meme squelette. Une recherche sur la cle complete seule rend donc invisible **un medicament retire du marche**. Il faut un repli sur le **premier bloc** de l'InChIKey, qui code la connectivite seule — en signalant alors que la stereochimie n'est pas appariee. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*