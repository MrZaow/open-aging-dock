# Audit IA — `CHEMBL108532` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL108532`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1cccc(C#CCCN2CC=C(c3ccccc3)CC2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.392 kcal/mol`** (conformations : `-10.466` / `-10.318` kcal/mol)
- Dispersion inter-conformations : `0.148 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.69`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 302.42` · `AlogP = 3.80` · `QED = 0.69` · `PSA = 29.26` · `HBA/HBD = 2/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 13 mesures ChEMBL, 5 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(3) dopamine receptor | Homo sapiens | `Ki` | **`0.36 nM`** |
| D(2) dopamine receptor | Homo sapiens | `EC50` | **`9.8 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`18 nM`** |
| Adrenergic receptor alpha-1 | Rattus norvegicus | `Ki` | **`107 nM`** |
| 5-hydroxytryptamine receptor 1A | Rattus norvegicus | `Ki` | **`1547 nM`** |

> Hors-cible le plus puissant : **D(3) dopamine receptor a `0.36 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL108532` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand D3 a `0.36 nM` — le hors-cible le plus puissant rencontre en 129 audits.**

| Cible | Organisme | Valeur |
|---|---|---|
| D3 | *Homo sapiens* | **`Ki = 0.36 nM`** |
| D2 (mitogenese) | *Homo sapiens* | `EC50 = 9.8 nM` |
| D2 ([3H]NPA) | *Rattus norvegicus* | `Ki = 18 nM` |
| Adrenergique alpha-1 | *Rattus norvegicus* | `Ki = 107 nM` |
| 5-HT1A | *Rattus norvegicus* | `Ki = 1547 nM` |

`0.36 nM` est **278 fois** sous le seuil de `100 nM` du projet. La selectivite D3 / D2 est d'un facteur **50**, ce qui place cette molecule parmi les ligands D3 selectifs caracterises — une classe activement exploree en addictologie (152 resultats PubMed sur la requete D3 selectif, verifies cette session).

Treize mesures au dossier : ce n'est pas une valeur isolee, c'est une sonde pharmacologique documentee. Le filtre de nouveaute du projet la rapporte pourtant a `max_tanimoto = 0.1667`, donc `nouvelle` — parce que la nouveaute n'est mesuree que contre les actifs 15-PGDH connus, jamais contre la pharmacopee ni contre les sondes publiees. **C'est le meme defaut de perimetre qui avait fait declarer `nouvelle` l'englitazone, une glitazone de phase 2, dans un lot precedent.**

**Alerte structurale relevee sur tout le vivier : 10 molecules portent le toxicophore MPTP, et je viens de les auditer toutes.**

Recherche de sous-structure `c1ccccc1C1=CC[NX3]CC1` sur les 183 molecules 15-PGDH du jeu public : **10 d'entre elles (5.5 %) contiennent une 4-aryl-1,2,3,6-tetrahydropyridine** — `CHEMBL110488`, `CHEMBL110489`, `CHEMBL108532`, `CHEMBL116261`, `CHEMBL126437`, `CHEMBL119273`, `CHEMBL126684`, `CHEMBL97285`, `CHEMBL109101`, `CHEMBL96777`.

C'est le squelette du MPTP, protoxine oxydee par la MAO-B en ion MPP+, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques par le transporteur de la dopamine (PMID `11837540`, *Neuropathology* 2001 ; PMID `2568664` ; 932 resultats PubMed sur tetrahydropyridine x neurotoxicite).

**Le precedent clinique existe et il est humain.** L'haloperideol subit in vivo une deshydratation en HPTP, une 4-aryl-tetrahydropyridine, puis une oxydation en pyridinium HPP+ — un metabolite decrit comme neurotoxique et dose chez des patients traites (PMID `9844810`, *Drug Metab Rev* 1998, metabolisme de l'haloperidol et de son produit de deshydratation HPTP ; PMID `11586051`, *Neuropsychobiology* 2001, analyse du metabolite pyridinium neurotoxique chez des patients). Ce n'est donc pas une inquietude theorique issue d'une sonde de laboratoire.

**La convergence que je releve est le point serieux.** Les 10 molecules ont maintenant ete auditees. **Les sept qui portent une mesure exploitable sont toutes des ligands dopaminergiques ou sigma, entre `0.36 nM` et `635 nM`** : `CHEMBL108532` (D3 `0.36 nM`), `CHEMBL110489` (D2 `1 nM`), `CHEMBL109101` (D2 `1.9 nM`), `CHEMBL96777` (sigma `2.72 nM`), `CHEMBL97285` (sigma `5.86 nM`), `CHEMBL126684` (sigma `66 nM`), `CHEMBL116261` (D2 `635 nM`).

Autrement dit, le vivier contient des protoxines de type MPTP **qui sont en meme temps des ligands du systeme dopaminergique**, c'est-a-dire du systeme meme dans lequel un metabolite de type MPP+ serait concentre et exercerait sa toxicite. S'y ajoute que le meme vivier contient 17 coumarines dont 8 sont des inhibiteurs nanomolaires de la MAO-B, l'enzyme qui realise cette bioactivation.

**Aucune de ces 10 molecules ne declenche d'alerte dans le pipeline actuel**, parce que l'alerte est structurale et que le contre-criblage ne lit que des valeurs d'affinite. Un seul filtre de sous-structure, applique avant l'amarrage, aurait ecarte 5.5 % du vivier. Je signale, je ne corrige pas.

Structure : 3-aminophenyl relie par un bras butynyle a une 4-phenyl-1,2,3,6-tetrahydropyridine. L'aniline primaire libre ajoute un risque propre de metabolite reactif par N-oxydation.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*