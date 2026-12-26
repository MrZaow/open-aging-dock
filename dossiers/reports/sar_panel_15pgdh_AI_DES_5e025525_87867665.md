<!-- task_key=sar_panel:15pgdh_AI_DES_5e025525 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## SAR Follow-Up Panel: `PIP-AMIDE-ACID` (`15pgdh_AI_DES_5e025525`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**Parent Lead:** `PIP-AMIDE-ACID` (`N#Cc1cccc(C2CCCN(C(=O)Cc3ccc(C(=O)O)cc3)C2)c1`, Consensus: `-10.959 kcal/mol`, MD: `STABLE_BINDER`; novel AI design — not indexed in PubChem)  
**Key Pocket Environment:** `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET213_A`, `NAD302_A`

---

### 1. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

All panel compounds were verified in PubChem with active commercial vendor listings (`Chemical Vendors` present in PubChem PUG-View; AKos / screening catalog IDs noted where indexed).

| Role | PubChem CID | Catalog / CAS | Canonical / Connectivity SMILES | MW | XLogP | TPSA (Å²) | Matched Structural Transformation vs. Parent |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Parent (Ref)** | *Not in PubChem* | — | `N#Cc1cccc(C2CCCN(C(=O)Cc3ccc(C(=O)O)cc3)C2)c1` | ~348.4 | — | — | 3-(3-cyanophenyl)piperidine + 4-(carboxymethyl)benzoyl amide |
| **Analog 1** | **121860876** | `AKOS026971568` *(CAS N/A in PubChem)* | `C1CN(CCC1C2=CC=CC=C2)C(=O)CC3=CC=C(C=C3)C(=O)O` | 323.4 | 3.1 | 57.6 | **Des-cyano + 3→4 piperidine shift**: keeps exact 4-(2-oxoethyl)benzoic acid warhead; probes 3-CN dipole & C3 vector |
| **Analog 2** | **119180139** | `AKOS025478969` *(CAS N/A in PubChem)* | `C1CN(CCC1C2=CC=CC=C2)C(=O)C3=CC=C(C=C3)C(=O)O` | 309.4 | 3.1 | 57.6 | **Linker contraction (`-CH2-` deletion)**: phenylacetyl → benzoyl; shortens acid reach by ~1.5 Å |
| **Analog 3** | **120225710** | `AKOS026159827` *(CAS N/A in PubChem)* | `C1CN(CCC1C2=CC=CC=C2)C(=O)CC3=CC(=CC=C3)C(=O)O` | 323.4 | 3.1 | 57.6 | **Para → meta carboxylate shift** on phenylacetyl ring (matched pair to CID 121860876) |
| **Analog 4** | **120094621** | `AKOS026069872` / `SCHEMBL26315228` | `C1CN(CCC1C2=CC=CC=C2)C(=O)C3=CC(=CC=C3)C(=O)O` | 309.4 | 3.1 | 57.6 | **Linker contraction + meta-acid**: completes 2×2 spacer × acid-vector matrix |
| **Analog 5** | **72850223** | PubChem Vendor-listed (`3-{1-[(2,5-difluorophenyl)acetyl]piperidin-3-yl}benzoic acid`) | `C1CC(CN(C1)C(=O)CC2=C(C=CC(=C2)F)F)C3=CC(=CC=C3)C(=O)O` | 359.4 | 3.3 | 57.6 | **C3-piperidine preserved + swapped acid/aryl ends**: places `-COOH` on 3-phenyl ring & 2,5-diF-PhAc on amide |
| **Negative Control** | **39580179** | PubChem Vendor-listed (methyl 4-(4-phenylpiperidine-1-carbonyl)benzoate) | `COC(=O)C1=CC=C(C=C1)C(=O)N2CCC(CC2)C3=CC=CC=C3` | 323.4 | 3.5 | 46.6 | **Acid → methyl ester knockout** (matched pair to CID 119180139): eliminates HBD (`1→0`) & anionic charge; adds `-OMe` clash |

*(Optional secondary C3-arylpiperidine comparator with CAS: **CID 18448495**, CAS `702682-98-2` / `DB-218635`, `4-[1-(4-isopropylbenzoyl)piperidin-3-yl]-2-methylbenzoic acid`, MW 365.5, XLogP 4.6, TPSA 57.6 Å².)*

---

### 2. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Negative-Control Cliff (`CID 39580179` vs. `CID 119180139`):**  
   `PIP-AMIDE-ACID` carries a *para*-phenylacetyl carboxylate anchored toward the polar / cofactor-proximal region (`GLN148_A`, `ASN95_A`, `GLY184_A`, `NAD302_A`), while the tertiary amide and 3-cyanophenylpiperidine pack against the hydrophobic channel (`LEU139_A`, `ALA140_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`). Esterifying the carboxylate (`CID 119180139` → `CID 39580179`) removes the anionic H-bond donor/acceptor pair (`HBD: 1 → 0`, `TPSA: 57.6 → 46.6 Å²`) and introduces a methyl substituent predicted to sterically clash near `GLN148_A` / `NAD302_A`. **Testable prediction:** `CID 39580179` will show a **≥10–50-fold potency loss** (or complete loss of `15-PGDH` inhibition at 10 µM) relative to its matched free-acid pair `CID 119180139`.

2. **Spacer Length & Carboxylate Vector Cliff (2×2 Matrix: `CID 121860876`, `119180139`, `120225710`, `120094621`):**  
   - **Methylene spacer (`121860876` vs. `119180139`):** Deleting the benzylic `-CH2-` contracts the distance between the amide carbonyl and carboxylate by ~1.5 Å and conjugates the benzoyl ring with the amide. If `PIP-AMIDE-ACID` relies on the tetrahedral `sp3` methylene kink to simultaneously engage `ASN95_A`/`GLN148_A` and `NAD302_A`, `119180139` will suffer a steep potency cliff relative to `121860876`.  
   - **Regiochemistry (*para* vs. *meta*, `121860876` vs. `120225710`):** Rotating the carboxylate from *para* to *meta* alters the H-bond vector by ~60°, directly diagnosing the directional tolerance of the `GLN148_A`/`ASN95_A` anchor.

3. **3-Cyanophenyl Dipole & Scaffold Orientation (`PIP-AMIDE-ACID` vs. `CID 121860876` & `CID 72850223`):**  
   Comparing parent `PIP-AMIDE-ACID` against des-cyano 4-isomer `CID 121860876` isolates the energetic contribution of the C3-piperidine geometry and *meta*-nitrile (`-C#N`) in the `LEU139_A`/`ILE190_A`/`ILE194_A`/`MET213_A` subpocket. Finally, `CID 72850223` flips the carboxylate onto the C3-aryl ring and places a lipophilic 2,5-difluorophenylacetyl group on the amide nitrogen—testing whether 15-PGDH permits an inverted binding mode or enforces strict asymmetry between the acyl and piperidine-aryl ends.