# Audit IA — `CHEMBL3318511` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318511`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(c2ccccc2)CC(O)=C1SCc1cccc(C(F)(F)F)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.624 kcal/mol`** (conformations : `-10.945` / `-10.303` kcal/mol)
- Dispersion inter-conformations : `0.642 kcal/mol`
- Nouveaute : Tanimoto max `0.2368` · QED `0.7245`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.754 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 378.42` · `AlogP = 5.85` · `QED = 0.72` · `PSA = 37.30` · `HBA/HBD = 3/1` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| L-lactate dehydrogenase A chain | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est L-lactate dehydrogenase A chain a `100000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318511` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'activite annotee n'est pas une activite : c'est un echec de criblage

ChEMBL, interroge cette session : `1` mesure, **`L-lactate dehydrogenase A chain`, `IC50 = 100000 nM`**, soit **`100 microM`**.

Il faut lire cette valeur pour ce qu'elle est. `100 microM` est typiquement la **concentration maximale testee** d'une campagne de criblage : c'est une borne superieure rapportee pour un compose **inactif**, pas une affinite. Ce candidat n'a donc aucun hors-cible connu — mais il n'a aucun profil non plus. Il vient d'une plaque de criblage `LDHA` ou il n'a rien donne.

Il n'y a donc **aucune raison de rejeter sur la pharmacologie**. Le probleme est ailleurs, et il est technique.

### 2. Le probleme central : la molecule amarree n'est pas celle qui existe en solution

C'est le point le plus important de ce dossier.

Le chassis est une **1,3-cyclohexanedione enolisee, substituee en position 2 par un thioether** — on le lit directement dans le `SMILES` : `O=C1CC(c2ccccc2)CC(O)=C1SCc1cccc(C(F)(F)F)c1`, ou le fragment `O=C1CC(...)CC(O)=C1S...` est l'enol d'un 1,3-dicetone portant un soufre sur le carbone central.

Or les 1,3-cyclohexanediones substituees en 2 sont des **acides carbones**, pas des alcools neutres. La dimedone, qui est la reference de cette famille, a un `pKa` voisin de `5,2`. A `pH 7,4`, un tel compose est **deprotone a plus de 99 %** : l'espece majoritaire en solution est un **anion delocalise**, pas la forme neutre.

*(C'est un raisonnement de chimie, pas une mesure que j'ai faite : je m'appuie sur le `pKa` connu de la famille, pas sur un dosage de ce compose precis. Mais la conclusion operationnelle ne depend pas de la valeur exacte.)*

L'amarrage a selon toute vraisemblance ete fait sur la forme neutre, telle qu'elle est ecrite dans le `SMILES`. Si c'est le cas, **le score de `-10.624 kcal/mol` decrit une espece chimique qui n'est pas presente dans le milieu.** Un anion et sa forme neutre n'ont ni la meme desolvatation, ni le meme reseau de liaisons hydrogene, ni la meme complementarite electrostatique dans un site qui loge un cofacteur `NAD+` charge.

La verification est triviale et ne coute rien : **re-amarrer la forme deprotonee et comparer.** Si le score s'effondre, le candidat tombe ; s'il tient, le dossier devient interessant. Tant que ce test n'est pas fait, le score affiche n'est pas interpretable.

### 3. Ce n'est pas un cas isole : c'est une serie entiere dans la file

Trois composes du **meme chassis** figurent simultanement dans la file d'audit, tous issus de la meme plaque `LDHA`, tous inactifs a la concentration maximale testee :

| Molecule | Amarrage | cLogP | TPSA | LDHA |
|---|---|---|---|---|
| `CHEMBL3318511` | `-10.624 kcal/mol` | `5.85` | `37.3` | `100 microM` |
| `CHEMBL3318512` | `-10.586 kcal/mol` | `5.14` | `37.3` | `100 microM` |
| `CHEMBL3318516` | `-10.533 kcal/mol` | `5.85` | `37.3` | `100 microM` |

La meme reserve de protonation s'applique aux trois, et les trois ont un `cLogP` eleve. Ce n'est pas trois candidats independants : c'est **une serie de criblage, soumise trois fois**, dont l'ensemble repose sur le meme calcul discutable.

### 4. Reserves secondaires, honnetement calibrees

- **Alerte RDKit `accepteur de Michael`.** Le catalogue la declenche sur l'enone. Je la signale mais je ne la surestime pas : dans un enol de 1,3-dicetone, la double liaison est desactivee par l'oxygene enolique, et l'electrophilie reelle est nettement plus faible que celle d'une enone franche. C'est une reserve, pas un motif de rejet.
- **`cLogP = 5.85`**, au-dessus de la limite de Lipinski. Avec `TPSA = 37.3 A2` et `3` contacts polaires sur `14`, une part du score vient de l'enfouissement de surface apolaire.
- **Les 1,3-dicetones sont des chelateurs de metaux** et des sources classiques d'interference de dosage. A verifier au moment du dosage enzymatique, pas avant.

### 5. Ce qu'il faut faire, dans l'ordre

1. **Re-amarrer la forme deprotonee** des trois membres de la serie. Cout nul, tranche la question principale.
2. Si le score tient : **dosage enzymatique `15-PGDH`**, avec un controle d'interference (preincubation, dependance au temps).
3. Panel de selectivite, le dossier ChEMBL etant vide.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Aucune pharmacologie disqualifiante : la seule valeur annotee, `100 microM` sur `LDHA`, est une inactivite de criblage. Mais le score d'amarrage porte tres probablement sur un **etat de protonation errone** — le chassis 1,3-cyclohexanedione enolise est anionique a `pH 7,4` — et la meme reserve vaut pour les deux autres membres de la serie presents dans la file. Re-amarrer l'anion avant toute autre depense.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*