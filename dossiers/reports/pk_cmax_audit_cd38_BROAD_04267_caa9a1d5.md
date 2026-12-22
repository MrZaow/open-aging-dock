<!-- task_key=pk_cmax_audit:cd38_BROAD_04267 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: TC-O-9311 -> CD38 (`cd38_BROAD_04267`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Preclinical PK and Exposure Gaps
- **Clinical Status**: Strictly preclinical glycine-benzamide CNS tool (`CHEMBL3633893`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human or compound-specific animal `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** values are published (`0` PubMed Title/Abstract hits for `TC-O-9311`; `PMID:26396690` reported BBB penetration and oral rat properties for the broader glycine benzamide lead series `7c`). Physicochemically (`MW 365.39`, `ALogP 3.32`, `PSA 88.69 A^2`, `HBD 3`, `0` Ro5, `QED 0.62`), it sits near the upper `PSA` boundary for passive CNS permeation.

## 2. ChEMBL Potency and Safety Profile
- **Primary & Off-Target Potency (`2` potent ChEMBL records)**: Potent full agonist of the CNS/pituitary orphan receptor **`GPR139` (`CHEMBL3632455`, `EC50 = 43.0 nM`, `Emax = 125%`, `pChEMBL = 7.37`, `PMID:26396690`)**, and weak **`FFAR4` (`GPR120`) agonist (`EC50 = 3,000.4 nM`, `pChEMBL = 5.52`)**. Inactive in `HDAC6` (`-0.3%` to `9.4%`) and `SARS-CoV-2` (`0.3–17.4%`) screens. Zero experimental `CD38` bioactivity; docking `-10.491 kcal/mol` (`STABLE_BINDER`, `1.405 A`).
- **Functional & Viability Notes**: `GPR139` co-expresses and functionally interacts with dopamine `D2` receptors in mesolimbic, nigrostriatal, and tuberoinfundibular pathways (`PMID:30971885`) and modulates dynorphin signaling (`PMID:40701991`). In ChEMBL (`CHEMBL5058564`), single-concentration Incucyte viability entries showed variable growth rates (`-1.0` to `0.87` in `U2OS`, `0.01–0.45` in `HEK-293T`, `0.64` in human fibroblasts) without a verified `IC50` or `CC50`.

## 3. Audit Rationale
- **Conclusion**: Preclinical CNS tool with zero human PK (`%F`, `Cmax`, `fu`), `43 nM` `GPR139` CNS agonism (`PMID:26396690`), and zero `CD38` bioactivity confirms `PK_LOW_EXPOSURE`.