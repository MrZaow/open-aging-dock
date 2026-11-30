# Audit IA — `CHEMBL3318670` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318670`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#Cc1cnn(C(=O)OCc2ccc(OCc3ccccc3)cc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.927 kcal/mol`** (conformations : `-9.825` / `-10.029` kcal/mol)
- Dispersion inter-conformations : `0.204 kcal/mol`
- Nouveaute : Tanimoto max `0.3182` · QED `0.7138`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 333.35` · `AlogP = 3.52` · `QED = 0.71` · `PSA = 77.14` · `HBA/HBD = 6/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`145 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `145 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318670` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Un carbamate active, c'est-a-dire un agent d'acylation des serine-hydrolases — et sa seule mesure est cachee sous une cible annotee `Unchecked`.**

`Ki = 145 nM` contre un champ `target_pref_name` valant **`Unchecked`**. Seul le descriptif d'essai nomme la cible : *FAAH de rat recombinante, mutant deltaTM, exprimee en E. coli*. La valeur est au-dessus du seuil de `100 nM` — de 45 % — donc le filtre conclut `propre`, **et il le ferait meme si la cible etait nommee**.

**Pourquoi la valeur numerique n'est pas le bon critere ici.** La molecule est un **pyrazol-1-yl carboxylate** : un carbamate dont le groupe partant est un pyrazole porteur d'un nitrile electro-attracteur, donc un carbamate fortement active. Ce motif n'inhibe pas la FAAH par liaison reversible — il **carbamoyle la serine catalytique**, de facon covalente. C'est le mecanisme pour lequel cette classe a ete concue.

Trois consequences :

1. **Un `Ki` de `145 nM` pour un inhibiteur covalent n'a pas de signification absolue** : la puissance apparente depend du temps de preincubation. Comparer cette valeur a un seuil de `100 nM` revient a appliquer un critere d'equilibre a une reaction chimique.
2. **La selectivite d'un agent d'acylation ne s'etablit pas par un panel d'affinites** mais par profilage proteomique des serine-hydrolases. Le corps humain en compte plus de 200, dont les cholinesterases, les lipases et les monoacylglycerol lipases.
3. **La FAAH est en soi une cible mal choisie ici** : elle degrade l'anandamide, donc son inhibition eleve le tonus endocannabinoide, une pharmacologie centrale.

**Cette molecule complete une serie que j'ai suivie dans ce vivier.** Les N-acylpyrazoles inhibiteurs de FAAH y sont presents avec leurs actifs (`17 nM`, `130 nM`, et celui-ci a `145 nM`) **et leur temoin negatif** (`CHEMBL3317463`, `5000 nM`). **Tous portent l'annotation `Unchecked`, et le contre-criblage rend le meme verdict pour les quatre.** Une serie entiere — son gradient d'activite, son controle negatif, son mecanisme covalent — passe sans declencher la moindre alerte.

`max_tanimoto = 0.3182` ; 3 contacts polaires sur 14.

**Donnee qui trancherait : profilage ABPP des serine-hydrolases, et mesure de k_inact/K_I plutot que d'un `Ki` apparent.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*