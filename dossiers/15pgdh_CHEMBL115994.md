# Audit IA — `CHEMBL115994` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115994`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(Cc1ccc(OC(F)(F)F)cc1)Nc1cc(C2CC2)[nH]n1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.764 kcal/mol`** (conformations : `-9.986` / `-9.542` kcal/mol)
- Dispersion inter-conformations : `0.444 kcal/mol`
- Nouveaute : Tanimoto max `0.2162` · QED `0.8856`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 325.29` · `AlogP = 3.37` · `QED = 0.89` · `PSA = 67.01` · `HBA/HBD = 3/2` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cyclin-dependent kinase 2 | Homo sapiens | `IC50` | **`66.99 nM`** |
| Cyclin-dependent kinase 2/cyclin A | Homo sapiens | `IC50` | **`67 nM`** |
| A2780 | Homo sapiens | `IC50` | **`4990 nM`** |

> Hors-cible le plus puissant : **Cyclin-dependent kinase 2 a `66.99 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115994` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de CDK2 a `67 nM` — cinquieme membre de la serie des aminopyrazoles du vivier.**

| Cible | Valeur |
|---|---|
| CDK2 / cycline A | `IC50 = 66.99 nM` et `67 nM` (deux essais) |
| Antiproliferatif, lignee A2780 | `IC50 = 4990 nM` |

Sous le seuil de `100 nM`, avec deux essais enzymatiques concordants.

**La serie complete, maintenant auditee.** Cinq N-(5-cyclopropyl-1H-pyrazol-3-yl)-2-arylacetamides figurent dans ce vivier :

| Molecule | Aryle | CDK2 | Cellule A2780 | Score |
|---|---|---|---|---|
| `CHEMBL114718` | 3'-fluorobiphenyle | `4 nM` | `182 nM` | `-10.954` |
| `CHEMBL114790` | 3'-methylbiphenyle | `9 nM` | `205 nM` | `-10.999` |
| `CHEMBL114156` | biphenyle-4-carboxylique | `11 nM` | `20000 nM` | `-10.169` |
| `CHEMBL115933` | biphenyle | `56 nM` | `111 nM` | `-10.868` |
| `CHEMBL115994` (celle-ci) | 4-(trifluoromethoxy)phenyle | `67 nM` | `4990 nM` | `-9.764` |

**Un facteur 17 sur la puissance CDK2 pour `1.235 kcal/mol` d'ecart au score.** L'ordre du classement suit approximativement celui de la puissance — ce qui merite d'etre note — mais l'amplitude est sans rapport, et le membre le moins puissant reste 1.5 fois sous le seuil du projet.

**Conflit mecanistique avec la finalite du programme.** L'inhibition de la 15-PGDH vise a elever le PGE2 pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026), ce qui passe obligatoirement par la proliferation des cellules satellites. **Un inhibiteur de CDK2 nanomolaire bloque la transition G1/S et, pour les composes les plus selectifs, induit la senescence** (PMID `38047585`, *Cancer Discovery* 2024, l'inhibiteur selectif CDK2 INX-315 induit arret du cycle et senescence).

**Je note que ce candidat porte le `QED` le plus eleve de sa serie — `0.886` — et 3 contacts polaires sur 14**, soit un profil physicochimique sain. Comme ailleurs dans ce vivier, la qualite des descripteurs et la securite du candidat sont deux informations sans rapport.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*