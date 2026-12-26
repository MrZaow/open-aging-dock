<!-- task_key=sar_panel:15pgdh_AI_PERI_07 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — `AI_PERI_07` (`15pgdh_AI_PERI_07`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**Parent De Novo Candidate:** `AI_PERI_07` — `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1`  
**Reference Profile:** Consensus docking `-10.641 kcal/mol` | MD Verdict: `STABLE_BINDER` | PubChem Lookup: Not present (`PUGREST.NotFound`, novel scaffold)  
**Binding-Site Footprint:** `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `MET213_A`, `NAD301_A`

---

## 1. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

Because the *para*-`CONH2` + benzotriazole-5-carbonyl combination (`AI_PERI_07`) is chemically novel (`PUGREST.NotFound`), the commercial panel is anchored on the exact **des-carboxamide parent core (`CID 17413707`)** and systematically varies (a) the distal *para*-benzyl substituent, (b) the piperidine-4-linker length, (c) the benzotriazole H-bond donor/acceptor geometry, and (d) an *N*-methylated negative control (`CID 53051553`) that blocks the key azole NH polar contact. All 6 compounds have verified **Chemical Vendors** entries in PubChem (`VendorSection = True`).

| Role | Compound / Catalog IDs | PubChem CID | CAS | Canonical / Connectivity SMILES | MW (g/mol) | XLogP | TPSA (Å²) | HBD / HBA | Structural Delta vs. `AI_PERI_07` |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **Parent (Ref)** | `AI_PERI_07` *(de novo synthesis)* | — | — | `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1` | ~363.4 | — | — | 2 / 4 | Reference (`-10.641 kcal/mol`, `STABLE_BINDER`) |
| **Analog 1** *(Core Comparator)* | `2H-benzotriazol-5-yl-(4-benzylpiperidin-1-yl)methanone` (`Z169953984`, `SCHEMBL1063362`) | **`17413707`** | — | `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=NNN=C4C=C3` | 320.4 | 3.2 | 61.9 | 1 / 3 | Deletes terminal *para*-`CONH2` (`-CONH2 → -H`) |
| **Analog 2** *(HBA Bioisostere)* | `2H-benzotriazol-5-yl-[4-[(4-methoxyphenyl)methyl]piperidin-1-yl]methanone` (`AKOS007651472`) | **`56309690`** | — | `COC1=CC=C(C=C1)CC2CCN(CC2)C(=O)C3=CC4=NNN=C4C=C3` | 350.4 | 3.2 | 71.1 | 1 / 4 | Replaces *para*-`CONH2` (HBD+HBA) with *para*-`OCH3` (HBA only) |
| **Analog 3** *(Linker Contraction)* | `2H-benzotriazol-5-yl-(4-phenylpiperidin-1-yl)methanone` (`Z285110212`, `AKOS001434212`) | **`24661218`** | — | `C1CN(CCC1C2=CC=CC=C2)C(=O)C3=CC4=NNN=C4C=C3` | 306.4 | 2.7 | 61.9 | 1 / 3 | Removes benzylic `-CH2-` spacer (`4-benzyl → 4-phenyl`) & *para*-`CONH2` |
| **Analog 4** *(Azole Hop: Indazole)* | `(4-benzylpiperidin-1-yl)-(1H-indazol-6-yl)methanone` (`AKOS002041315`, `MFCD14999067`, `SY265564`) | **`46341627`** | **`1029779-60-9`** | `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=C(C=C3)C=NN4` | 319.4 | 3.7 | 49.0 | 1 / 2 | Benzotriazole → 1H-indazol-6-yl (`N → CH`; deletes 1 triazole HBA) on `CID 17413707` core |
| **Analog 5** *(Azole Hop: Benzimidazole)* | `3H-benzimidazol-5-yl-(4-benzylpiperidin-1-yl)methanone` (`Z30162504`, `AKOS027597342`, `EBC-606722`) | **`15480517`** | **`251106-41-9`** | `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=C(C=C3)N=CN4` | 319.4 | 3.6 | 49.0 | 1 / 2 | Benzotriazole → 1H-benzimidazol-5-yl (1,3-azole HBA shift & higher basicity) on `CID 17413707` core |
| **Negative Control** *(N-Me Block/Clash)* | `(4-benzylpiperidin-1-yl)-(1-methylbenzotriazol-5-yl)methanone` (`AKOS021669559`) | **`53051553`** | — | `CN1C2=C(C=C(C=C2)C(=O)N3CCC(CC3)CC4=CC=CC=C4)N=N1` | 334.4 | 3.3 | 51.0 | 0 / 3 | `N1`-methylates the benzotriazole of `CID 17413707` (`HBD: 1 → 0`, blocks NH + adds steric methyl) |

*Backup Negative Control (if `AKOS021669559` stock is delayed):* `1,3-benzodioxol-5-yl-(4-benzylpiperidin-1-yl)methanone` (**PubChem CID `669592`**, **CAS `260428-23-7`**, `VendorSection = True`, MW 323.4, XLogP 3.9, HBD `0` / HBA `3`) also eliminates the azole NH donor while preserving bicyclic geometry.

---

## 2. Testable SAR & Potency-Cliff Hypotheses

`AI_PERI_07` occupies a two-part pharmacophore spanning the **cofactor-adjacent polar pocket** (`NAD301_A`, `GLY184_A`, `GLN148_A`) and an **extended hydrophobic channel** (`LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`):

1. **Primary Activity Cliff (Azole NH Donor Ablation — `CID 17413707` vs. `CID 53051553`):**  
   - **Hypothesis:** In the `STABLE_BINDER` pose, the benzotriazole NH / triazole N-lone-pair network engages the polar triad near `GLN148_A` / `GLY184_A` / `NAD301_A`, while the tertiary piperidine amide carbonyl anchors the hinge orientation. Methylating `N1` (`CID 53051553`) reduces `HBD` from `1` to `0`, freezes tautomerization, and projects an *N*-methyl group directly into the tight `GLY184_A`–`NAD301_A` interface.  
   - **Prediction:** `CID 53051553` will exhibit a **sharp potency cliff (≥10–50× loss or complete inactivity)** relative to `CID 17413707`, validating that the benzotriazole NH contact is obligatory rather than non-specific hydrophobic packing.

2. **Azole Nitrogen Topology & Basicity Gradient (`CID 17413707` vs. `CID 46341627` vs. `CID 15480517`):**  
   - **Hypothesis:** Replacing benzotriazole (`CID 17413707`, TPSA `61.9 Å²`, 3 azole nitrogens) with indazole (`CID 46341627`, TPSA `49.0 Å²`) or benzimidazole (`CID 15480517`, TPSA `49.0 Å²`) tests whether a second sp2 nitrogen acceptor contributes to H-bond/water-bridged stabilization near `GLN148_A`/`NAD301_A` and whether the higher basicity of benzimidazole perturbs desolvation or `NAD301_A` electrostatic complementarity.  
   - **Prediction:** If only the `N1-H`/`N2` dyad is needed, `CID 46341627` retains near-parent potency while `CID 15480517` drops >3–5× due to mismatched 1,3-vector geometry; if all three nitrogens participate (or lower benzotriazole pKa is required), `CID 17413707` outperforms both.

3. **Distal *para*-`CONH2` Anchoring & Linker Reach (`AI_PERI_07` vs. `CID 17413707` vs. `CID 56309690` vs. `CID 24661218`):**  
   - **Hypothesis:** The 4-benzylpiperidine vector threads the hydrophobic tunnel (`LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`) so the *para*-`CONH2` of `AI_PERI_07` reaches a polar exit/pocket contact without steric penalty.  
   - **Prediction:**  
     - `CID 17413707` (*para*-H) isolates the ΔΔG contribution of the *para*-`CONH2` group; a >5-fold drop vs. synthesized `AI_PERI_07` confirms productive polar engagement by the primary amide, whereas flat potency indicates the benzyl ring is strictly hydrophobic-driven (and `CID 17413707` provides superior lipophilic efficiency).  
     - `CID 56309690` (*para*-OMe, HBA-only) distinguishes whether an H-bond acceptor alone suffices vs. the NH2 donor of `AI_PERI_07`.  
     - `CID 24661218` (4-phenyl, `-CH2-` deleted) shortens the molecule by ~1.5 Å and rigidifies the exit angle; reduced activity vs. `CID 17413707` proves the flexible methylene hinge is required to clear `MET143_A`/`ILE194_A` and pack into the distal hydrophobic subpocket.

---

## 3. Recommended Tier-8 Assay Execution Order

1. **Purchase & Screen Commercial Baseline Pair First (`CID 17413707` + Negative Control `CID 53051553`)** alongside `CID 56309690`, `CID 24661218`, `CID 46341627`, and `CID 15480517` in a 15-PGDH NAD(+)-coupled enzymatic IC50 assay (e.g., 15-keto-PGE2 / NADH fluorescence readout).
2. **Gate for Custom Synthesis of `AI_PERI_07`:** If `CID 17413707` confirms measurable inhibition and `CID 53051553` shows the predicted potency cliff, synthesize `AI_PERI_07` (1-step amide coupling of 1H-benzotriazole-5-carboxylic acid with commercial 4-(piperidin-4-ylmethyl)benzamide) to quantify the exact *para*-`CONH2` boost.