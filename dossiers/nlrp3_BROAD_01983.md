# Audit IA — `GNTI` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_01983` · BroadHub `BROAD_01983`
- **Molecule** : `GNTI` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `VLNHDKDBGWXJEE-GYHUNEDQSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.911 kcal/mol`** (`-9.179` / `-10.643`)
- Dispersion inter-conformations : `1.464 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1759` · QED `0.2573`
- Contacts de poche : `11` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL485832`** (GUANIDINONALTRINDOLE, `max_phase = None`)

## 3. Bioactivites — 180 mesures, 65 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL485832`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Kappa-type opioid receptor | *Rattus norvegicus* | `Ki` | **`0.03 nM`** |
| Kappa-type opioid receptor | *Homo sapiens* | `Kd` | **`0.03981 nM`** |
| Mu-type opioid receptor | *Rattus norvegicus* | `Ki` | **`0.09 nM`** |
| Kappa-type opioid receptor | *Cavia porcellus* | `Ki` | **`0.18 nM`** |
| Delta-type opioid receptor | *Mus musculus* | `Ki` | **`1.1 nM`** |
| Mu-type opioid receptor | *Homo sapiens* | `Kd` | **`3.236 nM`** |
| Delta-type opioid receptor | *Homo sapiens* | `Kd` | **`15.49 nM`** |
| Delta-type opioid receptor | *Rattus norvegicus* | `Ki` | **`46.2 nM`** |
| Unchecked | *?* | `Potency` | `183.6 nM` |
| Geminin | *Homo sapiens* | `Potency` | `231.1 nM` |
| Thioredoxin glutathione reductase | *Schistosoma mansoni* | `Potency` | `794.3 nM` |
| HEK293 | *Homo sapiens* | `Potency` | `891.3 nM` |

> **8 cible(s) sous le seuil de `100 nM` du projet** sur 65 quantifiees. La plus puissante : Kappa-type opioid receptor a **`0.03 nM`**.

## 4. Analyse

**Un ligand des trois recepteurs opioides, dont le kappa a `Ki = 0.03 nM` et le mu a `0.09 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL485832`, **`GUANIDINONALTRINDOLE`** (`5'-GNTI`), une sonde pharmacologique dont 46 articles PubMed portent le nom. **180 mesures, 65 cibles quantifiees, 8 sous `100 nM`** :

| Recepteur | Valeur |
|---|---|
| Opioide kappa | **`Ki = 0.03 nM`** |
| Opioide mu | **`Ki = 0.09 nM`** |
| Opioide delta | **`Ki = 1.1 nM`** |

**Trente picomolaires sur le recepteur kappa : c'est, avec la paroxetine du lot precedent, l'affinite la plus elevee que j'aie rencontree dans ce vivier.** Et l'occupation des trois recepteurs opioides a des affinites sub-nanomolaires signifie qu'aucune dose ne peut etre administree sans effet opioide complet.

**Securite.** L'agonisme du recepteur kappa produit **dysphorie, sedation et effets aversifs** (278 articles) ; l'activite sur le recepteur mu expose a la **depression respiratoire** (3 035 articles), a la constipation et au risque d'accoutumance. **Chez des sujets ages, en prevention chronique, une molecule pan-opioide est hors de question** : la sedation et la depression respiratoire sont des causes directes de chutes et de deces dans cette population.

**Un conflit de lecture, en plus du risque.** La signalisation opioide module l'activite microgliale et la production de cytokines inflammatoires. Un candidat anti-NLRP3 qui occupe les trois recepteurs opioides produirait un effet anti-inflammatoire par une voie entierement distincte de l'inflammasome.

**Ce que ce candidat dit du criblage.** Le `5'-GNTI` est un derive de la naltrindole, lui-meme derive de la naltrexone : c'est un **squelette morphinane**, reconnaissable entre tous. Qu'un tel squelette arrive en tete du classement d'amarrage contre NLRP3 avec un Tanimoto de nouveaute de `0.1759` montre que **le filtre de nouveaute, qui ne compare qu'aux actifs connus de la cible, ne detecte pas qu'une molecule appartient a une classe pharmacologique massivement caracterisee ailleurs.**

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles). **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique, cytostatique ou anti-inflammatoire par une autre voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*