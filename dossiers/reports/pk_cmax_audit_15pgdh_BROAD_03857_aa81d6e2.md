<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03857 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: S-14506 -> 15-PGDH (`15pgdh_BROAD_03857`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status and Preclinical vs. Human PK
- **Identity & Status**: Unapproved preclinical phenylpiperazine `5-HT1A` agonist (`BROAD_03857`, PubChem `CID 131906`, `IFMQODYDAUKKEN-UHFFFAOYSA-N`, CAS `135722-25-7`, `CHEMBL1590266`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Preclinical PK & BBB (`PMID:20657759`, `PMID:9503258`)**: In rat and rhesus monkey PET studies, `[11C]S14506` / `[18F]S14506` crossed the BBB (`210%` SUV at `2 min` in rat; `~170%` SUV at `7 min` in monkey) but was **actively effluxed by P-gp** (increasing to `~350%` SUV with cyclosporin A in rat and `240%` SUV with tariquidar in monkey) and formed polar plasma radiometabolites (`1–3` species).
- **Human PK Gaps**: Zero human plasma `Cmax`, `%F`, `fu`, or `t1/2` exists.

## 2. ChEMBL Potency, Selectivity Gap, and Safety Blockers
- **ChEMBL (`CHEMBL1590266`)**: `MW 407.49`, `ALogP 3.54`, `PSA 44.81 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.68`, `32` bioactivities (`CHEMBL1201862`).
- **Experimental 15-PGDH Potency vs. Primary Target**: Directly screened against human **`15-PGDH` (`CHEMBL1293255`)** in PubChem qHTS AID 2429 (`CHEMBL1201862`), showing only **`Potency = 35,481.3 nM` (`35.5 µM`, `pChEMBL = 4.45`)**. In contrast, `S-14506` binds **`5-HT1A` receptors at `Kd = 0.15 nM`** (`PMID:9503258`) / **`0.79 nM`** (`PMID:11166326`, `PMID:20657759`) and antagonizes dopamine receptors (`PMID:7698199`) — a **`45,000×` to `236,000×` selectivity inversion** against `15-PGDH`. Also inhibits `CYP3A4` (`AC50 = 7,943.3 nM`) and `CYP1A2` (`AC50 = 25,118.9 nM`).
- **Safety Blockers**:
  1. **Cytotoxicity / Caspase-3 Apoptosis**: `PMID:30347827` demonstrated **"absolute cytotoxic activity"** of `S-14506` in SH-SY5Y neuroblastoma and PC-3 prostate cancer cells driven by **Akt pathway antagonism and caspase-3 induction**.
  2. **Extreme CNS Off-Target Potency**: Sub-nanomolar `5-HT1A` full agonism (`0.15 nM`) and D2 antagonism preclude achieving `35.5 µM` `15-PGDH` exposure without severe CNS/serotonergic toxicity.

## 3. Conclusion
- `35.5 µM` weak `15-PGDH` potency (`45,000–236,000×` weaker than `5-HT1A`), Akt/caspase-3 cytotoxicity, CYP3A4 inhibition, P-gp efflux, and zero human PK enforce `PK_SAFETY_BLOCK`.