<!-- task_key=sar_panel:cd38_BROAD_04267 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — TC-O-9311 (`cd38_BROAD_04267`)

**Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (CD38)  
**Parent Hit:** TC-O-9311 (`BROAD_04267`), PubChem CID `3376937`, CAS `444932-31-4` (`CHEMBL3633893`, `ZINC2761895`)  
**Docking & MD Baseline:** Consensus `-10.491 kcal/mol`, verdict `STABLE_BINDER`  
**Contacting Pocket Residues:** `ASP155_A`, `GLU146_A`, `LYS129_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `SER224_A`, `THR221_A`, `TRP125_A`, `TRP189_A`  
**Pharmacology Note:** Literature/vendor records identify TC-O-9311 (`444932-31-4`) as an established GPR139 agonist, making matched negative-control testing critical to deconvolute true CD38 enzymatic inhibition from off-target signaling.

---

### 1. Matched SAR Analog & Negative-Control Panel

All selected compounds have PubChem `Chemical Vendors` records and verified screening-library / catalog identifiers (CAS reported where indexed in PubChem Synonyms).

| Role | PubChem CID | CAS / Catalog IDs | Modification vs. Parent | MW / XLogP | HBD / HBA / Rot | TPSA (Å²) | Canonical Connectivity SMILES |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **Parent Hit** (`TC-O-9311`) | `3376937` | CAS `444932-31-4`; `MFCD02372953`, `ZINC2761895` | 3,5-diOMe benzoyl + acylsemicarbazide + 1-naphthyl | 365.4 / 3.3 | 3 / 4 / 4 | 88.7 | `COC1=CC(=CC(=C1)C(=O)NNC(=O)NC2=CC=CC3=CC=CC=C32)OC` |
| **Close Analog 1** (`3-OMe`) | `4068587` | `AKOS024382457`, `ST51030915` | Deletes 5-OMe (mono-*meta*-methoxy) | 335.4 / 3.3 | 3 / 3 / 3 | 79.5 | `COC1=CC=CC(=C1)C(=O)NNC(=O)NC2=CC=CC3=CC=CC=C32` |
| **Close Analog 2** (`4-OMe`) | `5092839` | `AKOS003595917`, `ST51030919` | Shifts 3-OMe → 4-OMe (*para* regioisomer) | 335.4 / 3.3 | 3 / 3 / 3 | 79.5 | `COC1=CC=C(C=C1)C(=O)NNC(=O)NC2=CC=CC3=CC=CC=C32` |
| **Close Analog 3** (`des-diOMe`) | `4604029` | `AKOS008667257`, `ST51030916` | Unsubstituted benzoyl core | 305.3 / 3.3 | 3 / 2 / 2 | 70.2 | `C1=CC=C(C=C1)C(=O)NNC(=O)NC2=CC=CC3=CC=CC=C32` |
| **Close Analog 4** (`3-F`) | `831774` | `ZINC355654`, `MFCD02372550`, `STK959760`, `AKOS005678061` | Replaces 3-OMe with *meta*-F isostere | 323.3 / 3.4 | 3 / 3 / 2 | 70.2 | `C1=CC=C2C(=C1)C=CC=C2NC(=O)NNC(=O)C3=CC(=CC=C3)F` |
| **Close Analog 5** (`4-OH`) | `4227822` | `AKOS024382459`, `ST51030918` | Replaces 3,5-diOMe with *para*-OH HBD | 321.3 / 3.0 | 4 / 3 / 2 | 90.5 | `C1=CC=C2C(=C1)C=CC=C2NC(=O)NNC(=O)C3=CC=C(C=C3)O` |
| **Negative Control** (`Amide-truncated`) | `770377` | `ZINC252046`, `CHEMBL1730500`, `MFCD00863442`, `MLS001210124` | Excises central `-NH-NH-C(=O)-` spacer → simple benzamide | 307.3 / 3.2 | 1 / 3 / 4 | 47.6 | `COC1=CC(=CC(=C1)C(=O)NC2=CC=CC3=CC=CC=C32)OC` |

*(Optional orthogonal aromatic-clamp control also verified as commercially listed: CID `978034` [`ZINC621302`, `CHEMBL1485057`, `STK415142`, `AKOS003329540`], `COC1=CC(=CC(=C1)C(=O)NNC(=O)NC2CCCCC2)OC`, MW `321.37`, XLogP `2.3`, HBD `3`, which retains the full polar linker while replacing the planar 1-naphthyl ring with a non-planar cyclohexyl ring.)*

---

### 2. Testable SAR & Potency-Cliff Hypothesis

1. **Bipartite Anchoring Model in the CD38 Pocket:**
   - **Aromatic Clamp (`TRP125_A`, `TRP189_A`):** The planar bicyclic 1-naphthyl moiety is positioned to π-stack against the conserved tryptophan clamp (`TRP125`/`TRP189`) that natively recognizes the nicotinamide/ribosyl core of NAD⁺.
   - **Central Acylsemicarbazide H-Bond Bridge (`ASP155_A`, `GLU146_A`, `SER186_A`, `THR221_A`, `SER224_A`):** The `-C(=O)-NH-NH-C(=O)-NH-` spacer provides 3 aligned H-bond donors and 2 carbonyl acceptors (`TPSA 88.7 Å²`), spanning ~5 Å to form a bidentate polar network across the acidic/hydroxyl floor (`GLU146`/`ASP155`/`SER186`/`THR221`/`SER224`).
   - **3,5-Dimethoxybenzoyl Subpocket (`LYS129_A`, `LYS190_A`, `SER224_A`):** The two *meta*-methoxy oxygens project outward symmetrically as H-bond acceptors toward `LYS129`/`LYS190` or ordered pocket water/`SER224`.

2. **Predicted Potency Cliffs & Experimental Readouts:**
   - **Primary Cliff — Linker Deletion (`CID 770377` vs. `CID 3376937`):** Excising the central `-NH-NH-C(=O)-` motif drops HBD count from `3 → 1` and TPSA from `88.7 → 47.6 Å²` while contracting the span between the 3,5-dimethoxyphenyl and 1-naphthyl rings. **Prediction:** `≥10–50×` loss of CD38 enzymatic inhibition (or complete ablation at ≤30 µM), confirming that both the polar H-bond triad and linker length are essential rather than nonspecific hydrophobic partitioning (`XLogP` remains `3.2` vs. `3.3`).
   - **Methoxy Additivity & Vector Test (`CID 4068587` vs. `CID 5092839` vs. `CID 4604029`):**
     - If **both** *meta*-OMe oxygens engage distinct polar contacts (`LYS129`/`LYS190`), `CID 4068587` (`3-OMe`) will lose ~2–5× potency vs. parent `CID 3376937`, whereas `CID 4604029` (`des-diOMe`) will drop further (~5–15×).
     - If `3-OMe` (`CID 4068587`) retains near-parent potency while `4-OMe` (`CID 5092839`) loses activity, the *para* vector is sterically occluded or misaligned with the H-bond acceptor pocket.
   - **HBA Strength vs. Polarity Rescue (`CID 831774` vs. `CID 4227822`):** `3-F` (`CID 831774`) tests whether an inductive EWG with weak HBA character suffices at the 3-position; `4-OH` (`CID 4227822`, `HBD=4`) tests whether introducing a phenolic H-bond donor can pick up a new productive contact with `ASP155_A` or `GLU146_A`.
   - **Recommended Assay Sequence:** Test all 7 compounds in a dose-response CD38 hydrolase/cyclase enzymatic assay (e.g., ε-NAD⁺ or NGD⁺ fluorimetric readout, 8-point curve up to 50 µM) with orthogonal SPR/DSF binding confirmation and a counter-screen against GPR139 to verify CD38-specific SAR divergence.