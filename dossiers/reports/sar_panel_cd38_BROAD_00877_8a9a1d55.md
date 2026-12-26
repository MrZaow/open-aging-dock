<!-- task_key=sar_panel:cd38_BROAD_00877 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-pro) -->

# Tier 8 SAR Panel Dossier — Cabotegravir (`cd38_BROAD_00877`) vs. Human CD38

## 1. Executive Summary & Novelty Check
- **Candidate:** Cabotegravir (`BROAD_00877`, GSK1265744; `CAS 1051375-10-0`; `CID 54713659`; `CHEMBL2403238`; `UNII HMH0132Z1Q`; FDA-approved / ChEMBL `max_phase=4.0`, Vocabria/Apretude/Cabenuva; task metadata lists Phase 3).
- **Target:** Human **CD38** (`UniProt P28907`, `CHEMBL4660`), a validated aging/NAD⁺-depletion ectoenzyme (`PMID: 29482842`, `DOI: 10.1016/j.tips.2018.02.001`).
- **In Silico Hit:** Consensus `−10.636 kcal/mol` (`LE=0.367 kcal/mol/HA`, 29 heavy atoms); MD verdict `STABLE_BINDER`. Contacts: `ASP155_A, GLU146_A, LYS190_A, NA7402_A, SER186_A, SER220_A, SER224_A, THR221_A, TRP125_A, TRP189_A`.
- **Novelty & Biomarker Caveat:** ChEMBL `CHEMBL4660` shows **0 bioactivities** for cabotegravir, cabotegravir Na (`CHEMBL3137330`), dolutegravir, or bictegravir. ClinicalTrials.gov v2 lists **142** cabotegravir trials and **0** targeting CD38 (e.g., `NCT05660980`, `NCT00920296`, `NCT01593046`, `NCT06411223`, `NCT05514509`). EuropePMC (`cabotegravir AND CD38`, 57 hits; e.g., `PMID: 42300985`, `DOI: 10.1111/imm.70154`) monitors **CD38⁺ T-cell expression** (immune activation), **not** direct CD38 NADase inhibition.
- **API Verification Note:** PubChem PUG REST returned `HTTP 429` (pre-fetch + live retry). All panel PubChem CID links (`pubchem.ncbi.nlm.nih.gov/compound/<CID>`), CAS, UNII, formulas, exact MWs, stereochemistry, and isomeric SMILES were live-verified via **US FDA/NCATS GSRS**, cross-checked with **ChEMBL**, **RCSB PDB**, **EuropePMC**, and **ClinicalTrials.gov v2**. PubChem `XLogP` is omitted; verified ChEMBL `ALogP` values are shown instead.

## 2. Structural Interpretation of the CD38 Pocket
Human CD38 crystal structures (`8D0M`, 2.04 Å, 78c-ADPR; `4XJS`, 2.8 Å, `HSX`; `3DZK`, 1.81 Å, NMN; `4TMF`, 2.05 Å; `8P8C`, 1.653 Å) map two functional zones:
1. **Nicotinamide Cleft (`TRP125`, `TRP189`, `GLU146`, `ASP155`):** Tryptophans drive π–π stacking with the electron-deficient `2,4-difluorobenzyl` ring; acidic gatekeepers `GLU146`/`ASP155` (near catalytic `GLU226`) set electrostatic complementarity.
2. **Polar Exit Wall (`THR221`, `SER186`, `SER220`, `SER224`, `LYS190`):** `THR221`/`SER186` anchor amide/core H-bonds (`SER186` drives human/mouse selectivity); `SER220`/`SER224`/`LYS190` frame the western oxazolidine ring.
3. **`NA7402_A` Audit:** Across 58 `P28907` PDBs, only **`7VKE`** contains `NA` (`NA A 404`), located **8.9–21.6 Å** from pocket Cα atoms (`GLU146` 8.9 Å, `ASP155` 12.1 Å, `TRP189` 12.3 Å, `TRP125` 17.5 Å, `THR221` 18.1 Å, `SER220` 21.6 Å, `SER224` 21.5 Å, `GLU226` 16.8 Å). Thus `NA7402_A` is an **MD-recruited bulk Na⁺ counter-ion** bridging the acidic cleft (`ASP155`/`GLU146`) and cabotegravir's `C5=O/C6-OH(O⁻)/C7=O` **tri-oxygen chelating triad** (`pKa1≈7.7`; **33.4%** anionic at pH 7.4, **16.6%** at pH 7.0, **11.2%** at pH 6.8).

