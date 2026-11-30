# Audit IA — `CHEMBL116731` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL116731`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(c2ccc(C(F)(F)F)cc2)Cc2nc3ccc(F)cc3c(O)c21`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.964 kcal/mol`** (conformations : `-10.434` / `-9.494` kcal/mol)
- Dispersion inter-conformations : `0.940 kcal/mol`
- Nouveaute : Tanimoto max `0.2297` · QED `0.6085`
- Contacts de poche : `12` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A, THR246_A, TYR151_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 375.32` · `AlogP = 5.01` · `QED = 0.61` · `PSA = 50.19` · `HBA/HBD = 3/1` · `RotB = 1` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL116731` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. Les trois mesures de cette molecule decrivent une guerison du paludisme chez la souris.**

Aucune des trois entrees ChEMBL n'est une valeur en `nM` : ce sont un **nombre de guerisons** (`5`) et deux **allongements moyens de survie** (`8.9` et `7.1` jours) chez la souris infectee par *Plasmodium berghei*. Champs sans unite, donc invisibles pour le filtre.

**Paire de congeneres a issue opposee in vivo, separes par `0.013 kcal/mol`.**

`CHEMBL116731` et `CHEMBL115061` partagent le meme chassis tetracyclique quinolinone-dione portant un 4-(trifluoromethyl)phenyle ; ils different par un fluor contre un ethyle sur le noyau aromatique. Leurs seules donnees sont des essais d'efficacite **in vivo** chez la souris infectee par *Plasmodium berghei* :

| | `CHEMBL116731` | `CHEMBL115061` |
|---|---|---|
| Nombre de guerisons | **`5`** | — |
| Allongement moyen de survie | **`8.9` et `7.1`** | `0.2`, `0.4`, `0.0` |
| Score d'amarrage consensus | `-9.964 kcal/mol` | `-9.951 kcal/mol` |

**L'un guerit des souris infectees, l'autre n'a aucun effet mesurable. L'ecart de score d'amarrage entre les deux est de `0.013 kcal/mol`** — soit, a temperature ambiante, un facteur 1.02 sur une constante d'affinite.

Je precise la portee du constat : les deux molecules sont amarrees sur la 15-PGDH et non sur une cible du parasite, donc rien n'exige que le classement reproduise leur efficacite antipaludique. Ce que la paire demontre est plus restreint et plus sur : **deux molecules dont la bioactivite demontree chez l'animal est radicalement differente sont indiscernables pour la fonction de score, et toutes deux invisibles pour le contre-criblage, puisque `nombre de guerisons` et `allongement de survie` n'ont pas d'unite.**

**Ce que cela implique pour ce candidat.** Une molecule qui guerit cinq souris d'une infection a *P. berghei* est biodisponible par voie systemique, atteint des concentrations actives dans le sang et exerce une activite pharmacologique puissante — sur une cible inconnue. Aucune donnee humaine, aucun panel, aucune `IC50` n'existe. **Ce n'est donc ni un candidat propre ni un candidat rejetable : c'est un candidat bioactif non caracterise**, ce qui est la situation la plus couteuse pour un programme.

Les antipaludiques de type quinolinone et acridone agissent principalement sur la detoxification de l'heme ou sur la chaine respiratoire mitochondriale du parasite (cytochrome bc1). Le second mecanisme pose une question directe : **le cytochrome bc1 humain est homologue de celui du parasite**, et l'inhibition de la chaine respiratoire est une toxicite a connaitre absolument dans un programme de longevite, ou la fonction mitochondriale est un critere d'efficacite.

Alertes physicochimiques : `cLogP = 5.01`, au-dela de la limite de Lipinski ; `QED = 0.609` ; **12 contacts de poche, le minimum du lot, dont un seul polaire** ; dispersion inter-conformations de `0.940 kcal/mol`.

**Donnees requises, par ordre de priorite : respiration mitochondriale sur cellules humaines (effet sur le complexe III), cytotoxicite sur lignees primaires, puis dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*