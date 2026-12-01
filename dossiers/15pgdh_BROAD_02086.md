# Audit IA — `H2L-5765834` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_02086` · BroadHub `BROAD_02086`
- **Molecule** : `H2L-5765834` · phase declaree `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.588 kcal/mol`** (`-10.528` / `-10.649`)
- Dispersion inter-conformations : `0.121 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2667` · QED `0.3882`
- Contacts de poche : `16` dont `4` polaire(s)

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL604677` | — | `None` | **`1.0`** |
| `CHEMBL1172261` | — | `None` | **`0.091`** |
| `CHEMBL268789` | — | `None` | **`0.104`** |
| `CHEMBL591743` | — | `None` | **`0.156`** |
| `CHEMBL442472` | — | `None` | **`0.339`** |

## 3. Bioactivites — 18 mesures, 3 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL604677`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Lysophosphatidic acid receptor 1 | *Homo sapiens* | `Ki` | **`48 nM`** |
| Lysophosphatidic acid receptor 3 | *Homo sapiens* | `Ki` | `230 nM` |
| Lysophosphatidic acid receptor 5 | *Homo sapiens* | `Ki` | `292 nM` |

> **1 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : Lysophosphatidic acid receptor 1 a **`48 nM`**.

## 4. Litterature

- PubMed strict (`"H2L-5765834"[All Fields]`) : **0** publication(s)

## 5. Analyse

**Antagoniste du recepteur LPA1 a `48 nM` — et le mieux score des 20.**

Identite confirmee : `CHEMBL604677`, Tanimoto `1.000`. **18 mesures, 3 cibles quantifiees, dont le recepteur 1 de l'acide lysophosphatidique a `Ki = 48 nM`** — 2 fois sous le seuil du projet. **Zero publication PubMed sous le nom `H2L-5765834`** : c'est un compose de catalogue sans litterature propre, ce qui rend la resolution par le nom d'autant plus indispensable — **aucune autre voie n'aurait revele cette activite.**

**C'est aussi le candidat le mieux score de ce lot** (`-10.588 kcal/mol`), donc celui qui serait remonte le plus haut dans le classement.

**Pourquoi la cible compte doublement ici.** L'acide lysophosphatidique est un **mediateur lipidique**, comme la PGE2, et son recepteur LPA1 un RCPG de la meme classe que les recepteurs prostanoides EP1-EP4. Deux consequences :

1. **Confusion mecanistique.** La signalisation LPA1 gouverne la migration des fibroblastes et la fibrose tissulaire ; un antagoniste produirait un effet anti-fibrotique dans un modele de reparation, sans rapport avec la 15-PGDH. C'est le meme piege que pour les inhibiteurs de 5-LOX, de LTA4 hydrolase et de COX de ce vivier.
2. **Signal sur le modele.** Qu'un amarrage contre une poche a prostaglandine selectionne un ligand de recepteur de lysophospholipide est coherent : les deux sites reconnaissent une tete polaire portee par une chaine lipidique. **C'est encourageant pour le realisme de la poche modelisee, et redoutable pour l'interpretation de tout essai in vivo.**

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