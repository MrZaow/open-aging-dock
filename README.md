# OpenAgingDock — Criblage 3D physique + Active Learning sur cibles du vieillissement

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25068724.svg)](https://doi.org/10.5281/zenodo.25068724)

Architecture modulaire (prête pour ouverture publique GitHub / GitHub Pages / CI) :
- **Vérificateur déterministe 3D** (`tools/verify_candidate.py`) : évalue toute molécule candidate de zéro (standardisation RDKit, filtres PAINS/Brenk, nouveauté Tanimoto < 0,40 vs ChEMBL, docking d'ensemble AutoDock Vina 1.2.7 multi-conformations, contacts 3D dans la poche).
- **Benchmark aveugle Actifs vs Leurres** (`src/benchmark_target.py`) : chaque cible doit prouver sa sélectivité sur les vrais inhibiteurs ChEMBL avant tout criblage.
- **Moteur CPU 24/7 + Active Learning** (`src/worker_dock_24_7.py`) : explore des lots (*shards*) de molécules approuvées (`BroadHub`) et achetables/synthétisées (`ChEMBL 37`), entraînant un modèle Ridge sur empreintes Morgan pour concentrer le CPU sur les familles chimiques les plus prometteuses.
- **Site Web Statique 3D** (`docs/index.html`) : observatoire autonome avec visualiseur 3D interactif (`3Dmol.js`), compatible double-clic local et GitHub Pages.

## Lanceurs rapides (Windows)
- `Lancer_Dock_24_7.bat` : démarre le worker 3D en arrière-plan (basse priorité sur 10 cœurs).
- `Voir_Status.bat` : affiche la progression et les meilleurs candidats par cible.
- `Ouvrir_Site_3D.bat` : ouvre le site web interactif avec visualiseur 3D de la poche.
- `Arreter_Dock.bat` : arrête proprement le worker.
