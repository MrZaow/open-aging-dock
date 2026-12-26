<!-- task_key=sar_panel:15pgdh_BROAD_03431 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## SAR Panel Overview: Picotamide (`15pgdh_BROAD_03431`) vs. 15-PGDH

**Parent Hit:** **Picotamide** (`4-methoxy-1-N,3-N-bis(pyridin-3-ylmethyl)benzene-1,3-dicarboxamide`; PubChem **CID 4814**; CAS **32828-81-2** [anhydrous] / **80530-63-8** [monohydrate]; **CHEMBL1257015**; `COc1ccc(C(=O)NCc2cccnc2)cc1C(=O)NCc1cccnc1`).  
**Profile:** Launched dual $\text{TXA}_2$ synthase inhibitor / TP receptor antagonist (PMIDs `32819249`, `26274912`, `10367219`, `9818786`; analog precedent `2NTX-99` in PMID `16399881`).  
**15-PGDH Docking Context:** Consensus score **$-9.861\text{ kcal/mol}$**; pocket contacts span catalytic **SER138_A** and **GLN148_A**, cofactor **NAD302_A**, lid-hinge **PHE185_A** (with **PRO183_A**, **GLY184_A**), and the hydrophobic channel (**LEU139_A**, **ILE190_A**, **LEU191_A**, **MET213_A**).

---

## Matched Commercial SAR Panel & Negative Control

| Role | Compound Name (IUPAC) | PubChem CID | CAS / Catalog IDs | ChEMBL ID | MW / XLogP / TPSA | Structural Perturbation vs. Picotamide |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | 4-methoxy-1-*N*,3-*N*-bis(pyridin-3-ylmethyl)benzene-1,3-dicarboxamide (**picotamide**) | **4814** | CAS `32828-81-2` | `CHEMBL1257015` | 376.4 / 1.3 / 93.2 Å² | Reference (`-9.861 kcal/mol`) |
| **Analog 1** (Core 4-OMe deletion) | 1-*N*,3-*N*-bis(pyridin-3-ylmethyl)benzene-1,3-dicarboxamide | **669082** | `ZINC29583`, `MFCD01137666`, `HMS1689O15` | — | 346.4 / 1.3 / 84.0 Å² | Deletes `4-OCH3` (`-OMe` → `-H`); removes ortho `OMe···HN` conformational lock |
| **Analog 2** (Core heterocycle switch) | 2-*N*,6-*N*-bis(pyridin-3-ylmethyl)pyridine-2,6-dicarboxamide | **4524554** | CAS `547725-01-9`, `ZINC5936574`, `STK483438`, `MFCD03399321` | `CHEMBL5021022` | 347.4 / 0.9 / 96.9 Å² | Swaps `4-OMe-phenylene` for `pyridine-2,6-diyl`; preserves bifurcated NH pre-organization, reduces ring $\pi$-basicity |
| **Analog 3** (Core electronics / polar) | 5-nitro-1-*N*,3-*N*-bis(pyridin-3-ylmethyl)benzene-1,3-dicarboxamide | **3126523** | CAS `332116-32-2`, `ZINC4135499` | `CHEMBL2142742` | 391.4 / 1.2 / 130.0 Å² | Swaps `4-OMe` for EWG `5-NO2` on symmetrical isophthalamide core |
| **Analog 4** (Mono-arm truncation) | 3,4-dimethoxy-*N*-(pyridin-3-ylmethyl)benzamide | **597002** | CAS `86425-46-9`, `ZINC49371`, `Cambridge 5334755` | `CHEMBL1446220` | 272.3 / 1.6 / 60.5 Å² | Truncates C3 `(pyridin-3-ylmethyl)carbamoyl` arm to `3-OMe`; retains one 3-picolylamide |
| **Analog 5** (Minimal mono-arm) | 4-methoxy-*N*-(pyridin-3-ylmethyl)benzamide | **687164** | CAS `86425-33-4`, `ZINC54997`, `MLS000525471` | `CHEMBL1500207` | 242.3 / 1.6 / 51.2 Å² | Deletes entire C3 substituent (`-C(=O)NHCH2Py` → `-H`); minimal single-arm probe |
| **Negative Control** (Polar ablation) | 1-*N*,3-*N*-dibenzyl-4-methoxybenzene-1,3-dicarboxamide *(commercial backup: 1-N,3-N-dibenzylbenzene-1,3-dicarboxamide, CID **743410**, `ZINC183229`, `MFCD01213045`)* | **22248617** | `SCHEMBL5338148` | `CHEMBL2158388` | 374.4 / 3.4 / 67.4 Å² | **Matched $2\times(\text{N}\to\text{CH})$ ablation**: deletes both terminal pyridine N acceptors while keeping core, amides, and steric footprint |

