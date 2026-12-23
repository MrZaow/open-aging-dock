<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123130 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL123130 (CHEMBL123130)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 24768235 (synonyms: urea TRPV1 antagonist, 14, CHEMBL123130, SCHEMBL2727185, BDBM20481, N-(2-{[(2-bromophenyl)carbamoyl]amino}ethyl)-N-(3-methylphenyl)acetamide); EuropePMC (`"CHEMBL123130" OR "GZGOHMHWVLIDJS-UHFFFAOYSA-N" OR "urea TRPV1 antagonist, 14" OR "BDBM20481"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical N-acyl-phenylenediamine bromophenylurea with 0 clinical trials (exact ID/InChIKey query = 0; generic TRPV1 antagonist text matched unrelated SB-705498 trials) and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=390.28 Da, ALogP=3.93, TPSA=61.44 A^2, HBD=2, HBA=2, RotB=5, FormalCharge=0, Ro5_violations=0, QED=0.8128
- **Formula / InChIKey:** `C18H20BrN3O2` | `GZGOHMHWVLIDJS-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 1 (Long aliphatic chain [MLSMR])
- **ADME implications:** Ro5-compliant (`MW=390.28`, `ALogP=3.93`, `TPSA=61.44 A^2`, `QED=0.8128`, `0` PAINS/Brenk; MLSMR `Long aliphatic chain` alert). Balanced permeability profile pending experimental solubility, CYP stability, and plasma `fu`.

#### 3. Verified ChEMBL Bioactivities & Literature
- Transient receptor potential cation channel subfamily V member 1 (`CHEMBL4794`, Homo sapiens): pKb < 6.6 [`CHEMBL814463`; `CHEMBL1138694`, PMID:15203132] — Antagonistic activity against human transient receptor potential vanilloid type 1 in FLIPR assay
- **Synthesis & Risk Summary:** Source paper `CHEMBL1138694` (`PMID:15203132`, *Bioorg Med Chem Lett* 2004) records only a censored threshold `pKb < 6.6` (`Kb > 251 nM`) on human TRPV1 (`CHEMBL4794`) in FLIPR assay `CHEMBL814463`. Prospective TRPV1 counterscreening (thermoregulation risk) and hERG profiling are warranted.