<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01442 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Difenpiramide (`CHEMBL1489662`, diphenpyramide / `Z-876`, MW `288.35 g/mol`, `max_phase = -1.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is a legacy non-ionizable anti-inflammatory amide (`PMID:304726`, `PMID:3515370`) with **no US FDA label** (OpenFDA 404) and **0 ClinicalTrials.gov records**. In historical European clinical trials for osteoarthritis and rheumatic disorders, the preferred adult oral regimen was **1,000 mg/day** in two divided doses (`500 mg BID`) for ~30 days (`PMID:3515370`). Quantitative human oral bioavailability (`%F`) is not reported in indexed EuropePMC/PubMed records; elimination occurs predominantly via feces following hepatic biotransformation to active **biphenylacetate (BPA)**, `p-hydroxy-biphenylacetate`, and `alpha-aminopyridine` (`PMID:3515370`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative human parent `Cmax` (`ng/mL` or `nM`), `t1/2`, or human plasma protein binding (`%` / `fu`) values exist in EuropePMC, PubMed, ChEMBL, or OpenFDA. Crucially, the pharmacological review `PMID:3515370` explicitly reports that *"the serum levels of the parent drug and BPA do not result in particularly elevated peaks,"* reflecting extensive first-pass conversion and fecal clearance. ChEMBL records 99 bioassays with **zero 15-PGDH activity** (`-10.391 kcal/mol` docking, `STABLE_BINDER`, `1.541 A` RMSD), while documenting sub-micromolar off-target binding to the **sodium-dependent dopamine transporter (`CHEMBL238`, `AC50 = 580 nM`, `pChEMBL = 6.24`)** and **norepinephrine transporter (`CHEMBL222`, `AC50 = 2,160 nM`)**, alongside COX-1/2 inhibition and selective **hRIO2 kinase** affinity (`PMID:25891899`).

### BBB Penetration & Tissue Distribution
Physicochemical properties (`MW = 288.35 Da`, `ALogP = 3.93`, `PSA = 41.99 A^2`, `HBD = 1`, `QED = 0.79`) favor passive membrane permeability, but no quantitative human CSF or tissue distribution data exist, and systemic parent exposure is constrained by rapid cleavage to BPA (`PMID:3515370`).

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). Historical 30-day studies reported ~2.5% mild GI adverse events (`PMID:3515370`), but modern GLP/clinical safety, chronic multi-month monitoring, and DDI data are absent, and `DAT` (`580 nM`) / `hRIO2` ribosome-biogenesis kinase off-targets remain uncharacterized clinically.

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Despite high oral dosing (`1,000 mg/day`), difenpiramide lacks modern regulatory approval, lacks verified human `Cmax`/`%F`/`fu` metrics, produces non-elevated serum parent peaks due to rapid conversion to BPA (`PMID:3515370`), and has no verified 15-PGDH inhibitory potency.