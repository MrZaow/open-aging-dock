# Audit IA — `verdinexor` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_04609` · BroadHub `BROAD_04609`
- **Molecule** : `verdinexor` · phase declaree `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.2692` · QED `0.3547`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL3545187` | VERDINEXOR | `2.0` | **`1.0`** |

## 3. Bioactivites — 19 mesures, 5 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL3545187`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Exportin-1 | *Homo sapiens* | `EC50` | **`24 nM`** |
| Jurkat | *Homo sapiens* | `EC50` | **`27 nM`** |
| SH-SY5Y | *Homo sapiens* | `IC50` | `300 nM` |
| SK-N-BE(2) | *Homo sapiens* | `IC50` | `1400 nM` |
| Influenza A virus | *Influenza A virus* | `EC50` | `3280 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : Exportin-1 a **`24 nM`**.

## 4. Litterature

- PubMed strict (`"verdinexor"[All Fields]`) : **34** publication(s) — PMID 41702788, 41600866, 41394564

## 5. Analyse

**Inhibiteur covalent de l'exportine-1 a `24 nM`.**

Identite confirmee : `CHEMBL3545187`, `VERDINEXOR`, `max_phase = 2.0`, Tanimoto `1.000`. **19 mesures, 2 cibles sous le seuil** : **XPO1 `EC50 = 24 nM`** et une `EC50` de `27 nM` sur lignee Jurkat — concordance qui confirme que l'effet cellulaire passe bien par la cible. 34 publications PubMed.

**Le mecanisme impose un rejet au-dela du seuil.** Le verdinexor appartient aux **SINE** (*selective inhibitors of nuclear export*) : il se lie de facon **covalente** a la cysteine 528 de l'exportine-1, par addition de Michael sur son acrylate conjugue. Trois consequences :

1. **Une `EC50` pour un inhibiteur covalent n'a pas de signification absolue** : la puissance apparente depend du temps d'exposition. Un seuil d'equilibre a `100 nM` ne s'applique pas a une reaction chimique.
2. **XPO1 exporte la majorite des proteines a signal d'export nucleaire** — p53, FOXO, NF-kB, les cyclines. Son blocage est une perturbation cellulaire globale, pas une modulation ciblee ; la classe (selinexor) porte une toxicite lourde : nausees, thrombocytopenie, hyponatremie, fatigue severe.
3. **Retenir p53 et FOXO dans le noyau favorise l'arret du cycle et la senescence** — l'inverse de l'effet regeneratif recherche. C'est le meme conflit que pour les cinq inhibiteurs de CDK2 du vivier (`4` a `67 nM`) et pour l'inhibiteur de MDM2 `SP-141`.

**Alerte structurale non detectee par le pipeline** : l'accepteur de Michael (acrylate trifluoromethyle conjugue) n'est signale ni par le contre-criblage d'affinite, ni par les catalogues PAINS et Brenk. C'est le sixieme chimiotype covalent que je releve dans ce projet.

Le candidat **n'a pas de score d'amarrage** dans le jeu public.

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