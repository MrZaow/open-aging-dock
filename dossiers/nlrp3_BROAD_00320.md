# Audit IA — `AMG-837` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_00320` · BroadHub `BROAD_00320`
- **Molecule** : `AMG-837` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `ZOPNBMMVVZRSGH-NRFANRHFSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.384 kcal/mol`** (`-9.101` / `-9.666`)
- Dispersion inter-conformations : `0.565 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2466` · QED `0.4266`
- Contacts de poche : `15` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1829173`** (sans nom enregistre, **`max_phase = None`**)

## 3. Bioactivites — 209 mesures, 5 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1829173`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Free fatty acid receptor 1 | *Homo sapiens* | `EC50` | **`1.3 nM`** |
| Free fatty acid receptor 1 | *Mus musculus* | `EC50` | **`1.5 nM`** |
| Free fatty acid receptor 1 | *Rattus norvegicus* | `EC50` | **`3.2 nM`** |
| MIN6 | *Mus musculus* | `EC50` | **`4.8 nM`** |
| Unchecked | *?* | `IC50` | `3000 nM` |

> **4 cible(s) sous le seuil de `100 nM` du projet** sur 5 quantifiees. La plus puissante : Free fatty acid receptor 1 a **`1.3 nM`**.

## 4. Analyse

**Un agoniste du recepteur FFAR1 a `1.3 nM` : la classe pharmacologique entiere a ete abandonnee pour hepatotoxicite.**

Identite confirmee par InChIKey exact : `CHEMBL1829173` (entree sans nom enregistre ni phase dans ChEMBL, ce qui aurait a nouveau fait echouer une recherche par nom). **209 mesures, 5 cibles quantifiees, 4 sous `100 nM`** : **recepteur FFAR1 / GPR40, `EC50 = 1.3`, `1.5` et `3.2 nM`** selon les essais, et une lignee de cellules beta pancreatiques MIN6 a `4.8 nM`.

**Un agoniste, pas un inhibiteur.** Le point est important pour le pipeline : l'amarrage score une affinite de poche, et le contre-criblage lit une valeur numerique. **Ni l'un ni l'autre ne distingue un agoniste d'un antagoniste.** Ici, le candidat est un **activateur** du FFAR1, concu pour amplifier la secretion d'insuline glucodependante — un medicament antidiabetique experimental, pas une sonde inerte.

**Le risque de classe.** Le chef de file de cette classe, le **fasiglifam** (TAK-875), a ete **arrete en phase 3 pour hepatotoxicite** ; 33 articles PubMed croisent GPR40/FFAR1/fasiglifam et l'atteinte hepatique. Le developpement de l'AMG-837 lui-meme s'est arrete en phase 1. Une classe dont le chef de file est tombe en phase 3 pour toxicite d'organe n'a pas sa place dans un programme de prevention chronique.

**Un effet metabolique qui confondrait la lecture.** Un agoniste du FFAR1 modifie la secretion d'insuline et la glycemie. Dans un programme de vieillissement, ou la sensibilite a l'insuline et la signalisation IGF-1 sont des determinants reconnus de la longevite, **tout benefice observe serait attribue a la mauvaise cause** : on mesurerait un effet antidiabetique, pas un effet anti-inflammasome.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement — l'*inflammaging* (679 articles sur PubMed associent NLRP3 au vieillissement). La finalite est donc **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou simple perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles).

**Un inhibiteur multikinase nanomolaire arrete ou tue le macrophage.** Il supprimera donc l'IL-1beta sans toucher NLRP3, et le criblage l'enregistrera comme un *hit*. C'est exactement le mecanisme que j'ai documente sur `nlrp3_CHEMBL78150` — la **tyrphostine A9**, un decoupleur mitochondrial qui presente 108 mesures sub-micromolaires sur 87 cibles sans rapport. **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique ou cytostatique n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline).

**Un raffinement que ce lot a rendu necessaire.** Sur le troglitazone, la cle complete ne rend **rien** : le SMILES du candidat declare un stereocentre que l'entree ChEMBL laisse indefini, et les deux cles divergent sur leur deuxieme bloc (`…-NTKDMRAZSA-N` contre `…-UHFFFAOYSA-N`) alors qu'il s'agit du meme squelette. Une recherche sur la cle complete seule rend donc invisible **un medicament retire du marche**. Il faut un repli sur le **premier bloc** de l'InChIKey, qui code la connectivite seule — en signalant alors que la stereochimie n'est pas appariee. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*