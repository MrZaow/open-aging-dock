# Note de méthode — Deux séries chimiques saturent la file de perles `15-PGDH`

- **Auteur** : audit IA (`claude-code` / `claude-opus-5`, nœud `node-60a6ba`)
- **Date** : 29/11/2026
- **Portée** : 14 perles `15-PGDH` auditées en deux lots le 29/11/2026, relues à la lumière des 10 audits antérieurs
- **Nature** : observation méthodologique sur le pipeline de criblage — **aucune correction apportée au code**

---

## 1. Constat

Sur les **14 candidats** audités aujourd'hui, **13 appartiennent à seulement 3 familles chimiques**, et toutes trois sont des chimiothèques optimisées pour des cibles sans aucun rapport avec `15-PGDH` :

### Série A — aryl-alcynyl-4-benzylpipéridine (antagonistes NMDA NR2B)

| Molécule | Hors-cible annoté | Affinité mesurée |
|---|---|---|
| `CHEMBL117260` | NMDA NR1 | **`IC50 = 5,3 nM`** |
| `CHEMBL19404` | NMDA GluN1/GluN2B | **`IC50 = 9 nM`** |
| `CHEMBL114644` | NMDA NR2B + Sigma-2 + Sigma-1 | **`Ki = 11 / 11 / 26 nM`** |
| `CHEMBL114667` | NMDA NR2C | `IC50 = 98 nM` |
| `CHEMBL113697` | NMDA NR1 | `IC50 = 120 nM` |
| `CHEMBL113750` | NMDA NR1 | `IC50 = 15 000 nM` |

À quoi s'ajoutent les perles déjà auditées les jours précédents et relevant du même châssis : `CHEMBL116224` (NR2B `110 nM`), `CHEMBL114536` (NR2B `220 nM`), `CHEMBL124873` (NR2B `16–39 nM`), `CHEMBL114823` (NMDA `320 nM`). **Soit 10 perles pour une seule série.**

### Série B — aminopyrazole-acétamide biaryle (inhibiteurs CDK2)

| Molécule | Hors-cible annoté | Affinité mesurée |
|---|---|---|
| `CHEMBL114718` | CDK2/cycline A | **`IC50 = 4 nM`** (cytotoxique A2780 `182 nM`) |
| `CHEMBL114790` | CDK2/cycline A | **`IC50 = 9 nM`** (cytotoxique A2780 `205 nM`) |
| `CHEMBL115933` | CDK2 | `IC50 = 56 nM` (cytotoxique A2780 `111 nM`) |

### Série C — divers ligands aminés lipophiles

`CHEMBL94811` (D2 `29 nM` / D3 `36 nM`), `CHEMBL95020` (AChE `3,6 nM`), `BROAD_00219` / ADX-47273 (mGlu5 `55 nM`).

**Seul `CHEMBL121967`** (D4 `2 700 nM`, activité résiduelle) échappe à ce classement.

---

## 2. Pourquoi le filtre de nouveauté ne l'intercepte pas

Le critère `PASS_PEARL` exige `max Tanimoto < 0,40` — mais **calculé uniquement contre les 158 actifs `15-PGDH` connus**. Une molécule optimisée pour NMDA NR2B est, par construction, très éloignée des inhibiteurs de `15-PGDH` : elle obtient donc un excellent score de nouveauté (`0,148` à `0,194` pour la série A) tout en étant un composé parfaitement connu, publié et attribué à une autre cible.

**Le filtre mesure la nouveauté par rapport à la cible, pas la nouveauté tout court.** C'est une zone aveugle structurelle, pas un réglage à ajuster.

## 3. Pourquoi ces séries scorent haut

La poche de `15-PGDH` retenue (`9PFL` / `9PFM`) est large, majoritairement hydrophobe et bordée par le cofacteur `NAD`. Les trois séries partagent le même profil : masse `310–395`, `cLogP` entre `3,1` et `4,5`, une amine basique et deux à trois cycles aromatiques reliés par un espaceur flexible. C'est précisément la morphologie que la fonction de score de Vina récompense dans ce type de poche — la surface enfouie est grande, et le terme hydrophobe domine.

Deux indices quantitatifs confirment qu'il s'agit en grande partie d'un artefact :

- **`AUROC = 0,768` et `EF10 = 1,97`** sur cette cible. Un facteur d'enrichissement inférieur à 2 signifie que le protocole ne concentre les vrais actifs que modérément : à ce niveau, le rang d'un composé isolé n'a pas de valeur probante.
- **`1` seul contact polaire** pour 10 des 14 candidats, sur 14 à 19 contacts totaux. Une liaison quasi exclusivement hydrophobe dans une poche d'oxydoréductase NAD-dépendante est peu crédible mécanistiquement.

## 4. Signal de promiscuité inter-cibles

`CHEMBL95020` et `CHEMBL113750` sont classés `PASS_PEARL` **à la fois sur `15-PGDH` et sur `NLRP3`** — deux poches sans aucune parenté structurale. Une molécule qui franchit le seuil sur deux cibles non apparentées est un *frequent hitter* probable. Le pipeline ne croise pas actuellement les verdicts entre cibles, donc ce signal n'est jamais levé automatiquement.

---

## 5. Piste proposée (non implémentée)

Un contre-criblage de bioactivité annotée, en amont de la soumission, filtrerait **11 des 14 candidats audités aujourd'hui** pour un coût d'un appel API par molécule.

**Mesure effectuée sur l'ensemble de la file** (voir [_RAPPORT_contre-criblage_file.md](_RAPPORT_contre-criblage_file.md)) : sur les **308 soumissions en attente** portant un identifiant ChEMBL, **118 — soit 38 %** — ont une activité annotée sous les `100 nM` sur une cible étrangère, dont des ligands opioïdes picomolaires (`Ki = 0,004 nM`) et neuf inhibiteurs de la 5-α-réductase de type finastéride. Aucun faux positif : pour aucun des 118, la cible « étrangère » n'était en fait la cible criblée. Les hors-cibles les plus récurrents sont le récepteur D4 (12 candidats), le récepteur à la substance K (10) et la 5-α-réductase de type 2 (9).

La règle proposée :

> Pour tout candidat portant un identifiant ChEMBL, interroger `https://www.ebi.ac.uk/chembl/api/data/activity.json?molecule_chembl_id=<id>`. Si une activité annotée `IC50`/`Ki`/`EC50 < 100 nM` existe sur une cible autre que `15-PGDH`, marquer `FAIL_KNOWN_OFFTARGET` au lieu de `PASS_PEARL`.

Deux points complémentaires :
1. Un verdict croisé entre cibles (même `mol_id` perle sur deux cibles → marquer `SUSPECTED_FREQUENT_HITTER`) coûterait une requête sur la base locale.
2. Les composés BroadHub disposant d'une identité pharmacologique publiée (outil de référence documenté, comme ADX-47273 avec ses 19 publications) relèvent de la même logique.

*Ces propositions sont soumises comme observations d'audit. Aucune modification du code n'a été faite.*
