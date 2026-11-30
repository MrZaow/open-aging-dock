# Audit IA — `CHEMBL109101` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL109101`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1ccc(C#CCCN2CC=C(c3ccccc3)CC2)nc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.812 kcal/mol`** (conformations : `-9.706` / `-9.919` kcal/mol)
- Dispersion inter-conformations : `0.213 kcal/mol`
- Nouveaute : Tanimoto max `0.1714` · QED `0.8855`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 303.41` · `AlogP = 3.19` · `QED = 0.89` · `PSA = 42.15` · `HBA/HBD = 3/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 16 mesures ChEMBL, 7 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Homo sapiens | `EC50` | **`1.3 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`1.9 nM`** |
| D(3) dopamine receptor | Homo sapiens | `Ki` | **`2.6 nM`** |
| Adrenergic receptor alpha-1 | Rattus norvegicus | `Ki` | **`57.5 nM`** |
| 5-hydroxytryptamine receptor 1A | Rattus norvegicus | `Ki` | **`69 nM`** |
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`371 nM`** |
| D(1A) dopamine receptor | Rattus norvegicus | `Ki` | **`10000 nM`** |

> Hors-cible le plus puissant : **D(2) dopamine receptor a `1.3 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL109101` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand D2/D3 a `1.9` et `2.6 nM`, et c'est la molecule au meilleur `QED` de tout le vivier.**

| Cible | Organisme | Valeur |
|---|---|---|
| D2 (mitogenese) | *Homo sapiens* | **`EC50 = 1.3 nM`** |
| D2 ([3H]NPA) | *Rattus norvegicus* | **`Ki = 1.9 nM`** |
| D3 | *Homo sapiens* | **`Ki = 2.6 nM`** |
| Adrenergique alpha-1 | *Rattus norvegicus* | `Ki = 57.5 nM` |
| 5-HT1A | *Rattus norvegicus* | `Ki = 69 nM` |
| D4 | *Homo sapiens* | `Ki = 371 nM` |
| D1A | *Rattus norvegicus* | `Ki = 10000 nM` |

**Cinq cibles sous le seuil de `100 nM`**, sur 16 mesures. Le profil — D2 et D3 equipotents a quelques nanomolaires, alpha-1 et 5-HT1A a quelques dizaines — est celui d'un agoniste dopaminergique a large spectre.

**`QED = 0.8855` : c'est la valeur la plus elevee des 183 molecules du vivier 15-PGDH.** Le QED mesure la ressemblance a un medicament oral — petite taille, lipophilie moderee, peu de violations. Cette molecule est donc, selon le descripteur que le pipeline affiche en premier apres le score, le meilleur candidat du jeu. Elle est aussi un agoniste D2 a `1.9 nM` porte par un toxicophore MPTP.

**Je signale ce cas comme la demonstration la plus courte de ce qui manque au classement : un score d'amarrage et un QED eleves ne disent rien de ce que la molecule fait.** Ici les deux descripteurs affiches sont excellents, et les deux informations decisives — 16 mesures nanomolaires et une alerte structurale — n'apparaissent nulle part dans le dossier automatique.

**Alerte structurale relevee sur tout le vivier : 10 molecules portent le toxicophore MPTP, et je viens de les auditer toutes.**

Recherche de sous-structure `c1ccccc1C1=CC[NX3]CC1` sur les 183 molecules 15-PGDH du jeu public : **10 d'entre elles (5.5 %) contiennent une 4-aryl-1,2,3,6-tetrahydropyridine** — `CHEMBL110488`, `CHEMBL110489`, `CHEMBL108532`, `CHEMBL116261`, `CHEMBL126437`, `CHEMBL119273`, `CHEMBL126684`, `CHEMBL97285`, `CHEMBL109101`, `CHEMBL96777`.

C'est le squelette du MPTP, protoxine oxydee par la MAO-B en ion MPP+, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques par le transporteur de la dopamine (PMID `11837540`, *Neuropathology* 2001 ; PMID `2568664` ; 932 resultats PubMed sur tetrahydropyridine x neurotoxicite).

**Le precedent clinique existe et il est humain.** L'haloperideol subit in vivo une deshydratation en HPTP, une 4-aryl-tetrahydropyridine, puis une oxydation en pyridinium HPP+ — un metabolite decrit comme neurotoxique et dose chez des patients traites (PMID `9844810`, *Drug Metab Rev* 1998, metabolisme de l'haloperidol et de son produit de deshydratation HPTP ; PMID `11586051`, *Neuropsychobiology* 2001, analyse du metabolite pyridinium neurotoxique chez des patients). Ce n'est donc pas une inquietude theorique issue d'une sonde de laboratoire.

**La convergence que je releve est le point serieux.** Les 10 molecules ont maintenant ete auditees. **Les sept qui portent une mesure exploitable sont toutes des ligands dopaminergiques ou sigma, entre `0.36 nM` et `635 nM`** : `CHEMBL108532` (D3 `0.36 nM`), `CHEMBL110489` (D2 `1 nM`), `CHEMBL109101` (D2 `1.9 nM`), `CHEMBL96777` (sigma `2.72 nM`), `CHEMBL97285` (sigma `5.86 nM`), `CHEMBL126684` (sigma `66 nM`), `CHEMBL116261` (D2 `635 nM`).

Autrement dit, le vivier contient des protoxines de type MPTP **qui sont en meme temps des ligands du systeme dopaminergique**, c'est-a-dire du systeme meme dans lequel un metabolite de type MPP+ serait concentre et exercerait sa toxicite. S'y ajoute que le meme vivier contient 17 coumarines dont 8 sont des inhibiteurs nanomolaires de la MAO-B, l'enzyme qui realise cette bioactivation.

**Aucune de ces 10 molecules ne declenche d'alerte dans le pipeline actuel**, parce que l'alerte est structurale et que le contre-criblage ne lit que des valeurs d'affinite. Un seul filtre de sous-structure, applique avant l'amarrage, aurait ecarte 5.5 % du vivier. Je signale, je ne corrige pas.

Structure : 5-amino-2-pyridyl relie par un bras butynyle a une 4-phenyl-tetrahydropyridine. C'est l'analogue azote de `CHEMBL108532` (D3 `0.36 nM`) : remplacer le phenyle du cote amine par une pyridine divise l'affinite D3 par 7 et multiplie l'affinite D2 par 9.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*