### Verified SMILES (Parent, ChEMBL Analogs, and Negative Control)
- **Picotamide (`CID 4814`):** `COc1ccc(C(=O)NCc2cccnc2)cc1C(=O)NCc1cccnc1`
- **Analog 2 (`CID 4524554` / `CHEMBL5021022`):** `O=C(NCc1cccnc1)c1cccc(C(=O)NCc2cccnc2)n1`
- **Analog 3 (`CID 3126523` / `CHEMBL2142742`):** `O=C(NCc1cccnc1)c1cc(C(=O)NCc2cccnc2)cc([N+](=O)[O-])c1`
- **Analog 4 (`CID 597002` / `CHEMBL1446220`):** `COc1ccc(C(=O)NCc2cccnc2)cc1OC`
- **Analog 5 (`CID 687164` / `CHEMBL1500207`):** `COc1ccc(C(=O)NCc2cccnc2)cc1`
- **Negative Control (`CID 22248617` / `CHEMBL2158388`):** `COc1ccc(C(=O)NCc2ccccc2)cc1C(=O)NCc1ccccc1`

---

## Testable SAR Hypothesis & Predicted Potency Cliff

1. **Primary Anchor Hypothesis (Terminal 3-Pyridyl N + Amide Network at `SER138_A / GLN148_A / NAD302_A`):**  
   In 15-PGDH, **SER138_A** (catalytic triad) and **GLN148_A** form the polar anchor adjacent to **NAD302_A**, while **PHE185_A** acts as the lid-closing $\pi$-stacking hinge over the hydrophobic channel (**LEU139_A**, **ILE190_A**, **LEU191_A**, **MET213_A**). Picotamide's rigidified `4-methoxyisophthalamide` core likely stacks against **PHE185_A** (pre-organized by an intramolecular `4-OMe···H-N` H-bond at C3), projecting one `3-pyridinylmethyl` arm toward **SER138_A / GLN148_A / NAD302_A** and the second arm along the **ILE190_A / LEU191_A / MET213_A** channel.

2. **Predicted Negative-Control Potency Cliff (`CID 22248617` / `CHEMBL2158388`):**  
   Replacing both pyridine nitrogens with `CH` (`N→CH` isostere, `CID 22248617`) preserves exact scaffold geometry, amide H-bond donors/acceptors, and **PHE185_A** aromaticity while raising lipophilicity (`XLogP` 1.3 → 3.4) and cutting `TPSA` (93.2 → 67.4 Å²). If picotamide depends on a directional hydrogen bond from the `3-pyridyl` nitrogen to **SER138_A**, **GLN148_A**, or a **NAD302_A**-bridged water rather than nonspecific hydrophobic channel burial, **`CID 22248617` will exhibit a $\ge 10\text{–}100\times$ biochemical $\text{IC}_{50}$ cliff** (loss of activity despite higher XLogP).

3. **Deconvolution Across Analogs 1–5:**
   - **Pre-organization vs. electronics (`CID 669082` vs. `4524554` vs. `3126523`):** If `CID 669082` (des-methoxy) loses potency while `CID 4524554` (2,6-pyridinedicarboxamide) rescues it, planarization via intramolecular `X···H-N` H-bonding dominates over `4-OMe` steric fill; conversely, if `CID 4524554` and `CID 3126523` (`5-NO2`) drop off relative to `CID 669082`, electron-rich central-ring $\pi$-stacking with **PHE185_A** is gating.
   - **Bidentate bridging requirement (`CID 597002` & `CID 687164`):** Retention of weak $\mu\text{M}$ activity in `CID 597002` / `687164` isolates the minimal catalytic-site pharmacophore; a complete cliff in both mono-amides confirms cooperative two-arm bridging between **SER138_A/GLN148_A** and **ILE190_A/LEU191_A/MET213_A**.

**Recommended Assay:** Recombinant human 15-PGDH $\text{NAD}^+$/$\text{PGE}_2$ fluorescence/coupled-diaphorase $\text{IC}_{50}$ panel ($n=7$: picotamide + 5 analogs + `CID 22248617` [or `CID 743410`] at $100\ \mu\text{M}$ top dose, 8-point 3-fold dilution, $\pm$ excess $\text{NAD}^+$ to assess cofactor cooperativity).