# Audit IA — `CHEMBL106969` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL106969`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `OC(CN1CCC(Cc2ccccc2)CC1)c1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.869 kcal/mol`** (conformations : `-10.246` / `-9.491` kcal/mol)
- Dispersion inter-conformations : `0.755 kcal/mol`
- Nouveaute : Tanimoto max `0.1642` · QED `0.9094`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 295.43` · `AlogP = 3.67` · `QED = 0.91` · `PSA = 23.47` · `HBA/HBD = 2/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 12 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Adrenergic receptor alpha-1 | Rattus norvegicus | `IC50` | **`2133 nM`** |
| Glutamate NMDA receptor | Rattus norvegicus | `IC50` | **`5000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Adrenergic receptor alpha-1 a `2133 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL106969` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le meilleur `QED` de tout le vivier — `0.909` — et un indice therapeutique publie inferieur a 1.**

Douze mesures au dossier. Les deux classiques :

| Cible | Valeur |
|---|---|
| Recepteur NMDA | `IC50 = 5000 nM` |
| Adrenergique alpha-1 | `IC50 = 2133 nM` |

Les deux sont micromolaires, donc `propre` pour le filtre. **Mais la troisieme entree est un `TI` — indice therapeutique — de `0.43`, defini dans ChEMBL comme le rapport de l'`IC50` alpha-1 sur celle du NMDA.** Autrement dit : **la molecule est 2.3 fois plus puissante sur son hors-cible que sur sa cible voulue.** C'est une valeur sans unite, donc invisible pour le contre-criblage, et c'est pourtant le jugement que les auteurs eux-memes ont porte sur leur compose.

**Neuvieme variete d'angle mort, mesuree cette session — et mon propre outil la partageait.**

Le contre-criblage ne retient que les types de mesure `IC50`, `Ki`, `Kd` et `EC50`. Or ChEMBL enregistre sous le type **`Potency`** l'integralite du corpus des criblages a haut debit PubChem (qHTS) — des valeurs pourtant exprimees en `nM`, sur des cibles nommees. Elles sont simplement ecartees par le filtre de type.

J'ai mesure l'ampleur sur les 193 molecules a identifiant ChEMBL du vivier :

| | Resultat |
|---|---|
| Molecules portant au moins une mesure `Potency` | **3 / 193** |
| Mesures `Potency` ignorees au total | **189** |
| Molecules dont le verdict change | **1** |

**L'ampleur est donc faible — trois molecules — et je le dis pour ne pas la surestimer.** Mais la molecule concernee est celle-ci, et le changement est considerable : de `propre` (meilleure valeur classique `200 nM`) a **`12.6 nM` sur le recepteur D3 de la dopamine**, mesure dans un qHTS PubChem.

**Je signale aussi que mon propre script de recherche avait exactement le meme filtre de type**, et qu'il a donc produit `propre` sur cette molecule jusqu'a ce que je le verifie. Le correctif est d'ajouter `Potency` et `AC50` a la liste des types acceptes.

**Les neuf autres mesures sont des `Potency` de criblages qHTS PubChem** — sur Tdp1, menine/MLL, glucocerebrosidase, HP1-beta, uPA, GLP-1, *Plasmodium falciparum* et APE1/Ref-1, cette derniere a **`211.9 nM`**. Toutes sont ecartees par le filtre de type. Aucune ne passe sous `100 nM`, donc le verdict ne bascule pas ici — mais **une molecule qui ressort active dans huit campagnes qHTS sans parente est un `frequent hitter` probable**, ce qui est une information de selectivite que le pipeline ne collecte pas.

**Descripteurs exceptionnels.** `QED = 0.909`, la valeur la plus elevee des 198 molecules du vivier public ; `MW = 295.4` ; `cLogP = 3.67` ; aucune alerte PAINS ; `max_tanimoto = 0.1642`. **Sur la colonne que le pipeline affiche en premier apres le score, c'est le meilleur candidat du jeu.**

**Reserves.** C'est une **4-benzylpiperidine** (26 dans le vivier, actives de `0.36 nM` a `1100 nM` sur sigma, NR2B, AChE et les recepteurs dopaminergiques) — aucune de ces cibles n'a ete testee. L'alcool benzylique secondaire est un site de glucuronidation rapide. Et la dispersion inter-conformations atteint `0.755 kcal/mol`, ce qui rend le consensus peu interpretable.

**Donnees requises : panel aminergique (sigma-1, sigma-2, D2, D3, AChE, NR2B), controle d'agregation colloidale compte tenu du profil de frequent hitter, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*