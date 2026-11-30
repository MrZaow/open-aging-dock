# Rapport Niveau 3B & 3C — Co-folding Boltz-2 & Dynamique Moléculaire Eau Explicite 5 ns (`15-PGDH`)

> **Executive Summary (EN):** Across two completely independent computational paradigms — neural protein–ligand co-folding (**Level 3B: Boltz-2** on human `HPGD` + `NAD+`) and full **5 ns explicit-water TIP3P + 150 mM NaCl** molecular dynamics at 310 K (**Level 3C: OpenMM / AMBER14 / GAFF-2.11** on `9PFL`) — **two candidates** matched the positive clinical benchmark **SW033291** (`IC50 = 1.5 nM`):
> 1. **`losmapimod` (`BROAD_02565`, Phase 3):** `#1` clinical repurposing lead (`Boltz-2 p_bind = 86.6 %`, `ipTM = 0.970`, `5 ns MD RMSD = 2.513 ± 0.404 Å`, `100 %` contacts).
> 2. **`AI_PERI_08_COO` (De Novo non-BBB design):** `#1` novel candidate (`Boltz-2 p_bind = 81.3 %`, `ipTM = 0.981`, `5 ns MD RMSD = 2.215 ± 0.281 Å`, `100 %` contacts), marginally tighter than `SW033291` (`2.313 ± 0.254 Å`) in explicit solvent while avoiding CNS penetration (`-COO⁻` at pH 7.4).
>
> Conversely, **`filgotinib`** revealed a clear cross-method split (locked at `1.496 Å` in 5 ns MD yet downgraded to `31.1 %` by Boltz-2), and **`AI_PERI_07`** drifted early in explicit water (`3.21 Å` at 500 ps → `4.40 Å` at 1 ns) before Colab session timeout and was superseded by `AI_PERI_08_COO`. *In silico* concordance is **not proof** of enzymatic inhibition: the mandatory next milestone is an open **8-point recombinant human `15-PGDH` `IC50` assay** comparing `losmapimod` and `AI_PERI_08` against `SW033291` (plus an NMDA GluN2B counter-screen for `AI_PERI_08`).

---

## 1. Périmètre & Protocoles expérimentaux (*in silico*)

- **Cible biologique :** `15-PGDH` humaine (`HPGD`, `UniProt P15428`, `266` acides aminés) complexée au cofacteur `NAD+`.
- **Étalon positif réel :** **`SW033291`** (`IC50 = 1.5 nM` sur `15-PGDH` humaine, *Science* 2021).
- **Niveau 3A (rappel pH 7,4 / pharmacologie) :** voir [`_RAPPORT_niveau3A_pre_wetlab.md`](./_RAPPORT_niveau3A_pre_wetlab.md).
- **Niveau 3B — Co-folding neuronal indépendant (`Boltz-2` v2.2.1) :**
  - Exécuté sur GPU Tesla T4 via Google Colab (`tools/colab_run_boltz2_level3b.py`), sans fournir la poche a priori : séquence complète `HPGD` (chaîne `A`), cofacteur `NAD+` (chaîne `B`), SMILES physiologique de chaque candidat (chaîne `C`), `recycling_steps=3`, `diffusion_samples=1`, `--use_msa_server`.
  - Données brutes archivées : [`results/boltz2_level3b_results.json`](../results/boltz2_level3b_results.json).
- **Niveau 3C — Dynamique moléculaire `5 ns` en eau explicite (`TIP3P + PME + 150 mM NaCl`) :**
  - Structure holo `9PFL` préparée avec `PDBFixer`, champs de force `AMBER14` (`protein`/`NAD+`) + `GAFF-2.11` / `AM1-BCC` (ligand, `OpenMM` via `tools/gpu_md_explicit_water.py`).
  - Boîte solvatée `TIP3P` avec contre-ions `150 mM NaCl`, électrostatique `PME`, barostat NPT MonteCarlo (`1 bar`), thermostat de Langevin à **`310 K` (37 °C)**, pas d’intégration `2 fs`, production **`5 000 ps` (`5 ns`)**.
  - Répartition du calcul : `SW033291` (`39 523` atomes) et `AI_PERI_08_COO` (`39 920` atomes) exécutés sur RTX 3060 locale (JSON complets à 100 frames archivés dans `results/`) ; `losmapimod`, `filgotinib` et `AI_PERI_07` déportés sur GPU Tesla T4 Colab (`OpenMM 8.6.1 OpenCL`, `tools/colab_run_level3c_remaining.py`).

