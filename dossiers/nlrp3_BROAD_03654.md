# Audit IA — `quinestrol` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_03654` · BroadHub `BROAD_03654`
- **Molecule** : `quinestrol` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `PWZUUYSISTUNDW-VAFBSOEGSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.788 kcal/mol`** (`-10.5` / `-9.077`)
- Dispersion inter-conformations : `1.423 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1744` · QED `0.7284`
- Contacts de poche : `10` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1201165`** (QUINESTROL, **`max_phase = 4.0`**)

## 3. Bioactivites — 127 mesures, 21 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1201165`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Prelamin-A/C | *Homo sapiens* | `Potency` | `112.2 nM` |
| Unchecked | *?* | `Potency` | `631 nM` |
| Streptococcus sp. 'group A' | *Streptococcus sp. 'group A'* | `EC50` | `1941 nM` |
| Streptokinase A | *Streptococcus pyogenes serotype M1* | `EC50` | `2605 nM` |
| Streptococcus | *Streptococcus* | `EC50` | `4175 nM` |
| Tyrosyl-DNA phosphodiesterase 1 | *Homo sapiens* | `Potency` | `4731.8 nM` |
| Nonstructural protein 1 | *Influenza A virus* | `Potency` | `8912.5 nM` |
| Plasmodium falciparum | *Plasmodium falciparum* | `Potency` | `11995.5 nM` |
| Geminin | *Homo sapiens* | `Potency` | `13335.9 nM` |
| Isocitrate dehydrogenase [NADP] cytoplasmic | *Homo sapiens* | `Potency` | `16360.1 nM` |
| Microtubule-associated protein tau | *Homo sapiens* | `Potency` | `19952.6 nM` |
| Peripheral myelin protein 22 | *Rattus norvegicus* | `Potency` | `20314.8 nM` |
| Ataxin-2 | *Homo sapiens* | `Potency` | `31622.8 nM` |
| DNA repair nuclease/redox regulator APEX1 | *Homo sapiens* | `Potency` | `31622.8 nM` |

> **Aucune activite sous `100 nM`.** La plus puissante : Prelamin-A/C a `112.2 nM`.

## 4. Analyse

**Zero cible sous `100 nM`. Le candidat passe tous les filtres du projet. Et c'est un oestrogene de synthese dont le metabolite actif se lie au recepteur des oestrogenes a `0.128 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL1201165`, **`QUINESTROL`**, **`max_phase = 4.0`**. Son dossier ChEMBL compte 127 mesures et 21 cibles quantifiees : **aucune sous `100 nM`**, la plus puissante etant la prelamine-A/C a `112.2 nM`. **Les 21 cibles sont du bruit de criblage haut debit** — streptokinase, proteine NS1 du virus grippal, *Plasmodium falciparum*, tau, ataxine-2 — et **pas une seule mesure sur un recepteur des oestrogenes.** La pharmacologie qui definit ce medicament est absente de son propre dossier.

**Pourquoi : c'est une prodrogue.** Le SMILES du candidat est celui de l'**ethinylestradiol porteur d'un ether cyclopentylique en position 3**. Cet ether est hydrolyse in vivo ; le quinestrol est un reservoir lipophile a liberation lente d'ethinylestradiol, et c'est pour cela qu'il est dose une fois par semaine. **La molecule administree n'est pas la molecule active.**

**J'ai mesure l'ecart.** En retirant le cyclopentyle du SMILES du candidat, j'obtiens l'InChIKey `BFPYWIDHMRZLRN-SLHNCBLASA-N`, qui resout sur **`CHEMBL691`, `ETHINYL ESTRADIOL`, `max_phase = 4.0`, 1 000 mesures et sept cibles sous `100 nM`** :

| Cible du metabolite | Valeur |
|---|---|
| Recepteur des oestrogenes | **`Ki = 0.128 nM`** |
| Recepteur des oestrogenes beta | **`IC50 = 8.1 nM`** |
| Sulfotransferase 1A1 | **`Kd = 4.3 nM`** |
| Recepteur des glucocorticoides | **`12.6 nM`** |
| Recepteur des androgenes | **`14.1 nM`** |
| Transporteur de la serotonine | **`Ki = 29 nM`** |

**Une douzieme variete d'angle mort, que je n'avais pas encore documentee : la prodrogue.** Le contre-criblage profile la molecule telle qu'elle est dessinee. L'organisme, lui, la coupe et expose les tissus a autre chose. **Rien dans le pipeline ne modelise le metabolisme.** Et le filtre de nouveaute ne rattrape pas non plus : j'ai calcule le Tanimoto entre le quinestrol et son propre metabolite, **`0.709`** — bien au-dessus du seuil de `0.40`, mais ce seuil ne se compare qu'aux actifs connus de la cible, jamais au metabolite du candidat.

**Securite.** Une exposition oestrogenique chronique en prevention du vieillissement, chez des sujets des deux sexes, est inacceptable : risque thromboembolique, effets proliferatifs mammaires et endometriaux, feminisation. Le quinestrol est d'ailleurs aujourd'hui surtout employe comme **sterilisant de rongeurs** en gestion des populations (198 articles).

**Recommandation.** Ajouter une detection des groupes hydrolysables — ethers d'aryle sur un phenol de steroide, esters aliphatiques — et, lorsqu'il y en a, **profiler aussi le fragment libere**. J'ai compte **8 molecules portant un ester aliphatique hydrolysable** parmi les 401 du vivier : le correctif est de portee modeste et de cout nul.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement — l'*inflammaging* (679 articles sur PubMed associent NLRP3 au vieillissement). La finalite est donc **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou simple perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles).

**Un inhibiteur multikinase nanomolaire arrete ou tue le macrophage.** Il supprimera donc l'IL-1beta sans toucher NLRP3, et le criblage l'enregistrera comme un *hit*. C'est exactement le mecanisme que j'ai documente sur `nlrp3_CHEMBL78150` — la **tyrphostine A9**, un decoupleur mitochondrial qui presente 108 mesures sub-micromolaires sur 87 cibles sans rapport. **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique ou cytostatique n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline).

**Un raffinement que ce lot a rendu necessaire.** Sur le troglitazone, la cle complete ne rend **rien** : le SMILES du candidat declare un stereocentre que l'entree ChEMBL laisse indefini, et les deux cles divergent sur leur deuxieme bloc (`…-NTKDMRAZSA-N` contre `…-UHFFFAOYSA-N`) alors qu'il s'agit du meme squelette. Une recherche sur la cle complete seule rend donc invisible **un medicament retire du marche**. Il faut un repli sur le **premier bloc** de l'InChIKey, qui code la connectivite seule — en signalant alors que la stereochimie n'est pas appariee. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*