# Audit IA — `CHEMBL3317636` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3317636`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(-c2oc(C3CC3)nc2C)cc1S(=O)(=O)Nc1cccc(C#N)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.322 kcal/mol`** (conformations : `-10.137` / `-10.506` kcal/mol)
- Dispersion inter-conformations : `0.369 kcal/mol`
- Nouveaute : Tanimoto max `0.2022` · QED `0.6538`
- Contacts de poche : `15` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 409.47` · `AlogP = 4.21` · `QED = 0.65` · `PSA = 105.22` · `HBA/HBD = 6/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `IC50` | **`11 nM`** |
| Hepatitis C virus | Hepacivirus hominis | `EC50` | **`30 nM`** |

> Hors-cible le plus puissant : **Unchecked a `11 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3317636` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de PI4KIIIbeta a `11 nM`, sous une cible annotee `Unchecked`.**

| Cible | Valeur |
|---|---|
| Phosphatidylinositol 4-kinase type 3-beta (humaine recombinante, Sf9) | **`IC50 = 11 nM`** |
| Virus de l'hepatite C, genotype 1b Con1, cellules HuH7 | `EC50 = 30 nM` |

`11 nM` est **9 fois** sous le seuil de `100 nM`. Le filtre a bien retenu la valeur, mais **le champ `target_pref_name` vaut `Unchecked`** : le dossier automatique affiche donc `Unchecked, 11 nM`, ce qui alerte sans informer. Seul le descriptif d'essai, que le pipeline ne lit pas, nomme la kinase.

**Pourquoi l'identite de la cible change le verdict.** La PI4KIIIbeta est un facteur de l'hote detourne par plusieurs virus a ARN pour construire leurs compartiments de replication ; la concordance entre `11 nM` sur l'enzyme et `30 nM` en antiviral cellulaire confirme que le mecanisme antiviral passe par elle. Mais c'est une kinase de l'hote, essentielle au trafic membranaire au niveau de l'appareil de Golgi. Son inhibition n'est pas un hors-cible banal : c'est l'interruption d'une fonction cellulaire generale.

**Un contre-criblage qui affiche `Unchecked` ne permet aucune de ces lectures.** C'est la variete d'angle mort la plus frequente du projet — je l'ai relevee sur la FAAH a `17 nM`, sur la polymerisation de la tubuline du tivantinib, et ici. Le correctif est de lire `assay_description` quand `target_pref_name` vaut `Unchecked`. Je signale, je ne corrige pas.

Structure : sulfonamide d'aryle sur un oxazole trisubstitue, avec un benzonitrile. `4 contacts polaires`, le maximum du lot, et `QED = 0.654`.

**Rappel de contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. S'y ajoutent 17 coumarines (dont 8 inhibitrices nanomolaires de la MAO-B, 8 sur 8 testees) et 10 tetrahydropyridines de type MPTP.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*