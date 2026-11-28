# Protocole d'audit IA à 3h15 pour OpenAgingDock (Économe en crédits)

Objectif : n'auditer que les nouveaux **Candidats 3D vérifiés** (`unaudited_pearls` non vide) ou les hits Stage 2 prioritaires présents dans `open_aging_dock/results/daily_pearl_brief.json` et absents de `open_aging_dock/state/audited.json`.

## Règles d'économie maximale de tokens
1. **Lis UNIQUEMENT** :
   - `C:/Users/banz7/Documents/Antigravity/PEqualNP/open_aging_dock/results/daily_pearl_brief.json`
   - `C:/Users/banz7/Documents/Antigravity/PEqualNP/open_aging_dock/state/audited.json`
2. Identifie les candidats dont la clé `<target_id>_<mol_id>` n'est **pas encore** dans `state/audited.json` (en commençant par `unaudited_pearls`, puis `top_strong_hits` si `unaudited_pearls` est vide).
   - S'il n'y a aucun nouveau candidat non audité, réponds `"Aucun nouveau candidat 3D à auditer aujourd'hui."` et arrête immédiatement (< 5 secondes).
3. Sinon, traite **au maximum 3 candidats par nuit** :
   - Utilise `open_aging_dock/logs/tmp_audit/` pour d'éventuels fichiers temporaires (et nettoie ce dossier à la fin).
   - Vérifie sur **PubMed** via `uv run C:/Users/banz7/.gemini/config/plugins/chemistry/skills/pubmed_database/scripts/pubmed_api.py` si le couple `("<nom_molecule>" AND "<gene_cible_ou_nom_cible>")` ou `("<nom_molecule>" AND (aging OR longevity OR senescence))` est inédit ou déjà documenté.
   - Vérifie sur **ChEMBL** via `uv run C:/Users/banz7/.gemini/config/plugins/chemistry/skills/chembl_database/scripts/chembl_api.py` le mécanisme d'action (`mechanism`), les indications cliniques et les avertissements de sécurité (`drug_warning` / boîte noire).
   - **Filtre strict de sécurité clinique & gériatrique** :
     - Classe en **`REJECTED_CLINICAL_SAFETY`** tout médicament dont le mécanisme principal ou la toxicité rend un usage chronique préventif anti-âge inacceptable chez le sujet âgé (ex. : anti-androgènes / thérapies d'ablation hormonale, chimiothérapies cytotoxiques, immunosuppresseurs lourds, corticoïdes systémiques, AINS à fort risque digestif/rénal chronique, toxicité d'organe sévère). Précise brièvement si seul le squelette chimique pourrait inspirer des analogues en chimie médicinale.
     - Autres verdicts possibles : **`PROMISING_NOVEL`**, **`KNOWN_TARGET_OR_MECHANISM`**, **`UNCERTAIN_NEEDS_DATA`**.
   - Écris un dossier concis en français dans `C:/Users/banz7/Documents/Antigravity/PEqualNP/open_aging_dock/dossiers/<target_id>_<mol_id>.md` contenant :
     - Scores 3D d'ensemble (kcal/mol sur chaque conformation PDB), contacts catalytiques 3D, Tanimoto max vs inhibiteurs ChEMBL, QED.
     - Résumé PubMed (PMIDs cliquables) & ChEMBL (MoA, phase clinique, alertes de tolérance).
     - Verdict explicite + justification clinique/gériatrique.
     - **Protocole de test enzymatique 48h ($IC_{50}$)** + lien ChEMBL/fournisseur uniquement si verdict = `PROMISING_NOVEL`.
   - Mets à jour `C:/Users/banz7/Documents/Antigravity/PEqualNP/open_aging_dock/state/audited.json` en ajoutant la clé `<target_id>_<mol_id>` :
     ```json
     "<target_id>_<mol_id>": {
       "verdict": "...",
       "one_line_reason": "...",
       "dossier_path": "dossiers/<target_id>_<mol_id>.md",
       "audited_at_utc": "..."
     }
     ```
4. À la fin (s'il y a eu au moins un nouvel audit), reconstruis le site 3D :
   `C:/Users/banz7/Documents/Antigravity/PEqualNP/open_aging_dock/.venv/Scripts/python.exe C:/Users/banz7/Documents/Antigravity/PEqualNP/open_aging_dock/src/build_site.py`