## 3. Six-Compound Experimental SAR Panel (5 Analogs + 1 Negative Control)

*Plate Controls:* **Parent Cabotegravir** (`CID 54713659`, `CAS 1051375-10-0`, `MW 405.35`, `CHEMBL2403238`, `PMID: 23845180`, `DOI: 10.1021/jm400645w`) and **CD38 Positive Control `78c`** (`CAS 1700637-55-3`, `CHEMBL3426034`, `PMID: 25828863`, `DOI: 10.1021/jm502009h`: `hCD38 IC50=7.3 nM`, `Ki=0.3 nM`; `mCD38 IC50=1.9 nM`; mouse `F=87%`, `CL=21 mL/min/kg`). *Backup:* **2-Fluoro Cabotegravir** (`CID 178248044`, `CAS 2883234-42-0`, `UNII 42V6LFD6ND`, `MW 387.36`).

| Role | Name | PubChem_CID | CAS | MW | Structural Delta | Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Analog 1 (Ring Expansion) | **Dolutegravir** | `54726191` | `1051375-16-6` | `419.38` | 5→6 western ring (`oxazolidine→[1,3]oxazinane`, `ΔMW +14.03 Da`); triad & `2,4-diF-Bn` intact | Tests steric volume & methyl exit vector near `SER186`/`SER220`/`SER224`/`LYS190`. Modest shift (`≤5–10×`) implies solvent exposure; `>10×` loss implies tight 5-ring fit. |
| Analog 2 (Bridged + `2,4,6-triF`) | **Bictegravir** | `90311989` | `1611493-60-7` | `449.38` | Bridged `[1,3]oxazepine` + `6-F` (`2,4-diF→2,4,6-triF`, `ΔMW +44.03 Da`) | Rigidifies cap & enforces orthogonal benzyl twist via ortho,ortho'-diF. Probes `TRP125`/`TRP189` π-slot geometry and `SER220`/`SER224` steric ceiling. |
| Analog 3 (Ortho-F Deletion) | **4-Fluoro Cabotegravir** (`2-Desfluoro`) | `54713660` | `1309560-71-1` | `387.36` | Single `2-F→H` (`ΔMW −17.99 Da`; `CHEMBL2403237`) | Breaks intramolecular `C2–F···H–N` amide lock & weakens aryl dipole. Isolates `2-F` pre-organization / `ASP155`/`GLU146` contact (`3–15×` drop if locked). |
| Analog 4 (Full Defluorination) | **Des-fluoro Cabotegravir** (`N-Benzyl`) | `176487577` | `2883234-41-9` | `369.37` | `2,4-diF→H,H` (`ΔMW −35.98 Da`) | Completes fluorination ladder (`triF/diF/4-F/H,H`). Inverts aryl quadrupole to test π–π stacking with electron-rich `TRP125`/`TRP189` (`≥10–30×` drop predicted). |
| Analog 5 (Chiral Enantiomer) | **ent-Cabotegravir** (`(3R,11aS)`) | `54713645` | `1309560-64-2` | `405.35` | Inversion `(3S,11aR)→(3R,11aS)` (`ΔMW 0.00 Da`; `CHEMBL2403239`) | Gold-standard stereospecificity control: identical MW, `ALogP`, `TPSA`, `pKa`, & achiral chelation. Active-site binding predicts **`≥10×` loss**; parity flags artifact. |
| Negative Control (Triad Block) | **6-O-Methyl Cabotegravir** (`Methoxy`) | `53469001` | `1335210-25-7` | `419.38` | `6-OH→6-OCH3` (`ΔMW +14.03 Da`; `HBD 2→1`; non-ionizable) | Abolishes enolate ionization (`pKa ~7.7`), H-bond donation, & `C5=O/C6-O⁻/C7=O` cation bridging (`NA7402_A`/`ASP155`/`GLU146`/`THR221`), adding steric clash. **`≥30–100×` cliff**. |

### Verified IDs, FDA GSRS Isomeric SMILES & Sourcing

