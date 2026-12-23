<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122009 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL122009 (CHEMBL122009)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 11811337 (synonyms: CHEMBL122009, 4-[4-Methoxy-3-(4-trifluoromethyl-benzylcarbamoyl)-phenyl]-butyric acid, GDVKJUMHVJMEDN-UHFFFAOYSA-N, BDBM50107543); EuropePMC (`"CHEMBL122009" OR "GDVKJUMHVJMEDN-UHFFFAOYSA-N" OR "BDBM50107543"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical phenylbutyric acid benzamide with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=395.38 Da, ALogP=4.05, TPSA=75.63 A^2, HBD=2, HBA=3, RotB=8, FormalCharge=0, Ro5_violations=0, QED=0.7071
- **Formula / InChIKey:** `C20H20F3NO4` | `GDVKJUMHVJMEDN-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Ro5-compliant (`MW=395.38`, `ALogP=4.05`, `TPSA=75.63 A^2`, `RotB=8`, `QED=0.7071`, `0` PAINS/Brenk/ChEMBL alerts). High rotatable bond count (`8`) and `ALogP=4.05` with an ionizable carboxylic acid suggest high plasma protein binding (`fu` low) and peripheral distribution.

#### 3. Verified ChEMBL Bioactivities & Literature
- Peroxisome proliferator-activated receptor alpha (`CHEMBL239`, Homo sapiens): EC50 = 2200.0 nM, pChEMBL=5.66 [`CHEMBL763845`; `CHEMBL1145047`, PMID:12904063] — In vitro effective concentration for agonist activity on human Peroxisome proliferator activated receptor alpha-Gal4 chimeric receptor in transfected KRP-297 cells
- Peroxisome proliferator-activated receptor gamma (`CHEMBL235`, Homo sapiens): EC50 = 3000.0 nM, pChEMBL=5.52 [`CHEMBL762741`; `CHEMBL1145047`, PMID:12904063] — Agonist activity on Gal4 chimeric human Peroxisome proliferator activated receptor gamma expressed in KRP-297 cells
- Peroxisome proliferator-activated receptor delta (`CHEMBL3979`, Homo sapiens): IA N/R [`CHEMBL759397`; `CHEMBL1145047`, PMID:12904063] — Agonist activity on Gal4 chimeric human Peroxisome proliferator activated receptor delta expressed in CHO-K1 cells
- Peroxisome proliferator-activated receptor alpha (`CHEMBL239`, Homo sapiens): EC50 = 2200.0 nM, pChEMBL=5.66 [`CHEMBL763567`; `CHEMBL1135098`, PMID:11738577] — Transactivation of human Peroxisome proliferator activated receptor alpha expressed in CHO-K1 cells
- Peroxisome proliferator-activated receptor gamma (`CHEMBL235`, Homo sapiens): EC50 = 3000.0 nM, pChEMBL=5.52 [`CHEMBL761027`; `CHEMBL1135098`, PMID:11738577] — Concentration of compound that affords half-maximum transactivation of human Peroxisome proliferator activated receptor gamma in CHO-K1 cells was determined in vitro
- **Synthesis & Risk Summary:** Source papers `CHEMBL1135098` (`PMID:11738577`) and `CHEMBL1145047` (`PMID:12904063`) report only micromolar agonist transactivation on human PPAR-alpha (`EC50 = 2200.0 nM`, `pChEMBL = 5.66`) and PPAR-gamma (`EC50 = 3000.0 nM`, `pChEMBL = 5.52`), with inactivity on PPAR-delta. Prospective PPAR-gamma selectivity/edema profiling is still required.