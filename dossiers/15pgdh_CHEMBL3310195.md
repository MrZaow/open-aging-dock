# Audit IA — `CHEMBL3310195` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3310195`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=c1[nH]c(=O)c2c(-c3ccc4c(c3)CCCC4)ccnc2[nH]1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.512 kcal/mol`** (conformations : `-10.944` / `-10.08` kcal/mol)
- Dispersion inter-conformations : `0.864 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.7213`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, PHE185_A, PRO183_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.356 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 293.33` · `AlogP = 2.16` · `QED = 0.72` · `PSA = 78.61` · `HBA/HBD = 3/2` · `RotB = 1` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3310195` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Les seules donnees existantes sont en microgrammes par millilitre

Le tableau agrege de ChEMBL ne renvoie **aucune valeur quantifiee en `nM`** pour ce compose. Un contre-criblage automatique le classerait « sans hors-cible connu ».

Les lignes brutes, recuperees cette session, contiennent pourtant quatre mesures. Toutes sont des **cytotoxicites sur lignees cellulaires humaines**, rapportees en `ug/mL` :

| Lignee | IC50 rapportee | equivalent molaire |
|---|---|---|
| `HCT116` | `18.6 ug/mL` | `63 microM` |
| `MCF7` | `24.4 ug/mL` | `83 microM` |
| `HeLa` | `29.1 ug/mL` | `99 microM` |
| `HepG2` | `39.9 ug/mL` | `136 microM` |

*(Conversion faite ici a partir de la masse molaire calculee par RDKit, `MW = 293.3 g/mol`.)*

**Un filtre qui cherche des `IC50` en `nM` ne voit rien de tout cela** — non parce que la donnee manque, mais parce que l'unite n'est pas celle qu'il lit. C'est le meme angle mort que pour `CHEMBL105541` de cette vague, dont les seules mesures sont des pourcentages d'inhibition in vivo et une `ID50` en `mg/kg`.

Recommandation : convertir les unites massiques en unites molaires a l'aide de la masse molaire, deja disponible dans la fiche molecule ChEMBL. Quelques lignes de code, et le filtre cesse d'etre aveugle a une partie de la base.

### 2. Ce que ces valeurs disent reellement

Il faut les lire avec mesure, dans les deux sens.

**Elles ne sont pas disqualifiantes.** `63` a `136 microM` est une cytotoxicite faible. A ces concentrations, la plupart des composes organiques perturbent les cellules de maniere non specifique.

**Mais elles ne sont pas rassurantes non plus.** L'etendue entre la lignee la plus sensible et la moins sensible est d'un facteur **2.1 seulement**, sur quatre lignees d'origines tissulaires sans rapport (colon, sein, col uterin, foie). Une cytotoxicite aussi uniforme sur des lignees aussi differentes est la signature d'une **toxicite generale** — membranaire, mitochondriale ou redox — et non d'un effet sur une cible.

Pour un compose destine a une **administration chronique preventive chez des sujets ages en bonne sante**, le fait que la seule pharmacologie documentee soit une toxicite non selective est un signal a ne pas ignorer, meme faible.

### 3. Le profil physico-chimique, lui, est le meilleur de la file

C'est l'element en faveur du compose, et il est notable.

`cLogP = 2.16` — **la lipophilie la plus basse de tous les candidats de cette file** — `TPSA = 78.61 A2`, `MW = 293.3`, `2` donneurs de liaison hydrogene, `1` seule liaison rotative.

Cela compte, parce que j'ai mesure sur l'ensemble de la file que le classement d'amarrage **penalise** la polarite (`rho = -0,390` contre la `TPSA`). Un compose a `cLogP 2.16` qui obtient malgre tout `-10.512 kcal/mol` n'a pas obtenu son score en enfouissant de la surface grasse. **Son score est, parmi ceux de cette file, l'un des moins suspects.**

La rigidite (`1` liaison rotative) est un second argument : elle reduit le cout entropique de liaison, et rend la pose amarree plus credible qu'une pose de molecule flexible.

### 4. Ce qu'il faut mesurer

1. **Dosage enzymatique `15-PGDH`.** Jamais fait. C'est la seule experience qui tranche, et ce candidat est l'un des rares de la file pour lesquels elle vaut la depense.
2. **Panel de selectivite**, le dossier ChEMBL se reduisant a quatre cytotoxicites.
3. **Controle de toxicite mitochondriale**, suggere par l'uniformite de la cytotoxicite sur les quatre lignees.

### 5. Pose

`-10.512 kcal/mol` (`-10.944` / `-10.08`), `14` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 2.356 A`. `max Tanimoto = 0.1667`, le plus bas de cette vague.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Aucun hors-cible nanomolaire : les seules donnees sont des cytotoxicites faibles (`63` a `136 microM`) et non selectives, invisibles au filtre parce que rapportees en `ug/mL`. En contrepartie, ce candidat a le profil physico-chimique le plus propre de la file (`cLogP 2.16`, `1` liaison rotative) : son score n'est pas un artefact de lipophilie. Il merite le dosage enzymatique.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*