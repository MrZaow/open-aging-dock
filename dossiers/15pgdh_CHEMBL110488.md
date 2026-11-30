# Audit IA — `CHEMBL110488` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL110488`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C(#Cc1ccccn1)CCN1CC=C(c2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.4 kcal/mol`** (conformations : `-10.579` / `-10.221` kcal/mol)
- Dispersion inter-conformations : `0.358 kcal/mol`
- Nouveaute : Tanimoto max `0.1818` · QED `0.8021`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 288.39` · `AlogP = 3.61` · `QED = 0.80` · `PSA = 16.13` · `HBA/HBD = 2/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`134.9 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est D(2) dopamine receptor a `134.9 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL110488` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage classe cette molecule `propre` (`D2 Ki = 134.9 nM`, au-dessus du seuil). Elle porte le squelette du MPTP.**

Unique mesure quantifiee : `Ki = 134.9 nM` sur D2 de rat (membranes striatales). Le filtre, qui ne lit que des valeurs, conclut a l'absence d'alerte. Mais la molecule est une **4-phenyl-1,2,3,6-tetrahydropyridine** — verifie par sous-structure SMARTS cette session.

**Alerte systemique relevee sur tout le vivier : 10 molecules portent le toxicophore MPTP.** Par recherche de sous-structure sur les 183 molecules 15-PGDH, **10 d'entre elles (5.5 %) contiennent une 4-aryl-1,2,3,6-tetrahydropyridine** — `CHEMBL110488`, `CHEMBL110489`, `CHEMBL108532`, `CHEMBL116261`, `CHEMBL126437`, `CHEMBL119273`, `CHEMBL126684`, `CHEMBL97285`, `CHEMBL109101`, `CHEMBL96777`. C'est le squelette exact du MPTP, protoxine convertie par la MAO-B en MPP+, un poison du complexe I mitochondrial qui detruit selectivement les neurones dopaminergiques nigro-stries (PMID `2568664` ; PMID `11837540`, *Neuropathology* 2001, neurotoxicite du MPTP ; 932 resultats PubMed sur tetrahydropyridine x neurotoxicite).

Cette alerte est **structurale et non pharmacologique** : elle ne depend d'aucune mesure, elle ne peut donc pas etre levee par un contre-criblage d'affinite, et aucun des dossiers automatiques ne la mentionne. Une 4-aryl-tetrahydropyridine ne devrait pas entrer dans un programme de vieillissement sans un test de conversion par la MAO-B et une evaluation de la toxicite dopaminergique.

**Convergence a signaler.** Le meme vivier contient 17 coumarines dont les quatre caracterisees sont des inhibiteurs MAO-B nanomolaires, et 10 protoxines activees par la MAO-B. Le criblage a donc enrichi simultanement en inhibiteurs et en substrats d'une meme enzyme. Les deux familles passent le contre-criblage actuel sans declencher d'alerte.

**Sur cette molecule precisement.** Le fragment 4-phenyl-tetrahydropyridine est porte tel quel, N-alkyle par une chaine butynyle reliee a une pyridine. La N-alkylation ne supprime pas la toxicite : le MPTP lui-meme est N-methyle, et l'oxydation par la MAO-B porte sur le carbone alpha de l'azote, qui reste accessible ici. `cLogP = 3.61`, `MW = 288.4` : la molecule franchira la barriere hemato-encephalique, condition necessaire de la neurotoxicite du MPTP.

S'y ajoute le `Ki` de `134.9 nM` sur D2 : une affinite dopaminergique modeste mais reelle, qui concentre la molecule precisement dans le systeme qu'un metabolite de type MPP+ detruirait.

**Je rejette sur la base d'une alerte structurale, pas d'une mesure.** C'est une position que je dois justifier : aucun essai ne montre que cette molecule est neurotoxique. Mais la 4-aryl-tetrahydropyridine est l'un des rares toxicophores dont le mecanisme est etabli au point d'etre utilise comme outil pour **fabriquer** un modele animal de maladie de Parkinson. Dans un programme dont la finalite est la prevention chez le sujet age, le rapport benefice-risque d'un tel fragment ne se discute pas.

**Donnee qui trancherait : essai de conversion par la MAO-B humaine recombinante (formation de l'ion pyridinium), sur cette molecule et sur les neuf autres tetrahydropyridines du vivier.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*