<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02831 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ML167 -> 15-PGDH (`15pgdh_BROAD_02831`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical quinazoline chemical probe (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dose, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or animal in vivo PK/BBB data** are published for `ML167` (`PMID:33066143` explicitly notes that no cellular activity data have been published for `ML167`, and recent `2026` sarcopenia studies tested synthetic `ML-167` analogs `3a/3c/6b` rather than `ML167` itself, `PMID:42797487`). Physicochemical properties (`MW 335.36`, `ALogP 3.90`, `PSA 84.32 A^2`, `HBD 2`) show `0` Ro5 violations (`QED 0.58`), but metabolic/PK liabilities of its dual furan rings remain uncharacterized.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1604618`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.58`, `0` hERG records.
- **Targets vs. 15-PGDH**: Biochemical **`CLK4` kinase inhibitor (`CHEMBL4203`, `IC50 = 136.0 nM`)** with moderate selectivity over **`CLK1` (`IC50 = 1,522 nM`)**, **`CLK2` (`IC50 = 1,648 nM`)**, and **`DYRK1B` (`IC50 = 4,420 nM`)** (`PMID:33066143` notes 442-kinase profiling off-target results were not disclosed). Zero experimental `15-PGDH` bioactivity (`8` potent ChEMBL records); docking `-9.974 kcal/mol` (`STABLE_BINDER`, `2.019 A` RMSD).
- **Safety / Viability**: ChEMBL Incucyte viability profiling shows negative growth rates in **`U2OS` (`-0.73`)** and **human fibroblasts (`-0.65`)** alongside reduced `HEK-293T` growth (`0.11–0.71`), indicating cytostatic/cytotoxic effects at screening concentrations.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Complete absence of human and animal PK (`Cmax`/`%F`/`fu`), unverified cellular target engagement, undisclosed 442-kinome off-targets, and `136 nM` `CLK4` potency enforce `PK_LOW_EXPOSURE`.