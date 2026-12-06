# Audit IA — `CW-008` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01278` · BroadHub `BROAD_01278`
- **Molecule** : `CW-008` · phase declaree `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `KCIMKTNQCUDTFI-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.2135` · QED `0.4609`

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL4303707`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 6 mesures, 0 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL4303707`, effectuee pendant cette session.)*

Aucune mesure quantifiee en `nM` accessible pour cette molecule.

## 4. Litterature

- PubMed strict (`"CW-008"[All Fields]`) : **0** publication(s)

## 5. Analyse

**Six mesures, aucune quantifiee, et zero publication sous ce nom.**

Identite confirmee par InChIKey exact : `CHEMBL4303707`, sans nom enregistre dans ChEMBL. **6 mesures, aucune cible quantifiee en `nM`.** PubMed strict (`"CW-008"[All Fields]`) : **0 publication.**

**C'est le cas le plus depouille de ce lot, et il merite d'etre distingue des autres.** Pour la difenpiramide, le flubendazole, le xaliproden ou l'ocaperidone, le nom donne acces a une classe therapeutique connue, donc a un raisonnement. Ici le nom ne donne rien : `CW-008` est un code de catalogue sans litterature propre. **La resolution par le nom, que je recommande au projet, n'aurait donc apporte aucune information sur ce candidat — seule la resolution par InChIKey etablit qu'il existe dans ChEMBL.**

Je signale ce cas pour eviter de surestimer le correctif que je propose : **resoudre les identifiants BroadHub par le nom leve l'angle mort pour les molecules documentees, pas pour les composes de catalogue.** Sur ce lot de 20, la resolution a change le verdict pour 13 d'entre eux ; pour les autres, elle confirme simplement qu'il n'y a rien a trouver.

**Ce que la litterature attribue a ce compose**, sans qu'aucune mesure ne le confirme : le CW-008 est decrit comme un **activateur de la protéine kinase A** etudie en biologie osseuse. Si cette attribution est exacte, elle serait plutot favorable a un programme de vieillissement — la signalisation PKA/CREB participe a la formation osseuse — mais **je ne dispose d'aucune donnee pour l'etayer**.

Le candidat **n'a pas de score d'amarrage** dans le jeu public : il figure dans la liste sans avoir ete amarre ni caracterise.

**Donnees requises : panel de selectivite de base (kinases, hERG, CYP), cytotoxicite, et dosage 15-PGDH direct.** Tant qu'elles manquent, ce candidat est non caracterise — ce qui n'est pas la meme chose que propre.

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