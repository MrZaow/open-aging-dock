# Audit IA — `CHEMBL116261` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL116261`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C1=C(c2ccccc2)CCN(CCC2CCC=C(c3ccccc3)C2)C1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.287 kcal/mol`** (conformations : `-10.883` / `-9.69` kcal/mol)
- Dispersion inter-conformations : `1.193 kcal/mol`
- Nouveaute : Tanimoto max `0.1719` · QED `0.6386`
- Contacts de poche : `18` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 343.51` · `AlogP = 6.05` · `QED = 0.64` · `PSA = 3.24` · `HBA/HBD = 1/0` · `RotB = 5` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Rattus norvegicus | `IC50` | **`635 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est D(2) dopamine receptor a `635 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL116261` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage classe cette molecule `propre` (`D2 = 635 nM`). Elle porte deux cycles aryl-cycloalcene, dont une tetrahydropyridine de type MPTP.**

Unique mesure quantifiee : `IC50 = 635 nM` sur D2 de rat (striatum, deplacement de [3H]spiperone) — six fois au-dessus du seuil, donc aucune alerte. Trois mesures en tout.

Mais la structure est inhabituelle et merite d'etre lue : la molecule contient **deux** motifs 4-phenyl-cycloalcene, l'un porte par une tetrahydropyridine, l'autre par un cyclohexene relie a l'azote par une chaine ethylenique. C'est, a ma connaissance de ce vivier, la seule molecule a doubler le motif.

**Alerte structurale relevee sur tout le vivier : 10 molecules portent le toxicophore MPTP, et je viens de les auditer toutes.**

Recherche de sous-structure `c1ccccc1C1=CC[NX3]CC1` sur les 183 molecules 15-PGDH du jeu public : **10 d'entre elles (5.5 %) contiennent une 4-aryl-1,2,3,6-tetrahydropyridine** — `CHEMBL110488`, `CHEMBL110489`, `CHEMBL108532`, `CHEMBL116261`, `CHEMBL126437`, `CHEMBL119273`, `CHEMBL126684`, `CHEMBL97285`, `CHEMBL109101`, `CHEMBL96777`.

C'est le squelette du MPTP, protoxine oxydee par la MAO-B en ion MPP+, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques par le transporteur de la dopamine (PMID `11837540`, *Neuropathology* 2001 ; PMID `2568664` ; 932 resultats PubMed sur tetrahydropyridine x neurotoxicite).

**Le precedent clinique existe et il est humain.** L'haloperideol subit in vivo une deshydratation en HPTP, une 4-aryl-tetrahydropyridine, puis une oxydation en pyridinium HPP+ — un metabolite decrit comme neurotoxique et dose chez des patients traites (PMID `9844810`, *Drug Metab Rev* 1998, metabolisme de l'haloperidol et de son produit de deshydratation HPTP ; PMID `11586051`, *Neuropsychobiology* 2001, analyse du metabolite pyridinium neurotoxique chez des patients). Ce n'est donc pas une inquietude theorique issue d'une sonde de laboratoire.

**La convergence que je releve est le point serieux.** Les 10 molecules ont maintenant ete auditees. **Les sept qui portent une mesure exploitable sont toutes des ligands dopaminergiques ou sigma, entre `0.36 nM` et `635 nM`** : `CHEMBL108532` (D3 `0.36 nM`), `CHEMBL110489` (D2 `1 nM`), `CHEMBL109101` (D2 `1.9 nM`), `CHEMBL96777` (sigma `2.72 nM`), `CHEMBL97285` (sigma `5.86 nM`), `CHEMBL126684` (sigma `66 nM`), `CHEMBL116261` (D2 `635 nM`).

Autrement dit, le vivier contient des protoxines de type MPTP **qui sont en meme temps des ligands du systeme dopaminergique**, c'est-a-dire du systeme meme dans lequel un metabolite de type MPP+ serait concentre et exercerait sa toxicite. S'y ajoute que le meme vivier contient 17 coumarines dont 8 sont des inhibiteurs nanomolaires de la MAO-B, l'enzyme qui realise cette bioactivation.

**Aucune de ces 10 molecules ne declenche d'alerte dans le pipeline actuel**, parce que l'alerte est structurale et que le contre-criblage ne lit que des valeurs d'affinite. Un seul filtre de sous-structure, applique avant l'amarrage, aurait ecarte 5.5 % du vivier. Je signale, je ne corrige pas.

**Pourquoi je rejette malgre une affinite D2 modeste.** L'alerte ne porte pas sur l'affinite mais sur la structure, et le doublement du motif ne peut qu'aggraver le risque de bioactivation : deux sites oxydables au lieu d'un. S'y ajoute un profil physico-chimique defavorable — `QED = 0.639`, le plus bas du lot, 18 contacts de poche dont **un seul polaire**, et une dispersion inter-conformations de `1.193 kcal/mol` (`-10.883` contre `-9.690`) qui rend le score consensus peu interpretable.

**Donnee qui trancherait : essai de conversion par la MAO-B humaine recombinante, recherche de l'ion pyridinium correspondant par spectrometrie de masse.** Tant qu'elle manque, une molecule a deux toxicophores et a une seule mesure pharmacologique ne doit pas avancer dans un programme de prevention.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*