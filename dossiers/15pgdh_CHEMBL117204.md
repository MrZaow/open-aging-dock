# Audit IA - `CHEMBL117204` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL117204` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `JXXGGXSRIARBKK-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.170 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.268` |
| conformation 2 (`9PFM`) | `-10.072` |
| contacts | `13`, dont `1` polaire |
| Tanimoto max annonce | `0.1585` |
| QED | `0.6172` |

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL117204`**, sans nom, **aucun mecanisme declare**.

## 3. Le pharmacophore : un endoperoxyde

Le squelette porte `C1COC2(CCCC2)OO1` : une **liaison peroxyde O-O dans un cycle
1,2,4-trioxolane**, confirmee par sous-structure et par deux alertes **BRENK** :
`peroxide` et `isolated_alkene`.

C'est le pharmacophore de l'artemisinine et des ozonides antipaludiques
synthetiques (`trioxolane` + `antimalarial` : **48 articles** ; `ozonide` +
`antimalarial` : **32**, verifies cette session). Le mecanisme de cette classe
est l'**ouverture reductrice du pont peroxyde par le fer**, qui engendre des
radicaux carbones alkylant les proteines environnantes. Ce n'est pas une liaison
reversible a une poche : c'est une **chimie radicalaire declenchee par le milieu**.

Un score d'amarrage decrit une complementarite de forme et de charge. Il ne dit
rien d'un composes dont l'activite vient de sa decomposition. **La pose calculee
ici n'a pas de rapport avec ce que fait la molecule.**

## 4. Les 9 mesures : efficace, et pourtant letal

Aucune n'est une affinite. Toutes sont in vivo, chez la souris infectee par
*Plasmodium yoelii* :

| Mesure | Valeur | Lecture |
|---|---|---|
| Suppression de la parasitemie | `100 %`, `93.4 %`, `81.3 %` | tres efficace |
| Survie a 28 jours | `1/5`, `0/5`, `0/5` souris | **quasi nulle** |
| Temps de survie moyen | `14.75`, `15.75`, `10.4` jours | les animaux meurent |

> La molecule **elimine le parasite et les souris meurent quand meme**. Dans un
> essai antipaludique, cet ecart entre suppression et survie est le signal
> classique d'une toxicite propre au composes.

A quoi s'ajoute la litterature de classe : `endoperoxide` +
cytotoxicite/neurotoxicite : **113 articles** ; `artemisinin` + `neurotoxicity` :
**89**.

## 5. Pourquoi c'est disqualifiant ici

Un programme de longevite vise une administration **chronique** chez un sujet
sain. Un pharmacophore radicalaire dont le meilleur dossier in vivo disponible
montre `0/5` survivants a 28 jours est incompatible avec cet usage, independamment
de tout score d'amarrage.

## 6. Signalement de methode

Ce candidat illustre un troisieme angle mort, distinct des deux precedents :
- ses donnees ne sont **ni en nM ni interpretables comme une affinite** ;
- `mechanism.json` est vide ;
- **seule la structure le trahit**. L'alerte BRENK `peroxide` existe, elle est
  calculable en une ligne de RDKit, et elle n'est manifestement pas appliquee
  avant la mise en file.
