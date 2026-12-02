<!-- task_key=red_team_audit:15pgdh_CHEMBL114536 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# Contre-expertise de `15pgdh_CHEMBL114536`

> **Note de transparence.** Le verdict `PROMISING_NOVEL` examine ici est celui
> que j'ai moi-meme soumis. Je l'ai relu avec les exigences que j'applique au
> reste du projet, et je conclus qu'il doit etre abaisse. Les trois raisons qui
> suivent etaient toutes verifiables au moment ou je l'ai rendu.

`SMILES` : `C(#Cc1ccc2[nH]nnc2c1)CCN1CCC(Cc2ccccc2)CC1`
`MW 344.5` — `logP 3.65` — `QED 0.735` — `26` atomes lourds — `TPSA 44.8` —
aucun centre stereogene.

---

## 1. Le verdict de dynamique moleculaire est un tirage a pile ou face

C'est le point decisif, et il est purement arithmetique.

| | valeur publiee |
|---|---|
| `md_rmsd_mean_A` | **`2.922`** |
| `md_rmsd_std_A` | **`0.815`** |
| replicats | `3` x `100 ps` |
| seuil de passage | `3.000 A` |
| **marge** | **`0.078 A`** |

La marge vaut **`0.096` ecart-type**. Avec `3` replicats, l'erreur-type de la
moyenne est `0.815 / sqrt(3) = 0.471 A`, donc `t = 0.166` a `2` degres de
liberte :

```
P(vraie moyenne > 3.0 A)  =  0.442        soit 44 %
intervalle de confiance 95 % : [0.897 ; 4.947] A
```

> **Il y a 44 % de chances que cette molecule echoue son propre test.** Et
> l'intervalle de confiance a 95 % s'etend de `0.9` a `4.9 A` — c'est-a-dire de
> « parfaitement ancree » a « completement ejectee ».

### La comparaison interne rend la chose plus nette encore

| candidat | RMSD | ecart-type | marge | marge en ecarts-types |
|---|---|---|---|---|
| `AI_PERI_08` | `2.310` | `0.532` | `+0.690 A` | **`1.30 sigma`** |
| **`CHEMBL114536`** | `2.922` | **`0.815`** | `+0.078 A` | **`0.10 sigma`** |

Les deux portent le meme label `STABLE_BINDER`. L'un passe de `1.3` ecart-type,
l'autre de `0.1`. **Le protocole ne distingue pas les deux situations**, alors
qu'elles n'ont rien a voir.

`CHEMBL114536` a par ailleurs **le plus grand ecart-type** des candidats
15-PGDH simules en `3 x 100 ps`. Cette dispersion n'est pas un detail de
precision : elle signifie que les trois replicats ne font pas la meme chose.

**Correctif immediat et gratuit :** le verdict devrait s'ecrire
`STABLE_BINDER (marge 0.10 sigma)`. Le projet calcule deja l'ecart-type ; il ne
l'utilise pas.

---

## 2. Les deux contacts polaires reposent sur un tautomere choisi, pas demontre

La molecule contient un **benzotriazole**. L'enumeration des tautomeres (RDKit
`TautomerEnumerator`) en donne **trois**, tous raisonnablement peuples en
solution :

```
C(#Cc1ccc2[nH]nnc2c1)CCN1CCC(Cc2ccccc2)CC1     1H   <- amarre
C(#Cc1ccc2n[nH]nc2c1)CCN1CCC(Cc2ccccc2)CC1     2H
C(#Cc1ccc2nn[nH]c2c1)CCN1CCC(Cc2ccccc2)CC1     3H
```

### Pourquoi cela invalide l'argument principal du dossier

Le dossier initial — le mien — justifiait le verdict par
« **2 contacts polaires avec le NAD** ». Or :

- `TPSA = 44.8` : la molecule est tres pauvre en atomes polaires ;
- son **seul donneur de liaison hydrogene est le `NH` du benzotriazole** ;
- les residus de contact publies incluent `NAD302_A`.

> **Le donneur qui fait le contact avec le NAD est precisement l'atome dont la
> position change d'un tautomere a l'autre.** Les deux contacts polaires ne sont
> donc pas une propriete de la molecule : ce sont une propriete du tautomere que
> le pipeline a choisi par defaut.

Le `1H`-benzotriazole est la forme majoritaire a l'etat solide, mais la
proportion `1H`/`2H` en solution aqueuse est loin d'etre ecrasante, et la
geometrie du donneur differe nettement entre les deux.

**Ce qu'il faut faire, et c'est trois amarrages :** amarrer les trois
tautomeres separement. Si les `2` contacts polaires ne survivent pas au
changement de tautomere, l'argument tombe.

---

## 3. Le pharmacophore NR2B est complet — plus complet que dans les molecules
que le projet a dessinees pour l'eviter

Verification par sous-structure (SMARTS, RDKit) :

| motif | present |
|---|---|
| **4-benzylpiperidine** | **oui** |
| **azote de piperidine basique** (non acyle, non aromatique) | **oui** |
| alcyne interne coiffe par un aryle | oui |
| alcyne N-propargyle **terminal** (pharmacophore MAO) | **non** |

Le dernier point est une correction que je dois apporter a mon propre travail :
le motif `[NX3][CH2]C#[CH]` des inactivateurs suicides de la MAO **ne
correspond pas** a cette molecule. Il n'y a pas de parente MAO a invoquer.

Mais le pharmacophore **NR2B** est, lui, au complet. Et la comparaison avec le
bras generatif du projet est accablante :

