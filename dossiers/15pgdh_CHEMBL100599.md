# Audit IA — `CHEMBL100599` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL100599`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `OC(CCCN1CCC(Cc2ccccc2)CC1)c1ccc(F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.852 kcal/mol`** (conformations : `-10.029` / `-9.676` kcal/mol)
- Dispersion inter-conformations : `0.353 kcal/mol`
- Nouveaute : Tanimoto max `0.1605` · QED `0.7958`
- Contacts de poche : `18` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 341.47` · `AlogP = 4.59` · `QED = 0.80` · `PSA = 23.47` · `HBA/HBD = 2/1` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL100599` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. Les cinq mesures de cette molecule sont des essais comportementaux in vivo chez la souris et le rat.**

Aucune des cinq entrees ChEMBL n'est une valeur en `nM` : quatre sont en `mg/kg`, la cinquieme en pourcentage. Le filtre n'en voit aucune.

| Mesure | Valeur | Essai |
|---|---|---|
| `ED50` | **`12.6 mg/kg`** | Hyperactivite induite par l'apomorphine, souris |
| `ED50` | `20.0 mg/kg` | Comportement d'escalade a l'apomorphine, souris |
| `ED50` | `200 mg/kg` | Escalade a l'apomorphine (seconde serie) |
| `ED50` | `200 mg/kg` | Hyperactivite a l'apomorphine (seconde serie) |
| Inhibition | **`48 %`** | Stereotypies a l'apomorphine, rat |

**L'antagonisme de l'apomorphine est le test comportemental de reference de l'activite antipsychotique.** Bloquer a `12.6 mg/kg` par voie systemique l'hyperactivite induite par un agoniste dopaminergique direct signifie que la molecule atteint le cerveau et y occupe les recepteurs D2 a des doses ordinaires. **C'est une demonstration in vivo d'activite centrale — bien plus contraignante qu'une affinite in vitro sur une cible isolee.**

**Comparaison avec son congener du meme vivier.** `CHEMBL100137`, audite dans un lot precedent, est la cetone correspondante (fonction `C=O` au lieu de `CH-OH`), et son `ED50` sur l'hyperactivite a l'apomorphine est de `4.7 mg/kg` contre `12.6 mg/kg` ici. **La reduction du carbonyle en alcool divise la puissance par 2.7 ; l'ecart au score d'amarrage est de `0.287 kcal/mol`.** Les deux molecules sont declarees `propres` par le contre-criblage, pour la meme raison : leurs donnees sont en `mg/kg`.

C'est la quatrieme fois dans ce projet que je rencontre des donnees `mg/kg` masquant une activite comportementale, apres `CHEMBL100137`, les donnees anticonvulsivantes de `CHEMBL95277` (indice protecteur `2.2`) et les essais d'oedeme auriculaire.

Structure : **4-benzylpiperidine** reliee par une chaine butanol a un 4-fluorophenyle. `cLogP = 4.59`. Je note **3 contacts polaires sur 18**, au-dessus de la mediane du vivier : le mode de liaison propose est un peu plus credible que la moyenne. Cela ne change rien au verdict.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*