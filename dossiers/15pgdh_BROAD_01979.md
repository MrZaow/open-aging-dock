# Audit IA — `GNF-2` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01979` · BroadHub `BROAD_01979`
- **Molecule** : `GNF-2` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `WEVYNIUIFUYDGI-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.624 kcal/mol`** (`-10.697` / `-10.551`)
- Dispersion inter-conformations : `0.146 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1875` · QED `0.7073`
- Contacts de poche : `15` dont `6` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL483847`** (sans nom enregistre, **`max_phase = None`**)

## 3. Bioactivites — 1000 mesures, 381 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL483847`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `IC50` | **`9 nM`** |
| Bcr/Abl fusion protein | *Homo sapiens* | `Kd` | **`92 nM`** |
| Geminin | *Homo sapiens* | `Potency` | `115.8 nM` |
| ADMET | *?* | `IC50` | `138 nM` |
| NON-PROTEIN TARGET | *?* | `IC50` | `138 nM` |
| LAMA-84 | *Homo sapiens* | `IC50` | `162.64 nM` |
| EM-2 | *Homo sapiens* | `IC50` | `235.09 nM` |
| K562 | *Homo sapiens* | `IC50` | `273 nM` |
| BV-173 | *Homo sapiens* | `IC50` | `285.53 nM` |
| MEG-01 | *Homo sapiens* | `IC50` | `503.36 nM` |
| NOS-1 | *Homo sapiens* | `IC50` | `570.75 nM` |
| Unchecked | *?* | `EC50` | `600 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 381 quantifiees. La plus puissante : Tyrosine-protein kinase ABL1 a **`9 nM`**.

## 4. Analyse

**Mille mesures, 381 cibles quantifiees — et le contre-criblage en annonce zero.**

Identite confirmee par InChIKey exact : `CHEMBL483847`. **1000 mesures, 381 cibles quantifiees en `nM`, 2 sous le seuil** : ABL1 `IC50 = 9 nM` et la proteine de fusion BCR-ABL `Kd = 92 nM`.

**C'est le dossier de bioactivite le plus volumineux de tous les candidats que j'ai audites dans ce projet** — mille mesures — et il etait entierement invisible parce que l'identifiant `BROAD_01979` n'existe pas dans ChEMBL.

Le GNF-2 est un **inhibiteur allosterique de BCR-ABL** se liant a la poche myristate, utilise comme sonde de reference pour distinguer l'inhibition allosterique de l'inhibition au site ATP. Sa specificite est reelle — 2 cibles sur 381 seulement sous `100 nM` —, ce qui en fait un bon outil pharmacologique et un mauvais candidat ici.

**Pourquoi le rejet malgre une bonne selectivite.** ABL1 n'est pas une kinase oncogenique isolee : c'est un regulateur de la dynamique de l'actine, de la reponse aux dommages de l'ADN et de l'adhesion cellulaire, exprime de facon ubiquitaire. Son inhibition chronique a `9 nM` est une perturbation de fonction normale, pas une correction de pathologie. La classe des inhibiteurs de BCR-ABL porte par ailleurs une toxicite cardiovasculaire et vasculaire documentee en traitement prolonge.

**Observation methodologique.** Ce candidat illustre que le volume de donnees disponibles n'a aucun rapport avec la visibilite qu'en a le pipeline : **mille mesures publiques, zero mesure vue.** La resolution d'identite ne coute qu'une requete HTTP.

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