<!-- task_key=red_team_audit:15pgdh_BROAD_01797 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

The prior audit classified **filgotinib** (`BROAD_01797` / `CHEMBL3301607`, maleate `CHEMBL4298167`) as `PROMISING_NOVEL` based on Phase 4 status, `TPSA = 96.67 A^2`, and low MD RMSD (`1.305 A` / `0.868 A`). ChEMBL enzymatic profiling and clinical safety literature contradict `PROMISING_NOVEL` for systemic anti-aging / 15-PGDH repurposing:

1. **10-87 nM Multi-JAK & Sub-Micromolar Tyrosine Kinase Pharmacology (`CHEMBL3301607`):**
   - **JAK1 (`CHEMBL2835`):** **IC50 = 10.0 nM** (`CHEMBL3351789`, `CHEMBL3621116`; `55.66 nM` in `CHEMBL3638964`).
   - **JAK2 (`CHEMBL2971`):** **IC50 = 25.0-41.16 nM** (`CHEMBL3621116`, `CHEMBL3638964`) — showing potent sub-50 nM JAK2 inhibition (hematopoietic/thrombotic liability) alongside JAK1.
   - **TYK2 (`CHEMBL3553`):** **IC50 = 86.77-116.0 nM** (`CHEMBL3638964`, `CHEMBL3621116`).
   - **Additional non-JAK kinases (`CHEMBL3351789`):** **VEGFR3 (`CHEMBL1955`) = 274 nM**, **FLT3 (`CHEMBL1974`) = 338 nM**, **CSF1R (`CHEMBL1844`) = 489 nM**, **JAK3 = 810 nM**.

2. **JAK-Class Boxed Safety Liabilities & Reproductive Toxicity:**
   - Filgotinib carries JAK-class risks (serious/opportunistic infections, herpes zoster, VTE/thrombosis, cytopenias, MACE/malignancy; see VigiBase/FAERS pharmacovigilance **PMID `43071031`**, *Drug Saf* 2026, and older-adult JAK safety review **PMID `43102811`**, *Drugs Aging* 2026).
   - Preclinical testicular/spermatogenesis toxicity prompted the dedicated Phase 2 MANTA/MANTA-RAy trials (**PMID `37137672`**, **PMID `35614292`**) and contributed to US FDA non-approval.

3. **Zero 15-PGDH Activity Data & Kinase Hinge-Binder Bias:**
   - `0` PubMed hits link filgotinib to 15-PGDH/HPGD. As an ATP-competitive `[1,2,4]triazolo[1,5-a]pyridine` kinase inhibitor (`-9.898 kcal/mol`), its docking fit mirrors the NAD+-pocket kinase artifact seen across this queue, and `10 nM` JAK1 / `25 nM` JAK2 immunosuppression makes unseparated systemic dosing untenable.

### Recommendation
Downgrade from `PROMISING_NOVEL`: requires biochemical 15-PGDH IC50 testing plus structural redesign to abolish `10-41 nM` JAK1/JAK2 immunosuppression before any regenerative application.