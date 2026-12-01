# Audit IA — `dicoumarol` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01432` · BroadHub `BROAD_01432`
- **Molecule** : `dicoumarol` · phase declaree `Launched`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.1833` · QED `None`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL1466` | DICUMAROL | `4.0` | **`1.0`** |

## 3. Bioactivites — 922 mesures, 17 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| NAD(P)H dehydrogenase [quinone] 1 | *Rattus norvegicus* | `Ki` | **`1 nM`** |
| NAD(P)H dehydrogenase [quinone] 1 | *Homo sapiens* | `IC50` | **`2.6 nM`** |
| G-protein coupled receptor 35 | *Homo sapiens* | `Ki` | **`39 nM`** |
| Cytochrome P450 2C9 | *Homo sapiens* | `IC50` | `300 nM` |
| Proprotein convertase subtilisin/kexin type 7 | *Homo sapiens* | `IC50` | `1300 nM` |
| Unchecked | *?* | `IC50` | `3100 nM` |
| Aldo-keto reductase family 1 member B1 | *Rattus norvegicus* | `IC50` | `4093 nM` |
| Mitogen-activated protein kinase 1 | *Homo sapiens* | `IC50` | `4426 nM` |
| Urease | *Canavalia ensiformis* | `IC50` | `15010 nM` |
| HCT-116 | *Homo sapiens* | `IC50` | `19000 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `19952.6 nM` |
| Bile salt export pump | *Homo sapiens* | `IC50` | `39930 nM` |

> **3 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : NAD(P)H dehydrogenase [quinone] 1 a **`1 nM`**.

## 4. Litterature

- PubMed strict (`"dicoumarol"[All Fields]`) : **762** publication(s) — PMID 43106022, 43046475, 42854659, 42507242, 42362135

## 5. Analyse

**Un anticoagulant commercialise, avec 922 mesures dans ChEMBL, declare sans donnee par le contre-criblage.**

Le dicoumarol est le **prototype des antivitamines K** — la molecule a partir de laquelle la warfarine a ete developpee. Identite confirmee : `CHEMBL1466`, `DICUMAROL`, `max_phase = 4.0`, Tanimoto `1.000`. **762 publications PubMed.**

**Trois cibles sous le seuil**, dont la principale n'est pas celle qu'on attend : **NQO1 `Ki = 1 nM`** (rat) et `IC50 = 2.6 nM` (humain), et GPR35 `39 nM`. S'y ajoute une inhibition du **CYP2C9 a `300 nM`** — cliniquement majeure chez un sujet polymedicamente.

**La NQO1 merite une mention particuliere pour ce projet.** C'est une **quinone-reductase a NAD(P)H**, c'est-a-dire une oxydoreductase a cofacteur dinucleotidique, comme la 15-PGDH est une deshydrogenase a NAD+. J'ai releve cette convergence a de nombreuses reprises dans ce vivier — aldo-ceto-reductases a NADPH (`20` et `98 nM`), amine oxydases a FAD (huit coumarines entre `0.9` et `9.8 nM`), DHODH, LDHA, tankyrases, ACMSD. **Un amarrage contre une poche a dinucleotide enrichit mecaniquement en liants d'autres sites a dinucleotide, et le dicoumarol en est l'exemple le plus pur.** Il est d'ailleurs lui-meme une **biscoumarine**, et le vivier 15-PGDH compte 17 coumarines.

**Le motif de rejet reste cependant l'anticoagulation.** Un antivitamine K administre en prevention chronique a des sujets ages expose a l'hemorragie majeure, avec un index therapeutique etroit et des interactions alimentaires et medicamenteuses innombrables — que l'inhibition du CYP2C9 a `300 nM` aggrave, puisque c'est l'enzyme qui metabolise la warfarine elle-meme. **Aucune optimisation ne separerait l'activite 15-PGDH de l'anticoagulation sur ce chassis.**

## L'angle mort, mesure sur ce lot

Le contre-criblage du projet interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant est un code `BROAD_xxxxx` qui n'existe pas dans ChEMBL. **La requete rend vide, et le dossier automatique conclut a l'absence de hors-cible.** Or la file transporte deja le champ `name`.

J'ai resolu par le nom les **20 candidats BroadHub** retrouves dans l'historique du depot, avec verification d'identite par empreinte de Morgan avant toute lecture de bioactivite. Resultat :

| | Nombre |
|---|---|
| Candidats BroadHub traites | **20** |
| Identite structurale confirmee (Tanimoto `1.000`) | **13** |
| Portant au moins une cible **sous `100 nM`** | **9** |
| Declares `0 mesure` par le contre-criblage | **20** |

Les hors-cibles les plus puissants ainsi retrouves : **HDAC1 `0.15 nM`** (mocetinostat), **p38-alpha `0.2 nM`** (R-1487), **5-HT1A `0.98 nM`** (S-14506), **NQO1 `1 nM`** (dicoumarol), **PLD1 `1 nM`** (FIPI), **VEGFR2 `1.3 nM`** (BFH-772), **VEGFR2 `2 nM`** (ZM-323881), **XPO1 `24 nM`** (verdinexor), **LPA1 `48 nM`** (H2L-5765834).

**Le correctif tient en une ligne** : si `mol_id` ne commence pas par `CHEMBL`, interroger `molecule/search.json?q=<name>`, verifier l'identite par Tanimoto, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite et les comptes PubMed ci-dessus proviennent d'interrogations live de ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les limites de verification sont signalees explicitement.*