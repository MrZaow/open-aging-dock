<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03081 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NS-11394 -> NLRP3 (`nlrp3_BROAD_03081`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Preclinical PK, CNS Receptor Occupancy, and Human Gaps
- **Clinical Status**: Strictly preclinical benzimidazole-biphenylcarbonitrile tool (`NS11394`; `CHEMBL4476044`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Rodent PK (`PMID:18791063`, `PMID:31738537`)**: **Zero human PK (`%F`, `Cmax`, `fu`, `t1/2`)** data exist. In Wistar rats (`1–30 mg/kg PO`, `PMID:18791060`), `NS-11394` displays good preclinical PK and rapid BBB entry (`MW 353.43`, `ALogP 4.79`, `PSA 61.84 A^2`, `HBD 1`, `0` Ro5, `QED 0.58`), reaching **`50%` rat brain `GABA_A` receptor occupancy at `Occ50 = 0.69 mg/kg PO`** (ChEMBL `PMID:31738537`). Thus, CNS pharmacology saturates at sub-milligram/kg oral doses.

## 2. ChEMBL Potency and CNS Safety Profile
- **Sub-Nanomolar `GABA_A` Affinity (`4` potent ChEMBL records)**: Binds human recombinant `GABA_A` benzodiazepine sites (`[3H]-Ro15-1788` displacement) with picomolar potency: **`alpha5/beta3/gamma2 Ki = 0.12 nM` (`pChEMBL = 9.92`)**, **`alpha1/beta3/gamma2 Ki = 0.41 nM` (`9.39`)**, **`alpha3/beta3/gamma2 Ki = 0.50 nM` (`9.30`)**, and **`alpha2/beta3/gamma2 Ki = 0.84 nM` (`9.08`)** (`PMID:31738537`), with functional partial-agonist efficacy ordered `alpha5 > alpha3 > alpha2 > alpha1` (`PMID:18791063`). Zero experimental `NLRP3` bioactivity; docking `-10.043 kcal/mol` (`STABLE_BINDER`, `0.819 A`).
- **CNS Side-Effect Ceiling**: Despite lower `alpha1` efficacy than diazepam, `NS-11394` **impairs learning and memory** in rats and mice (linked to `alpha5` efficacy, `PMID:18791063`, `PMID:23075708`), induces **motor impairment** (`PMID:23075708`), and **significantly aggravates dystonia** in `dt^sz` hamsters (`3–30 mg/kg i.p.`, `PMID:27693801`).

## 3. Audit Rationale
- **Conclusion**: Preclinical status lacking human PK, coupled with `0.12–0.84 nM` `GABA_A` saturation (`Occ50 = 0.69 mg/kg PO` in rat brain, `PMID:31738537`) and memory/motor/dystonia liabilities (`PMID:23075708`, `PMID:27693801`), establishes `PK_LOW_EXPOSURE`.