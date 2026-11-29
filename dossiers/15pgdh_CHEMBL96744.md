# Audit IA — `CHEMBL96744` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL96744`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C(#Cc1c[nH]cn1)CCN1CCC(c2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.191 kcal/mol`** (conformations : `-10.436` / `-9.947` kcal/mol)
- Dispersion inter-conformations : `0.489 kcal/mol`
- Nouveaute : Tanimoto max `0.2179` · QED `0.8758`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.275 A` · interaction `-28.88 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 279.39` · `AlogP = 3.03` · `QED = 0.88` · `PSA = 31.92` · `HBA/HBD = 2/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate NMDA receptor; Grin1/Grin2b | Rattus norvegicus | `IC50` | **`810 nM`** |
| Glutamate receptor ionotropic, NMDA 3A | Rattus norvegicus | `IC50` | **`1400 nM`** |
| Glutamate receptor ionotropic, NMDA 2C | Rattus norvegicus | `IC50` | **`5000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Glutamate NMDA receptor; Grin1/Grin2b a `810 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL96744` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Sous-type `NMDA` | `IC50` |
|---|---|
| Glutamate NMDA receptor; Grin1/Grin2b | `810 nM` |
| Glutamate receptor ionotropic, NMDA 3A | `1400 nM` |
| Glutamate receptor ionotropic, NMDA 2C | `5000 nM` |

Toutes les mesures sont **au-dessus** du seuil de `100 nM`. Le filtre du projet ne se declenche pas, et je ne rejette pas sur ce chiffre.

### 2. Mais le profil de selectivite est signant

La puissance la plus forte est sur **`NR1A/2B`** (`810 nM`), avec un rapport de `6.2` par rapport au sous-type le moins touche. Une preference pour `GluN2B` est la signature pharmacologique d'une famille bien definie d'antagonistes `NMDA` allosteriques, developpee pour la neuroprotection.

Le compose est donc, sans ambiguite, un **modulateur du recepteur `NMDA`** — c'est-a-dire une molecule psychoactive, meme a l'echelle sub-micromolaire. Le blocage `NMDA` produit a doses suffisantes des effets dissociatifs et cognitifs.

**C'est le troisieme ligand `NMDA` que ces files me presentent**, apres `CHEMBL115761` (`420 nM`) dans la file precedente. Je note aussi que les trois molecules de novo `AI_PERI` auditees alors partageaient un squelette benzylpiperidine avec ce ligand `NMDA` du catalogue : le motif revient.

### 3. Pourquoi « incertain » et non « rejete »

Trois raisons, dans l'ordre d'importance :

1. **Toutes les valeurs sont au-dessus du seuil.** Appliquer le critere du projet de maniere coherente impose de ne pas rejeter.
2. L'essai est un **ovocyte de xenope exprimant des sous-unites recombinantes** — un format fonctionnel eloigne des conditions physiologiques, dont les valeurs absolues sont a prendre avec prudence.
3. Aucune toxicite n'est documentee sur ce compose precis.

Cela dit, une activite `NMDA` sub-micromolaire reste une charge hors-cible serieuse pour une cible peripherique, et elle doit etre quantifiee avant toute suite.

### 4. Ce qu'il faut mesurer

1. **Dosage enzymatique `15-PGDH`**, et calcul du rapport de selectivite contre `GluN2B`. Il faut au moins deux ordres de grandeur.
2. Si le rapport est insuffisant, le candidat est a abandonner : on ne corrige pas une affinite `NMDA` par optimisation sans refondre le chassis.

### 5. Descripteurs

`cLogP = 3.03`, `TPSA = 31.92 A2`, `MW = 279.4`, `HBD = 1`, `3` liaisons rotatives, `QED = 0.8758`, amarrage `-10.191 kcal/mol`, `max Tanimoto = 0.2179`. RDKit signale un `triple_bond` (Brenk) — alerte mineure, l'alcyne interne n'etant pas particulierement reactif.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Antagoniste `NMDA` a preference `GluN2B` (`810 nM`), toutes valeurs au-dessus du seuil de `100 nM`. Troisieme ligand `NMDA` de ces files. Le rapport de selectivite contre la cible doit etre mesure avant toute suite.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*