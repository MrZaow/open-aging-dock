# Audit IA — `CHEMBL96620` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL96620`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `c1ccc2cc(OCN3CCCCC3)ccc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.773 kcal/mol`** (conformations : `-9.84` / `-9.706` kcal/mol)
- Dispersion inter-conformations : `0.134 kcal/mol`
- Nouveaute : Tanimoto max `0.2333` · QED `0.8128`
- Contacts de poche : `12` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A, TYR151_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 241.33` · `AlogP = 3.66` · `QED = 0.81` · `PSA = 12.47` · `HBA/HBD = 2/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL96620` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. Cette molecule fait chuter la pression arterielle de 44 mmHg chez le chat.**

Six mesures au dossier ChEMBL, aucune en `nM`. Toutes decrivent le meme essai : activite hypotensive chez le chat apres administration intraveineuse.

| Mesure | Valeur |
|---|---|
| Baisse de pression arterielle | **`44 mmHg`** |
| Effet maximal | **`52 %`** |
| Duree de l'effet | `17 min` |
| Baisse (seconde serie) | `20 mmHg` |
| Effet maximal (seconde serie) | `21 %` |
| Duree (seconde serie) | `2 min` |

**Une chute tensionnelle de 44 mmHg, soit la moitie de la pression de depart, est un effet pharmacologique majeur, demontre in vivo chez le mammifere.** Pour une indication de prevention chronique chez des sujets ages — population chez qui l'hypotension orthostatique se traduit directement en chutes, fractures et hospitalisations — c'est redhibitoire.

**Recapitulatif des angles morts d'unite et de type releves dans ce projet.** Le contre-criblage ne retient qu'une mesure de type `IC50`, `Ki`, `Kd` ou `EC50`, exprimee en `nM`, portant une cible nommee. Toute donnee hors de ce gabarit disparait. J'en ai rencontre neuf varietes distinctes, chacune sur un candidat reel : cible annotee `Unchecked` (FAAH `17 nM`, PI4KIIIbeta `11 nM`, tubuline du tivantinib) ; `ug/mL` (MIC de `1-4` sur cinq Gram-positives) ; `mg/kg` (antagonisme de l'apomorphine a `4.7 mg/kg`, anticonvulsivant d'indice protecteur `2.2`) ; rapports sans unite (antagonisme de la glycoproteine P, indice therapeutique de `0.43`, guerisons du paludisme) ; pourcentages (inhibition de la cyclophiline A) ; valeurs censurees (`<10000 nM`) ; champ d'unite vide (`Kd = 9.62E-7`) ; identifiant de forme saline (sigma-1 `31 nM`) ; et `standard_type = Potency`, qui ecarte l'integralite du corpus qHTS PubChem (D3 `12.6 nM`). **Celle-ci en ajoute une dixieme : `mmHg`.**

**Une seconde raison de rejeter, chimique celle-la.** La structure est un **N,O-acetal** : le groupe `-O-CH2-N<` relie un 2-naphtol a une piperidine par un unique carbone portant a la fois un oxygene et un azote. **Ce motif est hydrolytiquement instable** : en milieu aqueux il se decompose en naphtol, piperidine et **formaldehyde**. C'est le mecanisme des bases de Mannich O-substituees et des donneurs de formaldehyde.

Trois consequences : le compose amarre n'est pas celui qui existera en solution ; l'hypotension observee pourrait etre celle de l'un des produits de decomposition plutot que de la molecule dessinee ; et la liberation de formaldehyde est en soi une toxicite — agent alkylant et pontant des proteines.

**Je signale que ce risque appartient a une categorie que rien dans le pipeline ne couvre** : ni le contre-criblage par affinite, ni les catalogues PAINS et Brenk — j'ai verifie, la molecule ne declenche aucune alerte — ni les descripteurs physicochimiques. La question posee n'est pas `que fait cette molecule ?` mais `cette molecule existe-t-elle encore au moment du dosage ?`.

`MW = 241.3`, `cLogP = 3.66`, `QED = 0.813`, **12 contacts de poche dont un seul polaire** — descripteurs flatteurs pour un compose qui ne survivra pas au tampon.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*