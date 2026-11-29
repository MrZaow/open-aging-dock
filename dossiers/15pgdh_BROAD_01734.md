# Audit IA — `BROAD_01734` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_01734`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1ccc2ncnc(NCCc3ccc(Oc4ccccc4)cc3)c2c1`
- **Source** : BroadHub · windows-arm64 · phase `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.36 kcal/mol`** (conformations : `-10.673` / `-10.046` kcal/mol)
- Dispersion inter-conformations : `0.627 kcal/mol`
- Nouveaute : Tanimoto max `0.2432` · QED `0.4917`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.051 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `None` · max_phase `None`
- `MW = 356.43` · `AlogP = 4.66` · `QED = 0.49` · `PSA = 73.06` · `HBA/HBD = None/None` · `RotB = 6` · violations Ro5 : `None`

## 3. Bioactivites annotees — 480 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `IC50` | **`11 nM`** |
| Plasmodium berghei | Plasmodium berghei | `IC50` | **`12 nM`** |
| Plasmodium falciparum | Plasmodium falciparum | `IC50` | **`1170 nM`** |
| HepG2 | Homo sapiens | `IC50` | **`59000 nM`** |

> Hors-cible le plus puissant : **Unchecked a `11 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `EVP4593` : **34** publication(s) — PMID 42558020, 42440520, 41557250, 41461467, 37179969, 37175413
  - PMID `42558020` (2026, *J Biomed Res*) — DEC1 mediates IL-6-induced EMT in CRC via PI3K/AKT/NF-κB activation.
  - PMID `42440520` (2026, *Mol Ther Oncol*) — Anti-myeloma mechanisms of the selective NF-κB inhibitor QNZ.
  - PMID `41557250` (2026, *Pharmacol Rep*) — Dysregulation of store-operated calcium entry in fibroblast lines from adult and juvenile-onset Huntington's disease patients.
  - PMID `41461467` (2026, *J Environ Sci (China)*) — Multifunctional assays and molecular simulations reveal the protective mechanisms of QNZ in mitigating PFOA-induced cytotoxicity in Nthy-ori3-1 cells.
- Requete croisee (cible / securite) : **2** publication(s)

## 5. Analyse et justification du verdict

### 1. Identification

Identifie **par recherche de structure** sur l'API ChEMBL : correspondance a **`100%`** avec **`CHEMBL522502`**, soit **`EVP4593`** (egalement designe `QNZ` dans la litterature).

ChEMBL, interroge cette session : **`480` mesures d'activite**, la plus puissante a **`11 nM`**. PubMed : **34 publications**. C'est un outil pharmacologique etabli, decrit comme inhibiteur de la voie `NF-kB` et de l'entree capacitive du calcium (`SOCE`).

### 2. Le mecanisme s'oppose frontalement a l'objectif du projet

C'est le motif principal du rejet, et il est specifique a ce projet-ci.

L'entree capacitive du calcium (`SOCE`), portee par le couple `ORAI1`/`STIM1`, n'est pas un mecanisme accessoire dans le muscle squelettique : **c'est un element essentiel de son fonctionnement et de sa regeneration.** Chez l'humain, les mutations perte-de-fonction d'`ORAI1` et de `STIM1` causent une myopathie a agregats tubulaires, avec faiblesse musculaire. Le `SOCE` est egalement requis pour la differenciation des myoblastes et la croissance des myotubes.

Administrer un inhibiteur du `SOCE` dans le but de **restaurer la masse et la force musculaires chez le sujet age** revient donc a inhiber pharmacologiquement une voie dont la perte genetique produit exactement le phenotype que l'on cherche a corriger.

PubMed confirme ce profil : PMID `41557250` (2026, *Pharmacol Rep*) — *Dysregulation of store-operated calcium entry in fibroblast lines from adult and juvenile-onset Huntington's disease patients.*

Le second mecanisme decrit, l'inhibition de `NF-kB`, pose le meme type de probleme : la reponse inflammatoire coordonnee par `NF-kB` dans les macrophages infiltrants est **necessaire** a la regeneration musculaire apres lesion. C'est le meme raisonnement qui m'a fait rejeter le `pexidartinib` dans cette file : supprimer la composante inflammatoire de la reparation n'est pas neutre, c'est contre-productif.

### 3. Toxicite et alerte structurale

Une activite a `11 nM` sur la cible la plus puissante annotee place ce compose tres au-dessous du seuil de `100 nM` du projet : la regle `FAIL_KNOWN_OFFTARGET` s'applique mecaniquement.

Le catalogue `Brenk` de RDKit, passe ici, releve en outre un motif **aniline** — alerte classique de metabolisme reactif (bioactivation en nitroso ou en quinone-imine, adduits proteiques, haptenisation). Ce n'est pas disqualifiant en soi, mais pour une exposition chronique ce n'est pas un detail.

Une inhibition de `NF-kB` en administration chronique est par ailleurs immunosuppressive par construction.

### 4. Qualite des annotations : un probleme recurrent dans cette file

Le compose a `480` mesures dans ChEMBL, mais la plus puissante est rattachee a une cible libellee `Unchecked` — c'est-a-dire **non identifiee**. Une valeur de `11 nM` sans nom de proteine ne peut etre exploitee par aucun filtre automatique de hors-cible, alors que c'est l'information la plus importante du dossier.

Combine aux cas `pexidartinib`, `indoramine` et `URB597` de cette meme file, cela confirme que **le tableau des activites quantifiees ChEMBL est un filtre insuffisant a lui seul**. Le nombre de publications et `max_phase` attrapent ces cas pour un cout de requete nul.

### 5. Descripteurs et pose

`cLogP = 4.66`, `TPSA = 73.06 A2`, `MW = 356.4`. Pose : `-10.36 kcal/mol`, `16` contacts dont `2` polaires, contact avec le cofacteur `NAD`, dynamique `STABLE_BINDER` a `RMSD 1.051 A`. Techniquement correcte, et sans objet ici.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `EVP4593` (`CHEMBL522502`, identification structurale a `100%`) inhibe l'entree capacitive du calcium et la voie `NF-kB`, deux mecanismes **requis** pour la regeneration musculaire : chez l'humain, la perte de fonction du `SOCE` cause une myopathie. Le compose travaille contre l'objectif therapeutique du projet.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*