# Audit IA — `CHEMBL94738` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL94738`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1ccc(C2CN3CCCC3c3ccccc32)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.058 kcal/mol`** (conformations : `-9.621` / `-10.495` kcal/mol)
- Dispersion inter-conformations : `0.874 kcal/mol`
- Nouveaute : Tanimoto max `0.2273` · QED `0.7162`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 317.35` · `AlogP = 4.99` · `QED = 0.72` · `PSA = 3.24` · `HBA/HBD = 1/0` · `RotB = 1` · violations Ro5 : `0`

## 3. Bioactivites annotees — 7 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sodium-dependent serotonin transporter | Mus musculus | `Ki` | **`4.8 nM`** |
| Sodium-dependent noradrenaline transporter | Mus musculus | `Ki` | **`10.6 nM`** |
| Sodium-dependent dopamine transporter | Mus musculus | `Ki` | **`128 nM`** |

> Hors-cible le plus puissant : **Sodium-dependent serotonin transporter a `4.8 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL94738` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de recapture triple — serotonine, noradrenaline, dopamine.**

| Transporteur | Valeur |
|---|---|
| SERT (serotonine) | **`Ki = 4.8 nM`** |
| NET (noradrenaline) | **`Ki = 10.6 nM`** |
| DAT (dopamine) | `Ki = 128 nM` |

**Deux transporteurs monoaminergiques sous le seuil de `100 nM`**, le troisieme juste au-dessus. C'est le profil pharmacologique d'un antidepresseur a triple action, mesure dans un essai fonctionnel de recapture neuronale — donc une activite, pas une simple liaison.

Structure : squelette pyrrolo-isoquinoline tetracyclique rigide portant un trifluoromethylphenyle. J'ai verifie qu'il ne s'agit pas d'un medicament connu deguise : la similarite Morgan avec la sertraline est de `0.255`, avec la fluoxetine de `0.237`, et une recherche de similarite ChEMBL a 85, 70 et 60 % ne rend **aucun** voisin nomme. **C'est une serie propre, simplement tres active sur les transporteurs.** Je le dis explicitement parce que c'etait mon hypothese de depart et qu'elle est fausse.

**Pourquoi c'est redhibitoire en prevention chronique.** Un inhibiteur de recapture de la serotonine a `4.8 nM` expose au syndrome serotoninergique en association, a l'hyponatremie — frequente et grave chez le sujet age — et au risque hemorragique par inhibition de l'agregation plaquettaire. L'inhibition simultanee du NET ajoute une composante hypertensive et tachycardisante.

`cLogP = 4.99`, 13 contacts de poche dont **un seul polaire**, dispersion inter-conformations de `0.874 kcal/mol`.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*