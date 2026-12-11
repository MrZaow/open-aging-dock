# OpenAgingLab — Atlas ouvert du repositionnement anti-âge (3D + GPU + IA)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25068724.svg)](https://doi.org/10.5281/zenodo.25068724)

Architecture modulaire axée **Repositionnement-d'abord** (prête pour GitHub / GitHub Pages / CI) :
- **Bibliothèque clinique humaine élargie** (`src/prepare_library.py` -> `data/shards/shard_000_*.tsv`) : **8 348 médicaments humains** (2 281 Approuvés `Launched` + 660 `Phase 3` + 4 621 `Phase 2` + 786 `Phase 1` issus de `BroadHub` + `ChEMBL 37`), criblés exclusivement (0 préclinique, 0 catalogue) et tous achetables pour validation paillasse.
- **Vérificateur déterministe 3D** (`tools/verify_candidate.py`) : évalue toute molécule de zéro (standardisation RDKit, filtres PAINS, docking d'ensemble AutoDock Vina 1.2.7 multi-conformations, contacts 3D, tolérance cible primaire connue pour les médicaments cliniques repositionnés).
- **Benchmark aveugle Actifs vs Leurres** (`src/benchmark_target.py`) : chaque cible doit prouver sa sélectivité (`AUROC >= 0,70`) sur les vrais inhibiteurs ChEMBL avant tout criblage.
- **Moteur CPU/GPU 24/7 + Audit clinique IA** (`src/worker_dock_24_7.py`, `src/worker_gpu_md.py`, `src/autobalance.py`) : explore en priorité les *shards* cliniques (`shard_000_*.tsv`), enchaîne en MD eau explicite 310 K sur GPU, et audite nouveauté PubMed, dose/`Cmax` humaine, usage chronique vs cure courte et disponibilité CAS.
- **Site Web Statique 3D** (`docs/index.html`) : observatoire autonome avec visualiseur 3D interactif (`3Dmol.js`) et Packs Labo téléchargeables (`CC0 1.0`).

## Lanceurs rapides (Windows)
- `Lancer_Dock_24_7.bat` : démarre le worker 3D en arrière-plan (basse priorité sur 10 cœurs).
- `Voir_Status.bat` : affiche la progression et les meilleurs candidats par cible.
- `Ouvrir_Site_3D.bat` : ouvre le site web interactif avec visualiseur 3D de la poche.
- `Arreter_Dock.bat` : arrête proprement le worker.
