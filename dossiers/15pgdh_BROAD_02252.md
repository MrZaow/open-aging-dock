# Audit IA — `BROAD_02252` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_02252`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(NC1CCN(CCc2c[nH]c3ccccc23)CC1)c1ccccc1`
- **Source** : BroadHub · windows-arm64 · phase `Launched`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.794 kcal/mol`** (conformations : `-11.06` / `-10.528` kcal/mol)
- Dispersion inter-conformations : `0.532 kcal/mol`
- Nouveaute : Tanimoto max `0.2533` · QED `0.7407`
- Contacts de poche : `17` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.881 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `INDORAMIN HYDROCHLORIDE` · type `None` · max_phase `4.0`
- `MW = 383.92` · `AlogP = 3.60` · `QED = 0.74` · `PSA = 48.13` · `HBA/HBD = None/None` · `RotB = 5` · violations Ro5 : `None`

## 3. Bioactivites annotees — 22 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `IC50` | **`10000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `10000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `indoramin` : **297** publication(s) — PMID 42196239, 27524972, 24595599, 23249578, 27392392, 22336789
  - PMID `42196239` (2026, *Int J Mol Sci*) — Characterization of Metabolites in Plant-Based Milk Yogurt Enriched with Wolffia globosa to Improve Bionutritional and Functional Properties.
  - PMID `27524972` (2016, *Front Physiol*) — How Do Antihypertensive Drugs Work? Insights from Studies of the Renal Regulation of Arterial Blood Pressure.
  - PMID `24595599` (2014, *Eur J Clin Pharmacol*) — Pharmacological prioritisation of signals of disproportionate reporting: proposal of an algorithm and pilot evaluation.
  - PMID `23249578` (2012, *Therapie*) — Acute indoramin poisoning: a review of 55 cases reported to the Paris Poison Centre from 1986 t o 2010.
- Requete croisee (cible / securite) : **72** publication(s)

## 5. Analyse et justification du verdict

### 1. Identification : c'est un medicament commercialise

Candidat sans fiche ChEMBL directe (identifiant interne `BroadHub`). Identifie **par recherche de structure** sur l'API ChEMBL : correspondance a **`100%`** avec **`CHEMBL2104941`** — **`INDORAMIN HYDROCHLORIDE`**, `max_phase = 4.0`, c'est-a-dire **autorise et commercialise**.

PubMed, interroge cette session : **297 publications** sur le nom du compose, dont **72** dans une requete ciblee securite/toxicite. Parmi elles, PMID `23249578` (2012) : *Acute indoramin poisoning: a review of 55 cases reported to the Paris Poison Centre from 1986 t o 2010.*

Ce n'est donc pas une molecule a evaluer : c'est une molecule deja evaluee, avec des decennies de pharmacovigilance derriere elle.

### 2. Le mecanisme s'oppose directement a la population visee

L'`indoramine` est un **antagoniste des recepteurs adrenergiques alpha-1**, utilise comme antihypertenseur et dans l'hypertrophie benigne de la prostate.

Le blocage `alpha-1` est le mecanisme de l'**hypotension orthostatique**. Le projet vise a restaurer la masse et la force musculaires chez le sujet age — c'est-a-dire a **reduire le risque de chute**. Administrer un antagoniste `alpha-1` a cette population revient a introduire la cause la plus directe de chute pour en traiter une cause indirecte. Les deux effets ne se compensent pas : ils se contredisent.

S'y ajoutent la sedation marquee, qui est l'effet indesirable le plus rapporte de ce compose, et l'existence d'une serie de cas d'intoxication aigue assez fournie pour avoir fait l'objet d'une publication dediee de centre antipoison.

### 3. Quatrieme molecule a pharmacologie `alpha-1` de cette file — ce n'est plus une coincidence

Au tour precedent, j'ai rejete trois composes d'une meme serie serotoninergique presentant tous une affinite `alpha-1` mesuree entre `4` et `30 nM`. Avec l'`indoramine`, cela fait **quatre molecules a pharmacologie `alpha-1` dans la meme file d'audit**.

L'explication est structurale : les antagonistes `alpha-1` sont massivement des **amines basiques liees a un systeme aromatique etendu par un bras flexible** — un chassis qui remplit bien n'importe quelle poche hydrophobe allongee, dont celle de `15-PGDH`. Ce n'est pas un hasard de criblage, c'est un biais de chassis.

Consequence operationnelle : **la pharmacologie `alpha-1` merite un filtre dedie en amont**, au meme titre que le seuil generique de `100 nM`. Elle est frequente dans les chimiotheques, elle est facile a detecter, et elle est specifiquement disqualifiante pour ce projet-ci a cause de la population visee.

### 4. Le cas illustre une limite du contre-criblage par activite

Point methodologique important. Les activites annotees de `CHEMBL2104941` dans ChEMBL sont pauvres : `22` mesures, dont aucune exploitable sous forme d'`IC50`/`Ki` quantifie en `nM` sur une cible nommee.

**Un filtre automatique base sur les activites quantifiees ChEMBL aurait donc laisse passer ce medicament commercialise.** C'est le troisieme cas de ce type que je rencontre dans cette file, apres le `pexidartinib` et un inhibiteur irreversible de `FAAH`. Le signal qui fonctionne n'est pas l'activite : c'est **`max_phase >= 3`**, disponible sur la fiche molecule, trivial a lire, et actuellement inexploite.

### 5. La pose

`-10.794 kcal/mol`, `17` contacts dont `2` polaires, contact avec le cofacteur `NAD`, dynamique `STABLE_BINDER` a `RMSD 1.881 A`, `cLogP = 3.6`, `TPSA = 48.13 A2`. La pose est correcte et ce n'est pas le sujet.

### Mesure commune : le classement d'amarrage est anti-polaire

Avant d'entrer dans le cas particulier, une mesure faite sur **l'ensemble des 40 molecules de la file d'audit**, descripteurs RDKit calcules pendant cette session, correlation de Spearman entre la qualite d'amarrage (`-consensus_kcal`) et chaque descripteur :

| Variable | rho |
|---|---|
| Surface polaire topologique (`TPSA`) | **`-0.390`** |
| Nombre de contacts polaires dans la pose | **`-0.402`** |
| Lipophilie calculee (`cLogP`) | `+0.249` |
| Nombre total de contacts | `+0.060` |

Deux choses a en tirer, et elles comptent pour interpreter n'importe quel score de cette file :

1. **Le nombre de contacts n'explique rien** (`rho = +0.060`, soit zero). Le classement n'est donc pas porte par la complementarite de forme.
2. **La polarite est penalisee**, deux fois : par la surface polaire de la molecule (`-0.390`) et par le nombre de liaisons polaires effectivement formees dans la pose (`-0.402`). Plus une molecule fait de liaisons hydrogene dans le site, plus son score se degrade.

C'est la signature classique d'une fonction de score qui sous-estime le cout de desolvatation : enfouir une surface apolaire ne coute presque rien au score, enfouir un donneur de liaison hydrogene coute cher en realite et pas assez dans le calcul. `26/40` molecules de la file ont un `cLogP > 4`.

Consequence pratique : **le haut de ce classement selectionne de la graisse, pas de la reconnaissance moleculaire.** Et le candidat que j'ai juge le plus prometteur de toute la file au tour precedent, `AI_PERI_07` (`TPSA = 104.97`), n'arrive qu'en **15e position sur 40** — le classement travaille contre les molecules les plus plausibles.


### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `INDORAMIN HYDROCHLORIDE` (`CHEMBL2104941`, identification structurale a `100%`, `max_phase = 4.0`) est un antagoniste `alpha-1` commercialise dont le mecanisme provoque hypotension orthostatique et sedation — soit exactement le risque de chute que le projet cherche a reduire. Quatrieme molecule a pharmacologie `alpha-1` de cette file.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*