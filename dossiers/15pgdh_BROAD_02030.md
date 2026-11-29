# Audit IA — `BROAD_02030` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_02030`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c2c(N)ncnc21`
- **Source** : BroadHub · windows-arm64 · phase `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.983 kcal/mol`** (conformations : `-11.192` / `-10.774` kcal/mol)
- Dispersion inter-conformations : `0.418 kcal/mol`
- Nouveaute : Tanimoto max `0.2418` · QED `0.502`
- Contacts de poche : `17` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.517 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `None` · max_phase `None`
- `MW = 451.45` · `AlogP = 4.37` · `QED = 0.50` · `PSA = 77.04` · `HBA/HBD = None/None` · `RotB = 3` · violations Ro5 : `None`

## 3. Bioactivites annotees — 96 mesures ChEMBL, 35 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Eukaryotic translation initiation factor 2-alpha kinase 3 | Homo sapiens | `IC50` | **`0.4 nM`** |
| L929 | Mus musculus | `IC50` | **`0.4 nM`** |
| Unchecked | ? | `IC50` | **`0.4 nM`** |
| MEF | Mus musculus | `IC50` | **`7.3 nM`** |
| Receptor-interacting serine/threonine-protein kinase 1 | Homo sapiens | `IC50` | **`18 nM`** |
| Mast/stem cell growth factor receptor Kit | Homo sapiens | `IC50` | **`154 nM`** |
| SARS-CoV-2 | Severe acute respiratory syndrome coronavirus 2 | `IC50` | **`250 nM`** |
| Aurora kinase B | Homo sapiens | `IC50` | **`407 nM`** |
| Protein-tyrosine kinase 6 | Homo sapiens | `IC50` | **`412 nM`** |
| Eukaryotic translation initiation factor 2-alpha kinase 1 | Homo sapiens | `IC50` | **`420 nM`** |
| Mitogen-activated protein kinase kinase kinase 10 | Homo sapiens | `IC50` | **`452 nM`** |
| Tyrosine-protein kinase Mer | Homo sapiens | `IC50` | **`474 nM`** |

*(+ 23 autres cibles moins puissantes)*

> Hors-cible le plus puissant : **Eukaryotic translation initiation factor 2-alpha kinase 3 a `0.4 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `GSK2606414` : **223** publication(s) — PMID 43097899, 42919397, 42822072, 42802286, 42758439, 42617904
  - PMID `43097899` (2026, *Phytomedicine*) — Resveratrol triggers endoplasmic reticulum stress-induced osteosarcoma cell death via protein kinase AMP-activated catalytic subunit alpha 1.
  - PMID `42919397` (2026, *J Transl Med*) — BRAP maintains SEC24D stability to regulate ER stress and promote cervical adenocarcinoma progression.
  - PMID `42822072` (2026, *Vet Microbiol*) — Endoplasmic reticulum stress activated by IBRV induces mitophagy to impair the RIG-I-MAVS-mediated type I interferon pathway and facilitate viral replication.
  - PMID `42802286` (2026, *Inflamm Res*) — PP4 deficiency drives airway epithelial senescence via the PERK-eIF2α-ATF4-p21 axis in severe asthma.
- Requete croisee (cible / securite) : **52** publication(s)

## 5. Analyse et justification du verdict

### Identification

**GSK2606414**, inhibiteur de reference de la kinase `PERK` (`EIF2AK3`), outil pharmacologique tres utilise.

La correspondance a ete etablie **par structure**, pas par le nom : une recherche de similarite sur l'API ChEMBL a partir du SMILES du candidat renvoie `CHEMBL2171124` a **100 %** de similarite.

### Une activite primaire a `0.4 nM`, mesuree

L'interrogation de ChEMBL faite cette session, sur l'entree retrouvee par correspondance structurale a **100 %**, donne **96 mesures** et le profil suivant :

| Cible | Mesure | Valeur |
|---|---|---|
| `PERK` / Eukaryotic translation initiation factor 2-alpha kinase 3 (*H. sapiens*) | `IC50` | **`0.4 nM`** |
| `RIPK1` — Receptor-interacting serine/threonine-protein kinase 1 (*H. sapiens*) | `IC50` | **`18 nM`** |
| `KIT` — Mast/stem cell growth factor receptor (*H. sapiens*) | `IC50` | `154 nM` |

Une activite sub-nanomolaire sur `PERK` plus une activite a `18 nM` sur `RIPK1` : ce compose est un **outil a double mecanisme sur deux voies majeures de stress cellulaire**. Il est d'ailleurs employe comme tel — la recherche PubMed renvoie **223 publications**, et les titres recents retournes portent tous sur la voie `PERK-eIF2alpha-ATF4` utilisee comme levier experimental (par ex. **PMID `42802286`**, 2026, *Inflamm Res*, sur la senescence epitheliale via cet axe).

### Pourquoi le rejet

- **`PERK` est un noeud de la reponse au stress du reticulum endoplasmique.** Son inhibition prolongee est associee a une toxicite pancreatique bien documentee pour cette classe, le pancreas exocrine etant particulierement dependant de cette voie en raison de sa charge de synthese proteique. Je signale ce point comme **inference de classe** fondee sur le mecanisme, et non comme mesure faite sur ce compose.
- **`RIPK1` a `18 nM`** ajoute une interference avec la necroptose et la signalisation `TNF`.
- Un compose utilise dans 223 publications comme **sonde de la voie PERK** ne peut pas etre developpe comme agent de regeneration musculaire : toute observation phenotypique serait ininterpretable, le mecanisme dominant etant celui du stress du RE, pas celui de `PGE2`.

### Le score est eleve, et c'est precisement ce qui doit alerter

`-10.983 kcal/mol` place ce composé au **quatrieme rang de toute la file d'audit**. Ce n'est pas un hasard : les inhibiteurs de kinases ATP-competitifs sont des heterocycles plats, riches en azote, concus pour se loger dans une poche a cofacteur nucleotidique. La poche de `15-PGDH` **contient un cofacteur `NAD`**, qui est lui aussi un nucleotide.

Il y a donc une raison structurale pour que les inhibiteurs de kinases scorent bien ici, **sans que cela indique une selectivite reelle**. Ce point merite d'etre verifie a l'echelle de la file : si les composes annotes comme inhibiteurs de kinases sont sur-representes en tete de classement, c'est un biais systematique du protocole sur cette cible, pas une serie de decouvertes.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Score d'amarrage `-10.983 kcal/mol`, `17` contacts dont `3` polaire(s), MD `STABLE_BINDER` (RMSD `1.517 A`) — la pose n'est pas en cause, l'identite pharmacologique du compose l'est.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*