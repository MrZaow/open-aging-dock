<!-- task_key=pk_cmax_audit:cd38_BROAD_02029 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK2578215A -> CD38 (`cd38_BROAD_02029`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Preclinical PK, Low Oral Bioavailability (%F), and BBB Failure
- **Clinical Status**: Strictly preclinical 2-arylmethyloxy-N-arylbenzamide tool (`CHEMBL2204495`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK (`PMID:22863203`)**: **Zero human PK (`%F`, `Cmax`, `fu`, `t1/2`)** data exist. In Swiss albino mice (`10 mg/kg PO`, ChEMBL `PMID:22863203`), oral bioavailability is poor (**`F = 12.2%`**). Crucially, even after high-dose parenteral administration (**`100 mg/kg IP`** in mice; `PMID:22863203`), `GSK2578215A` inhibited `LRRK2` Ser910/Ser935 phosphorylation in spleen and kidney **but failed to inhibit `LRRK2` in mouse brain**, demonstrating poor in vivo brain exposure despite low `PSA` (`64.11 A^2`, `MW 399.43`, `HBD 1`, **`ALogP 5.11`**, `1` Ro5 violation, `QED 0.46`).

## 2. ChEMBL Potency, Selectivity, and Cellular Stress Findings
- **Primary Potency (`12` potent ChEMBL records)**: Potent and highly kinome-selective **`LRRK2` kinase inhibitor** (`IC50 = 8.9 nM`, `pChEMBL = 8.05` in ChEMBL; `~10 nM` against WT and G2019S mutant `LRRK2`, `0.3–1.0 uM` cellular Ser910/935 inhibition; `PMID:22863203`). Residual activity across off-target kinases (`ZAP70`, `YES1`, `WNK1`, `TBK1`, `TAK1`, `TrkA`, `TIE2`) remained `80–120%` at `1 uM` (`PMID:22863203`). Zero experimental `CD38` bioactivity; docking `-10.663 kcal/mol` (`STABLE_BINDER`, `1.15 A`).
- **Secondary Mechanistic Liabilities**: In `SH-SY5Y` dopaminergic cells, `GSK2578215A` (`1 nM`–uM) triggered Drp-1-mediated mitochondrial fragmentation, intracellular ROS elevation (`4-HNE`), and disrupted autophagic fusion (`PMID:25118928`, `PMID:26435084`), and suppressed `RAD51`-`BRCA2` homologous recombination DNA repair (`PMID:33784003`).

## 3. Audit Rationale
- **Conclusion**: Poor `12.2%` mouse oral bioavailability, absent brain target engagement at `100 mg/kg IP` (`PMID:22863203`), zero human PK, `ALogP 5.11`, and `8.9 nM` `LRRK2` off-target saturation yield `PK_LOW_EXPOSURE`.