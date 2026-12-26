<!-- task_key=sar_panel:15pgdh_CHEMBL14698 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `15pgdh_CHEMBL14698` (`CHEMBL14698` / PubChem CID `54681279`)

### 1. Parent Profile & Binding-Pocket Rationale
- **Target**: 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`)
- **Parent**: `CHEMBL14698` (PubChem CID `54681279`, `3-Benzylsulfanyl-4-hydroxy-6-o-tolyl-pyran-2-one`; MW `324.4`, XLogP `4.4`, HBD `1`, HBA `4`, RotBonds `4`; prior HIV-1 protease activity `IC50 = 14,160 nM`, `pChEMBL = 4.85` on `CHEMBL243` from `CHEMBL1149949`)
- **Docking / MD**: Consensus score `-10.171 kcal/mol`, `STABLE_BINDER`
- **Pocket Architecture**: The acidic 4-hydroxy-2-pyrone core (`C4-OH` / `C2=O`) anchors the polar catalytic/cofactor interface near **`GLN148_A`**, **`GLY184_A`**, and **`NAD302_A`**, while the two flanking hydrophobic substituents—the C6 *o*-tolyl ring and the C3 benzylthio (`-SCH2Ph`) arm—pack into the surrounding lipophilic channel formed by **`LEU139_A`**, **`ALA140_A`**, **`MET143_A`**, **`ILE190_A`**, **`LEU191_A`**, **`ILE194_A`**, and **`ILE210_A`**.

> **Catalog Availability Note**: Exact non-benzannulated 3-(benzylsulfanyl)-4-hydroxy-6-aryl-2-pyrones from `CHEMBL1149949` (e.g., des-methyl `CID 54689059`, *p*-tolyl `CID 54681193`, *m*-Cl `CID 54681222`) currently show **0 Chemical Vendors** in PubChem PUG-View. Accordingly, the 5+1 purchase panel below selects **PubChem-vendor-verified** (`Chemical Vendors` present) 4-hydroxy-2-pyrone and benzannulated 4-hydroxycoumarin matched pairs, reserving custom synthesis of `3-(benzylsulfanyl)-2-pyrones` for hit follow-up.

---

### 2. Matched SAR Panel (5 Purchasable Close Analogs + 1 Negative Control)

| Role | Compound Name | PubChem CID | CAS | MW | XLogP | HBD / HBA | Structural Change vs Parent (`CID 54681279`) | SMILES (Canonical) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent** | `3-Benzylsulfanyl-4-hydroxy-6-o-tolyl-pyran-2-one` (`CHEMBL14698`) | `54681279` | — | 324.4 | 4.4 | 1 / 4 | Reference 4-OH-2-pyrone | `CC1=CC=CC=C1C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O` |
| **Analog 1** | `4-hydroxy-3-(phenylsulfanyl)-2H-chromen-2-one` | `54684644` | — | 270.3 | 3.6 | 1 / 4 | C5–C6 benzannulation (coumarin hop) + `-SCH2Ph -> -SPh` | `C1=CC=C(C=C1)SC2=C(C3=CC=CC=C3OC2=O)O` |
| **Analog 2** | `4-Hydroxy-3-benzylcoumarin` | `54686112` | `15074-18-7` | 252.26 | 2.7 | 1 / 3 | C5–C6 benzannulation + `-S- -> -CH2-` linker swap (`-CH2Ph`) | `C1=CC=C(C=C1)CC2=C(C3=CC=CC=C3OC2=O)O` |
| **Analog 3** | `Phenprocoumon` | `54680692` | `435-97-2` | 280.3 | 3.6 | 1 / 3 | Branched C3 `1-phenylpropyl` on 4-OH-coumarin core | `CCC(C1=CC=CC=C1)C2=C(C3=CC=CC=C3OC2=O)O` |
| **Analog 4** | `4-Hydroxy-6-phenyl-2H-pyran-2-one` | `54695630` | `5526-38-5` | 188.18 | 1.8 | 1 / 3 | Core fragment: removes C3 `-SCH2Ph` & C6 *o*-Me | `C1=CC=C(C=C1)C2=CC(=CC(=O)O2)O` |
| **Analog 5** | `6-(4-Chlorophenyl)-4-hydroxy-2H-pyran-2-one` | `54690215` | — | 222.62 | 2.4 | 1 / 3 | Matched pair to Analog 4 with *para*-Cl on C6 phenyl | `C1=CC(=CC=C1C2=CC(=CC(=O)O2)O)Cl` |
| **Negative Control** | `4-Methoxy-6-phenylpyran-2-one` | `249888` | `4225-45-0` | 202.21 | 2.1 | 0 / 3 | **O-methylated `C4-OH -> C4-OMe`** (blocks polar HBD/enol) + C3 truncation | `COC1=CC(=O)OC(=C1)C2=CC=CC=C2` |

*All 6 panel compounds (`54684644`, `54686112`, `54680692`, `54695630`, `54690215`, `249888`) have active `Chemical Vendors` records verified in PubChem PUG-View.*

---

### 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar-Anchor Cliff (`C4-OH -> C4-OMe`, Analog 4 vs Negative Control `CID 249888`)**:
   - **Hypothesis**: The enolic `C4-OH` (`HBD = 1`, acidic enolate) forms an indispensable H-bond/electrostatic bridge with **`GLN148_A`** and/or the **`NAD302_A`** nicotinamide-ribose region.
   - **Prediction**: O-methylation (`CID 249888`, `HBD = 0`) abolishes `C4-OH` H-bond donation and enol ionization while introducing a methyl steric clash at the polar anchor, producing a **>=10-fold potency cliff** (complete loss of sub-100 uM 15-PGDH inhibition relative to active 4-OH analogs).
2. **C3 Lipophilic Anchor & Thioether Linker Cliff (Analogs 1–3 vs Analog 4 `CID 54695630`)**:
   - **Hypothesis**: Deleting the C3 `-SCH2Ph` arm (`CID 54695630`, MW `188.18`) vacates the **`ILE190_A` / `LEU191_A` / `ILE194_A` / `ILE210_A`** hydrophobic subpocket, causing a sharp affinity drop (weak mM fragment-level activity only) compared with C3-aryl/benzyl-substituted warheads (`CID 54684644`, `CID 54686112`, `CID 54680692`).
   - **Prediction**: Comparing **`CID 54684644` (`-SPh`)** vs **`CID 54686112` (`-CH2Ph`)** isolates whether the sulfur atom's lone-pair polarizability/bond angle (~99 deg C–S–C) or the 1-carbon methylene spacer dominates C3 pocket complementarity, while **`CID 54680692` (Phenprocoumon)** tests whether α-ethyl branching can gain extra van der Waals contacts with `ILE194_A`/`ILE210_A` or encounters steric crowding.
3. **C6 Aryl Electronics & *para*-Cl Subpocket Probe (Analog 5 `CID 54690215` vs Analog 4 `CID 54695630`)**:
   - **Hypothesis**: In the **`LEU139_A` / `ALA140_A` / `MET143_A`** subpocket, a *para*-chloro substituent (`CID 54690215`) enhances hydrophobic surface burial and lowers the 4-OH `pKa` inductively without rotating the C6 aryl ring out of plane (unlike *ortho*-methyl in `CHEMBL14698`).
   - **Prediction**: If `CID 54690215` outperforms `CID 54695630` by >=2–3-fold in the biochemical assay, it validates a productive *para*-halo vector for follow-up synthesis on the full 3-benzylthio core (e.g., `6-(4-chlorophenyl)-3-(benzylsulfanyl)-4-hydroxy-2H-pyran-2-one` or *meta*-Cl `CHEMBL14759` / `CID 54681222`).

---

### 4. Recommended Assay & Decision Gate
- **Assay**: Recombinant human 15-PGDH `NAD(+)`-coupled enzymatic assay (10-point dose-response up to `100 uM`, `n=2` technical replicates) benchmarking `CID 54684644`, `CID 54686112`, `CID 54680692`, `CID 54695630`, `CID 54690215`, and negative control `CID 249888`.
- **Go/No-Go Criterion**: Advance to custom synthesis of exact 3-(benzylsulfanyl)-6-aryl-4-hydroxy-2-pyrones (`CID 54681279` / `CID 54689059` / `CID 54681222`) only if at least one C3-substituted 4-OH analog shows `IC50 <= 25 uM` **and** `>=5-fold` selectivity over negative control `CID 249888`.