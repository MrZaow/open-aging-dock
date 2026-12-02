## Sotrastaurine — un immunosuppresseur pan-PKC qui simulerait le resultat recherche

`BROAD_04075` est la **sotrastaurine** (AEB071, Novartis), resolue en
`CHEMBL565612` : **639 mesures, 370 cibles en nM, 20 sous 100 nM**, mecanisme
declare « Protein kinase C (PKC) inhibitor », Phase 2.

| cible | IC50 |
|---|---|
| PKC-theta | **0.22 nM** |
| PKC-beta | **0.64 nM** |
| PKC-alpha | **0.8 nM** |
| PKC-delta | **1.3 nM** |
| PIM2 | 1.585 nM (Ki) |
| PKD3 | 2.1 nM |

### Deux disqualifications, pas une

**1. Risque clinique.** La sotrastaurine a ete developpee comme
immunosuppresseur pour le rejet de greffe et le psoriasis. Ce n'est pas un
effet indesirable : c'est son indication. Une immunosuppression pan-PKC chez
une population agee est l'oppose de ce qu'un programme sur l'inflammation
chronique peut se permettre.

**2. Confondant d'essai, et il est exact.** **PKC-delta phosphoryle NLRP3** et
participe a son activation ; PKC-theta porte la signalisation du recepteur T.
Une molecule qui eteint les deux a moins de 1.5 nM **supprimerait la production
d'IL-1beta dans n'importe quel essai d'inflammasome**, sans jamais toucher
NLRP3 lui-meme.

> Si cette molecule etait testee et « marchait », le resultat serait un faux
> positif que le protocole actuel n'aurait aucun moyen de detecter.

### Signalement structurel

Alerte BRENK `phthalimide` (le coeur bisindolylmaleimide). C'est le
pharmacophore de la staurosporine et des Ro-31, c'est-a-dire le chimiotype le
plus promiscue de l'inhibition de kinases — ce que confirment les 370 cibles
mesurees.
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
