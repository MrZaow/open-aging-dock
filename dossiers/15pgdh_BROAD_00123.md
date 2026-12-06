# Audit IA — `A-674563` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_00123` · BroadHub `BROAD_00123`
- **Molecule** : `A-674563` · phase declaree `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `BPNUQXPIQBZCMR-IBGZPJMESA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.2152` · QED `0.5482`

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL379218`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 525 mesures, 391 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL379218`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Dual specificity protein kinase CLK2 | *Homo sapiens* | `Kd` | **`0.51 nM`** |
| Dual specificity protein kinase CLK4 | *Homo sapiens* | `Kd` | **`0.53 nM`** |
| Dual specificity protein kinase CLK1 | *Homo sapiens* | `Kd` | **`1.4 nM`** |
| Dual specificity tyrosine-phosphorylation-regulated kinase 1A | *Homo sapiens* | `EC50` | **`2 nM`** |
| Dual specificity tyrosine-phosphorylation-regulated kinase 1B | *Homo sapiens* | `Kd` | **`3.9 nM`** |
| Protein kinase C eta type | *Homo sapiens* | `Kd` | **`9.5 nM`** |
| RAC-alpha serine/threonine-protein kinase | *Homo sapiens* | `Ki` | **`11 nM`** |
| Protein kinase C epsilon type | *Homo sapiens* | `Kd` | **`11 nM`** |
| Protein kinase C theta type | *Homo sapiens* | `Kd` | **`12 nM`** |
| Citron Rho-interacting kinase | *Homo sapiens* | `Kd` | **`13 nM`** |
| cAMP-dependent protein kinase (PKA) | *Homo sapiens* | `Ki` | **`16 nM`** |
| cGMP-dependent protein kinase 2 | *Homo sapiens* | `Kd` | **`19 nM`** |

> **28 cible(s) sous le seuil de `100 nM` du projet** sur 391 quantifiees. La plus puissante : Dual specificity protein kinase CLK2 a **`0.51 nM`**.

## 4. Litterature

- PubMed strict (`"A-674563"[All Fields]`) : **19** publication(s) — PMID 42886762, 39066803, 39011110

## 5. Analyse

**Le dossier de bioactivite le plus fourni de tout ce projet : 525 mesures, 391 cibles quantifiees, 28 sous le seuil de `100 nM`. Le contre-criblage en annonce zero.**

Les plus puissantes : CLK2 `Kd = 0.51 nM`, CLK4 `0.53 nM`, CLK1 `1.4 nM`, DYRK `2` et `3.9 nM`, PKC-eta `9.5 nM`. **Vingt-huit cibles distinctes sous `100 nM` dans un panel de 391 kinases : ce n'est pas une sonde selective, c'est un inhibiteur de kinase massivement promiscue.**

**Ce candidat est le plus demonstratif du lot pour une raison methodologique.** La recherche par nom (`A-674563`) ne rend **aucun** resultat dans ChEMBL, et la recherche par similarite de SMILES rend **zero voisin a 90 %**. Seule l'interrogation par InChIKey exact, recalcule localement, retrouve `CHEMBL379218` et ses 525 mesures. **Deux des trois methodes de resolution auraient confirme le verdict `propre` sur la molecule la mieux caracterisee du lot.**

**Sur le fond.** Un compose actif sous `100 nM` sur 28 kinases sans parente fonctionnelle ne peut etre exploite dans aucun programme chronique : la selectivite ne s'obtient pas par optimisation a partir d'un tel point de depart, et les effets observes in vivo seraient inattribuables. Les CLK et les DYRK regulent l'epissage alternatif et la phosphorylation de tau — leur inhibition a l'echelle sub-nanomolaire est une perturbation cellulaire globale.

Le candidat **n'a pas de score d'amarrage** dans le jeu public : il figure dans la liste sans avoir ete evalue.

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