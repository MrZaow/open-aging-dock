<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL106969 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL106969` (CHEMBL106969)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `SWJSKHQZLJYDSG-UHFFFAOYSA-N` | **PubChem CID**: `5189624`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `295.43` Da | **ALogP**: `3.67` | **TPSA**: `23.47` A2
- **HBD / HBA / RotB**: `1 / 2 / 5` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.9094`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Glutamate NMDA receptor` (`CHEMBL1907608`, Rattus norvegicus): `IC50 = 5000.0 nM`, pChEMBL=5.30 — N-methyl-D-aspartate glutamate receptor antagonistic activity in cell culture(CC)model (PMID:1681106)
  - `Adrenergic receptor alpha-1` (`CHEMBL1907610`, Rattus norvegicus): `IC50 = 2133.0 nM`, pChEMBL=5.67 — Binding affinity against alpha-1 adrenergic receptor (PMID:1681106)
  - `ADMET` (`CHEMBL612558`, N/A): `TI = 0.43 ` — Therapeutic index is the ratio of IC50 value for Alpha-1 adrenergic receptor to that for NMDA. (PMID:1681106)
  - `Unchecked` (`CHEMBL612545`, N/A): `Potency = 6513.1 nM`, pChEMBL=5.19 — PUBCHEM_BIOASSAY: qHTS Assay for Lipid Storage Modulators in Drosophila S3 Cells. (Class of assay: confirmatory)  (CHEMBL1201862)
  - `Menin/Histone-lysine N-methyltransferase MLL` (`CHEMBL2093861`, Homo sapiens): `Potency = 22387.2 nM`, pChEMBL=4.65 — PUBCHEM_BIOASSAY: qHTS Assay for Inhibitors Targeting the Menin-MLL Interaction in MLL Related Leukemias: Competition With Texas Red Labeled MLL-derived Mutant Peptide. (Class of assay: confirmatory)  (CHEMBL1201862)
  - `Lysosomal acid glucosylceramidase` (`CHEMBL2179`, Homo sapiens): `Potency = 25118.9 nM` — PUBCHEM_BIOASSAY: qHTS Assay for Inhibitors and Activators of N370S glucocerebrosidase as a Potential Chaperone Treatment of Gaucher Disease. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID1473, AID2293, AID2577, AID2578, AID2587, AID2588, AID2589, AID2590, AID2592, AID2593, AID2595, AID2596, AID2597, AID2613, AID2671, AID488845] (CHEMBL1201862)
  - `Plasmodium falciparum` (`CHEMBL364`, Plasmodium falciparum): `Potency = 9285.0 nM` — PUBCHEM_BIOASSAY: Primary qHTS for delayed death inhibitors of the malarial parasite plastid, 96 hour incubation. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID488745, AID488752, AID488774, AID504848, AID504850] (CHEMBL1201862)
  - `Chromobox protein homolog 1` (`CHEMBL1741193`, Homo sapiens): `Potency = 112201.8 nM` — PUBCHEM_BIOASSAY: HTS for Inhibitors of HP1-beta Chromodomain Interactions with Methylated Histone Tails. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID488962] (CHEMBL1201862)
  - `Unchecked` (`CHEMBL612545`, N/A): `Potency = 2511.9 nM` — PUBCHEM_BIOASSAY: qHTS for Inhibitors of Cell Surface uPA Generation. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID493178] (CHEMBL1201862)
  - `Plasmodium falciparum` (`CHEMBL364`, Plasmodium falciparum): `Potency = 2936.2 nM` — PUBCHEM_BIOASSAY: Primary qHTS for delayed death inhibitors of the malarial parasite plastid, 48 hour incubation. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID488752, AID488774, AID504848, AID504850] (CHEMBL1201862)
  - `Unchecked` (`CHEMBL612545`, N/A): `Potency = 15848.9 nM` — PubChem BioAssay. qHTS of GLP-1 Receptor Inverse Agonists: Cytotox Screen. (Class of assay: confirmatory)  (CHEMBL1201862)
  - `DNA repair nuclease/redox regulator APEX1` (`CHEMBL5619`, Homo sapiens): `Potency = 211.9 nM` — PubChem BioAssay. qHTS Assay for Inhibitors of the Human Apurinic/apyrimidinic Endonuclease 1 (APE1).   (Class of assay: confirmatory)  (CHEMBL1201862)

#### 4. Exposure Assessment & Next Steps
Preclinical ifenprodil analog (`CHEMBL106969`, `CID:5189624`, `WAY-631650`, CAS `136089-88-8`) with 0 human PK/trials (`ClinicalTrials=0`, `OpenFDA=0`). Despite high QED (`0.9094`, Ro5=0, MW 295.43, ALogP 3.67, TPSA 23.47 A2, 0 PAINS/Brenk/ChEMBL alerts), ChEMBL documents potent sub-micromolar inhibition of human DNA repair nuclease/redox regulator `APEX1` (`CHEMBL5619`, confirmatory PubChem BioAssay `CHEMBL1614211`, `Potency = 211.9 nM`), posing a DNA base-excision repair liability. In `PMID:1681106` (1991), it also binds rat alpha-1 adrenergic receptor (`IC50 = 2133.0 nM`, `pChEMBL = 5.67`) more potently than rat NMDA receptor (`IC50 = 5000.0 nM`, `TI = 0.43`), and shows promiscuous confirmatory activity across 8 additional PubChem qHTS screens (`2511.9-112201.8 nM`, including a Cytotox Screen at `15848.9 nM`).

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — deprioritize unless orthogonal validation rules out APEX1 DNA-repair inhibition, qHTS promiscuity, alpha-1 cardiovascular liability, and unscreened hERG block (basic N-benzylpiperidine, TPSA 23.47 A2).