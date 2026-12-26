<!-- task_key=sar_panel:rock2_CHEMBL5219660 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# SAR Panel & Potency-Cliff Hypothesis: JT-001 (`CHEMBL5219660`) on ROCK2

## 1. Candidate & Pocket Context
- **Candidate**: **JT-001** (`CHEMBL5219660`, PubChem CID `135240787`, CAS `2238819-65-1`, MW 402.5, XLogP 3.0, HBD 2, HBA 5).
- **Disambiguation**: In ChEMBL/PubChem, `CHEMBL5219660` (CAS `2238819-65-1`) is the sulfonylurea NLRP3 inhibitor (`NLRP3-IN-19`; NLRP3 `CHEMBL1741208` IC50 = 63.0 nM, pChEMBL 7.20; hepatocyte IC50 > 100,000 nM), distinct from the clinical antiviral nucleoside VV116 (`NCT05279235`) that shares the code name `JT001`.
- **ROCK2 Binding Profile**: Consensus docking = **-10.389 kcal/mol** (`STABLE_BINDER`) across 10 pocket residues: `ILE98_A`, `GLY99_A`, `ARG100_A` (P-loop), `ALA119_A`, `LYS121_A` (catalytic β3 Lys), `MET169_A` (hinge), `ASP218_A` (catalytic loop), `LEU221_A`, `ALA231_A`, and `ASP232_A` (DFG Asp).

---

## 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | Name | PubChem CID | CAS / Vendor | Structural Change vs. JT-001 | SAR Hypothesis in ROCK2 Pocket |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **JT-001** (`NLRP3-IN-19`) | `135240787` | CAS `2238819-65-1` (`HY-156034`, `CS-0891213`) | `1,2,3,5,6,7-hexahydro-s-indacene` + acidic sulfonylurea + `6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazine` | Reference `-10.389 kcal/mol` pose: indacene packs in `ILE98_A`/`ALA119_A`/`LEU221_A`/`ALA231_A` cleft; anionic sulfonylurea bridges `LYS121_A`–`ASP232_A`; pyrazoloxazine engages `MET169_A` hinge/P-loop. |
| **Analog 1** | **GDC-2394** | `135242204` | CAS `2238822-07-4` (`HY-148258`, `CS-0617410`, `T69745`) | Adds `(6S)-methylamino` on C6 of the dihydropyrazoloxazine ring (MW 431.5, XLogP 2.2) | Probes electrostatic tolerance near `ASP218_A`/`ASP232_A` vs. `ARG100_A`: a protonated `-NH2(+)Me` can pick up an extra salt bridge to `ASP218_A`/`ASP232_A` or clash electrostatically with `ARG100_A`. |
| **Analog 2** | **Emlenoflast** (`Inzomelid` / `IZD174`) | `122480653` | CAS `1995067-59-8` (PubChem Vendors; `RefChem:136694`) | Opens fused `1,3-oxazine` ring into a flexible `1-isopropyl-1H-pyrazol-3-yl` head (MW 388.5, HBA 4) | Deletes the oxazine ether oxygen HBA and introduces rotational flexibility at pyrazole N1; tests whether the constrained oxazine oxygen is required for `MET169_A` / `LYS121_A` H-bonding. |
| **Analog 3** | **MCC950** (`CRID3` / `CP-456773`) | `9910393` | CAS `210826-40-7` (PubChem Vendors; Na salt CID `91826093`, CAS `256373-96-3`) | Replaces pyrazoloxazine with `4-(2-hydroxypropan-2-yl)furan-2-yl` (MW 404.5, HBD 3, HBA 5) | Swaps the pyrazole `sp2` N-acceptor for a furan + tertiary alcohol; tests whether `MET169_A` requires an aromatic aza-acceptor or tolerates an aliphatic `-OH` HBD/HBA near `ASP232_A`. |
| **Analog 4** | **Selnoflast** (`RO7486967` / `IZD334` base) | `137402358` | CAS `2260969-36-4` (PubChem Vendors; K salt CID `155658608`, CAS `2260969-37-5`) | Replaces planar heteroaromatic pyrazoloxazine with saturated basic `1-ethylpiperidin-4-yl` (MW 391.5, XLogP 3.3) | Eliminates the flat pyrazole pi-system packing against `MET169_A`/`LEU221_A`/`ALA119_A`; tests whether heteroaromatic hinge complementarity is essential or replaceable by a basic amine near `ASP218_A`. |
| **Analog 5** | **NP3-146** (`NLRP3-IN-5`) | `10195003` | CAS `210826-47-4` (`HY-145087`, `CS-0343487`, `T39552`) | Replaces rigid tricyclic `hexahydro-s-indacene` with `4-chloro-2,6-diisopropylphenyl` (paired with MCC950 furan; MW 443.0) | Tests the hydrophobic subpocket (`ILE98_A`/`ALA119_A`/`LEU221_A`/`ALA231_A`) steric boundary: ortho-isopropyl rotation tests whether planar indacene pre-organization is required or causes P-loop `GLY99_A` clash. |
| **Negative Control** | **Ruvonoflast** (`NT-0796`) | `152031485` | CAS `2272917-13-0` (`GLXC-27951`, `RefChem:1159720`) | Retains `hexahydro-s-indacene` carbamoyl core, but replaces acidic sulfonylurea with neutral α-(pyrimidin-2-ylmethyl) isopropyl ester carbamate (MW 409.5) | **Key polar disruption + steric clash**: abolishes the anionic `-C(=O)N(-)SO2-` clamp to `LYS121_A` and `ASP232_A`, while the bulky chiral `iPr`-ester/methylpyrimidine branch clashes with `GLY99_A`/`ILE98_A`/`LEU221_A`. *(Auxiliary fragment baseline: pyrazoloxazine sulfonamide head CID `119031861`, CAS `1803609-80-4`, `CS-0380050`/`EN300-219833`.)* |

