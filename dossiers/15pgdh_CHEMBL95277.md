# Audit IA — `CHEMBL95277` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL95277`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1ccc(-c2nn(C(=O)NC3CCCCC3)c(=O)c3cc4c(cc23)OCO4)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.62 kcal/mol`** (conformations : `-10.679` / `-10.561` kcal/mol)
- Dispersion inter-conformations : `0.118 kcal/mol`
- Nouveaute : Tanimoto max `0.2532` · QED `0.6325`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 406.44` · `AlogP = 3.26` · `QED = 0.63` · `PSA = 108.47` · `HBA/HBD = 7/2` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL95277` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. La molecule a en realite six mesures, dont un indice therapeutique in vivo de `2.2`.**

Aucune des six entrees ChEMBL n'est un `IC50`/`Ki` en `nM`, donc le filtre n'en voit aucune. Les voici, relevees cette session :

| Mesure | Valeur | Essai |
|---|---|---|
| `ED50` | `26.2 umol/kg` | Convulsions audiogenes, souris DBA/2 |
| `ED50` | `28.4 umol/kg` | Convulsions audiogenes, souris DBA/2 |
| `TD50` | `63.8 umol/kg` | **Dose toxique**, souris DBA/2 |
| Indice protecteur | **`2.2`** | Rapport `TD50 / ED50`, phase clonique |
| `Rm` | `0.108` | Lipophilie relative |
| `cLogP` | `4.0` | PALLAS 2.0 |

**Ce n'est pas un hors-cible manque : c'est une toxicite in vivo mesuree et publiee, invisible parce qu'exprimee en `umol/kg` et en rapport sans unite.**

Deux conclusions en decoulent.

D'abord, la molecule est un **anticonvulsivant actif par voie systemique** — donc centralement actif, a dose entiere, chez l'animal. Une activite centrale demontree in vivo est bien plus disqualifiante pour une prevention chronique peripherique qu'une affinite in vitro sur une cible isolee.

Ensuite, et c'est le point decisif, **l'indice protecteur de `2.2` signifie que la dose toxique ne vaut que 2.2 fois la dose efficace**. Pour un medicament preventif administre des annees a des sujets ages, une fenetre therapeutique de ce rang est inexploitable. Les anticonvulsivants de reference se situent un ordre de grandeur au-dessus (198 resultats PubMed pour la requete `protective index` x `anticonvulsant`, verifies cette session).

Structure : phtalazinone portant un methylenedioxyphenyle (motif d'inactivation mecanistique du CYP3A4, PMID `31748224`) et une aniline primaire libre — cette derniere est un precurseur classique de metabolite reactif par N-oxydation.

**Je signale cette molecule comme le cas le plus net d'angle mort d'unite du projet : le filtre ne manque pas une affinite, il manque un rapport de toxicite.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*