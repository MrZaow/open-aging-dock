<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4559962 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL4559962` (`CHEMBL4559962`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 346.31 Da | **ALogP**: 4.58 | **TPSA**: 62.22 A^2
- **HBD / HBA / RotB**: 2 / 3 / 2 | **Ro5 violations**: 0
- **QED**: 0.6676 | **Fsp3**: 0.111 | **Rings (Aromatic)**: 3 (3)
- **PAINS**: None (0) | **BRENK**: catechol
- **InChIKey**: `YDBKXZBEADSYFG-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `155510469`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL4559962`, 5 records, `PMID:31675229`, *J Med Chem* 2019)**:
  - Human DNA topoisomerase 2-alpha (`CHEMBL1806`, kDNA decatenation): **`IC50 = 3400.0 nM`** (`3.4 uM`, `pChEMBL = 5.47`) and **`97.0%` inhibition at 30 uM**.
  - CD-1 mouse active microsomes (`CHEMBL612558`): `Metabolite detected` (first-order kinetics), while `Metabolite not detected` via CYP450-mediated oxidative pathway (`CHEMBL612545`) and `Stable` in inactive microsomes (`CHEMBL612558`).
- **PubChem (`CID 155510469`, `BDBM50505825`, 5 bioassays)**: mirrors `AID 1527439` (Active `3.4 uM` TOP2A), `AID 1527438`, `AID 1527457`, `AID 1527458`, `AID 1527460`. Zero 15-PGDH or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: `CHEMBL4559962` inhibits human DNA topoisomerase 2-alpha (`IC50 = 3400.0 nM`, `97.0%` at `30 uM`, `PMID:31675229`), triggers an RDKit BRENK alert (`catechol` on its 8-hydroxyquinoline/acetamidophenol metal-chelating motif), and undergoes active non-CYP mouse microsomal metabolism. TOP2A/TCF inhibition and metal chelation represent major systemic toxicity barriers for chronic 15-PGDH therapy.
