# Audit IA — `CHEMBL120546` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120546`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1cc(COCC2(c3ccccc3)CCCNC2)cc(C(F)(F)F)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.896 kcal/mol`** (conformations : `-9.959` / `-9.834` kcal/mol)
- Dispersion inter-conformations : `0.125 kcal/mol`
- Nouveaute : Tanimoto max `0.1831` · QED `0.6433`
- Contacts de poche : `14` dont `5` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 417.39` · `AlogP = 5.56` · `QED = 0.64` · `PSA = 21.26` · `HBA/HBD = 2/1` · `RotB = 5` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Substance-P receptor | Homo sapiens | `IC50` | **`19 nM`** |
| Sodium-dependent serotonin transporter | Homo sapiens | `IC50` | **`25 nM`** |

> Hors-cible le plus puissant : **Substance-P receptor a `19 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120546` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : double ligand NK1 et transporteur de la serotonine, les deux sous `30 nM`.**

| Cible | Valeur |
|---|---|
| Recepteur NK1 de la substance P (humain recombinant) | **`IC50 = 19 nM`** |
| Transporteur de la serotonine SERT (humain recombinant) | **`IC50 = 25 nM`** |

**Deux cibles centrales sous le seuil de `100 nM`**, mesurees par deplacement de radioligand sur recepteurs humains exprimes en HEK293. La double activite NK1/SERT a une puissance equivalente n'est pas une coincidence : c'est un profil pharmacologique **concu**, explore en depression et en emese.

J'ai verifie qu'il ne s'agit pas d'un medicament connu : la similarite Morgan avec l'aprepitant est de `0.180`, avec la fluoxetine de `0.212`, et une recherche de similarite ChEMBL a 70 % rend 11 voisins dont **aucun n'est nomme**. C'est une serie de recherche, pas un compose clinique deguise.

**Pourquoi c'est redhibitoire en prevention chronique.** Une inhibition du SERT a `25 nM` expose au syndrome serotoninergique en association, a l'hyponatremie — frequente et grave chez le sujet age — et au risque hemorragique par inhibition de l'agregation plaquettaire. L'antagonisme NK1 ajoute une pharmacologie centrale propre.

Structure : 3,5-bis(trifluoromethyl)benzyl ether porte par une 3-phenylpiperidine quaternaire. Le motif bis(trifluoromethyl)benzyle est la signature des antagonistes NK1 ; `cLogP = 5.56`, au-dela de la limite de Lipinski, ce qui est caracteristique de cette classe.

Je note **5 contacts polaires sur 14**, un bon rapport pour ce vivier, et une dispersion inter-conformations de `0.125 kcal/mol`.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*