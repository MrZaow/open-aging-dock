<!-- task_key=pk_cmax_audit:cd38_BROAD_03627 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PTC-028 -> CD38 (`cd38_BROAD_03627`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Preclinical small-molecule oncology candidate (`0` CT.gov trials for `PTC-028`/`PTC028`; OpenFDA `404`; absent from ChEMBL under `C19H14F5N5`—note `MORAB-028` was excluded as an unrelated IgM antibody).
- **Preclinical vs. Human PK (`PMID:29158468`, `PMC5752598`)**: **Zero human clinical dose, `%F`, plasma `Cmax`, `t1/2`, or `fu` data** exist. In CD-1 mice, single oral `PTC-028` (`10` and `20 mg/kg`) gave dose-proportional exposure with `Tmax = 1 h`, **`Cmax = 0.79 ug/mL` (`1.99 uM` at `MW 397.32`) and `1.49 ug/mL` (`3.75 uM`)**, and `AUC0-24h = 10.9` and `26.1 ug*h/mL`, respectively (`15 mg/kg` PO twice weekly showed cisplatin/paclitaxel-like xenograft efficacy). CNS/orthotopic medulloblastoma survival benefit suggests brain penetration (`PMID:30348991`).

## 2. Mechanism, Potency, and Cytotoxicity / Safety Profile
- **Targets vs. CD38**: Originally characterized as a post-translational **BMI-1 hyperphosphorylation/depletion agent (`100 nM`)** (`PMID:29158468`), `PTC-028` was subsequently shown to act directly as an **anti-mitotic tubulin polymerization inhibitor** (analog of `PTC596`/unesbulin) causing **G2/M mitotic arrest, `MCL-1` loss, impaired `MYC`/`AKT` signaling, ATP depletion, mitochondrial ROS, and caspase-3/7 apoptosis** independent of BMI-1 (`PMID:32232850`, `PMID:33037737`, `PMID:40594589`). Zero `CD38` bioactivity; docking `-10.675 kcal/mol` (`STABLE_BINDER`, `1.25 A` RMSD).
- **Safety / Cytotoxicity**: Kills ovarian cancer (`OVCAR4`, `OV90`, `CP20` `IC50 ~ 100 nM`, `~95%` loss at `500 nM`; `PMID:29158468`), MDS (`PMID:33037737`), multiple myeloma (`PMID:32232850`), neuroblastoma (`PMID:40594589`), and autoreactive plasma cells (`PMID:37799772`), and induces senescence/SASP in DIPG (`PMID:33086074`). Mouse `Cmax` (`1.99–3.75 uM`) is `20–38x` above its `100 nM` cytotoxic `IC50`.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`PTC-028` analog `PTC596`/unesbulin required intermittent oncology dosing with `40%` Grade >=3 neutropenia, `PMID:43058872`).
- **Conclusion**: Potent `100 nM` anti-mitotic tubulin/mitochondrial-ROS cytotoxicity and absence of human PK mandate `PK_SAFETY_BLOCK`.