| Compound | UNII / ChEMBL | Formula | ALogP / TPSA (HBD/HBA) | FDA GSRS Isomeric SMILES | Suppliers |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Cabotegravir** | `HMH0132Z1Q` / `CHEMBL2403238` | `C19H17F2N3O5` | `0.96` / `100.87` (`2/6`) | `C[C@H]1CO[C@]2([H])Cn3cc(c(=O)c(c3C(=O)N12)O)C(=O)NCc4ccc(cc4F)F` | Sigma, MCE, Cayman, TRC |
| **Dolutegravir** | `DKO1W9H7M1` / `CHEMBL1229211` | `C20H19F2N3O5` | `1.35` / `100.87` (`2/6`) | `C[C@@H]1CCO[C@@]2([H])Cn3cc(c(=O)c(c3C(=O)N12)O)C(=O)NCc4ccc(cc4F)F` | Sigma, MCE, Selleckchem, Cayman |
| **Bictegravir** | `8GB79LOJ07` / `CHEMBL3989866` | `C21H18F3N3O5` | `1.63` / `100.87` (`2/6`) | `C1C[C@@H]2C[C@H]1N3[C@@]([H])(Cn4cc(c(=O)c(c4C3=O)O)C(=O)NCc5c(cc(cc5F)F)F)O2` | MCE, Selleckchem, Cayman, Sigma |
| **4-F-Cabotegravir** | `N5HR8TPD25` / `CHEMBL2403237` | `C19H18FN3O5` | `0.82` / `100.87` (`2/6`) | `C[C@H]1CO[C@@H]2Cn3cc(c(=O)c(c3C(=O)N12)O)C(=O)NCc4ccc(cc4)F` | Clearsynth, Simson, Veeprho |
| **Des-F-Cabotegravir** | `F2CJ6P9KYY` / — | `C19H19N3O5` | n/a (not in ChEMBL) | `C[C@H]1CO[C@]2([H])Cn3cc(c(=O)c(c3C(=O)N12)O)C(=O)NCc4ccccc4` | Simson, Pharmaffiliates, Veeprho |
| **ent-Cabotegravir** | `9E59JYZ7AY` / `CHEMBL2403239` | `C19H17F2N3O5` | `0.96` / `100.87` (`2/6`) | `C[C@@H]1CO[C@@]2([H])Cn3cc(c(=O)c(c3C(=O)N12)O)C(=O)NCc4ccc(cc4F)F` | Clearsynth, Simson, SynInnova, KM |
| **6-OMe-Cabotegravir** | `78C9KML3A4` / — | `C20H19F2N3O5` | n/a (`HBD 1`, non-ion.) | `C[C@H]1CO[C@]2([H])Cn3cc(c(=O)c(c3C(=O)N12)OC)C(=O)NCc4ccc(cc4F)F` | Clearsynth, Simson, Pharmaffiliates, Daicel |

*QC:* Non-approved analogs are stocked as analytical standards; require `≥95%` LC-MS/qNMR purity and **chiral HPLC** for `ent-Cabotegravir`/parent to exclude eutomer carryover.

## 4. Translational PK, Free-Concentration Math & Safety
Because CD38 is an **extracellular ectoenzyme**, unbound plasma/interstitial drug (`Cmax,u`, `Ctau,u`) directly governs target engagement without an intracellular membrane barrier.

