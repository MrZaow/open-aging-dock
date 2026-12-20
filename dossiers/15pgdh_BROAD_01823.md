# Audit IA — `flubendazole` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01823` · BroadHub `BROAD_01823`
- **Molecule** : `flubendazole` · phase declaree `Launched`
- **InChIKey recalcule depuis le SMILES** : `CPEUVMUXAHMANV-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.159 kcal/mol`** (`-10.503` / `-9.814`)
- Dispersion inter-conformations : `0.689 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2222` · QED `0.7277`
- Contacts de poche : `14` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1454946`** (FLUBENDAZOLE, `max_phase = 2.0`)

## 3. Bioactivites — 632 mesures, 9 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1454946`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | *?* | `EC50` | `100 nM` |
| Hs-578T | *Homo sapiens* | `IC50` | `125 nM` |
| BT-549 | *Homo sapiens* | `IC50` | `125 nM` |
| MDA-MB-231 | *Homo sapiens* | `IC50` | `250 nM` |
| NON-PROTEIN TARGET | *?* | `Potency` | `943.3 nM` |
| PC-3M | *Homo sapiens* | `EC50` | `1430 nM` |
| Mitogen-activated protein kinase 1 | *Homo sapiens* | `Potency` | `10000 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `19952.6 nM` |
| Relaxin receptor 1 | *Homo sapiens* | `Potency` | `25118.9 nM` |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `100 nM`.

## 4. Litterature

- PubMed strict (`"flubendazole"[All Fields]`) : **439** publication(s) — PMID 43045360, 42958322, 42853390

## 5. Analyse

**Un anthelminthique commercialise, 632 mesures dans ChEMBL, declare sans donnee — et aucune de ses 632 mesures ne porte sur sa vraie cible.**

Identite confirmee par InChIKey exact : `CHEMBL1454946`, `FLUBENDAZOLE`, `max_phase = 2.0` dans ChEMBL bien que commercialise. **632 mesures, 9 cibles quantifiees, aucune sous le seuil de `100 nM`** : la plus puissante est une `EC50` de `100 nM` sur cible annotee `Unchecked`, puis des `IC50` de `125` a `250 nM` sur lignees mammaires. **439 publications PubMed.**

**Le contre-criblage conclurait donc `propre` deux fois : d'abord faute de pouvoir interroger `BROAD_01823`, ensuite — s'il avait resolu l'identite — parce qu'aucune valeur ne passe sous `100 nM`.** Or le flubendazole est un benzimidazole anthelminthique dont le mecanisme etabli est la **liaison a la beta-tubuline et l'inhibition de la polymerisation des microtubules**. Cette activite ne figure dans aucune des 632 mesures sous forme de valeur en `nM`.

**C'est la meme configuration que pour la difenpiramide de ce lot** — un AINS commercialise dont ChEMBL contient 99 mesures mais aucune sur la cyclooxygenase. **Le volume de mesures n'est pas une garantie de couverture : la pharmacologie principale d'un medicament peut etre entierement absente de la base.** Et c'est aussi la configuration du tivantinib, releve plus tot dans ce projet, dont la polymerisation de la tubuline — son vrai mecanisme — figurait sous une cible annotee `Unchecked`.

**Pourquoi le rejet.** Un agent antitubuline administre en chronique est antimitotique : il frappe les tissus a renouvellement rapide — moelle, epithelium digestif — et **bloque la proliferation des cellules satellites**. L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). Le flubendazole porte de surcroit un antecedent embryotoxique et teratogene de classe chez l'animal, documente pour les benzimidazoles.

Le candidat est par ailleurs score `-10.159 kcal/mol`, donc bien classe.

## L'angle mort, et la methode qui le leve

Le contre-criblage du projet interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Les 20 candidats BroadHub de ce lot sont tous declares `0 mesure`.**

J'ai compare trois methodes de resolution sur ces 20 molecules :

| Methode | Resultat |
|---|---|
| Recherche par **nom** (`molecule/search.json?q=`) | echoue des que le synonyme n'est pas indexe — aucun resultat pour le flubendazole, A-674563, BIBR-1532 |
| Recherche par **similarite** de SMILES | echoue silencieusement sur certaines structures : `0` voisin a 90 % pour un medicament commercialise |
| Recherche par **InChIKey exact**, recalcule localement depuis le SMILES | **resout 19 des 20** |

**Et la methode change le resultat, pas seulement la commodite.** Le radiprodil illustre le piege : la recherche par nom rend `CHEMBL1802037`, de Tanimoto `1.000` mais **sans aucune mesure** ; la recherche par InChIKey rend `CHEMBL182066`, le vrai RADIPRODIL de phase 2, avec **43 mesures dont quatre sous `100 nM`** (NR2B a `3.162 nM`). Une resolution par le nom aurait confirme le verdict `propre` — avec une identite pourtant verifiee a Tanimoto `1.000`.

**Bilan sur les 20 : 13 portent au moins une cible sous `100 nM`.** Les plus puissantes : **CLK2 `0.51 nM`** (A-674563), **HDAC1 `0.15 nM`** (mocetinostat), **p38-alpha `0.2 nM`** (R-1487), **5-HT1A `0.98 nM`** (S-14506), **NQO1 `1 nM`** (dicoumarol), **PLD1 `1 nM`** (FIPI), **VEGFR2 `1.3 nM`** (BFH-772), **VEGFR2 `2 nM`** (ZM-323881), **NR2B `3.16 nM`** (radiprodil), **XPO1 `24 nM`** (verdinexor), **TNKS2 `29.2 nM`** (exo-IWR-1), **LPA1 `48 nM`** (H2L-5765834), **TERT `91 nM`** (BIBR-1532).

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite et les comptes PubMed proviennent d'interrogations live de ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les limites de verification sont signalees explicitement.*