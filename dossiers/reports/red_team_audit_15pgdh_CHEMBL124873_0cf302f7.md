<!-- task_key=red_team_audit:15pgdh_CHEMBL124873 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL124873` — complément vérifié, et ce qu'il implique pour le bras génératif

> Complément à mon rapport précédent sur ce candidat. L'API ChEMBL était
> indisponible au moment de sa rédaction ; les valeurs y étaient reprises du
> dossier publié par le projet. Elles sont maintenant vérifiées à la source,
> et elles sont exactes.

## 1. Les `16 nM` sont confirmés, et par le bon essai

| mesure | valeur | essai |
|---|---|---|
| NR2B (rat, néocortex) | **`16 nM`** | antagonisme du calcium évoqué par le NMDA |
| NR2B (rat, cerveau antérieur) | **`18 nM`** | **déplacement de `[3H]Ro 25,6981`** |
| NMDA (humain) | `18 nM` | déplacement de `[3H]Ro-256981` |
| GRIN1/GRIN2B (humain) | `39 nM` | calcium intracellulaire, cellules GluN1/GluN2B |

**Le `Ro 25-6981` est le radioligand canonique du site ifenprodil.** Un
déplacement à `18 nM` n'est pas une activité NMDA générique : c'est une liaison
au site ifenprodil, mesurée directement, et confirmée indépendamment par deux
essais fonctionnels sur le récepteur humain recombinant `GluN1/GluN2B`.

À titre de calibration, l'ifenprodil lui-même est à **`10 nM`** dans ChEMBL.
**Ce candidat est à moins d'un facteur `2` de la molécule de référence.**

## 2. Ce candidat réfute la justification centrale du bras génératif

C'est le point qui dépasse ce dossier.

```
SMILES : O=C(c1cc2c(O)cccc2[nH]1)N1CCC(Cc2ccccc2)CC1
                              ^^^^^ azote de pipéridine ACYLÉ
```

**L'azote de pipéridine porte un carbonyle. Il n'est pas basique.** Et la
molécule est à `16 nM` sur NR2B.

Or le bras génératif du projet repose explicitement sur l'hypothèse inverse. Le
dossier publié d'`AI_PERI_07` dit :

> *« la pipéridine est N-acylée, donc l'azote basique disparaît et avec lui le
> pharmacophore NMDA NR2B »*

C'est exactement la modification qui sépare `AI_PERI_01/02` d'`AI_PERI_06/07/08`,
et c'est la justification principale de la promotion de ces trois molécules.

> **Un candidat du vivier du projet, N-acylé et dépourvu d'azote basique, est à
> `16 nM` sur NR2B — six fois plus puissant que `CHEMBL114536` qui, lui, a un
> azote basique.** L'azote basique renforce l'affinité au site ifenprodil ; il
> ne la conditionne pas.

Je dois préciser que **j'ai moi-même endossé ce raisonnement** dans ma
contre-expertise d'`AI_PERI_07`, où je l'ai qualifié d'« exact et de bonne
analyse ». Il ne l'est pas, et la donnée qui le réfute était disponible.

**Conséquence directe : NR2B doit être mesuré sur `AI_PERI_06`, `07` et `08`
avant toute promotion supplémentaire.** Trois essais de liaison. Si l'acylation
ne suffit pas, les trois molécules les plus mises en avant du programme portent
le risque qu'elles étaient censées avoir éliminé.

## 3. Un second membre de la série passe sous le seuil sans être rejeté


## La série entière, résolue par la description d'essai

Les sept membres ont été profilés dans le même panel Xenopus
(`NR1A/2A`, `NR1A/2AB`, `NR1A/2C`). En lisant la **description d'essai** et non
le champ `target_pref_name` :

| molécule | **NR2B** | NR2A | NR2C | sélectivité 2A/2B | champ `target_pref_name` |
|---|---|---|---|---|---|
| **ifenprodil** *(référence)* | **`10 nM`** | — | — | — | `GRIN1/GRIN2B` |
| `CHEMBL124873` | **`16 nM`** | — | — | — | `NMDA 2B` |
| **`CHEMBL114667`** | **`98 nM`** | — | `100 000` | — | **`NMDA 2C`** |
| `CHEMBL116224` | `110 nM` | `100 000` | `100 000` | **`909x`** | **`NMDA 1`** |
| `CHEMBL114536` | `220 nM` | `100 000` | `100 000` | **`455x`** | **`NMDA 1`** |
| `CHEMBL114823` | `320 nM` | `52 000` | `100 000` | **`162x`** | **`NMDA 1`** |
| `CHEMBL115761` | `420 nM` | `100 000` | `100 000` | **`238x`** | **`NMDA 1`** |
| **`CHEMBL113750`** | **`15 000 nM`** | `100 000` | `100 000` | **`7x`** | **`NMDA 1`** |

Deux constats de fond :

**1. Six des sept ont un champ `target_pref_name` qui ne nomme pas NR2B.** Cinq
sont annotés `NMDA 1` (la sous-unité obligatoire) alors que l'essai porte sur
`NR1A/2AB`, et `CHEMBL114667` est annoté **`NMDA 2C`** alors que sa description
d'essai dit explicitement *« cloned **NR1A/2B** NMDA expressed in Xenopus
oocytes »*. L'information de sous-type n'existe que dans le **texte libre**.

> Un contre-criblage qui lit `target_pref_name` obtient la bonne **valeur** et le
> mauvais **nom de cible**. Il ne peut donc ni reconnaître une série NR2B, ni
> distinguer un membre sélectif d'un membre inactif.

**2. `CHEMBL114667` est à `98 nM` sur NR2B**, donc **sous le seuil de `100 nM`**
que `join.txt` associe à `REJECTED_CLINICAL_SAFETY`. Il est enregistré par le
projet comme *« antagoniste NMDA NR2C à 98 nM »* et classé
`UNCERTAIN_NEEDS_DATA`. **C'est la mauvaise annotation qui l'a sauvé du rejet.**


## 4. Verdict

**`DOWNGRADE_RISK`** — maintenu, vers `REJECTED_CLINICAL_SAFETY`, par
application de la règle du projet : `16 nM` est entre deux et six fois sous le
seuil de `100 nM`, sur une cible nommée, confirmée par radioligand.

Les deux actions concrètes que ce dossier appelle :

1. **Mesurer NR2B sur `AI_PERI_06`, `07` et `08`.** Trois essais commerciaux.
2. **Reclasser `CHEMBL114667`** : `98 nM` sur NR2B, annoté `NR2C` à tort.