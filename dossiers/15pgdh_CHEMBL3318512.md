# Audit IA — `CHEMBL3318512` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318512`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(CSC2=C(O)CC(c3ccccc3)CC2=O)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.586 kcal/mol`** (conformations : `-11.001` / `-10.171` kcal/mol)
- Dispersion inter-conformations : `0.830 kcal/mol`
- Nouveaute : Tanimoto max `0.2239` · QED `0.8454`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.619 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 324.44` · `AlogP = 5.14` · `QED = 0.85` · `PSA = 37.30` · `HBA/HBD = 3/1` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| L-lactate dehydrogenase A chain | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est L-lactate dehydrogenase A chain a `100000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318512` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. La seule valeur annotee est une inactivite de criblage

ChEMBL, interroge cette session : `1` mesure, **`L-lactate dehydrogenase A chain`, `IC50 = 100000 nM`**, soit **`100 microM`**.

`100 microM` est typiquement la **concentration maximale testee** d'une campagne de criblage : c'est une borne superieure rapportee pour un compose **inactif**, pas une affinite. Ce candidat n'a donc aucun hors-cible connu — et aucun profil non plus. `0` publication PubMed.

Il n'y a **aucune raison de rejeter sur la pharmacologie**. Le probleme est technique.

### Le probleme de l'etat de protonation, commun a la serie

Le chassis est une **1,3-cyclohexanedione enolisee, substituee en position 2 par un thioether**. Or les 1,3-cyclohexanediones substituees en 2 sont des **acides carbones** : la dimedone, reference de la famille, a un `pKa` voisin de `5,2`. A `pH 7,4`, l'espece majoritaire en solution est donc un **anion delocalise**, pas la forme neutre ecrite dans le `SMILES`.

*(Raisonnement de chimie appuye sur le `pKa` connu de la famille, pas sur un dosage de ce compose precis. La conclusion operationnelle n'en depend pas.)*

Si l'amarrage a ete fait sur la forme neutre — ce que le `SMILES` suggere — alors **le score decrit une espece qui n'est pas presente dans le milieu**. Un anion et sa forme neutre n'ont ni la meme desolvatation, ni le meme reseau de liaisons hydrogene, ni la meme complementarite electrostatique dans un site organise autour d'un cofacteur `NAD+` charge.

**Trois composes de ce chassis sont dans la file** (`CHEMBL3318511`, `CHEMBL3318512`, `CHEMBL3318516`), tous issus de la meme plaque de criblage `LDHA`, tous inactifs a la concentration maximale testee. La meme reserve vaut pour les trois. La verification coute une re-execution d'amarrage sur la forme deprotonee.


### 2. Reserves secondaires, calibrees honnetement

- **Alerte RDKit « accepteur de Michael »**, declenchee sur l'enone. Je la signale sans la surestimer : dans un enol de 1,3-dicetone, la double liaison est desactivee par l'oxygene enolique et l'electrophilie reelle est bien plus faible que celle d'une enone franche. C'est une reserve, pas un motif de rejet.
- **`cLogP = 5.14`**, au-dessus de la limite de Lipinski. Avec `TPSA = 37.3 A2` et `3` contacts polaires sur `15`, une part du score vient de l'enfouissement de surface apolaire — le biais anti-polaire que j'ai mesure sur toute la file.
- **Les 1,3-dicetones chelatent les metaux** et sont une source classique d'interference de dosage. A controler au moment du dosage enzymatique.

### 3. Ce qu'il faut faire, dans l'ordre

1. **Re-amarrer la forme deprotonee** des trois membres de la serie. Cout nul, tranche la question principale.
2. Si le score tient : **dosage enzymatique `15-PGDH`** avec controle d'interference (dependance au temps, preincubation, detergent).
3. Panel de selectivite, le dossier ChEMBL etant vide.

### 4. Descripteurs et pose

`cLogP = 5.14`, `TPSA = 37.3 A2`, `MW = 324.4`, `QED = 0.8454`. Pose : `-10.586 kcal/mol` (`-11.001` / `-10.171`), ecart inter-conformations `0.830 kcal/mol`, `15` contacts dont `3` polaires, dynamique `STABLE_BINDER` a `RMSD 1.619 A`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Aucune pharmacologie disqualifiante : la seule valeur ChEMBL est une inactivite de criblage a `100 microM`. Mais le score d'amarrage porte tres probablement sur un **etat de protonation errone**, le chassis 1,3-cyclohexanedione enolise etant anionique a `pH 7,4`. Re-amarrer l'anion avant toute autre depense.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*