<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04269 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: TC-S-7005 -> NLRP3 (`nlrp3_BROAD_04269`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK and Exposure Gaps
- **Clinical Status**: Strictly preclinical 2-amino-isoxazolopyridine tool (`CHEMBL522618`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human or animal plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** values exist in EuropePMC, PubMed, or ChEMBL (`1` PubMed Title/Abstract hit: `PMID:39480521`; discovery paper `PMID:18790636`). Physicochemical parameters (`MW 359.39`, `ALogP 4.79`, `PSA 69.41 A^2`, `HBD 1`, `0` Ro5, `QED 0.56`) reflect lipophilic kinase-inhibitor space without validated systemic exposure.

## 2. ChEMBL Potency, Mitotic Arrest, and Organ-Fibrosis Risks
- **Polo-Like Kinase Potency (`4` potent ChEMBL records)**: Ultra-potent **`PLK2` inhibitor (`IC50 = 4.0 nM`, `pChEMBL = 8.40`)**, **`PLK3` inhibitor (`IC50 = 24.0 nM`, `pChEMBL = 7.62`)**, and **`PLK1` inhibitor (`IC50 = 214.0 nM`, `pChEMBL = 6.67`)** (`PMID:18790636`; `6x` `PLK3/PLK2` and `50x` `PLK1/PLK2` selectivity). Zero experimental `NLRP3` bioactivity; docking `-9.518 kcal/mol` (`STABLE_BINDER`, `0.947 A`).
- **Cell-Cycle Toxicity & `PLK2` Liability**: `TC-S-7005` induces **cell-cycle arrest (`4N` DNA content doubling) in human `HCT-116` cells (`IC50 = 7,320 nM` = `7.32 uM`, `pChEMBL = 5.13`, `PMID:18790636`)**, suppresses proliferation/migration and sensitizes mutant-p53 tumor cells to DNA-damaging chemotherapy and radiation (`PMID:39480521`), and shows partial activity in `Caco-2`/`HDAC6` screens (`34.8%` / `31.1%`). Moreover, genetic/chronic `PLK2` depletion induces **cardiac fibrosis and atrial fibrillation** (`PMID:34433292`) and **pro-fibrotic pulmonary myofibroblast remodeling** (`PMID:33799608`), while modulating synaptic/tau/alpha-synuclein homeostasis (`PMID:37654026`, `PMID:39773002`).

## 3. Audit Rationale
- **Conclusion**: Absent human/animal PK, `4 nM` `PLK2` / `24 nM` `PLK3` / `214 nM` `PLK1` inhibition causing mitotic arrest (`HCT-116 IC50 = 7.32 uM`, `PMID:18790636`), and `PLK2`-loss cardiopulmonary fibrosis risk (`PMID:34433292`, `PMID:33799608`) mandate `PK_SAFETY_BLOCK`.