<!-- task_key=sar_panel:15pgdh_CHEMBL14342 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — `15pgdh_CHEMBL14342` (`CHEMBL14342`)

## 1. Candidate Anchor & Pocket Context
- **Target**: 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`)
- **Parent Candidate**: `CHEMBL14342` | PubChem **CID `54720011`** | `3-(2,3-dihydro-1,4-benzodioxin-6-ylmethylsulfanyl)-4-hydroxy-6-phenyl-2H-pyran-2-one`
- **SMILES**: `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccc2c(c1)OCCO2` (Canonical: `C1COC2=C(O1)C=CC(=C2)CSC3=C(C=C(OC3=O)C4=CC=CC=C4)O`)
- **Properties**: MW `368.4` | XLogP `3.7` | HBD `1` | HBA `6` | TPSA `90.3 Å²` | RotB `4`
- **In Silico Docking / MD**: Consensus `-10.306 kcal/mol` (`STABLE_BINDER`)
- **15-PGDH Contact Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- **Public Bioactivity & Sourcing Note**: In ChEMBL, `CHEMBL14342` has a single HIV-1 protease record (`IC50 = 3420.0 nM`, `pChEMBL = 5.47`, `CHEMBL1149949`) alongside close literature analogs `CHEMBL14578` (`CID 54711484`, `790.0 nM`), `CHEMBL14930` (`CID 54689059`, `1700.0 nM`), and `CHEMBL277060` (`CID 54681179`, `490.0 nM`). Because `CID 54720011` and those direct 3-benzylthio-6-phenylpyrones currently lack active PubChem `Chemical Vendors` listings (`CV=False`), all 5 SAR analogs and the negative control below were verified as commercially purchasable (`Chemical Vendors` present in PubChem PUG-View, `CV=True`).

---

## 2. Matched SAR Panel (5 Purchasable Analogs + 1 Negative Control)

| Role | PubChem CID | CAS | Compound Name | Canonical SMILES | MW / XLogP | HBD / TPSA (Å²) | Structural Delta & SAR Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent Anchor** | `54720011` (`CHEMBL14342`) | — | 3-(2,3-Dihydro-1,4-benzodioxin-6-ylmethylsulfanyl)-4-hydroxy-6-phenyl-2H-pyran-2-one | `C1COC2=C(O1)C=CC(=C2)CSC3=C(C=C(OC3=O)C4=CC=CC=C4)O` | `368.4` / `3.7` | `1` / `90.3` | Reference `-10.306 kcal/mol` (`STABLE_BINDER`) |
| **Analog 1** (C3 rigid carbonyl swap) | **`135447422`** | `14895-21-7` | 3-Benzoyl-4-hydroxy-6-phenyl-2H-pyran-2-one | `C1=CC=C(C=C1)C2=CC(=C(C(=O)O2)C(=O)C3=CC=CC=C3)O` | `292.3` / `3.9` | `1` / `63.6` | Replaces C3 `-SCH2-(benzodioxan)` with rigid `-C(=O)Ph`; probes C3 thioether hinge & benzodioxane HBA loss |
| **Analog 2** (C3-H core fragment) | **`54695630`** | `5526-38-5` | 4-Hydroxy-6-phenyl-2H-pyran-2-one | `C1=CC=C(C=C1)C2=CC(=CC(=O)O2)O` | `188.18` / `1.8` | `1` / `46.5` | Deletes entire C3 `-SCH2-(benzodioxan)` arm; isolates core pyrone + C6-Ph binding energy & LE |
| **Analog 3** (C6-Ph → Me truncation) | **`54694326`** | — | 4-Hydroxy-6-methyl-3-(phenylsulfanyl)-2H-pyran-2-one | `CC1=CC(=C(C(=O)O1)SC2=CC=CC=C2)O` | `234.27` / `2.8` | `1` / `71.8` | Retains 4-OH-3-(arylthio)-2-pyrone; replaces C6-Ph with Me & removes `-CH2-`/dioxane to test C6-Ph necessity |
| **Analog 4** (Benzannulated scaffold hop) | **`54684644`** | — | 4-Hydroxy-3-(phenylsulfanyl)-2H-chromen-2-one | `C1=CC=C(C=C1)SC2=C(C3=CC=CC=C3OC2=O)O` | `270.3` / `3.6` | `1` / `71.8` | Fuses C6-Ph onto C5–C6 (4-hydroxycoumarin) keeping C3 `-SPh`; probes coplanar rigidification vs free C6-Ph twist |
| **Analog 5** (4-Cl hydrophobic vector) | **`54694327`** | `247237-62-3` | 3-[(4-Chlorophenyl)sulfanyl]-4-hydroxy-2H-chromen-2-one | `C1=CC=C2C(=C1)C(=C(C(=O)O2)SC3=CC=C(C=C3)Cl)O` | `304.7` / `4.2` | `1` / `71.8` | Matched pair to `54684644` adding *para*-Cl on C3-S-phenyl to probe `MET143_A`/`ILE190_A`/`LEU191_A` pocket |
| **Negative Control** (`4-OH → 4-OMe` block) | **`4327588`** | — | 3-Benzyl-4-methoxy-2H-chromen-2-one | `COC1=C(C(=O)OC2=CC=CC=C21)CC3=CC=CC=C3` | `266.29` / `3.5` | `0` / `35.5` | Retains C3-benzyl + lactone `C=O`, caps `4-OH` as `4-OMe` (`HBD 1→0`), blocking polar anchor & clashing at C4-O |

*(Optional core-matched fragment negative control: PubChem **CID `249888`**, CAS `4225-45-0`, `4-methoxy-6-phenyl-2H-pyran-2-one`, `COC1=CC(=O)OC(=C1)C2=CC=CC=C2`, MW `202.21`, XLogP `2.1`, HBD `0`, TPSA `35.5 Å²`, `CV=True` — direct `4-OH → 4-OMe` pair for Analog 2 `CID 54695630`.)*

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & `4-OH → 4-OMe` Potency Cliff (Testable via `CID 4327588` and `CID 249888`)**:
   - The 4-hydroxy-2-pyrone enol (`4-OH`, acidic vinylogous carboxylic acid motif) + C2-carbonyl in `CHEMBL14342` acts as the mimetic headgroup anchoring against `GLN148_A` and the `NAD302_A` cofactor cleft (adjacent to `PRO183_A`–`GLY184_A`–`PHE185_A`).
   - **Prediction**: O-methylation (`CID 4327588`, `HBD = 0`, `TPSA = 35.5 Å²`) eliminates both the H-bond donor and negative-charge/oxyanion character while adding a methyl steric clash at the C4-O vector. Expect a **>=100-fold potency cliff (`IC50` shift > 2 log units, `ΔΔG > +2.7 kcal/mol`)** relative to active `4-OH` analogs (`54684644`, `54694327`, `135447422`), confirming target-specific polar anchoring rather than non-specific hydrophobic binding.

2. **C3-Thioether Reach vs. C6-Phenyl Pi/Hydrophobic Contact (`CID 135447422`, `54695630`, `54694326`, `54684644`, `54694327`)**:
   - **Core vs. Tail Decomposition (`54695630` vs `135447422`)**: If `CID 54695630` (MW `188.18`) retains measurable inhibition (`LE >= 0.35`), the 4-hydroxy-6-phenyl-2-pyrone headgroup drives core recognition (`ALA140_A`, `GLN148_A`, `NAD302_A`), whereas a steep >10-fold gain from `54695630` → `135447422` (`3-benzoyl`) or `54684644`/`54694327` (`3-arylthio`) proves productive engagement of the hydrophobic channel (`LEU139_A`, `MET143_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`).
   - **Note on Intramolecular H-Bonding (`135447422`)**: The `3-benzoyl` carbonyl in `135447422` can form an intramolecular 6-membered H-bond with `4-OH`; if `135447422` loses potency relative to `3-arylthio` analogs (`54684644`, `54694327`), it indicates the `4-OH` must remain solvent/receptor-exposed rather than internally chelated.
   - **C6-Phenyl Requirement (`54694326` vs `54684644` / `54694327`)**: Loss of potency upon C6-Ph → Me truncation (`CID 54694326`) directly tests whether an aromatic ring at C5–C6 is required for `PHE185_A`/`LEU139_A` hydrophobic/pi contacts, while `54684644` → `54694327` (*para*-Cl) tests halogen-bond / lipophilic subpocket expansion toward `ILE190_A`/`LEU191_A`.

3. **Recommended Experimental Validation Plan**:
   - Screen all 6 purchasable compounds (`135447422`, `54695630`, `54694326`, `54684644`, `54694327`, negative control `4327588`; optionally `249888`) in a 10-point `15-PGDH` enzymatic NADH-fluorescence assay (`PGE2` + `NAD+`) with `TDT`/`SW033291` positive control.
   - **Go/No-Go Gate**: Advance the 4-hydroxy-2-pyrone series to custom resynthesis of `CHEMBL14342` (`54720011`) and `CHEMBL277060` (`54681179`) if at least one `4-OH` analog shows `IC50 <= 10 µM` AND `>=10-fold` selectivity over the `4-OMe` negative control `CID 4327588`.