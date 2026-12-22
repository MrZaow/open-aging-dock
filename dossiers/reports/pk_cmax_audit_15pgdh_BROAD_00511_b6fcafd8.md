<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00511 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AZ960 -> 15-PGDH (`15pgdh_BROAD_00511`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK, Oral Bioavailability (%F), and Exposure Gaps
- **Clinical Status**: Strictly preclinical tool compound (`CHEMBL1774055`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Rodent PK (`PMID:21493067`)**: **Zero human PK (`%F`, `Cmax`, `fu`, `t1/2`, CSF/BBB)** data exist. In Han Wistar rats (`10 mg/kg PO` and `3 mg/kg IV`; ChEMBL `PMID:21493067`), `AZ960` exhibited oral bioavailability **`F = 44.0%`**, systemic clearance **`CL = 7.5 mL/min/kg`**, **`Vdss = 2.6 L/kg`**, **`t1/2 = 5.7 h`**, rat microsome `CLint = 17.0 mL/min/g`, and modest aqueous solubility (`13,000 nM` = `13 uM`). Physicochemical profile (`MW 354.36`, `ALogP 4.18`, `PSA 89.42 A^2`, `HBD 3`, `0` Ro5, `QED 0.64`) provides oral rat absorption, with no verified human or CNS exposure (tested orally in mouse AD itch models without brain PK, `PMID:39616021`, `PMID:41301837`).

## 2. ChEMBL Potency, Cytotoxicity, and Safety Profile
- **Primary & Off-Target Kinases (`9` potent ChEMBL records)**: Picomolar/low-nanomolar **JAK2 inhibitor** (`Ki = 0.45 nM`, `pChEMBL = 9.35`, `PMID:27519462`; `IC50 < 3.0 nM`, `PMID:21493067`) and **JAK3 inhibitor** (`IC50 = 9.0 nM`, `pChEMBL = 8.05`, `PMID:21493067`), with additional activity at **`LIMK1` (`IC50 = 151.4 nM`)**, **`LIMK2` (`IC50 = 1,949.8 nM`, `PMID:36205722`)**, **`TbERK8` (`Ki = 1,250 nM`, `T. brucei IC50 = 120 nM`, `PMID:27519462`)**, and rat `INS1` (`IC50 = 10,000 nM`). Zero experimental `15-PGDH` bioactivity in ChEMBL; docking `-9.892 kcal/mol` (`STABLE_BINDER`, `2.357 A`).
- **Cytotoxicity & Apoptosis Liability**: In ChEMBL (`PMID:21493067`), `AZ960` potently kills JAK2-driven cells: **`TEL-JAK2` Ba/F3 `GI50 = 24.0 nM`**, human **`SET2` (`JAK2 V617F`) `GI50 = 33.0 nM`**, and **`TEL-JAK3` Ba/F3 `GI50 = 350.0 nM`**. In HTLV-1-infected T-cell leukemia lines (`MT-1`, `MT-2`; `PMID:21159615`), `AZ960` induced **growth arrest and apoptosis** via downregulation of `p-JAK2`, `Bcl-2`, and `Mcl-1`, and suppressed `p-STAT1/3/5` and viability in osteosarcoma cells (`PMID:34761621`).

## 3. Audit Rationale
- **Conclusion**: Absent human PK combined with sub-nanomolar `JAK2` (`0.45 nM`) / `JAK3` (`9.0 nM`) inhibition that triggers `24–33 nM` cellular growth-inhibitory cytotoxicity and apoptosis (`PMID:21493067`, `PMID:21159615`) mandates `PK_SAFETY_BLOCK`.