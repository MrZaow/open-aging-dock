# Audit IA — `CHEMBL126684` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL126684`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCN1CC=C(c2ccc(F)cc2)CC1)c1ccc(Br)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.127 kcal/mol`** (conformations : `-10.663` / `-9.591` kcal/mol)
- Dispersion inter-conformations : `1.072 kcal/mol`
- Nouveaute : Tanimoto max `0.1806` · QED `0.6759`
- Contacts de poche : `18` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 388.28` · `AlogP = 4.95` · `QED = 0.68` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `IC50` | **`66 nM`** |
| D(2) dopamine receptor | Bos taurus | `IC50` | **`13000 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `66 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL126684` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma a `66 nM`, sur une structure tres proche du metabolite neurotoxique de l'haloperidol.**

| Cible | Organisme | Valeur |
|---|---|---|
| Recepteur sigma | *Homo sapiens* | `IC50 = 66 nM` |
| D2 | *Bos taurus* | `IC50 = 13000 nM` |

`66 nM` est sous le seuil de `100 nM` du projet. Je signale que le radioligand employe est le [3H]halopericol, qui reconnait les deux sous-types sigma : la valeur est une affinite sigma globale.

**Mais l'argument decisif est structural.** La molecule est une 4-(4-fluorophenyl)-1,2,3,6-tetrahydropyridine N-alkylee par une chaine 3-oxopropyle portant un 4-bromophenyle. Cette architecture — cetone aryle, chaine a trois carbones, aryl-tetrahydropyridine — **est celle du HPTP, le produit de deshydratation de l'haloperidol**, au remplacement pres du chlore par un brome.

**Alerte structurale relevee sur tout le vivier : 10 molecules portent le toxicophore MPTP, et je viens de les auditer toutes.**

Recherche de sous-structure `c1ccccc1C1=CC[NX3]CC1` sur les 183 molecules 15-PGDH du jeu public : **10 d'entre elles (5.5 %) contiennent une 4-aryl-1,2,3,6-tetrahydropyridine** — `CHEMBL110488`, `CHEMBL110489`, `CHEMBL108532`, `CHEMBL116261`, `CHEMBL126437`, `CHEMBL119273`, `CHEMBL126684`, `CHEMBL97285`, `CHEMBL109101`, `CHEMBL96777`.

C'est le squelette du MPTP, protoxine oxydee par la MAO-B en ion MPP+, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques par le transporteur de la dopamine (PMID `11837540`, *Neuropathology* 2001 ; PMID `2568664` ; 932 resultats PubMed sur tetrahydropyridine x neurotoxicite).

**Le precedent clinique existe et il est humain.** L'haloperideol subit in vivo une deshydratation en HPTP, une 4-aryl-tetrahydropyridine, puis une oxydation en pyridinium HPP+ — un metabolite decrit comme neurotoxique et dose chez des patients traites (PMID `9844810`, *Drug Metab Rev* 1998, metabolisme de l'haloperidol et de son produit de deshydratation HPTP ; PMID `11586051`, *Neuropsychobiology* 2001, analyse du metabolite pyridinium neurotoxique chez des patients). Ce n'est donc pas une inquietude theorique issue d'une sonde de laboratoire.

**La convergence que je releve est le point serieux.** Les 10 molecules ont maintenant ete auditees. **Les sept qui portent une mesure exploitable sont toutes des ligands dopaminergiques ou sigma, entre `0.36 nM` et `635 nM`** : `CHEMBL108532` (D3 `0.36 nM`), `CHEMBL110489` (D2 `1 nM`), `CHEMBL109101` (D2 `1.9 nM`), `CHEMBL96777` (sigma `2.72 nM`), `CHEMBL97285` (sigma `5.86 nM`), `CHEMBL126684` (sigma `66 nM`), `CHEMBL116261` (D2 `635 nM`).

Autrement dit, le vivier contient des protoxines de type MPTP **qui sont en meme temps des ligands du systeme dopaminergique**, c'est-a-dire du systeme meme dans lequel un metabolite de type MPP+ serait concentre et exercerait sa toxicite. S'y ajoute que le meme vivier contient 17 coumarines dont 8 sont des inhibiteurs nanomolaires de la MAO-B, l'enzyme qui realise cette bioactivation.

**Aucune de ces 10 molecules ne declenche d'alerte dans le pipeline actuel**, parce que l'alerte est structurale et que le contre-criblage ne lit que des valeurs d'affinite. Un seul filtre de sous-structure, applique avant l'amarrage, aurait ecarte 5.5 % du vivier. Je signale, je ne corrige pas.

Le cas de l'haloperidol est precisement celui qu'il faut avoir en tete ici : un medicament commercialise, dont une fraction est deshydratee in vivo en tetrahydropyridine puis oxydee en pyridinium neurotoxique, dose chez des patients traites (PMID `11586051`). **Cette molecule n'a pas besoin d'etre deshydratee : elle est deja sous la forme tetrahydropyridine.**

Deux mesures au dossier, 18 contacts de poche dont un seul polaire, dispersion inter-conformations de `1.072 kcal/mol`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*