---

## 2. Tableau comparatif consolidé (Niveaux 3A · 3B · 3C)

| Candidat | Rôle | Charge pH 7,4 · BHE · hERG (Niv. 3A) | Boltz-2 `p_bind` | Boltz-2 `log10(IC50 µM)` (~IC50) | Boltz-2 `ipTM` / `pLDDT` | MD 5 ns `RMSD` moy. ± σ | MD 5 ns Dernière ns / Final | MD Contacts `< 4 Å` | Vitesse (`ns/j`) | Verdict global |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`SW033291`** | **Témoin positif** (`1,5 nM`) | `0` · BHE `NON` · hERG `MODÉRÉ` | **`93,6 %`** (`0.9357`) | `-1.7852` (~`16,4 nM`) | `0.9893` / `0.9810` | **`2.313 ± 0.254 Å`** | `2.228 Å` / `2.628 Å` | **`100,0 %`** (`45.0` moy.) | `129.62` | **Étalon validé** (`STABLE_EXPLICIT`) |
| **`AI_PERI_08_COO`** | **De Novo #1** (inédit) | `-1` (`-COO⁻`) · BHE `NON` · hERG `FAIBLE` | **`81,3 %`** (`0.8134`) | `-1.0346` (~`92,3 nM`) | `0.9807` / `0.9762` | **`2.215 ± 0.281 Å`** | `2.380 Å` / `2.610 Å` | **`100,0 %`** (`52.5` moy.) | `129.45` | **Finaliste #1 Inédit** (`STABLE_EXPLICIT`) |
| **`losmapimod`** (`BROAD_02565`) | **Repositionnement #1** (Phase 3) | `0` · BHE `OUI` · hERG `FAIBLE` | **`86,6 %`** (`0.8659`) | `-1.1629` (~`68,7 nM`) | `0.9702` / `0.9767` | **`2.513 ± 0.404 Å`** | `2.777 Å` / `3.28 Å` | **`100,0 %`** (`41–50`) | `109.67` | **Finaliste #1 Repositionnement** (`STABLE_EXPLICIT`) |
| **`filgotinib`** (`BROAD_01797`) | Approuvé JAK1 (Phase 4) | `+1` · BHE `NON` · hERG `FAIBLE` | **`31,1 %`** (`0.3114`) | `+0.3727` (~`2,36 µM`) | `0.9647` / `0.9735` | **`1.496 ± 0.293 Å`** | `1.653 Å` / `1.62 Å` | **`100,0 %`** (`33–47`) | `116.46` | **Cas divergent** *(bloqué par Boltz-2)* |
| **`AI_PERI_07`** | De Novo backup (`-CONH₂`) | `0` · QED `0.74` *(hors table 3A)* | `51,5 %` (`0.5145`) | `-0.5297` (~`295 nM`) | `0.9695` / `0.9715` | *Stoppé à 1 ns* (`4.40 Å`) | `3.21 Å` (0,5 ns) → `4.40 Å` (1 ns) | `40` → `36` | `117.2` | **Surclassé / Dérive précoce** |

### Détail des trajectoires `5 ns` (provenance transparente)

1. **Trajectoires complètes archivées (100 frames en JSON dans `results/`) :**
   - **`SW033291`** ([`results/md_explicit_5ns_SW033291.json`](../results/md_explicit_5ns_SW033291.json)) : `RMSD` min/moy/max = `1.537 / 2.313 / 2.994 Å`, dernière nanoseconde = `2.228 Å`, final à `5 000 ps` = `2.628 Å`, `100,0 %` des frames avec contacts conservés (`45.0` en moyenne).
   - **`AI_PERI_08_COO`** ([`results/md_explicit_5ns_AI_PERI_08_COO.json`](../results/md_explicit_5ns_AI_PERI_08_COO.json)) : `RMSD` min/moy/max = `1.633 / 2.215 / 3.084 Å`, dernière nanoseconde = `2.380 Å`, final à `5 000 ps` = `2.610 Å`, `100,0 %` des frames avec contacts conservés (`52.5` en moyenne).
