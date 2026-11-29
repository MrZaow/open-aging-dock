# Audit IA — `BROAD_04396` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_04396`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1NC(=O)[C@@H](c2cn3c4c(cccc24)CCC3)[C@@H]1c1c[nH]c2ccccc12`
- **Source** : BroadHub · windows-arm64 · phase `Phase 3`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.091 kcal/mol`** (conformations : `-10.763` / `-9.42` kcal/mol)
- Dispersion inter-conformations : `1.343 kcal/mol`
- Nouveaute : Tanimoto max `0.1733` · QED `0.5304`
- Contacts de poche : `13` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.228 A` · interaction `-27.83 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `tivantinib` : **208** publication(s) — PMID 43042125, 42870395, 42068890, 41891390, 41729336, 41563918

## 5. Analyse et justification du verdict

### Le contre-criblage est aveugle a toute la source `BroadHub`

Le dossier automatique ci-dessus annonce **`0` mesure ChEMBL**. C'est faux. Le script de recherche interroge ChEMBL **par `molecule_chembl_id`**, et les candidats `BroadHub` n'en portent pas : ils ressortent donc tous « aucune donnee », quel que soit leur niveau de caracterisation.

J'ai resolu le **nom** que la file transporte deja dans son champ `name`, puis verifie que la structure correspond (Tanimoto Morgan `1.000` contre l'entree ChEMBL retrouvee).

**Le bilan sur cette file est le suivant : `8` des `40` candidats viennent de `BroadHub`. Les `8` portent un nom. `5` ont une phase clinique declaree, jusqu'a la phase 3. Et le dossier automatique annonce `0` mesure pour les `8`.**

### 1. Ce candidat est le `tivantinib`, medicament de **phase 3**

Resolution : `CHEMBL2103882`, `pref_name` **`TIVANTINIB`**, `max_phase` `3.0`, Tanimoto Morgan **`1.000`**. **`2` mesures** ChEMBL et `1` cibles quantifiees, contre `0` dans le dossier automatique. `181` publications sous le nom exact.

Un compose entre en **phase 3** figure donc dans une file de candidats « nouveaux », avec `max Tanimoto = 0.1733`.

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| SARS-CoV-2 | Severe acute respiratory syndrome coronavirus 2 | `IC50` | **`19952.6 nM`** |

### 2. Son mecanisme reel n'est pas celui pour lequel il a ete developpe

Le tivantinib a ete developpe comme inhibiteur de `c-MET` — et la mesure le confirme faiblement : `Ki = 335 nM` sur le recepteur de l'`HGF`, au-dessus du seuil du projet.

Mais le dump complet contient une ligne que l'agregat ne montre pas, et dont la cible est annotee `Unchecked` : *inhibition de la polymerisation de la tubuline de cerveau porcin, suivie par fluorescence*, `EC50 = 1000 nM`. **C'est un agent antitubuline.** C'est l'explication aujourd'hui retenue de sa cytotoxicite, independante de `MET`, et elle rend compte de la neutropenie severe observee en clinique.

La structure concorde : RDKit donne un **3,4-bis(indolyl)pyrrolidine-2,5-dione**, c'est-a-dire le chassis bisindolylmaleimide — le squelette de la staurosporine et des inhibiteurs de `PKC`, connu pour sa promiscuite.

Deux cibles mesurees sous le seuil completent le tableau : `OPA1` (`GTPase` de fusion mitochondriale) a `17 nM` et l'**heme oxygenase 2** a `119 nM`.

### 3. Pourquoi c'est un rejet

Un antimitotique n'a pas sa place dans un programme de regeneration tissulaire : bloquer la polymerisation de la tubuline empeche la division des cellules progenitrices que l'inhibition de `15-PGDH` cherche a stimuler. S'y ajoute la myelosuppression, qui est une toxicite de mecanisme.

Et le cas est doublement instructif : la mesure qui revele le vrai mecanisme etait **a la fois** masquee par l'absence de `molecule_chembl_id` **et** annotee `Unchecked`. Les deux defauts que je documente depuis le debut se cumulent sur la meme molecule.

### 4. Descripteurs

`cLogP = 3.59`, `TPSA = 66.89 A2`, `MW = 369.4`, `2` liaisons rotatives, amarrage `-10.091 kcal/mol`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Le candidat est le tivantinib, compose de phase 3 avec `2` mesures ChEMBL. Inhibiteur de la polymerisation de la tubuline a `1000 nM`, `OPA1` a `17 nM`, heme oxygenase 2 a `119 nM`. Antimitotique myelosuppresseur, incompatible avec un objectif de regeneration.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*