# Audit IA — `CHEMBL91204` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL91204`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCCCc1ccc2[nH]c3nc(O)nc-3cc2c1)N1CCCCC1`
- **Source** : ChEMBL37 · node-60a6ba · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.23 kcal/mol`** (conformations : `-10.323` / `-10.138` kcal/mol)
- Dispersion inter-conformations : `0.185 kcal/mol`
- Nouveaute : Tanimoto max `0.2432` · QED `0.6887`
- Contacts de poche : `16` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.24 A` · interaction `-43.11 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 352.44` · `AlogP = 3.49` · `QED = 0.69` · `PSA = 82.11` · `HBA/HBD = 4/2` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Phosphodiesterase 3 | Homo sapiens | `IC50` | **`60 nM`** |
| Oryctolagus cuniculus | Oryctolagus cuniculus | `EC50` | **`170 nM`** |
| P2Y purinoceptor 12 | Homo sapiens | `EC50` | **`420 nM`** |

> Hors-cible le plus puissant : **Phosphodiesterase 3 a `60 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL91204` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Phosphodiesterase 3 | Homo sapiens | `IC50` | **`60 nM`** |
| Oryctolagus cuniculus | Oryctolagus cuniculus | `EC50` | **`170 nM`** |
| P2Y purinoceptor 12 | Homo sapiens | `EC50` | **`420 nM`** |

`Phosphodiesterase 3` a **`60 nM`**, mesure sur `PDE` plaquettaire humaine par hydrolyse de l'`AMPc`. Sous le seuil de `100 nM`. Les deux lignes suivantes montrent l'effet fonctionnel : **inhibition de l'agregation plaquettaire** a `170 nM` (collagene) et `420 nM` (`ADP`).

### 2. Ce n'est pas un hors-cible latent, c'est un effet pharmacologique acquis

Le compose n'a pas seulement une affinite : il **produit deja un effet systemique mesure**, l'inhibition de l'agregation plaquettaire a concentration nanomolaire. Pour un traitement chronique, cela signifie un **risque hemorragique** permanent.

La classe porte en outre un signal propre. Les inhibiteurs de `PDE3` augmentent la contractilite et la frequence cardiaques via l'`AMPc`, et l'experience clinique de l'insuffisance cardiaque chronique a associe cette classe a une **surmortalite** en traitement prolonge, alors meme que l'hemodynamique s'ameliorait a court terme. C'est exactement le profil qu'un programme de longevite ne peut pas se permettre : benefice de surface, cout a long terme.

### 3. Structure

Un **pyrimido-indole hydroxyle** porte une chaine butyle terminee par un amide de piperidine. La verification chiffree n'apporte rien ici : Tanimoto Morgan `0.17` contre le cilostazol et `0.139` contre la milrinone — **aucune parente de chassis**. Je ne revendique donc aucune appartenance de serie : **la conclusion repose entierement sur les mesures**, et c'est suffisant.

### 4. Descripteurs

`cLogP = 3.49`, `TPSA = 82.11 A2`, `MW = 352.4`, `HBD = 2`, `QED = 0.6887`, amarrage `-10.23 kcal/mol`. RDKit signale une `Aliphatic_long_chain` (catalogue Brenk) : la chaine butyle qui relie les deux extremites, alerte mineure.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de `PDE3` a `60 nM` avec inhibition fonctionnelle de l'agregation plaquettaire des `170 nM`. Risque hemorragique en traitement chronique, et signal de surmortalite documente pour la classe en usage prolonge.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*