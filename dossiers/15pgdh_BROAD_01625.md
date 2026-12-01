# Audit IA — `entasobulin` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01625` · BroadHub `BROAD_01625`
- **Molecule** : `entasobulin` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `LJIUXAHLYIPHOK-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.068 kcal/mol`** (`-9.869` / `-10.267`)
- Dispersion inter-conformations : `0.398 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2125` · QED `0.2815`
- Contacts de poche : `14` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL428957`** (sans nom enregistre, **`max_phase = None`**)

## 3. Bioactivites — 1 mesures, 1 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL428957`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| NON-PROTEIN TARGET | *?* | `IC50` | **`50 nM`** |

> **1 cible(s) sous le seuil de `100 nM` du projet** sur 1 quantifiees. La plus puissante : NON-PROTEIN TARGET a **`50 nM`**.

## 4. Analyse

**Une seule mesure, sur une cible non identifiee — mais le nom designe un agent antitubuline.**

Identite confirmee par InChIKey exact : `CHEMBL428957`. **1 mesure, 1 cible quantifiee, sous le seuil** : `IC50 = 50 nM` sur une cible annotee `NON-PROTEIN TARGET`. **La valeur passe le seuil de `100 nM`, mais elle ne nomme rien** : ni le contre-criblage ni moi ne pouvons dire ce qui est inhibe a `50 nM`.

**Ce que le nom indique.** `entasobulin` porte le suffixe **-bulin**, reserve par la nomenclature internationale aux agents agissant sur la **tubuline**. Si cette attribution est exacte, la valeur de `50 nM` sur `NON-PROTEIN TARGET` correspond vraisemblablement a une inhibition de la polymerisation de la tubuline — qui est effectivement un essai sans cible proteique unique, d'ou l'annotation.

**Je pose cela comme une inference de nomenclature, non comme une mesure.** C'est exactement le type de raisonnement que le contre-criblage ne peut pas faire, et qu'un auditeur humain ou IA peut faire a partir du champ `name` que la file transporte deja.

**Si l'inference est exacte, le verdict devrait etre le rejet.** Un agent antitubuline administre en chronique est antimitotique : il frappe les tissus a renouvellement rapide et **bloque la proliferation des cellules satellites**. L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). C'est le meme conflit que pour le **flubendazole** et le **tivantinib** de ce projet, dont le mecanisme antitubuline etait lui aussi absent des mesures quantifiees — pour le tivantinib, il figurait sous une cible annotee `Unchecked`.

**Je classe `UNCERTAIN` plutot que `REJECTED` parce que je rejette sur des donnees, pas sur un suffixe.** **Donnee qui trancherait, et elle est triviale : un essai de polymerisation de la tubuline, ou simplement la lecture du descriptif de l'essai ayant produit les `50 nM`.**

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

J'ai compare trois methodes de resolution sur les 32 candidats BroadHub que j'ai traites dans ce projet :

| Methode | Resultat |
|---|---|
| par **nom** (`molecule/search.json?q=`) | echoue des que le synonyme n'est pas indexe (flubendazole, A-674563, BIBR-1532 : aucun resultat) |
| par **similarite** de SMILES | echoue silencieusement : `0` voisin a 90 % pour un medicament commercialise |
| par **InChIKey exact**, recalcule localement depuis le SMILES | **resout tous les cas ou la molecule existe dans la base** |

**La methode change le verdict, pas seulement la commodite.** Le radiprodil en est la preuve : la recherche par nom rend une entree de Tanimoto `1.000` **sans aucune mesure**, et seul l'InChIKey retrouve celle qui porte les 43 mesures et le NR2B a `3.162 nM`.

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline). Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire.*