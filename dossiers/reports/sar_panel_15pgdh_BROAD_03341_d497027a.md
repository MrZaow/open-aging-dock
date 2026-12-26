<!-- task_key=sar_panel:15pgdh_BROAD_03341 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# SAR Panel & Potency-Cliff Plan: PF-04457845 (`15pgdh_BROAD_03341`) on 15-PGDH

## 1. Hit Summary & Binding-Site Rationale
- **Candidate**: **PF-04457845** (`BROAD_03341`, PubChem CID `24771824`, CAS `1020315-31-4`, Phase 2 FAAH inhibitor; `NCT00981357`, `NCT01618656`, `NCT00836082`, `NCT01092845`, `NCT01665573`; PMID `30528676`)
- **Target**: `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)` (`15pgdh`)
- **In silico profile**: Consensus docking `-10.536 kcal/mol` (`STABLE_BINDER`)
- **Contacting pocket residues**:
  - **Polar patch**: `ASN95_A`, `GLN147_A`, `GLN148_A` — positioned to engage the **urea carbonyl / NH** (`HBD=1`, `TPSA=80.2`) and the adjacent **pyridazin-3-yl** ring nitrogen acceptors (`N2`).
  - **Hydrophobic / subpocket channel**: `LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `ILE210_A` — encloses the rigid `4-(3-aryloxybenzylidene)piperidine` core and the terminal `5-(trifluoromethyl)pyridin-2-yloxy` lipophilic anchor.

Because PF-04457845 is a known covalent FAAH carbamylating agent (`PMID 30528676`), this matched SAR panel uses **6 commercially purchasable analogs** (all verified `Chemical Vendors = True` in PubChem) to test non-covalent 15-PGDH binding determinants, scaffold rigidity, tail occupancy, and polar-contact necessity.

---

## 2. Commercially Purchasable Matched SAR Panel

| Role | Compound / Name | PubChem CID | CAS (Verified) | MW | XLogP | HBD / HBA | TPSA | Key Structural Delta vs PF-04457845 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent Hit** | **PF-04457845** | `24771824` | `1020315-31-4` | 455.4 | 3.3 | 1 / 8 | 80.2 | Reference: pyridazin-3-yl urea + benzylidene `=CH-` + `5-CF3-pyridin-2-yloxy` tail |
| **Analog 1 (Regioisomer)** | `N-pyrazin-2-yl-4-(3-{[5-(trifluoromethyl)pyridin-2-yl]oxy}benzylidene)piperidine-1-carboxamide` (`CHEMBL1651533`) | `24967991` | *N/A* (`BDBM50335378`) | 455.4 | 3.2 | 1 / 8 | 80.2 | **Pyridazin-3-yl -> pyrazin-2-yl** (translocates ortho-N2 to para-N4; exact MW/TPSA match) |
| **Analog 2 (Linker + Head)** | **PF-3845** | `25154867` | `1196109-52-0` | 456.5 | 4.4 | 1 / 7 | 67.4 | **Pyridazin-3-yl -> pyridin-3-yl** (removes N2) + **benzylidene `=CH-` -> saturated `-CH2-`** |
| **Analog 3 (Core + Tail)** | **JNJ-40355003** | `46863664` | `1394894-41-7` | 422.9 | 3.5 | 1 / 4 | 57.7 | **Piperidine-`=CH-` -> piperazine-`-CH2-`**, `pyridin-3-yl`, and **`5-CF3-pyridin-2-yloxy` -> `4-chlorophenoxy`** |
| **Analog 4 (Ortho-Cl + Truncated Tail)** | **JNJ-42165279** | `54576693` | `1346528-50-4` | 410.8 | 2.6 | 1 / 7 | 66.9 | **`4-Cl-pyridin-3-yl`** (ortho-Cl to urea NH) + piperazine-`-CH2-` + compact **`2,2-difluoro-1,3-benzodioxol-5-yl`** tail |
| **Analog 5 (Tail Deletion)** | `4-benzyl-N-pyridin-3-ylpiperidine-1-carboxamide` (`Z166703130`) | `24528639` | *N/A* (`AKOS001223441`) | 295.4 | 2.7 | 1 / 2 | 45.2 | Retains `N-pyridin-3-yl` urea core (`HBD=1`), **deletes entire `5-CF3-pyridin-2-yloxy` tail** |
| **Negative Control (Polar Knockout)** | `(4-Benzylpiperidin-1-yl)-pyridin-3-ylmethanone` | `669081` | `260428-25-9` | 280.4 | 3.0 | **0** / 2 | 33.2 | **Matched amide isostere of Analog 5**: deletes urea `NH` (**`HBD: 1 -> 0`**) and lacks `5-CF3-pyridin-2-yloxy` tail |

### Verified Connectivity SMILES
- **Parent (`24771824`)**: `C1CN(CCC1=CC2=CC(=CC=C2)OC3=NC=C(C=C3)C(F)(F)F)C(=O)NC4=NN=CC=C4`
- **Analog 1 (`24967991`)**: `C1CN(CCC1=CC2=CC(=CC=C2)OC3=NC=C(C=C3)C(F)(F)F)C(=O)NC4=NC=CN=C4`
- **Analog 2 (`25154867`)**: `C1CN(CCC1CC2=CC(=CC=C2)OC3=NC=C(C=C3)C(F)(F)F)C(=O)NC4=CN=CC=C4`
- **Analog 3 (`46863664`)**: `C1CN(CCN1CC2=CC(=CC=C2)OC3=CC=C(C=C3)Cl)C(=O)NC4=CN=CC=C4`
- **Analog 4 (`54576693`)**: `C1CN(CCN1CC2=CC3=C(C=C2)OC(O3)(F)F)C(=O)NC4=C(C=CN=C4)Cl`
- **Analog 5 (`24528639`)**: `C1CN(CCC1CC2=CC=CC=C2)C(=O)NC3=CN=CC=C3`
- **Negative Control (`669081`)**: `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CN=CC=C3`

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Ortho-Diazine Cliff (`ASN95_A`, `GLN147_A`, `GLN148_A`)**:
   - **Hypothesis**: The urea `NH` (`HBD=1`) plus the pyridazine `N2` acceptor in PF-04457845 form a bidentate or water-mediated H-bond/electrostatic network with `ASN95_A / GLN147_A / GLN148_A` (and pre-organize the coplanar aryl-urea conformation).
   - **Experimental readout**:
     - If `N2` directly contacts `ASN95_A` or `GLN147_A/GLN148_A`, **Analog 1 (`24967991`, pyrazin-2-yl)** and **Analog 2 (`25154867`, PF-3845)** will show a **≥5–20-fold IC50 loss** despite identical or nearly identical lipophilicity and tail geometry.
     - **Analog 4 (`54576693`, JNJ-42165279)** introduces an ortho-`4-Cl` next to the urea `NH`, sterically twisting the aryl-urea plane and probing whether coplanarity near `ASN95_A/GLN147_A` is strictly enforced.
     - **Negative Control (`669081`, CAS `260428-25-9`)** deletes the urea `NH` (`HBD=0`) on top of tail truncation, predicting **complete loss of 15-PGDH inhibition** (`IC50 > 50 uM` vs Analog 5 `24528639` and Parent `24771824`).

2. **Conformational Pre-Organization & Hydrophobic Subpocket Cliff (`LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `ILE210_A`)**:
   - **Hypothesis**: The rigid `sp2` benzylidene (`=CH-`) in PF-04457845 locks the `3-aryloxybenzyl` vector into the hydrophobic `LEU139/ALA140/MET143/ILE190/LEU191/ILE194/ILE210` channel, while the `5-(trifluoromethyl)pyridin-2-yloxy` ring fills the deep `ILE190/ILE194/ILE210` lipophilic terminus.
   - **Experimental readout**:
     - Comparing **Analog 1 (`24967991`, `=CH-`)** vs **Analog 2 (`25154867`, `-CH2-`)** separates the entropic penalty of saturating the exocyclic double bond from diazine HBA geometry.
     - Comparing **Analog 3 (`46863664`, `4-chlorophenoxy`)** vs **Analog 2 (`25154867`, `5-CF3-pyridin-2-yloxy`)** tests whether the distal pyridine `N` and `-CF3` dipole confer specific affinity beyond generic lipophilic bulk (`XLogP 3.5 vs 4.4`).
     - Comparing **Analog 5 (`24528639`)** vs **Analog 2 (`25154867`)** isolates the quantitative `ΔΔG` contribution of the entire `5-CF3-pyridin-2-yloxy` tail; a **>50-fold drop** in Analog 5 confirms deep-pocket hydrophobic anchoring is essential for the `-10.536 kcal/mol` score.

3. **Suggested Assay Cascade (15-PGDH)**:
   - Run a **10-point dose-response biochemical 15-PGDH enzymatic assay** (NAD+ reduction / NADH fluorescence or coupled diaphorase-resazurin readout) ± pre-incubation time-dependence (0 vs 60 min) to rule in/out slow covalent carbamylation, followed by **DSF/TSA (`ΔTm`)** against **PF-04457845 (`24771824`)** and the **6-compound panel** above.