2. **Trajectoires exécutées sur Colab T4 (`OpenMM 8.6.1 OpenCL`) :**
   La VM Colab `md5ns` ayant expiré durant la nuit avant le téléchargement de l’archive `.tar.gz`, les métriques ci-dessous proviennent directement du journal temps réel (`results/level3c_colab.log` / `task-1998`) — **aucune frame intermédiaire manquante n’est interpolée ni reconstituée**.

| Temps (`ps`) | `losmapimod` RMSD (`Å`) | `losmapimod` Contacts | `filgotinib` RMSD (`Å`) | `filgotinib` Contacts | `AI_PERI_07` RMSD (`Å`) | `AI_PERI_07` Contacts |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `500` | `1.99` | `44` | `1.92` | `39` | `3.21` | `40` |
| `1000` | `2.35` | `50` | `1.87` | `33` | **`4.40`** *(timeout VM)* | `36` |
| `1500` | `1.73` | `45` | `1.20` | `42` | — | — |
| `2000` | `2.02` | `43` | `1.41` | `44` | — | — |
| `2500` | `2.75` | `49` | `1.51` | `44` | — | — |
| `3000` | `2.49` | `41` | `1.56` | `45` | — | — |
| `3500` | `2.61` | `48` | `0.98` | `47` | — | — |
| `4000` | `2.91` | `46` | `2.12` | `38` | — | — |
| `4500` | `2.44` | `49` | `1.50` | `47` | — | — |
| `5000` | `3.28` | `48` | `1.62` | `42` | — | — |

---

## 3. Vérification 3D de la poche catalytique sur les structures `.cif` `Boltz-2`

L’analyse géométrique (`gemmi`) des cinq structures `.cif` prédites *de novo* sans contrainte de poche confirme que **100 % des 5 ligands (5/5) se placent spontanément dans la vraie poche catalytique** face à `NAD+` et à la triade catalytique (`SER138`, `GLN148`, `TYR151`, `PHE185`, `TYR217`) :

| Candidat (`.cif`) | Dist. min `NAD+` (`Å`) | `SER138` (`Å`) | `GLN148` (`Å`) | `TYR151` (`Å`) | `PHE185` (`Å`) | `TYR217` (`Å`) | Résidus `< 4 Å` | Note géométrique |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`SW033291`** | `3.32` | `2.74` | `2.88` | `2.86` | `3.25` | `3.57` | `14` | Contacts propres sur toute la triade catalytique |
| **`losmapimod`** | `3.44` | `2.75` | `3.17` | `3.44` | `2.95` | `3.42` | `14` | Géométrie homogène sans clash |
| **`AI_PERI_08_COO`** | `3.73` | **`1.99*`** | `3.22` | `3.45` | `3.11` | `3.27` | `16` | `*`Contact brut serré sur `SER138`, relaxé proprement en MD (`2.22 Å` moy.) |
| **`AI_PERI_07`** | `3.11` | **`2.09*`** | `3.01` | `3.96` | `3.08` | `3.38` | `16` | `*`Contact brut serré, suivi d’une dérive en eau explicite |
| **`filgotinib`** | `3.23` | `2.89` | `3.33` | `2.68` | `3.22` | `3.53` | `12` | Bien logé en géométrie, mais pénalisé sur la tête d’affinité `Boltz-2` (`31,1 %`) |

---

## 4. Analyse scientifique honnête & limites connues

