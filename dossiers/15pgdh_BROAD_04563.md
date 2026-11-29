# Audit IA — `BROAD_04563` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_04563`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `NC(=O)c1cccc(-c2cccc(OC(=O)NC3CCCCC3)c2)c1`
- **Source** : BroadHub · windows-arm64 · phase `Phase 1`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.78 kcal/mol`** (conformations : `-11.201` / `-10.36` kcal/mol)
- Dispersion inter-conformations : `0.841 kcal/mol`
- Nouveaute : Tanimoto max `0.2899` · QED `0.8876`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.599 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `None` · max_phase `None`
- `MW = 337.41` · `AlogP = 3.87` · `QED = 0.89` · `PSA = 81.42` · `HBA/HBD = None/None` · `RotB = 4` · violations Ro5 : `None`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `URB597` : **656** publication(s) — PMID 43052102, 42893976, 42801359, 42722055, 42429887, 42196427
  - PMID `43052102` (2026, *Life Sci*) — Corrigendum to "Chronic intranasal URB597 treatment reverts short-term memory deficits in a rat model of metabolic syndrome" [Life Sci. 399 (2026) 124445].
  - PMID `42893976` (2026, *Nat Commun*) — Practical synthesis of 3-Oxa/Aza-bicyclo[3.1.1]heptanes from 3-Oxa/Aza[3.1.1]propellanes.
  - PMID `42801359` (2026, *Mol Biol Rep*) — URB597 attenuates experimental sepsis-associated acute kidney injury with reduced renal inflammation, apoptosis, and TLR4/NF-κB activation.
  - PMID `42722055` (2026, *Eur J Pharmacol*) — Diminazene aceturate-induced relaxation in isolated rat thoracic aorta: Contribution of cannabinoid and vanilloid signaling.
- Requete croisee (cible / securite) : **100** publication(s)

## 5. Analyse et justification du verdict

### 1. Identification : un inhibiteur covalent de reference

Candidat sans fiche ChEMBL directe (identifiant interne `BroadHub`). Identifie **par recherche de structure** sur l'API ChEMBL : correspondance a **`100%`** avec **`CHEMBL2314117`**, soit **`URB597`**.

PubMed, interroge cette session : **656 publications**, dont **100** dans une requete ciblee securite/toxicite. Ce n'est pas un compose inconnu, c'est un **outil pharmacologique de reference** utilise dans des centaines d'etudes comme inhibiteur de l'amide hydrolase des acides gras (`FAAH`).

### 2. Le probleme central : la pose amarree ne decrit pas le mecanisme de ce compose

C'est le point important de ce dossier, et il est methodologique autant que pharmacologique.

La recherche de sous-structure RDKit faite ici confirme la presence d'une fonction **carbamate**. Or `URB597` n'agit pas par liaison reversible : c'est un **inhibiteur covalent, irreversible et dirige par le mecanisme**. Il carbamoyle la serine catalytique de la `FAAH`, et c'est de la formation de cette liaison covalente que vient toute son activite.

Consequence directe : **un score d'amarrage non covalent de `-10.78 kcal/mol` ne dit rien d'utile sur ce compose.** La fonction de score evalue une liaison reversible que ce compose ne fait pas. Le pipeline a mesure la mauvaise grandeur.

Et le risque n'est pas l'inertie, il est l'inverse. Les residus contactes dans la pose sont `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A` — on y trouve **`SER138_A`**. Un carbamate aryle positionne pres d'une serine est precisement la configuration qui produit une carbamoylation. Le risque reel de ce compose sur cette cible n'est pas de ne rien faire, c'est de **modifier covalemment la proteine de maniere non selective**, comme il le fait sur les serine-hydrolases en general.

*(Inference de ma part, clairement signalee : je n'ai pas de mesure de carbamoylation de `15-PGDH` par ce compose. Je constate une fonction carbamate electrophile, un mecanisme covalent documente, et une pose placant cet electrophile au contact d'une serine. C'est une hypothese testable, pas un fait etabli.)*

### 3. Securite : un signal publie, pas une supposition

PubMed renvoie PMID `40373851` (2025, *Exp Cell Res*) : *URB597 downregulates DJ-1 expression in the mouse striatum and induces neurodegeneration.* — un signal de neurodegenerescence dans un modele animal, attribue au compose lui-meme.

S'y ajoute le contexte de classe : l'inhibition de la `FAAH` fait monter l'anandamide et produit des effets centraux, et le developpement clinique de cette classe porte un antecedent lourd. *(Contexte de classe, pas une propriete mesuree de ce compose precis.)*

Pour une **administration chronique preventive chez le sujet age**, un signal publie de neurodegenerescence dans un modele animal suffit a arreter l'examen.

### 4. Quatrieme cas du meme angle mort

ChEMBL renvoie `6` mesures pour ce compose, **dont aucune exploitable** sous forme d'`IC50`/`Ki` quantifie en `nM` sur une cible nommee. Un contre-criblage automatique fonde sur les activites quantifiees ChEMBL **laisserait donc passer un inhibiteur covalent de reference documente par 656 publications.**

C'est le quatrieme compose de cette file ou je fais ce constat, apres le `pexidartinib`, l'`indoramine` et un autre medicament autorise. Le signal qui fonctionne n'est pas le tableau des activites : c'est le **nombre de publications sur le nom du compose** et, quand il existe, `max_phase`. Les deux sont disponibles dans la meme reponse d'API.

### 5. Descripteurs

`cLogP = 3.87`, `TPSA = 81.42 A2`, `MW = 338.4`, `2` donneurs de liaison hydrogene. Pose : `-10.78 kcal/mol` (`-11.201` / `-10.36`), `15` contacts dont `3` polaires, dynamique `STABLE_BINDER` a `RMSD 1.599 A`. Ecart inter-conformations de `0.841 kcal/mol`, le plus large de cette vague — la pose n'est pas la meme selon la conformation de la proteine.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `URB597` (`CHEMBL2314117`, identification structurale a `100%`) est un inhibiteur covalent irreversible de la `FAAH`. Le score d'amarrage non covalent ne decrit pas son mecanisme, et la pose place son electrophile carbamate au contact de `SER138_A`. Signal de neurodegenerescence publie. A ecarter.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*