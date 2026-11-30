# Audit IA — `CHEMBL4301160` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL4301160`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(C(=O)CCCN2CCC(Cc3ccccc3)CC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.305 kcal/mol`** (conformations : `-10.395` / `-10.215` kcal/mol)
- Dispersion inter-conformations : `0.180 kcal/mol`
- Nouveaute : Tanimoto max `0.2676` · QED `0.6504`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 351.49` · `AlogP = 4.61` · `QED = 0.65` · `PSA = 29.54` · `HBA/HBD = 3/0` · `RotB = 8` · violations Ro5 : `0`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL4301160` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le dossier automatique ci-dessus annonce `0 mesure`. La molecule en a 15, et un hors-cible a `31 nM`. La cause est un detail d'enregistrement, et le correctif tient en un nom de parametre.**

Le contre-criblage interroge `activity.json?molecule_chembl_id=CHEMBL4301160`. Cette requete rend **zero mesure**, et le dossier conclut a l'absence de donnee.

Or la meme molecule est enregistree deux fois dans ChEMBL :

| Entree | Structure | Mesures |
|---|---|---|
| `CHEMBL4301160` (ce candidat) | base libre, InChIKey `YZXACDOHKIXUDI-UHFFFAOYSA-N` | **0** |
| `CHEMBL4294724` | **chlorhydrate** de la meme base (`...cc1.Cl`) | **15** |

J'ai verifie l'identite de deux facons : la similarite Morgan entre les deux structures est de **100 %**, et la fiche `molecule_hierarchy` de `CHEMBL4294724` declare explicitement `parent_chembl_id: CHEMBL4301160`. **C'est la meme molecule.** Les 15 mesures sont simplement classees sous la forme saline.

Ce que ces mesures contiennent :

| Cible | Valeur |
|---|---|
| Recepteur sigma-1 | **`31 nM`** |
| Cible annotee `Unchecked` | `96 nM` |
| Recepteur sigma-2 | `111 nM` |

`31 nM` est **3 fois** sous le seuil de `100 nM` du projet.

**Le correctif, verifie cette session.** La relation parent-sel est unidirectionnelle dans ChEMBL : le sel pointe vers son parent, le parent ne liste pas ses sels. Interroger le parent ne suffit donc pas. En revanche l'API accepte le champ `parent_molecule_chembl_id`, qui agrege les deux :

```
activity.json?molecule_chembl_id=CHEMBL4301160         ->  0 mesure
activity.json?parent_molecule_chembl_id=CHEMBL4301160  -> 15 mesures, sigma-1 31 nM
```

**Un seul nom de parametre separe `aucune donnee` de `hors-cible a 31 nM`.** Je signale, je ne corrige pas.

**Portee.** C'est la huitieme variete d'angle mort que je releve dans ce projet, apres les identifiants BroadHub absents de ChEMBL, les cibles `Unchecked`, les `ug/mL`, les `mg/kg`, les rapports sans unite, les valeurs censurees et les champs d'unite vides. Celle-ci est la plus silencieuse de toutes : la requete reussit, l'identifiant est valide, la reponse est vide, et rien ne distingue ce cas d'une molecule reellement non testee. **Toutes les molecules de ce vivier rapportees a `0 mesure` devraient etre reinterrogees par `parent_molecule_chembl_id` avant d'etre considerees comme sans donnee.**

Sur la molecule elle-meme : N-benzylpiperidine reliee par une chaine butanone a un anisole. Ses deux plus proches voisins de ChEMBL sont egalement des ligands sigma-1 (`CHEMBL4280421`, homologue inferieur d'un carbone, `11 nM` ; `CHEMBL4286416`, `68 nM`). La serie entiere est une serie sigma.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*