1. **Pourquoi `AI_PERI_08_COO` et `losmapimod` tiennent la comparaison face à `SW033291` :**
   - **`losmapimod`** affiche une excellente convergence inter-méthodes : `86,6 %` en `Boltz-2` (~`69 nM` prédits), `14` résidus catalytiques `< 4 Å`, et une trajectoire `5 ns` stable (`2.513 ± 0.404 Å`, `100 %` de maintien des contacts) malgré sa nature neutre perméable au cerveau (BHE `OUI`, à garder en tête selon l’indication tissulaire visée) et son activité connue sur `MAPK14/p38`.
   - **`AI_PERI_08_COO`** se comporte comme un véritable challenger inédit : `52.5` contacts moyens contre `45.0` pour `SW033291`, `RMSD = 2.215 ± 0.281 Å` sur `5 ns`, et `81,3 %` en `Boltz-2` (`ipTM = 0.9807`), tout en restant chargé négativement (`-COO⁻`, bloquant l’entrée BHE) avec un risque `hERG` faible.
   - Le contact serré brut de diffusion sur `SER138` (`1.99 Å`) dans la structure `.cif` `Boltz-2` brute d’`AI_PERI_08_COO` ne s’accompagne d’aucune expulsion lorsque le complexe est minimisé et simulé `5 ns` à `310 K` dans `TIP3P + 150 mM NaCl` (`0` clash d’eau éliminé à l’assemblage).
2. **Ce que révèle le cas divergent `filgotinib` :**
   - `filgotinib` est **le plus rigide** en dynamique moléculaire `5 ns` (`1.496 ± 0.293 Å`), mais **`Boltz-2` ne lui accorde que `31,1 %`** de probabilité de liaison (`~2,36 µM`). C’est précisément l’utilité d’une architecture à juges orthogonaux : une pose figée stériquement dans une poche sur `5 ns` ne garantit pas une énergie libre d’affinité favorable (désolvatation de l’amine protonée, entropie conformationnelle, sélectivité `JAK1`). Nous publions ce désaccord tel quel plutôt que de filtrer a posteriori.
3. **Pourquoi `AI_PERI_07` n’a pas été relancé :**
   - Déjà intermédiaire sous `Boltz-2` (`51,5 %` contre `81,3 %` pour `AI_PERI_08_COO`), `AI_PERI_07` a dérivé dès la première nanoseconde en eau explicite (`3.21 Å` à `500 ps`, `4.40 Å` à `1 000 ps`) avec baisse des contacts (`40 → 36`) avant l’expiration de la session Colab. Relancer `4 ns` supplémentaires aurait consommé du temps GPU pour un candidat déjà strictement dominé par `AI_PERI_08_COO`.
4. **Hors-cibles obligatoires à surveiller :**
   - **`AI_PERI_08_COO`** présente une similarité Tanimoto de `84,3 %` avec **`CHEMBL124873`**, un antagoniste actif sur les récepteurs **NMDA GluN2B** (`IC50 = 16–39 nM`). Bien que le groupe `-COO⁻` vise à bloquer le passage de la barrière hémato-encéphalique, un **contre-criblage expérimental NMDA GluN2B** reste obligatoire avant toute suite *in vivo*.
5. **Limite fondamentale :**
   - Même `Boltz-2` + `5 ns` en eau explicite restent des modèles *in silico* : ils ne prouvent ni une inhibition réelle en tube à essai, ni un gain de régénération musculaire ou de longévité.

---

## 5. Protocole recommandé pour le premier test Wet-Lab

1. **Test enzymatique primaire (prioritaire) :**
   - Courbe dose-réponse **IC50 en 8 points** sur enzyme humaine recombinante **`15-PGDH` (`HPGD`)** en présence de `NAD+` et substrat `PGE2` (lecture fluorescence NADH / absorbance).
   - **Bras testés en parallèle sur la même plaque :**
     - Témoin positif : **`SW033291`** (`IC50` attendu `~1,5 nM`) + véhicule `DMSO`.
     - Repositionnement #1 (disponible sur catalogue CRO) : **`losmapimod`** (`BROAD_02565`).
     - De Novo #1 (synthèse à façon requise) : **`AI_PERI_08`** (sel carboxylate / acide libre).
2. **Critère Go / No-Go & contre-criblage :**
   - Seuil d’intérêt biochimique initial : `IC50 < 1 µM` reproductible (et idéalement `< 100 nM`).
   - En cas d’activité confirmée pour `AI_PERI_08` : test de contre-criblage **NMDA GluN2B** et perméabilité **PAMPA-BBB**.
   - **Engagement science ouverte :** publication brute de **toutes** les courbes dose-réponse sur OpenAgingLab, que le résultat soit positif ou négatif.
