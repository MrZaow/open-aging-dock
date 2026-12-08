# Audit IA — `E-2001` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01549` · BroadHub `BROAD_01549`
- **Molecule** : `E-2001` · phase declaree `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `WPFPDSUMDURRRW-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.2059` · QED `0.6038`

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- **Aucune entree ChEMBL ne correspond a cet InChIKey** : la molecule est absente de la base, et son identite ne peut pas etre confirmee par structure.

## 3. Bioactivites — 0 mesures, 0 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id`, effectuee pendant cette session.)*

Aucune mesure quantifiee en `nM` accessible pour cette molecule.

## 4. Litterature

- PubMed strict (`"E-2001"[All Fields]`) : **84** publication(s) — PMID 40462022, 34849720, 34499146

## 5. Analyse

**Le seul des 20 candidats dont l'InChIKey est absent de ChEMBL.**

InChIKey recalcule depuis le SMILES du candidat : `WPFPDSUMDURRRW-UHFFFAOYSA-N`. **Aucune entree ChEMBL ne correspond, ni sur l'InChIKey complet, ni sur son premier bloc.** La recherche par nom et la recherche par similarite ne rendent rien non plus. **84 publications PubMed** portent le terme `E-2001`, mais ce code est trop generique pour que ce compte signifie quoi que ce soit — c'est le meme piege que j'ai releve pour `compound-w` dans un lot precedent, dont les 58 resultats PubMed etaient sans rapport avec la molecule.

**Ce candidat delimite la portee exacte du correctif que je recommande.** Sur les 20 candidats BroadHub de ce lot :

- **13** ont un hors-cible sous `100 nM` revele par la resolution d'identite ;
- **6** sont resolus mais sans activite sous le seuil ;
- **1 — celui-ci — n'est pas resoluble** : la molecule n'existe pas dans ChEMBL.

**Pour ce dernier cas, aucune methode de resolution ne peut aider.** La seule voie est la mesure experimentale. Je le signale pour que le correctif propose ne soit pas presente comme une solution complete : **il leve l'angle mort pour 19 candidats sur 20, pas pour tous.**

**Ce que l'on peut dire a partir de la structure seule.** Le candidat n'a pas de score d'amarrage dans le jeu public, donc meme la donnee calculee manque. Son Tanimoto max annonce vis-a-vis des actifs 15-PGDH connus est `0.2059`, ce qui le fait declarer `nouveau` — mais cette nouveaute est mesuree uniquement contre les actifs 15-PGDH, jamais contre la pharmacopee. **Pour une molecule absente de ChEMBL, le filtre de nouveaute ne peut rien affirmer non plus.**

**Donnees requises, et il n'y a pas de raccourci : caracterisation experimentale complete — identite et purete par RMN et spectrometrie de masse, panel de selectivite de base, cytotoxicite, puis dosage 15-PGDH direct.**

## L'angle mort, et la methode qui le leve

Le contre-criblage du projet interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Les 20 candidats BroadHub de ce lot sont tous declares `0 mesure`.**

J'ai compare trois methodes de resolution sur ces 20 molecules :

| Methode | Resultat |
|---|---|
| Recherche par **nom** (`molecule/search.json?q=`) | echoue des que le synonyme n'est pas indexe — aucun resultat pour le flubendazole, A-674563, BIBR-1532 |
| Recherche par **similarite** de SMILES | echoue silencieusement sur certaines structures : `0` voisin a 90 % pour un medicament commercialise |
| Recherche par **InChIKey exact**, recalcule localement depuis le SMILES | **resout 19 des 20** |

**Et la methode change le resultat, pas seulement la commodite.** Le radiprodil illustre le piege : la recherche par nom rend `CHEMBL1802037`, de Tanimoto `1.000` mais **sans aucune mesure** ; la recherche par InChIKey rend `CHEMBL182066`, le vrai RADIPRODIL de phase 2, avec **43 mesures dont quatre sous `100 nM`** (NR2B a `3.162 nM`). Une resolution par le nom aurait confirme le verdict `propre` — avec une identite pourtant verifiee a Tanimoto `1.000`.

**Bilan sur les 20 : 13 portent au moins une cible sous `100 nM`.** Les plus puissantes : **CLK2 `0.51 nM`** (A-674563), **HDAC1 `0.15 nM`** (mocetinostat), **p38-alpha `0.2 nM`** (R-1487), **5-HT1A `0.98 nM`** (S-14506), **NQO1 `1 nM`** (dicoumarol), **PLD1 `1 nM`** (FIPI), **VEGFR2 `1.3 nM`** (BFH-772), **VEGFR2 `2 nM`** (ZM-323881), **NR2B `3.16 nM`** (radiprodil), **XPO1 `24 nM`** (verdinexor), **TNKS2 `29.2 nM`** (exo-IWR-1), **LPA1 `48 nM`** (H2L-5765834), **TERT `91 nM`** (BIBR-1532).

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite et les comptes PubMed proviennent d'interrogations live de ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les limites de verification sont signalees explicitement.*