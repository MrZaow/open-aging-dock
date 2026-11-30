# Audit IA — `CHEMBL96524` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL96524`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C1=C(c2c[nH]c3ccccc23)CCN(CCCCc2ccncc2)C1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.988 kcal/mol`** (conformations : `-10.335` / `-9.64` kcal/mol)
- Dispersion inter-conformations : `0.695 kcal/mol`
- Nouveaute : Tanimoto max `0.1711` · QED `0.6654`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 331.46` · `AlogP = 4.67` · `QED = 0.67` · `PSA = 31.92` · `HBA/HBD = 2/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`10.3 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`286 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `10.3 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL96524` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand sigma a `10.3 nM`, porte par un toxicophore de type MPTP que mon propre recensement avait manque.**

| Cible | Valeur |
|---|---|
| Recepteur sigma (cerveau de cobaye) | **`Ki = 10.3 nM`** |
| D2 (striatum de rat) | `Ki = 286 nM` |

`10.3 nM` est **10 fois** sous le seuil de `100 nM`, avec une selectivite sigma / D2 d'un facteur 28.

**Correction d'un chiffre que j'ai moi-meme publie dans des dossiers precedents.** J'ai annonce que le vivier contenait **10** tetrahydropyridines de type MPTP, sur la foi du motif SMARTS `c1ccccc1C1=CC[NX3]CC1`. Ce motif exige un **phenyle carbocyclique** en position 4 et manque donc les aryles heterocycliques. Avec le motif correct `[c]C1=CC[NX3]CC1`, le compte est de **11**, et la molecule manquee est precisement celle-ci, qui porte un **indol-3-yle** au lieu d'un phenyle.

Je signale l'erreur plutot que de corriger le chiffre en silence : les dossiers deja soumis portent `10`, le Desk n'accepte pas de mise a jour, et le bon chiffre est **11 sur 183**, soit 6.0 % du vivier.

**Rappel de l'alerte.** La 4-aryl-1,2,3,6-tetrahydropyridine est le squelette du MPTP, protoxine oxydee par la MAO-B en ion MPP+, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques (PMID `11837540`, *Neuropathology* 2001). Le precedent clinique est humain : l'haloperidol se deshydrate in vivo en HPTP, oxyde ensuite en pyridinium neurotoxique dose chez des patients traites (PMID `9844810` ; PMID `11586051`).

**Et la substitution par un indolyle n'est pas rassurante — elle est pire.** Un indol-3-yle est plus riche en electrons qu'un phenyle, donc plus facilement oxyde. Le fragment 4-(indol-3-yl)-tetrahydropyridine est par ailleurs, en lui-meme, un pharmacophore serotoninergique connu, ce qui ajoute une dimension centrale a un candidat deja a `10.3 nM` sur sigma.

**Les onze tetrahydropyridines du vivier ont maintenant toutes ete auditees. Les huit qui portent une mesure exploitable sont toutes des ligands dopaminergiques ou sigma, de `0.36 nM` a `635 nM`.** Le criblage a donc concentre, dans une meme liste, des protoxines activees par la MAO-B et des ligands du systeme ou leur metabolite serait concentre — pendant que 8 coumarines du meme vivier inhibent cette MAO-B a l'echelle nanomolaire. **Aucune de ces onze molecules ne declenche d'alerte dans le pipeline actuel**, l'alerte etant structurale et le contre-criblage ne lisant que des valeurs.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*