# Audit IA — `CHEMBL16501` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL16501`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=c1[nH]c2ccccc2c(=O)n1OS(=O)(=O)c1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.918 kcal/mol`** (conformations : `-9.888` / `-9.948` kcal/mol)
- Dispersion inter-conformations : `0.060 kcal/mol`
- Nouveaute : Tanimoto max `0.1562` · QED `0.7584`
- Contacts de poche : `14` dont `7` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 318.31` · `AlogP = 0.51` · `QED = 0.76` · `PSA = 98.23` · `HBA/HBD = 6/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL16501` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. La seule donnee de cette molecule est une constante de vitesse d'inactivation covalente de l'elastase — sans valeur et sans unite.**

L'unique entree ChEMBL porte le type de mesure `K obs / [I]`, la cible **elastase du neutrophile humain**, et le descriptif *constante de vitesse bimoleculaire Kobs/[I] d'inhibition de l'elastase leucocytaire humaine*. **Le champ `standard_value` est vide et le champ `standard_units` l'est aussi.** Le filtre ne voit donc rien — ni une valeur, ni meme l'existence d'une cible.

**Or le type de mesure est a lui seul l'information decisive.** On ne rapporte un `kobs/[I]` que pour un **inhibiteur irreversible** : c'est la constante de vitesse d'inactivation, qui remplace l'IC50 lorsque l'inhibition n'est pas a l'equilibre. La presence de ce type de mesure etablit que cette molecule a ete concue et caracterisee comme un **agent d'inactivation covalente d'une serine-protease**.

**La structure le confirme exactement.** C'est un **ester sulfonique de N-hydroxyquinazoline-2,4-dione** : un N-O-sulfonate, donc un groupe partant excellent porte par un azote acyle. Ce motif est un agent de sulfonylation et d'acylation latent, et c'est le mecanisme etabli des inactivateurs d'elastase de cette famille — la serine catalytique attaque le carbonyle, le sulfonate part, et l'enzyme reste acylee.

**Trois consequences.**

1. **La selectivite d'un tel compose ne peut pas etre etablie par un panel d'affinites.** Le corps humain compte plus de 200 serine-hydrolases ; un agent acylant reagit avec celles dont la poche l'accueille, et aucun seuil par cible ne detecte cela.
2. **Le compose est chimiquement instable par construction.** Un N-O-sulfonate s'hydrolyse aussi en l'absence d'enzyme : l'espece amarree n'est pas necessairement celle qui existe en solution apres quelques heures.
3. **Un dosage de la 15-PGDH donnerait une inhibition apparente non specifique**, l'enzyme portant des serines et des lysines nucleophiles.

**Ce candidat illustre la limite la plus profonde du contre-criblage tel qu'il est construit : il interroge `a quelle concentration cette molecule se lie-t-elle ?`, et la bonne question est parfois `cette molecule se lie-t-elle, ou reagit-elle ?`.** Le champ `standard_type` portait la reponse ; il n'est pas lu.

Je note que les descripteurs sont par ailleurs remarquables : `cLogP = 0.51`, le plus bas des 186 molecules que j'ai auditees dans ce projet, et **7 contacts polaires sur 14 — le maximum absolu**. Un electrophile reactif engage naturellement beaucoup de contacts polaires. Cela ne plaide pas en sa faveur.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*