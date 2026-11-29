# Audit IA — `CHEMBL105541` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL105541`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cccc(-c2noc(CN3C(=O)c4ccccc4C3=O)n2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.277 kcal/mol`** (conformations : `-9.916` / `-10.637` kcal/mol)
- Dispersion inter-conformations : `0.721 kcal/mol`
- Nouveaute : Tanimoto max `0.2388` · QED `0.6938`
- Contacts de poche : `12` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, NAD301_A, PHE185_A, SER138_A, SER248_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.798 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 319.32` · `AlogP = 2.84` · `QED = 0.69` · `PSA = 76.30` · `HBA/HBD = 5/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL105541` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Aucune activite in vitro — mais une pharmacologie in vivo potente

Le tableau agrege de ChEMBL ne renvoie **aucune valeur quantifiee en `nM` sur une cible nommee** pour ce compose. Un contre-criblage automatique le classerait « sans hors-cible connu ».

Les lignes brutes, recuperees cette session, disent tout autre chose. Les quatre mesures existantes sont **in vivo chez la souris**, dans un modele de douleur :

| Dose | Effet |
|---|---|
| `6.25 mg/kg` | **`79.2 %`** d'inhibition |
| `3.12 mg/kg` | **`67.1 %`** d'inhibition |
| `1.56 mg/kg` | **`25.5 %`** d'inhibition |

Et une dose efficace mediane : **`ID50 = 2.9 mg/kg`**.

Le modele est l'**inhibition des crampes abdominales induites par l'acide acetique chez la souris**. C'est un test d'analgesie viscerale classique. Une inhibition de `79.2 %` a quelques `mg/kg` par voie systemique designe un compose **reellement actif chez l'animal entier**, avec absorption, distribution et exposition tissulaire suffisantes.

### 2. Pourquoi ce modele precis est disqualifiant pour cette cible

C'est le point central, et il est specifique a `15-PGDH`.

La reponse de crampes induite par l'acide acetique est **dependante des prostaglandines** : l'irritation peritoneale declenche une liberation locale de `PGE2`, qui sensibilise les nocicepteurs. C'est pourquoi ce test est le modele de reference pour les anti-inflammatoires non steroidiens.

Un compose qui supprime `79.2 %` de cette reponse a `6.25 mg/kg` **abaisse donc, directement ou indirectement, la signalisation prostaglandine.**

Or le projet cherche exactement l'inverse : inhiber `15-PGDH` pour **empecher la degradation de la `PGE2`** et en elever le niveau tissulaire.

**Ce compose et la cible travaillent en sens oppose sur la meme molecule de signalisation.** Ce n'est pas un effet lateral acceptable : s'il etait administre, son activite anti-prostaglandine annulerait le benefice recherche, et un resultat negatif en regeneration musculaire serait ininterpretable.

C'est le sixieme compose de cette file dont la pharmacologie connue s'oppose a l'objectif therapeutique, apres le `pexidartinib`, l'`efatutazone`, l'`EVP4593`, l'inhibiteur de `CDK2` et l'inhibiteur de 5-alpha-reductase. Mais c'est le premier ou l'opposition porte sur **la molecule effectrice elle-meme** plutot que sur un tissu ou un type cellulaire.

### 3. Le filtre ne pouvait pas le voir, pour une raison mecanique

Les valeurs disponibles sont des **pourcentages d'inhibition et une `ID50` en `mg/kg`**. Un filtre qui cherche des `IC50`/`Ki`/`Kd`/`EC50` exprimes en `nM` ne trouve rien — non parce que la donnee manque, mais parce que **l'unite n'est pas celle qu'il lit**.

C'est le meme angle mort que pour le candidat `CHEMBL3310195` de cette vague, dont les seules mesures sont en `ug/mL`. Recommandation : traiter les lignes `assay_type = 'F'` (fonctionnel) et les unites non molaires comme un **signal de presence de donnees**, a lire, et non comme une absence.

### 4. Alerte structurale

Le catalogue `Brenk` de RDKit, passe ici, releve un motif **phtalimide** sur ce compose (`Cc1cccc(-c2noc(CN3C(=O)c4ccccc4C3=O)n2)c1`). L'alerte vise la reactivite potentielle et la parente structurale avec des composes a profil teratogene. Je la signale pour completude ; elle n'est pas le motif du rejet, qui tient entierement a la pharmacologie mesuree.

### 5. Descripteurs et pose

`cLogP = 2.84`, `TPSA = 76.3 A2`, `MW = 319.3`. Pose : `-10.277 kcal/mol`, `12` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.798 A`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Analgesique systemique actif chez la souris (79.2 % d'inhibition a 6.25 mg/kg, ID50 2.9 mg/kg) dans un modele dependant des prostaglandines. Le compose abaisse la signalisation `PGE2` que l'inhibition de `15-PGDH` vise a elever : les deux effets se soustraient.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*