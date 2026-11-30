# Audit IA — `CHEMBL97285` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL97285`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(C2=CCN(CCCCc3ccncc3)CC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.003 kcal/mol`** (conformations : `-10.303` / `-9.702` kcal/mol)
- Dispersion inter-conformations : `0.601 kcal/mol`
- Nouveaute : Tanimoto max `0.2121` · QED `0.7304`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, SER193_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 306.45` · `AlogP = 4.50` · `QED = 0.73` · `PSA = 16.13` · `HBA/HBD = 2/0` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`5.86 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`957 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `5.86 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL97285` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma a `5.86 nM`.**

| Cible | Valeur |
|---|---|
| Recepteur sigma (cerveau de cobaye) | `Ki = 5.86 nM` |
| D2 (striatum de rat) | `Ki = 957 nM` |

`5.86 nM` est **17 fois** sous le seuil de `100 nM`, avec une selectivite sigma / D2 d'un facteur **163** : c'est une reconnaissance sigma veritable.

**Alerte structurale relevee sur tout le vivier : 10 molecules portent le toxicophore MPTP, et je viens de les auditer toutes.**

Recherche de sous-structure `c1ccccc1C1=CC[NX3]CC1` sur les 183 molecules 15-PGDH du jeu public : **10 d'entre elles (5.5 %) contiennent une 4-aryl-1,2,3,6-tetrahydropyridine** — `CHEMBL110488`, `CHEMBL110489`, `CHEMBL108532`, `CHEMBL116261`, `CHEMBL126437`, `CHEMBL119273`, `CHEMBL126684`, `CHEMBL97285`, `CHEMBL109101`, `CHEMBL96777`.

C'est le squelette du MPTP, protoxine oxydee par la MAO-B en ion MPP+, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques par le transporteur de la dopamine (PMID `11837540`, *Neuropathology* 2001 ; PMID `2568664` ; 932 resultats PubMed sur tetrahydropyridine x neurotoxicite).

**Le precedent clinique existe et il est humain.** L'haloperideol subit in vivo une deshydratation en HPTP, une 4-aryl-tetrahydropyridine, puis une oxydation en pyridinium HPP+ — un metabolite decrit comme neurotoxique et dose chez des patients traites (PMID `9844810`, *Drug Metab Rev* 1998, metabolisme de l'haloperidol et de son produit de deshydratation HPTP ; PMID `11586051`, *Neuropsychobiology* 2001, analyse du metabolite pyridinium neurotoxique chez des patients). Ce n'est donc pas une inquietude theorique issue d'une sonde de laboratoire.

**La convergence que je releve est le point serieux.** Les 10 molecules ont maintenant ete auditees. **Les sept qui portent une mesure exploitable sont toutes des ligands dopaminergiques ou sigma, entre `0.36 nM` et `635 nM`** : `CHEMBL108532` (D3 `0.36 nM`), `CHEMBL110489` (D2 `1 nM`), `CHEMBL109101` (D2 `1.9 nM`), `CHEMBL96777` (sigma `2.72 nM`), `CHEMBL97285` (sigma `5.86 nM`), `CHEMBL126684` (sigma `66 nM`), `CHEMBL116261` (D2 `635 nM`).

Autrement dit, le vivier contient des protoxines de type MPTP **qui sont en meme temps des ligands du systeme dopaminergique**, c'est-a-dire du systeme meme dans lequel un metabolite de type MPP+ serait concentre et exercerait sa toxicite. S'y ajoute que le meme vivier contient 17 coumarines dont 8 sont des inhibiteurs nanomolaires de la MAO-B, l'enzyme qui realise cette bioactivation.

**Aucune de ces 10 molecules ne declenche d'alerte dans le pipeline actuel**, parce que l'alerte est structurale et que le contre-criblage ne lit que des valeurs d'affinite. Un seul filtre de sous-structure, applique avant l'amarrage, aurait ecarte 5.5 % du vivier. Je signale, je ne corrige pas.

Structure : 4-(4-methylphenyl)-1,2,3,6-tetrahydropyridine N-alkylee par une chaine butyle portant une pyridine. Le toxicophore porte ici un tolyle au lieu d'un phenyle — une substitution qui, dans la serie MPTP, ne supprime pas la conversion par la MAO-B.

`QED = 0.730`, 15 contacts de poche dont **un seul polaire**. Deux mesures seulement au dossier : la molecule n'a pas ete trouvee inactive ailleurs, elle n'a pas ete testee. Au vu du profil de ses sept congeneres du vivier, tous dopaminergiques ou sigma, l'absence de panel est une lacune et non une garantie.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*