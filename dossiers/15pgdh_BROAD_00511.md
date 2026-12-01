# Audit IA — `AZ960` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00511` · BroadHub `BROAD_00511`
- **Molecule** : `AZ960` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `SUNXHXDJOIXABJ-NSHDSACASA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.892 kcal/mol`** (`-9.686` / `-10.097`)
- Dispersion inter-conformations : `0.411 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1538` · QED `0.6395`
- Contacts de poche : `15` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1774055`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 46 mesures, 8 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1774055`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tyrosine-protein kinase JAK2 | *Homo sapiens* | `Ki` | **`0.45 nM`** |
| Tyrosine-protein kinase JAK3 | *Homo sapiens* | `IC50` | **`9 nM`** |
| Trypanosoma brucei | *Trypanosoma brucei* | `IC50` | `120 nM` |
| LIM domain kinase 1 | *Homo sapiens* | `IC50` | `151.36 nM` |
| Unchecked | *?* | `Ki` | `1250 nM` |
| LIM domain kinase 2 | *Homo sapiens* | `IC50` | `1949.84 nM` |
| INS1 | *Rattus norvegicus* | `IC50` | `10000 nM` |
| LIM domain kinase 1/2 | *Homo sapiens* | `IC50` | `10000 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 8 quantifiees. La plus puissante : Tyrosine-protein kinase JAK2 a **`0.45 nM`**.

## 4. Analyse

**JAK2 a `Ki = 0.45 nM`, JAK3 a `9 nM` : une immunosuppression de classe, chez des sujets ages traites a titre preventif.**

Identite confirmee par InChIKey exact : `CHEMBL1774055` (entree sans nom enregistre ; 17 articles PubMed nomment `AZ960`). **46 mesures, 8 cibles quantifiees, 2 sous `100 nM`** : **JAK2 `Ki = 0.45 nM`** et **JAK3 `IC50 = 9 nM`**. Juste au-dessus du seuil, LIMK1 a `151 nM`.

**1. Le risque de classe des inhibiteurs de JAK est lourd et bien documente.** 163 articles croisent inhibiteur de JAK et thrombose ou thromboembolie ; la classe porte en clinique des mises en garde pour evenements thrombotiques, infections graves et seconds cancers. **En prevention chronique chez des sujets ages, c'est-a-dire la population la plus exposee aux infections et aux evenements thrombotiques, c'est redhibitoire.**

**2. JAK2 touche l'hematopoiese elle-meme.** 580 articles croisent JAK2 et hematopoiese : la voie JAK2/STAT5 transduit les signaux de l'erythropoietine et de la thrombopoietine. Une inhibition a `0.45 nM` produit anemie et thrombopenie — effets de classe observes avec les inhibiteurs de JAK2 en clinique. **Dans un programme de longevite, l'anemie du sujet age est precisement l'un des marqueurs de fragilite que l'on cherche a corriger.**

**3. Le confondant.** La voie JAK/STAT transduit la signalisation de nombreuses cytokines inflammatoires. Un inhibiteur de JAK fera baisser les marqueurs d'inflammation par une voie entierement distincte de la 15-PGDH : **tout signal anti-inflammatoire observe serait attribue a la mauvaise cause.**

**Un point sur l'etendue du dossier.** Avec 46 mesures seulement, ce candidat ressemble a une molecule peu caracterisee. **Il ne l'est pas : ce qui est mesure suffit a trancher.** C'est le second cas de ce lot — avec le lifirafenib du lot precedent — ou un petit nombre de mesures accompagne une disqualification nette, et cela confirme que **le volume de donnees ChEMBL n'est pas un indicateur de risque.**

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*