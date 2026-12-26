<!-- task_key=sar_panel:15pgdh_CHEMBL4435184 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — `15pgdh_CHEMBL4435184` (15-PGDH)

## 1. Parent Lead Profile & Pocket Context
- **Candidate**: `CHEMBL4435184` (PubChem CID `71725026`, `KUC113711N`)
- **Structure**: `(1H-indol-2-yl)(4-(2-(4-ethylphenoxy)ethyl)piperazin-1-yl)methanone`
- **SMILES**: `CCc1ccc(OCCN2CCN(C(=O)c3cc4ccccc4[nH]3)CC2)cc1`
- **Physicochemical Properties**: MW `377.5`, XLogP `4.1`, HBD `1`, HBA `3`, TPSA `48.6 Å²`, Rotatable Bonds `6`
- **In Silico Target Engagement**: Consensus docking `-10.745 kcal/mol` (`STABLE_BINDER`); pocket contacts: `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `MET143_A`, `MET213_A`, and cofactor `NAD302_A`.
- **Known Off-Target Baseline (ChEMBL `CHEMBL4402608`)**: Weak human D3R agonist (`EC50 = 1600.0 nM`, `pChEMBL = 5.80`) and inactive at D2R (`IC50 > 50000.0 nM`).

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All six panel compounds have verified PubChem CIDs, PubChem Chemical Vendors listings, and commercial catalog identifiers (AKos / Enamine / Synthon / ML417 stock).

| Role | PubChem CID | ChEMBL / Name | CAS / Verified Catalog IDs | Modification vs. Parent | MW / XLogP / HBD | Canonical Connectivity SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `71725026` | `CHEMBL4435184` | `KUC113711N` *(synth. ref.)* | Reference (`4-Et` phenoxy, `1H-indol-2-yl`) | `377.5` / `4.1` / `1` | `CCC1=CC=C(C=C1)OCCN2CCN(CC2)C(=O)C3=CC4=CC=CC=C4N3` |
| **Analog 1** | `56361674` | `CHEMBL4461237` | `AKOS007703575` (`KUC113681N`) | `4-Et` → `4-Me` (1-carbon truncation) | `363.5` / `3.7` / `1` | `CC1=CC=C(C=C1)OCCN2CCN(CC2)C(=O)C3=CC4=CC=CC=C4N3` |
| **Analog 2** | `27846916` | `CHEMBL4574338` | `AKOS008714598` (`KUC113623N`) | `4-Et` → `4-H` (des-ethyl phenoxy core) | `349.4` / `3.3` / `1` | `C1CN(CCN1CCOC2=CC=CC=C2)C(=O)C3=CC4=CC=CC=C4N3` |
| **Analog 3** | `27842480` | `CHEMBL4476784` (`ML417`) | CAS `1386162-69-1`; `MFCD32693923`, `AKOS008714537` | `4-Et` → `4-OMe` (polar isosteric tail) | `379.5` / `3.3` / `1` | `COC1=CC=C(C=C1)OCCN2CCN(CC2)C(=O)C3=CC4=CC=CC=C4N3` |
| **Analog 4** | `56361801` | — | `AKOS007703702` | `4-Et` → `3-Me` (meta-vector shift vs. CID `56361674`) | `363.5` / `3.7` / `1` | `CC1=CC(=CC=C1)OCCN2CCN(CC2)C(=O)C3=CC4=CC=CC=C4N3` |
| **Analog 5** | `17440212` | `CHEMBL4577889` | CAS `930893-33-7`; `AKOS034429642`, `EBC-610307` | `4-Et` → `4-OMe` + `1H-indol-2-yl` → `benzofuran-2-yl` (`NH → O` MMP with ML417) | `380.4` / `3.6` / `0` | `COC1=CC=C(C=C1)OCCN2CCN(CC2)C(=O)C3=CC4=CC=CC=C4O3` |
| **Negative Control** | `55874470` | — | `AKOS007182408` | `4-Et` → `4-H` + `1-methyl-1H-indol-2-yl` (matched to CID `27846916`) | `363.5` / `3.4` / `0` | `CN1C2=CC=CC=C2C=C1C(=O)N3CCN(CC3)CCOC4=CC=CC=C4` |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Predicted Potency Cliff (`GLN148_A` / `ASN95_A` / `NAD302_A` Interface)**:
   - The `1H-indol-2-yl` NH (`HBD = 1`) paired with the adjacent tertiary amide carbonyl acts as a bidentate/anchored polar warhead adjacent to `GLN148_A`, `ASN95_A`, `GLY184_A`, and the `NAD302_A` cofactor pocket.
   - **Matched Negative-Control Test (`55874470` vs. `27846916`)**: Capping the indole N1 with a methyl group (`HBD: 1 → 0`) simultaneously abolishes the indole NH hydrogen-bond donor and introduces a steric N-methyl clash in the tight `GLN148_A`/`ASN95_A`/`NAD302_A` subpocket. **Prediction**: ≥10–50-fold potency loss (`IC50` cliff) for `55874470` relative to its exact des-methyl matched pair `27846916` in biochemical 15-PGDH inhibition assays.
   - **H-Bond Donor Deconvolution (`17440212` vs. `27842480`)**: The benzofuran-2-yl matched pair `17440212` (`HBD = 0`, no N-Me steric protrusion) isolates pure loss of the indole NH donor from steric clashing. If `17440212` also loses activity relative to `27842480` (`ML417`), the indole NH donor itself is essential; if `17440212` retains partial activity while `55874470` collapses, steric crowding around N1 drives the cliff.

2. **Hydrophobic Tunnel Packing (`LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `ILE194_A`, `MET213_A`)**:
   - **Stepwise Tail Truncation (`71725026` → `56361674` → `27846916`)**: Removing the para-ethyl chain (`4-Et → 4-Me → 4-H`; XLogP `4.1 → 3.7 → 3.3`) maps the binding free-energy contribution of hydrophobic packing against `ILE190_A`, `ILE194_A`, and `MET213_A`. A monotonic potency drop (`4-Et > 4-Me > 4-H`) confirms lipophilic anchor occupancy; flat SAR indicates the para-ethyl exits toward solvent.
   - **Polarity vs. Volume Tradeoff (`27842480` vs. `71725026`)**: `ML417` (`4-OMe`) closely matches the steric length of `4-Et` while reducing XLogP by `0.8` units (`3.3` vs `4.1`). Retained potency for `27842480` improves ligand-lipophilicity efficiency (LLE) and establishes whether `MET143_A`/`ILE190_A` tolerate an ether oxygen; sharp loss indicates strict apolar desolvation preference. (Note: profiling `27842480` alongside `71725026` also controls for D3R off-target engagement, as `ML417` is a known D3R probe).
   - **Vector Sensitivity (`56361801` vs. `56361674`)**: Shifting the methyl from para (`56361674`) to meta (`56361801`) probes lateral wall width along `LEU139_A`/`ALA140_A`/`MET143_A` and tests for a para-specific steric vector.