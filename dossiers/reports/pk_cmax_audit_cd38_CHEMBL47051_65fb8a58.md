<!-- task_key=pk_cmax_audit:cd38_CHEMBL47051 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL47051 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL47051` | **Source Phase**: `Catalog`
- **InChIKey**: `SJVFAHZPLIXNDH-UHFFFAOYSA-N` | **PubChem CID**: `100105`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `387.44` Da, ALogP = `4.22`, TPSA = `75.63` A^2, HBD = `2`, HBA = `3`, RotB = `6`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.664`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: Long aliphatic chain; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Menin/Histone-lysine N-methyltransferase MLL** (Homo sapiens): `Potency = 15848.9 nM`, pChEMBL=4.80 [Doc:CHEMBL1201862] — PUBCHEM_BIOASSAY: qHTS Assay for Inhibitors Targeting the Menin-MLL Interaction in MLL Related Leukemias: Competition With Texas Red Labeled MLL-derived Mutant Peptide. (Class o...
- **DNA polymerase iota** (Homo sapiens): `Potency 89125.1 nM` [Doc:CHEMBL1201862] — PUBCHEM_BIOASSAY: qHTS for Inhibitors of Polymerase Iota. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID588623]
- **Luciferin 4-monooxygenase** (Photinus pyralis): `Potency 23934.1 nM` [Doc:CHEMBL1201862] — PUBCHEM_BIOASSAY: qHTS profiling assay for firefly luciferase inhibitor/activator using purified enzyme and Km concentrations of substrates (counterscreen for miR-21 project). (...
- **Guanine nucleotide-binding protein G(s) subunit alpha isoforms short** (Homo sapiens): `Potency 11220.2 nM` [Doc:CHEMBL1201862] — PubChem BioAssay. qHTS for Agonist of gsp, the Etiologic Mutation Responsible for Fibrous Dysplasia/McCune-Albright Syndrome: qHTS. (Class of assay: confirmatory)
- **DNA repair nuclease/redox regulator APEX1** (Homo sapiens): `Potency 37685.8 nM` [Doc:CHEMBL1201862] — PubChem BioAssay. qHTS Assay for Inhibitors of the Human Apurinic/apyrimidinic Endonuclease 1 (APE1).   (Class of assay: confirmatory)
- **PubChem BioAssay (`CID 100105`)**: `570` total assay rows, `4` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `cd38`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.