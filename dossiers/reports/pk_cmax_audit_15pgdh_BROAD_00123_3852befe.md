<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00123 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: A-674563 -> 15-PGDH (`15pgdh_BROAD_00123`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status and Preclinical vs. Human PK
- **Identity & Status**: Unapproved preclinical indazole-pyridine kinase inhibitor (`BROAD_00123`, PubChem `CID 11314340`, `BPNUQXPIQBZCMR-IBGZPJMESA-N`, `CHEMBL379218`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Preclinical PK (`PMID:16678413`, `PMID:17523610`)**: Orally bioavailable in animals (`%F = 67%` mouse at `10 mg/kg`, `70%` reported in `PMID:17523610`; `63%` dog at `2.5 mg/kg`; `30%` rat at `5 mg/kg`; `13%` monkey at `2.5 mg/kg`), but rapidly cleared with **`t1/2 = 1.0 h`** in mouse (`10 mg/kg PO` and `3 mg/kg IV`).
- **Human PK Gaps**: Human plasma `Cmax`, `%F`, `fu`, `t1/2`, and CSF exposure are completely unpublished (`0` clinical studies).

## 2. ChEMBL Properties, Polypharmacology, and Safety Blockers
- **ChEMBL (`CHEMBL379218`)**: `MW 358.45`, `ALogP 3.88`, `PSA 76.82 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.55`, `525` total bioactivities (`181` with `pChEMBL`).
- **Targets vs. 15-PGDH**: Zero experimental `15-PGDH` (`HPGD`) records (`-10.764 kcal/mol` docking only, `md_verdict: null`). Instead, `A-674563` is an ultra-potent promiscuous kinase inhibitor: **`CLK2 Kd = 0.51 nM`**, **`CLK1 Kd = 1.4 nM`**, **`DYRK1B Kd = 3.9 nM`**, **`PRKCE Kd = 11 nM`**, **`ROCK1 Kd = 37 nM`** (`PMID:22037378`), **`Akt1 Ki = 11 nM` / `IC50 = 14 nM`** (`PMID:16678413`, `PMID:17523610`), **`PKA Ki = 16 nM`**, plus `CDK2` (`PMID:29470540`) and `FLT3-ITD` (`PMID:27074558`).
- **Safety Blockers**:
  1. **Cardiovascular Toxicity**: `PMID:17523610` explicitly documented **in vivo cardiovascular hypotension** and **depolarization of Purkinje fibers in vitro**, alongside measurable **`hERG` patch-clamp block (`IC50 = 13,400 nM`, `pChEMBL = 4.87`)**.
  2. **Sub-Micromolar Cytotoxicity**: Inhibits proliferation/viability of `MIA PaCa-2` cells at **`EC50 = 400 nM`** (`PMID:16678413`) and **`640 nM`** (`PMID:17523610`).

## 3. Conclusion
- Absent human PK, short mouse `t1/2 = 1.0 h`, in vivo hypotension/Purkinje fiber electrophysiology liability, `400 nM` cytotoxicity, and `0.51–14 nM` multi-kinase off-targets dictate `PK_SAFETY_BLOCK`.