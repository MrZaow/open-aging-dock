# Audit IA — `xaliproden` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_04703` · BroadHub `BROAD_04703`
- **Molecule** : `xaliproden` · phase declaree `Phase 3`
- **InChIKey recalcule depuis le SMILES** : `WJJYZXPHLSLMGE-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.25` · QED `0.5208`

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1512580`** (XALIPRODEN, `max_phase = 3.0`)

## 3. Bioactivites — 17 mesures, 4 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1512580`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| DNA repair nuclease/redox regulator APEX1 | *Homo sapiens* | `Potency` | `17782.8 nM` |
| Ubiquitin carboxyl-terminal hydrolase 1 | *Homo sapiens* | `Potency` | `19952.6 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `19952.6 nM` |
| Bile salt export pump | *Homo sapiens* | `IC50` | `117100 nM` |

> Aucune activite annotee sous `100 nM`. La plus puissante est DNA repair nuclease/redox regulator APEX1 a `17782.8 nM`.

## 4. Litterature

- PubMed strict (`"xaliproden"[All Fields]`) : **52** publication(s) — PMID 42309342, 41876014, 39936416

## 5. Analyse

**Un candidat de phase 3, declare sans donnee, dont la pharmacologie principale est absente de ChEMBL.**

Identite confirmee par InChIKey exact : `CHEMBL1512580`, `XALIPRODEN`, `max_phase = 3.0`. **17 mesures, 4 cibles quantifiees, aucune sous `100 nM`** : APEX1 `Potency 17782.8 nM`, UCHL1 `19952.6 nM`, SARS-CoV-2 `19952.6 nM`, pompe d'export des sels biliaires `117100 nM`. 52 publications PubMed.

**Un contre-criblage qui aurait resolu l'identite conclurait donc `propre`.** Or le xaliproden est un **agoniste du recepteur 5-HT1A** developpe jusqu'en phase 3 dans la sclerose laterale amyotrophique et la maladie d'Alzheimer. **Son activite 5-HT1A ne figure dans aucune des 17 mesures en `nM`.**

**Troisieme occurrence de la meme configuration dans ce seul lot**, apres la difenpiramide (AINS, aucune mesure COX) et le flubendazole (antitubuline, aucune mesure tubuline). **Pour ces trois medicaments, la pharmacologie qui a motive leur developpement clinique est absente de ChEMBL, et les mesures presentes sont des criblages secondaires sans rapport.** C'est une limite de la base, pas du pipeline — mais elle a une consequence directe : **un contre-criblage fonde sur la seule presence de valeurs ne peut pas detecter la pharmacologie d'un medicament connu.** La seule parade est de lire la classe therapeutique attachee au nom.

**Sur le fond.** Le vivier 15-PGDH contient deja de nombreux ligands serotoninergiques, dont `S-14506` dans ce meme lot a `0.98 nM` sur 5-HT1A. Une activite 5-HT1A centrale est incompatible avec une prevention chronique peripherique. **Je rejette sur l'appartenance de classe, etablie par le nom et la litterature, et non sur une valeur mesuree — je le signale explicitement.**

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