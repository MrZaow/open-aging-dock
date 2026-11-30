# Audit IA — `CHEMBL115903` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115903`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC1(Cc2ccccc2)C(=O)Nc2ccc(-c3cccc(Cl)c3)cc21`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.255 kcal/mol`** (conformations : `-9.884` / `-10.626` kcal/mol)
- Dispersion inter-conformations : `0.742 kcal/mol`
- Nouveaute : Tanimoto max `0.2273` · QED `0.6693`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 347.85` · `AlogP = 5.46` · `QED = 0.67` · `PSA = 29.10` · `HBA/HBD = 1/1` · `RotB = 3` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Progesterone receptor | Homo sapiens | `IC50` | **`267 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Progesterone receptor a `267 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115903` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Antagoniste du recepteur de la progesterone a `267 nM` — au-dessus du seuil, mais une activite endocrinienne ne se juge pas a un seuil de `100 nM`.**

Unique mesure : `IC50 = 267 nM` en antagonisme du recepteur de la progesterone (blocage de la transcription induite par la progesterone). Le filtre conclut `propre`.

**Je ne partage pas cette lecture, sans aller jusqu'au rejet.** Le seuil de `100 nM` est raisonnable pour une cible dont l'occupation partielle est sans consequence. Il l'est beaucoup moins pour un recepteur nucleaire : les recepteurs steroidiens sont des facteurs de transcription dont l'occupation, meme partielle et meme prolongee a faible niveau, produit des effets cumulatifs sur l'endometre, le sein et l'os. Pour un medicament de prevention administre des annees, une activite anti-progestative a `267 nM` doit etre caracterisee avant d'etre ecartee.

S'y ajoute que les recepteurs steroidiens partagent un domaine de liaison au ligand homologue : une molecule active sur le PR a `267 nM` a toutes les chances d'avoir une activite mesurable sur le recepteur des glucocorticoides, celui des androgenes ou celui des mineralocorticoides. **Aucun de ces trois n'a ete teste.** Une seule mesure sur une famille de quatre recepteurs homologues ne permet pas de conclure.

**Alerte physico-chimique.** `cLogP = 5.46`, au-dela de la limite de Lipinski, et `QED = 0.669`. Une oxindole 3,3-disubstituee portant un biphenyle chlore : structure rigide et tres lipophile, ce qui est le profil type d'un ligand de recepteur nucleaire. La dispersion inter-conformations atteint `0.742 kcal/mol`, avec la particularite d'etre **inversee** par rapport au reste du lot (la seconde conformation donne un meilleur score que la premiere).

**Donnees requises : panel complet des recepteurs steroidiens (PR, GR, AR, MR, ER), liaison aux proteines plasmatiques, et solubilite cinetique compte tenu du cLogP.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*