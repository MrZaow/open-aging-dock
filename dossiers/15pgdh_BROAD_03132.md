# Audit IA — `ocaperidone` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_03132` · BroadHub `BROAD_03132`
- **Molecule** : `ocaperidone` · phase declaree `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `ZZQNEJILGNNOEP-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.1556` · QED `0.4991`

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2104619`** (OCAPERIDONE, `max_phase = 2.0`)

## 3. Bioactivites — 5 mesures, 1 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL2104619`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `19952.6 nM` |

> Aucune activite annotee sous `100 nM`. La plus puissante est SARS-CoV-2 a `19952.6 nM`.

## 4. Litterature

- PubMed strict (`"ocaperidone"[All Fields]`) : **13** publication(s) — PMID 42856001, 23251349, 12110994

## 5. Analyse

**Un antipsychotique, declare sans donnee, et dont les cinq mesures disponibles ne disent presque rien.**

Identite confirmee par InChIKey exact : `CHEMBL2104619`, `OCAPERIDONE`, `max_phase = 2.0` — la file du projet annonce `Preclinical`, **ChEMBL enregistre une phase 2**. 13 publications PubMed. **5 mesures, 1 cible quantifiee, aucune sous le seuil de `100 nM`.**

**L'ocaperidone est un antipsychotique de la famille de la risperidone**, developpe comme antagoniste D2 / 5-HT2A. Cette pharmacologie — celle qui a motive son developpement clinique — **n'apparait pas dans les mesures quantifiees de ChEMBL**. C'est la cinquieme occurrence de ce decalage dans ce seul lot de 20 candidats, apres la difenpiramide, le flubendazole, le xaliproden et le PFK-158.

**Pourquoi le rejet ne depend pas de la valeur manquante.** Le vivier 15-PGDH contient deja une quinzaine de ligands dopaminergiques que j'ai audites, avec des `Ki` descendant a `0.36 nM` sur D3 et `0.9 nM` sur D2. Les antipsychotiques atypiques portent chez le sujet age une **surmortalite documentee**, outre l'hyperprolactinemie, le syndrome extrapyramidal et la prise de poids. Pour une prevention chronique dans cette population, la classe est exclue.

**Je rejette donc sur l'appartenance de classe, etablie par l'identite structurale et par la litterature, et non sur une valeur mesuree — je le signale explicitement**, comme pour la difenpiramide et le xaliproden de ce meme lot.

Le candidat **n'a pas de score d'amarrage** dans le jeu public.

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