| Drug / Regimen (FDA Label) | MW | `Cmax,tot` (µg/mL / µM) | `Ctau,tot` (µg/mL / µM) | PPB / `fu` | **`Cmax,u` (nM)** | **`Ctau,u` (nM)** | IN `IC50` (`Cmax,u/IC50`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Cabotegravir** Oral 30 mg QD (Vocabria) | `405.35` | `8.0` / `19.74` | `4.6` / `11.35` | `>99.8%` (`≤0.0020`) | **`≤39.5`** | **`≤22.7`** | `3.0 nM` (`≤13.2×`); `27.7× PA-IC90` |
| **Cabotegravir** LA 600 mg Q2M (Apretude) | `405.35` | `4.0` / `9.87` | `1.6` / `3.95` | `>99.8%` (`≤0.0020`) | **`≤19.7`** | **`≤7.9`** | `3.0 nM` (`≤6.6×`); `9.6× PA-IC90` |
| **Dolutegravir** Oral 50 mg QD (Tivicay) | `419.38` | `3.67` / `8.75` | `1.11` / `2.65` | `≥98.9%` (`≤0.0110`) | **`≤96.3`** | **`≤29.1`** | `2.7 nM` (`≤35.7×`) |
| **Bictegravir** Oral 50 mg QD (Biktarvy) | `449.38` | `6.15` / `13.69` | `2.61` / `5.81` | `>99%` (`≤0.0100`) | **`≤136.9`** | **`≤58.1`** | `7.5 nM` (`≤18.3×`) |

- **Exposure Margin:** Cabotegravir (`PA-IC90=0.166 µg/mL=0.410 µM`; oral `AUC0-tau=145 µg·h/mL`; chromatographic `LogD7.4=3.49` in `CHEMBL2401737`) delivers `Cmax,u≤39.5 nM` (oral) / `≤19.7 nM` (LA IM). Direct repurposing therefore demands **`hCD38 IC50 ≤ 20–40 nM`**—matching `78c` (`IC50=7.3 nM`, `Ki=0.3 nM`; `PMID: 25828863`) and `PMID: 37696000` (`IC50=11 nM`). Consensus docking (`−10.636 kcal/mol`; naive `Kd≈16 nM` at 298 K) typically overestimates affinity by `2–4 kcal/mol`. **Dolutegravir and bictegravir reach `2.4–3.5×` higher `Cmax,u` (`96–137 nM`)**, making them stronger repurposing leads if equipotent in vitro.
- **ADME & Safety:** Primarily cleared by `UGT1A1` (minor `UGT1A9`); contraindicated with strong UGT inducers. FDA warnings: **hypersensitivity**, **hepatotoxicity**, **depressive disorders**. Real-world older-adult (`PMID: 43173512`) and 1-year hepatic/MASLD (`PMID: 43128278`) cohorts support chronic tolerability, though non-HIV repurposing must mitigate HIV-INSTI resistance risk in undiagnosed/co-infected patients.

## 5. Falsifiable Potency-Cliff Hypothesis & Test Plan
- **Hypothesis:** CD38 binding requires the **ionizable `C5=O/C6-OH(O⁻)/C7=O` triad** contacting `ASP155`/`GLU146`/`THR221` (directly or via `Na⁺`, `NA7402_A`), anchored by chiral western packing (`SER186`/`SER220`/`SER224`/`LYS190`) and electron-deficient `2,4-diF-Bn` π–π stacking with `TRP125`/`TRP189`.
- **Testable Cliff Predictions (`ΔΔG = RT ln(fold-loss)` at 298 K):**
  1. **`6-OMe` vs. Parent:** **`≥30–100×` loss (`ΔpIC50≥1.5–2.0`, `ΔΔG≥2.0–2.7 kcal/mol`)** and loss of pH 6.8→8.0 sensitivity. *Falsified if:* `<5×` shift.
  2. **`ent-Cabotegravir` vs. Parent:** **`≥10×` eutomer/distomer ratio** confirms chiral recognition. *Falsified if:* `≤3×` (implies achiral chelation/PAINS).
  3. **Fluorination Ladder (`Bictegravir ≥ Cabotegravir > 4-F > Des-F`):** Monotonic drop (`Des-F ≥10–30×` weaker) validates `TRP125`/`TRP189` π-acceptor stacking; `4-F` isolates `2-F` conformational locking.
  4. **Buffer & Orthogonal Controls:** Recombinant WT hCD38 NADase (ε-NAD⁺, pH 7.4, ±0.01% Triton X-100) across **0 vs. 140 mM Na⁺**, **±1 mM MgCl₂/EDTA**, and **±4% HSA** (`PA-IC90`-style shift), plus orthogonal **SPR or nanoDSF/ITC** (`0.01–100 µM`, 10-point, *n*=3).
- **Go / No-Go Gate:** Advance to cellular `NAD⁺/NADH` rescue & mouse PK/PD only if `hCD38 IC50≤1 µM` (SPR/ITC confirmed), `6-OMe` drops `≥30×`, `ent-CAB` shifts `≥10×`, and activity survives Triton X-100/EDTA controls.