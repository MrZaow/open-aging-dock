<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19136 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL19136` (`CHEMBL19136`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `9948863` | **Synonyms**: `CHEMBL19136`, `SCHEMBL10543991`, `XFZHNLAPVOHWLM-UHFFFAOYSA-N`, `BDBM50013533`, `5-[4-(2-Quinolylmethyloxy)benzyl]tetrazole`, `2-[4-(1H-Tetrazol-5-ylmethyl)-phenoxymethyl]-quinoline`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL19136` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL19136` string; ChEMBL-linked literature reviewed via PMID:2104935, PMID:2157009.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F (preclinical guinea pig oral PD at 25 mg/kg only).

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `317.35` Da | **ALogP**: `2.92` | **TPSA**: `76.58` A^2
- **HBD**: `1` | **HBA**: `5` | **RotB**: `5`
- **Ro5 Violations**: `0` | **QED**: `0.6122`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (8 records):
- `CHEMBL666681` -> `CHEMBL5645` (Cysteinyl leukotriene receptor 1 [Cavia porcellus]): **Ki = 275.0 nM**, pChEMBL=6.56 (`CHEMBL1124743` (PMID:2157009)) — Binding affinity against Cysteinyl leukotriene D4 receptor from guinea pig lung was determined using [3H]LTD4 (0.2 nM)
- `CHEMBL685586` -> `CHEMBL2094254` (Cysteinyl leukotriene receptor [Homo sapiens]): **IC50 = 1000.0 nM**, pChEMBL=6.00 (`CHEMBL1124743` (PMID:2157009)) — Inhibition of the spasmogenic activity of LTD4 in guinea pig parenchymal strips.
- `CHEMBL685121` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **Inhibition = 88.0 %** (`CHEMBL1124940` (PMID:2104935)) — Tested for the inhibition of LTD4-induced broncho constriction in Guinea pig, injected intraduodenally at a dose of 25 mg/kg
- `CHEMBL685130` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **Inhibition = -15.0 %** (`CHEMBL1124940` (PMID:2104935)) — Tested for the inhibition of LTD4-induced bronchoconstriction in Guinea pig, injected intraduodenally, dose of 3 mg/kg
- `CHEMBL680118` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **Inhibition = 90.0 %** (`CHEMBL1124940` (PMID:2104935)) — Inhibition of LTD4-induced broncho constriction in Guinea pig after intragastrical administration of a dose of 25 mg/kg
- `CHEMBL680120` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **Inhibition = 4.0 %** (`CHEMBL1124940` (PMID:2104935)) — Inhibition of LTD4-induced broncho constriction in Guinea pig after intragastrical administration of a dose of 3 mg/kg
- `CHEMBL684077` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **Inhibition = 76.0 %** (`CHEMBL1124940` (PMID:2104935)) — Tested for the inhibition of ovalbumin- induced bronchoconstriction in Guinea pig, injected intragastrically. Compound dose is 25 mg/kg
- `CHEMBL684076` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **Inhibition = 6.0 %** (`CHEMBL1124940` (PMID:2104935)) — Tested for the inhibition of ovalbumin- induced bronchoconstriction in Guinea pig, injected intragastrically. Compound dose is 10 mg/kg
- **PubChem BioAssays** (9 records: Active=3, Inactive=0, Unspecified/Inconclusive=6).

### 4. Linked Primary Literature
- `CHEMBL1124743` (PMID:2157009, DOI `10.1021/jm00166a016`, J Med Chem 1990): Development of a novel series of (2-quinolinylmethoxy)phenyl-containing compounds as high-affinity leukotriene receptor antagonists. 1. Initial structure-activity relationships.
- `CHEMBL1124940` (PMID:2104935, DOI `10.1021/jm00163a039`, J Med Chem 1990): N-[(arylmethoxy)phenyl] carboxylic acids, hydroxamic acids, tetrazoles, and sulfonyl carboxamides. Potent orally active leukotriene D4 antagonists of novel structure.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; 275 nM CysLT1 antagonism is non-cytotoxic/benign pharmacologically but requires selectivity check.
- Docking consensus score `-10.362 kcal/mol` (`max_tanimoto=0.2424`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.