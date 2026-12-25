<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL31691 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `nlrp3_CHEMBL31691` (`CHEMBL31691`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nlrp3` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL31691`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 1` records.
- **Registry Checks:** PubChem `CID 44279348` (`1` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL31691"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 376.41 Da`, `ALogP = 4.19`, `TPSA = 62.99 A^2`, `HBD = 0`, `HBA = 4`, `RotB = 2`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.6726`.
- **InChIKey:** `LGVVOIKNYFMTNS-UHFFFAOYSA-N` | **Consensus Docking:** `-9.773 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `0`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Human Oxytocin receptor** (`CHEMBL2049`, doc `CHEMBL1135944`, `PMID:11992786`): **`Ki = 398.11 nM`** (`pChEMBL = 6.40`, displacement of [3H]oxytocin from human OT receptor; PubChem `AID 151808` Active).
- **Literature (`PMID:11992786`, 2002)**: Benzofuran analog of L-371,257 developed as a potent oxytocin receptor antagonist; zero human PK, hERG, or NLRP3 data.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: confirmed potent sub-micromolar human GPCR off-target blockade (**human Oxytocin receptor `Ki = 398.11 nM`**, `PMID:11992786`), creating reproductive/endocrine and central oxytocinergic off-target risk in the absence of human PK, hERG, or experimental NLRP3 selectivity data.