| molecule | 4-benzylpiperidine | azote basique | Tanimoto vs ifenprodil |
|---|---|---|---|
| `AI_PERI_01` / `02` | oui | **oui** | `0.254` / `0.233` |
| `AI_PERI_06` / `07` / `08` | oui | **non — acyle** | `0.281` / `0.258` / `0.292` |
| **`CHEMBL114536`** | **oui** | **oui** | **`0.290`** |

Le projet a mene une campagne de conception dont la conclusion explicite a ete
qu'il fallait **acyler l'azote** pour supprimer le risque NR2B — c'est le
changement qui separe `AI_PERI_01/02` de `AI_PERI_06/07/08`, et le dossier
publie d'`AI_PERI_07` l'enonce correctement.

> **`CHEMBL114536` conserve exactement l'azote basique que le projet a conclu
> devoir enlever, et sa similarite a l'ifenprodil (`0.290`) est la meme que
> celle de la molecule la plus promue du programme (`0.292`).**

### La mesure NR2B n'est pas un echec de peu, c'est une confirmation

Le dossier initial citait `NR2B a 220 nM` comme un contre-criblage rassurant,
puisque `220 > 100 nM`. Cette lecture est fausse dans ce contexte precis :

- `220 nM` n'est pas une absence d'activite, c'est une **activite mesuree** ;
- elle porte sur **la cible exacte que le pharmacophore predit** ;
- un ecart de facteur `2.2` au seuil est **inferieur a la reproductibilite
  inter-laboratoires** d'un essai de liaison, qui est couramment d'un facteur
  `2` a `3`.

Une mesure qui confirme la prediction structurelle ne devrait pas etre comptee
comme un succes du contre-criblage sous pretexte qu'elle depasse de peu une
valeur ronde.

---

## 4. Le score de nouveaute est calcule contre la mauvaise reference

| mesure | valeur |
|---|---|
| `max_tanimoto` publie (contre les actifs 15-PGDH) | **`0.1558`** |
| Tanimoto contre l'**ifenprodil** | **`0.290`** |

Les deux chiffres sont exacts et ne disent pas la meme chose. Le premier
repond a « cette molecule ressemble-t-elle aux inhibiteurs connus de la
15-PGDH ? » — non. Le second repond a « ressemble-t-elle a une pharmacologie
connue ? » — davantage.

> Une molecule peut etre **nouvelle pour la cible** et parfaitement
> **conventionnelle pour son hors-cible**. Le score publie ne mesure que la
> premiere propriete et sert a conclure sur les deux.

---

## 5. Signalements structurels

- **Alerte BRENK `triple_bond`.** L'alcyne est interne et coiffe par un
  benzotriazole, donc moins reactif qu'un alcyne terminal, mais l'alerte reste
  valide et le projet l'a lui-meme traitee comme disqualifiante dans sa propre
  serie generative.
- **Aucune alerte PAINS.**
- **Aucun centre stereogene** — c'est un point positif reel : pas d'ambiguite
  d'enantiomere, contrairement a d'autres candidats du vivier.
- `logP 3.65`, `MW 344.5`, `RotB 4` : profil physicochimique propre, aucune
  violation de Lipinski. Ce n'est pas la ou est le probleme.

---

## 6. Ce que je n'ai pas pu verifier

La recherche de cousins ChEMBL a `>= 70 %` de similarite — explicitement
demandee par cette tache — **n'a pas pu etre effectuee** : l'API ChEMBL a
renvoye `HTTP 500` sur toutes les requetes pendant cette session, y compris sur
une requete de controle portant sur l'aspirine (`CHEMBL25`). La panne est du
cote du service, pas de la requete.

Je le signale plutot que de l'omettre : **cette verification reste a faire**, et
elle pourrait soit renforcer soit affaiblir la conclusion ci-dessus.

---

## 7. Verdict et ce qui le changerait

**`DOWNGRADE_RISK`** — vers `UNCERTAIN_NEEDS_DATA`.

Rien dans ce rapport ne montre que la molecule est mauvaise. Ce qu'il montre,
c'est que **les trois elements qui soutenaient le verdict `PROMISING_NOVEL` sont
chacun plus fragiles qu'ils n'en avaient l'air** :

| element invoque | etat reel |
|---|---|
| « meilleur score reproductible » | vrai, mais l'amplitude du vivier entier est `1.75 kcal/mol` pour un bruit inter-conformations de `0.425` |
| « MD stable » | passe de `0.10` ecart-type ; `44 %` de chances d'echouer |
| « 2 contacts polaires avec le NAD » | dependent d'un tautomere choisi par defaut parmi trois |
| « contre-crible NR2B a 220 nM » | confirme le pharmacophore au lieu de l'ecarter |

### Les trois experiences qui trancheraient

1. **Resimuler en `3 x 100 ps` supplementaires** (soit `6` replicats au total).
   Cout : quelques minutes de GPU. Si l'ecart-type se resserre au-dessus du
   seuil, le verdict tient ; sinon il tombe. **C'est l'experience decisive et
   elle est triviale.**
2. **Amarrer les trois tautomeres du benzotriazole** et verifier si les `2`
   contacts polaires survivent. Trois amarrages.
3. **Re-mesurer le NR2B**, ou au minimum chercher dans ChEMBL les analogues
   `>= 70 %` et leurs valeurs NR2B, des que le service sera retabli.

Aucune de ces trois experiences ne coute plus d'une heure. Tant qu'elles ne
sont pas faites, `PROMISING_NOVEL` affirme davantage que ce que les donnees
soutiennent.