## AGN-195183 — un agoniste retinoide RAR-alpha

`BROAD_00234` est **AGN-195183 / NRX195183**, resolu en `CHEMBL107430`,
29 mesures, mecanisme declare « Retinoic acid receptor alpha agonist »,
Phase 2.

| mesure | valeur |
|---|---|
| RAR-alpha | **Kd 3 nM** |
| T47D (sein) | IC50 **1.4 nM** |
| SK-BR-3 (sein) | IC50 **11 nM** |
| CYP3A4 / 2D6 / 2C19 | 25 000 nM |

### Pourquoi c'est un rejet net

Les agonistes de RAR-alpha sont **teratogenes de classe** : c'est la propriete
qui impose un plan de prevention de grossesse a l'isotretinoine et a tous ses
analogues. S'y ajoute le syndrome de differenciation retinoide, documente pour
l'ATRA.

La lecture de la structure annoncait le resultat : le motif
tetramethyl-tetrahydronaphtalene porte par un acide benzoique est le
pharmacophore retinoide canonique — celui du bexarotene et du tamibarotene.
Le contre-criblage ne lit pas les structures ; il n'a rien vu.

### Note

`logP 5.62` et une violation de Lipinski. Les trois valeurs CYP a 25 000 nM
sont des bornes d'inactivite, pas des mesures d'activite : elles ne doivent pas
etre comptees comme un profil propre.
### Annexe — comment cette molecule est arrivee ici

Le contre-criblage du projet a rendu **0 mesure** pour ce candidat. Il
l'interroge par son identifiant de catalogue, qui n'existe pas dans ChEMBL.

J'ai recalcule l'InChIKey depuis le SMILES publie et interroge
`molecule.json?molecule_structures__standard_inchi_key=`. La molecule est
trouvee immediatement.

> Ce n'est pas une donnee manquante : c'est une requete qui ne pose pas la
> bonne question. Le silence de la source est lu comme un certificat de
> proprete.

### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
