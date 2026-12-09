# Audit IA — `S-14506` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_03857` · BroadHub `BROAD_03857`
- **Molecule** : `S-14506` · phase declaree `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.2625` · QED `0.679`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL1590266` | — | `None` | **`1.0`** |
| `CHEMBL297792` | S-3304 | `1.0` | **`0.109`** |
| `CHEMBL279678` | S-ETOMIDATE | `-1.0` | **`0.136`** |
| `CHEMBL2051970` | PIVOPRIL | `2.0` | **`0.082`** |
| `CHEMBL4300766` | LISOFYLLINE, (S)- | `2.0` | **`0.094`** |

## 3. Bioactivites — 37 mesures, 15 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1590266`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 1A | *Homo sapiens* | `Ki` | **`0.98 nM`** |
| Unchecked | *?* | `Potency` | `5011.9 nM` |
| Polyunsaturated fatty acid lipoxygenase ALOX15B | *Homo sapiens* | `Potency` | `6309.6 nM` |
| Cytochrome P450 3A4 | *Homo sapiens* | `Potency` | `7943.3 nM` |
| Microtubule-associated protein tau | *Homo sapiens* | `Potency` | `11220.2 nM` |
| Lethal factor | *Bacillus anthracis* | `Potency` | `12589.3 nM` |
| Lysosomal acid glucosylceramidase | *Homo sapiens* | `Potency` | `12589.3 nM` |
| Tyrosyl-DNA phosphodiesterase 1 | *Homo sapiens* | `Potency` | `18837.5 nM` |
| Aldehyde dehydrogenase 1A1 | *Homo sapiens* | `Potency` | `28183.8 nM` |
| 3-hydroxyacyl-CoA dehydrogenase type-2 | *Homo sapiens* | `Potency` | `31622.8 nM` |
| Lysine-specific demethylase 4E | *Homo sapiens* | `Potency` | `35481.3 nM` |
| 15-hydroxyprostaglandin dehydrogenase [NAD(+)] | *Homo sapiens* | `Potency` | `35481.3 nM` |

> **1 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : 5-hydroxytryptamine receptor 1A a **`0.98 nM`**.

## 4. Litterature

- PubMed strict (`"S-14506"[All Fields]`) : **18** publication(s) — PMID 23692952, 11166326, 11104831

## 5. Analyse

**Agoniste 5-HT1A a `0.98 nM`.**

Identite confirmee : `CHEMBL1590266`, Tanimoto `1.000`. **37 mesures, 15 cibles quantifiees**, dont **5-HT1A `Ki = 0.98 nM`** — soit **102 fois** sous le seuil de `100 nM` du projet. 18 publications PubMed. Le S-14506 est un agoniste 5-HT1A de reference en pharmacologie experimentale.

Une affinite sub-nanomolaire pour un recepteur serotoninergique central est incompatible avec une prevention chronique peripherique : syndrome serotoninergique en association, effets sur la thermoregulation et la vigilance, hypotension.

**Ce candidat appartient a une famille deja largement representee dans ce projet.** Le vivier 15-PGDH compte 50 molecules (27 %) portant un fragment aminergique privilegie, et parmi celles que j'ai auditees les valeurs mesurees s'etendent de `0.36 nM` (D3) a `1100 nM` (NR2B), en passant par sigma-1 `2.6 nM` et l'acetylcholinesterase `3.6 nM`. **Un fait mesure sur l'ensemble du vivier : ces fragments representent 19/40 (48 %) des quarante meilleurs scores d'amarrage contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, test exact de Fisher unilateral `p = 0.0015`.** La fonction de score enrichit donc significativement en pharmacologie SNC promiscue, et ce candidat en est une illustration de plus.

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