---

## 3. Testable Potency-Cliff Hypothesis & Verification Plan
- **Primary Potency-Cliff Hypothesis**: JT-001's ROCK2 affinity (`-10.389 kcal/mol`) depends on a **two-point pharmacophore lock**: (1) an **acidic acylsulfonamide / sulfonylurea anion** (`pKa ~4.5–5.5`) bridging the catalytic `LYS121_A` ammonium and DFG `ASP232_A` / `ASP218_A` triad, and (2) **planar tricyclic `hexahydro-s-indacene` + heteroaromatic pyrazoloxazine** burial across `ILE98_A`/`ALA119_A`/`MET169_A`/`LEU221_A`/`ALA231_A`.
- **Predicted Potency Cliff**:
  1. **Steepest loss (≥50–100× IC50 shift; cliff ≥2.5 kcal/mol)** with **Ruvonoflast (`NT-0796`, CID `152031485`)** in an **esterase-free biochemical ROCK2 kinase assay** (e.g., TR-FRET or ADP-Glo with purified recombinant ROCK2, avoiding cellular esterase cleavage of the isopropyl ester), because removing the anionic sulfonylurea warhead collapses the `LYS121_A` electrostatic anchor and introduces P-loop steric clash.
  2. **Modest-to-sharp drop** with **Selnoflast (`CID 137402358`)** if hinge `MET169_A` strictly requires a planar `sp2` heteroaromatic acceptor rather than an `sp3` piperidine, whereas **Emlenoflast (`CID 122480653`)** and **MCC950 (`CID 9910393`)** isolate the contribution of the fused oxazine ether oxygen versus pyrazole N2.
  3. **Gain or selectivity flip** with **GDC-2394 (`CID 135242204`)**, where the `(6S)-NHMe` group directly tests productive salt-bridge formation with `ASP218_A`/`ASP232_A` versus repulsion by `ARG100_A`.
- **Experimental Readout**: Profile all 7 compounds (JT-001 + 5 close analogs + NT-0796) in a 10-point biochemical ROCK2 (and ROCK1 counter-screen) IC50 assay alongside an NLRP3 reference control to separate true ROCK2 SAR from baseline NLRP3 scaffold effects.