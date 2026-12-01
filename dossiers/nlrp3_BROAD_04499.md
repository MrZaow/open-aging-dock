# Audit IA — `troglitazone` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_04499` · BroadHub `BROAD_04499`
- **Molecule** : `troglitazone` · phase annoncee par la file : `Withdrawn`
- **InChIKey recalcule depuis le SMILES** : `GXPHKUHSUJUWKP-NTKDMRAZSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.44 kcal/mol`** (`-9.472` / `-9.408`)
- Dispersion inter-conformations : `0.064 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1899` · QED `0.7166`
- Contacts de poche : `12` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **bloc 1 de l'InChIKey (meme squelette, stereochimie non appariee) — repli apres echec de la cle complete**
- Entree ChEMBL : **`CHEMBL408`** (TROGLITAZONE, **`max_phase = 4.0`**)

## 3. Bioactivites — 1000 mesures, 72 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL408`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | *?* | `Potency` | **`3 nM`** |
| DNA repair nuclease/redox regulator APEX1 | *Homo sapiens* | `Potency` | **`4.5 nM`** |
| NON-PROTEIN TARGET | *?* | `Potency` | **`6 nM`** |
| Forkhead box protein M1 | *Homo sapiens* | `Ki` | **`51.97 nM`** |
| Liver | *Rattus norvegicus* | `IC50` | **`53.2 nM`** |
| Peroxisome proliferator-activated receptor gamma | *Homo sapiens* | `Potency` | **`89.1 nM`** |
| Mesenchymal stem cells | *Homo sapiens* | `EC50` | `100 nM` |
| 3T3-L1 | *Mus musculus* | `EC50` | `130 nM` |
| Peroxisome proliferator-activated receptor gamma | *Mus musculus* | `EC50` | `780 nM` |
| Voltage-dependent L-type calcium channel subunit alpha-1C | *Cavia porcellus* | `IC50` | `800 nM` |
| 5-hydroxytryptamine receptor 2B | *Homo sapiens* | `Ki` | `835 nM` |
| Carbonic anhydrase 2 | *Homo sapiens* | `IC50` | `970 nM` |
| Mitogen-activated protein kinase 1 | *Homo sapiens* | `IC50` | `1238 nM` |
| Aldo-keto reductase family 1 member B1 | *Rattus norvegicus* | `IC50` | `2038 nM` |

> **6 cible(s) sous le seuil de `100 nM` du projet** sur 72 quantifiees. La plus puissante : Unchecked a **`3 nM`**.

## 4. Analyse

**Un medicament retire du marche mondial pour hepatotoxicite mortelle — que la resolution par InChIKey exact ne retrouvait meme pas.**

La file annonce elle-meme **`phase = Withdrawn`**. Cela aurait du suffire a l'ecarter avant tout calcul ; le candidat a pourtant ete amarre, score a `-9.44 kcal/mol` et presente comme a auditer.

**Un angle mort de resolution, nouveau et distinct.** L'InChIKey recalcule depuis le SMILES du candidat est `GXPHKUHSUJUWKP-NTKDMRAZSA-N`. Interroge tel quel, ChEMBL rend **zero resultat**. Le SMILES du projet declare un stereocentre en C5 du cycle thiazolidinedione que l'entree ChEMBL laisse indefini : les premiers blocs sont identiques (`GXPHKUHSUJUWKP`), les seconds divergent. **Il a fallu un repli sur le bloc de connectivite pour retrouver `CHEMBL408`, `TROGLITAZONE`, `max_phase = 4.0`, et ses 1 000 mesures.** Une correction du pipeline qui se contenterait de la cle complete laisserait donc ce compose invisible — c'est un piege a signaler en meme temps que le correctif.

**Profil mesure.** 1 000 mesures, 72 cibles quantifiees, **6 sous `100 nM`**, dont l'APEX1 (nuclease de reparation de l'ADN et regulateur redox) a `4.5 nM` et le **PPAR-gamma a `89.1 nM`** — cette derniere en `standard_type = Potency`, c'est-a-dire dans la categorie que j'ai deja documentee comme ignoree par le filtre : **meme corrige de l'angle mort BroadHub, le compose passerait encore a travers si le filtre ne lit que `IC50`, `Ki`, `Kd` et `EC50`.** Il faut les deux correctifs pour que ce medicament retire declenche une alerte.

**Securite.** Le troglitazone a ete retire au Royaume-Uni en 1997 et aux Etats-Unis en 2000 apres des insuffisances hepatiques fulminantes, dont plusieurs mortelles ou ayant conduit a une transplantation. 203 articles sur PubMed croisent `troglitazone` et `hepatotoxicity`, 123 traitent de son retrait. L'hepatotoxicite est idiosyncratique, non predite par les hors-cibles nanomolaires, et **attribuee au squelette lui-meme et a ses metabolites quinoniques**, pas a une affinite de recepteur.

**La lecon generale.** Ce candidat demontre qu'un contre-criblage fonde uniquement sur des affinites ne peut pas detecter la classe de risque la plus lourde — la toxicite d'organe idiosyncratique. **Le champ `phase` du vivier contient deja l'information : `Withdrawn`. Il suffirait de la lire.** Je recommande un filtre dur en amont de l'amarrage : tout candidat dont la phase declaree vaut `Withdrawn` est ecarte sans calcul.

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