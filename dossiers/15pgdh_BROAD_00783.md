# Audit IA — `brequinar` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_00783` · BroadHub `BROAD_00783`
- **Molecule** : `brequinar` · phase annoncee par la file : `Phase 2`
- **InChIKey recalcule depuis le SMILES** : `PHEZJEYUWHETKO-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.042 kcal/mol`** (`-10.488` / `-9.596`)
- Dispersion inter-conformations : `0.892 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1829` · QED `0.4883`
- Contacts de poche : `15` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL38434`** (BREQUINAR, **`max_phase = 2.0`**)

## 3. Bioactivites — 384 mesures, 90 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL38434`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Dihydroorotate dehydrogenase (quinone), mitochondrial | *Homo sapiens* | `IC50` | **`0.48 nM`** |
| Dihydrofolate reductase | *Homo sapiens* | `IC50` | **`1.8 nM`** |
| ADMET | *?* | `IC50` | **`15 nM`** |
| Dihydroorotate dehydrogenase (quinone), mitochondrial | *Rattus norvegicus* | `IC50` | **`33 nM`** |
| U-937 | *Homo sapiens* | `EC50` | **`44 nM`** |
| HCT-15 | *Homo sapiens* | `IC50` | **`56.23 nM`** |
| MOLM-13 | *Homo sapiens* | `IC50` | **`60 nM`** |
| Vesicular stomatitis virus | *Vesicular stomatitis virus* | `EC50` | **`78 nM`** |
| Yellow fever virus | *Yellow fever virus* | `EC50` | **`78 nM`** |
| West Nile virus | *West Nile virus* | `EC50` | **`78 nM`** |
| Dengue virus | *Dengue virus* | `EC50` | **`78 nM`** |
| Western equine encephalitis virus | *Western equine encephalitis virus* | `EC50` | **`78 nM`** |

> **17 cible(s) sous le seuil de `100 nM` du projet** sur 90 quantifiees. La plus puissante : Dihydroorotate dehydrogenase (quinone), mitochondrial a **`0.48 nM`**.

## 4. Analyse

**Dix-sept cibles sous le seuil, dont deux enzymes a cofacteur a moins de `2 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL38434`, **`BREQUINAR`**, `max_phase = 2.0`. **384 mesures, 90 cibles quantifiees, 17 sous `100 nM`** : **dihydroorotate deshydrogenase mitochondriale (DHODH) `IC50 = 0.48 nM`**, **dihydrofolate reductase (DHFR) `1.8 nM`**, une entree ADMET a `15 nM`, une seconde mesure DHODH a `33 nM`, et des `EC50` antiproliferatives de `44` a `56 nM`.

**Deux raisons de rejeter, independantes.**

**1. Immunosuppression.** Le brequinar est un inhibiteur de DHODH developpe comme immunosuppresseur et antitumoral. Le blocage de la synthese de novo des pyrimidines frappe les lymphocytes en proliferation. Chez des sujets ages en prevention chronique, une immunosuppression est inacceptable — et la toxicite limitante de ce compose en clinique a ete la myelosuppression et la mucite.

**2. Convergence vers les enzymes a cofacteur nucleotidique.** La DHODH est une **flavoenzyme** couplee a l'ubiquinone ; la DHFR est une **oxydoreductase a NADPH**. J'ai documente cette convergence tout au long de ces audits : aldo-ceto-reductases a NADPH (`20` et `98 nM`), amine oxydases a FAD (huit coumarines entre `0.9` et `9.8 nM`, plus une cyclopropylamine inactivatrice de la LSD1), NQO1 a `1 nM` (dicoumarol), tankyrases a NAD+, LDHA, ACMSD. **La 15-PGDH etant une deshydrogenase a NAD+ a repliement de Rossmann, l'amarrage contre sa poche enrichit mecaniquement en liants de sites a cofacteur — et le brequinar, qui touche deux de ces enzymes sous `2 nM`, en est l'illustration la plus nette.**

**Un confondant supplementaire, propre a ce programme.** L'inhibition de la DHODH perturbe indirectement la chaine respiratoire mitochondriale, dont la fonction est un critere d'efficacite en biologie du vieillissement. Tout effet mitochondrial observe serait attribue a la mauvaise cause.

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