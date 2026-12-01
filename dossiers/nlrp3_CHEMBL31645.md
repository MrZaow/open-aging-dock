# Audit IA - `CHEMBL31645` sur `NLRP3`

- **Candidat** : `nlrp3_CHEMBL31645` - ChEMBL37, amarre par `MacBook-Air-de-Robin`
- **Phase annoncee par la file** : `Catalog`
- **InChIKey recalcule depuis le SMILES** : `JYLJKYYZLQWHGN-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-9.994 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.249` |
| conformation 2 (`9PFM`) | `-9.738` |
| contacts de poche | `8`, dont `3` polaires |
| Tanimoto max annonce | `0.2051` |
| QED | **`0.7441`** |

`3` contacts polaires sur `8` est le meilleur ratio des trois candidats parus
dans cette regeneration, et le `QED` de `0.744` est bon.

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact**, recalcule localement depuis le SMILES.
- Entree ChEMBL : **`CHEMBL31645`**, sans nom, `max_phase = None`, aucun synonyme,
  **aucun mecanisme declare**.

## 3. Bioactivites - 1 mesure, 1 cible quantifiee en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Oxytocin receptor | *Homo sapiens* | `Ki` | `794.33 nM` |

Essai : deplacement de l'`[3H]ocytocine` du recepteur OT humain.

> **Aucune cible sous `100 nM`.** `794 nM` est huit fois au-dessus du seuil : pris
> isolement, ce n'est pas une affinite disqualifiante.

## 4. Pourquoi je ne conclus pas

Trois raisons de ne pas ecarter, et trois de ne pas retenir.

**Ne pas ecarter :**
- `794 nM` est une affinite faible, du niveau que l'on tolere comme hors-cible.
- Aucune alerte PAINS ni BRENK.
- Proprietes physico-chimiques franchement bonnes : `MW 376.4`, `logP 3.32`,
  `TPSA 78.5`, `HBD 1`, `HBA 4`, `rotB 2`, `QED 0.744`. Deux liaisons rotables
  seulement : molecule rigide, ce qui est favorable a une pose d'amarrage fiable.

**Ne pas retenir :**
- **Une seule mesure.** L'absence d'autres cibles n'est pas une preuve de
  selectivite, c'est une absence de test. La molecule n'a, a ma connaissance,
  jamais ete passee dans un panel.
- **La seule pharmacologie connue designe un GPCR**, et le chemotype va dans le
  meme sens : carboxamide d'azaindole relie a une piperidine portant une
  **benzoxazin-2-one** (motif confirme par sous-structure). C'est une
  architecture classique d'antagoniste du recepteur de l'ocytocine.
- **La famille OT/V1a/V1b/V2 est etroitement apparentee.** Les antagonistes
  ocytocine croisent regulierement la vasopressine : `"oxytocin receptor
  antagonist" AND "vasopressin"` donne **64 articles** (PubMed, Titre/Resume,
  verifie cette session). Une activite V1a ou V2 a quelques centaines de
  nanomolaires aurait des consequences cardiovasculaires et renales, et **elle
  n'est pas mesuree**.

## 5. Ce qu'il faudrait pour trancher

Par ordre de cout croissant :

1. **Un panel GPCR de contre-criblage**, en incluant explicitement **V1a, V1b et
   V2**. C'est la question ouverte, et elle est bon marche.
2. **Une mesure d'engagement reelle sur NLRP3** - liaison directe ou essai
   fonctionnel d'inflammasome. Aucune n'existe aujourd'hui, pour ce candidat
   comme pour tout le vivier.
3. **Une dynamique moleculaire**, non lancee ici (`md_verdict = None`), en lisant
   l'energie d'interaction et pas seulement le RMSD.

## 6. Note de methode

Ce candidat illustre le cas sain : le contre-criblage par InChIKey **a bien
fonctionne**, il a trouve la seule mesure existante, et cette mesure est
au-dessus du seuil. Le verdict incertain ne traduit pas un defaut d'outil mais
une **rarete de donnees** - une molecule de catalogue testee une fois, il y a
longtemps, sur une cible unique.
