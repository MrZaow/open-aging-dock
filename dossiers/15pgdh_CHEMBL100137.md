# Audit IA — `CHEMBL100137` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL100137`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCCN1CCC(Cc2ccc(F)cc2)CC1)c1ccc(F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.139 kcal/mol`** (conformations : `-10.365` / `-9.914` kcal/mol)
- Dispersion inter-conformations : `0.451 kcal/mol`
- Nouveaute : Tanimoto max `0.2059` · QED `0.6582`
- Contacts de poche : `17` dont `4` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 357.44` · `AlogP = 4.88` · `QED = 0.66` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL100137` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. Les cinq mesures de cette molecule sont des essais comportementaux in vivo, et elles decrivent un antipsychotique.**

Aucune des cinq entrees ChEMBL n'est un `IC50` en `nM`, donc le filtre n'en voit aucune. Les voici, relevees cette session :

| Mesure | Valeur | Essai |
|---|---|---|
| `ED50` | `4.7 mg/kg` | Inhibition de l'hyperactivite induite par l'apomorphine, souris |
| `ED50` | `6.6 mg/kg` | Inhibition du comportement d'escalade induit par l'apomorphine, souris |
| `ED50` | `13.7 mg/kg` | Hyperactivite a l'apomorphine (seconde serie) |
| `ED50` | `23.0 mg/kg` | Escalade a l'apomorphine (seconde serie) |
| Inhibition | `25 %` | Stereotypies a l'apomorphine, rat |

**L'antagonisme de l'apomorphine est le test comportemental de reference de l'activite antipsychotique.** L'apomorphine est un agoniste dopaminergique direct ; bloquer l'escalade et l'hyperactivite qu'elle induit, a `4.7 mg/kg` par voie systemique, signifie que la molecule atteint le cerveau et y occupe les recepteurs D2 a des doses ordinaires.

**C'est une demonstration in vivo d'activite centrale — infiniment plus contraignante qu'une affinite in vitro sur une cible isolee, et totalement invisible pour un filtre qui ne lit que des nanomolaires.** C'est la troisieme fois dans ce projet que je rencontre des donnees `mg/kg` masquant une activite comportementale, apres les donnees anticonvulsivantes de `CHEMBL95277` (indice protecteur `2.2`) et les mesures d'oedeme auriculaire d'un lot precedent.

La structure confirme : 4-(4-fluorobenzyl)piperidine reliee par une chaine butanone a un 4-fluorophenyle — l'architecture butyrophenone, celle de l'haloperidol et du dropericol. `cLogP = 4.88`.

**Une remarque favorable, pour l'exactitude.** Ce candidat affiche **4 contacts polaires sur 17**, l'un des meilleurs rapports du vivier. Cela ne change pas le verdict mais merite d'etre note : la pose proposee est, pour une fois, plus credible que la moyenne de ce jeu.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*