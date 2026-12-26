<!-- task_key=sar_panel:rock2_CHEMBL6068426 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 8 `sar_panel` — Delocamten (`CHEMBL6068426`) vs ROCK2 (`CHEMBL2973`)

**Verdict:** `SAR_PANEL_READY` | **Queue:** `tier_c_promising_followup` | **Target:** ROCK2 (`O75116`, `CHEMBL2973`) | **Seed:** Delocamten / MYK-224 / BMS-986435 (`CHEMBL6068426`, CAS `2417411-02-8`, CID `146586175`, Phase 2)

> **API Note:** PubChem PUG REST returned `HTTP 429` globally from this IP (matching pre-fetched `pubchem_error`/`pubmed_*_error`). Every analog's PubChem CID, InChIKey, SMILES, formula, MW, Crippen `ALogP` (in place of rate-limited `XLogP`), TPSA, HBD/HBA, RtB, QED, and MolPort SKU was **round-trip verified** via **ChEMBL REST** + **UniChem forward/reverse (`sourceID=22`)**, plus **ClinicalTrials.gov v2**, **openFDA**, **EuropePMC**, **RCSB PDB**, **KLIFS**, and **UniProt**. Unverified CAS entries are marked `N/A`.

## 1. Context & Translational Rationale
Delocamten (`(6S,7S)-6-fluoro-7-(2-fluoro-5-methylphenyl)-3-(oxan-4-yl)-5,6,7,8-tetrahydro-1H-pyrido[2,3-d]pyrimidine-2,4-dione`; `NPPSFOUMKWFJKX-HOTGVXAUSA-N`; `WO2020092208A1` / `US20250034129A1`) is an oral Phase 2 **cardiac myosin inhibitor** (MyoKardia/BMS; 0 ChEMBL `ROCK2` records). Docking yielded `consensus = -9.955 kcal/mol`, `max_tanimoto = 0.2021`, `QED = 0.8427`, yet MD flags **`MARGINAL_BINDER`** (`RMSD = 3.179 A`, `interaction = -25.7 kcal/mol`). This 6-compound SAR panel tests (1) canonical **MET172** hinge binding via an `N1-Me` knockout, (2) modular `N3`, linker, and `meta-Me` aryl vectors, and (3) separation from **cardiac myosin** off-target negative inotropy.

## 2. Pocket Geometry & Isoform Conservation (`7P6N` / `O75116` vs ROCK1 `Q13464`)
In **PDB `7P6N`** (Chain A, 3.0 A, ligand `5YS`, KLIFS `14314`, DFG-in/αC-in, `PMID:35816678`, `DOI:10.1021/acs.jmedchem.2c00474`), catalytic `LYS121` (`2.60 A` to `5YS.O1`) and `ASP232` (`3.31 A` to `5YS.N3`) flank the 10 docked residues:

| ROCK2 (`O75116`) | ROCK1 (`Q13464`) | Min Dist to `5YS` | Role in ATP Pocket |
| :--- | :--- | :--- | :--- |
| **MET172** | MET156 (IDENT) | **3.34 A** (`N–N24`) | Canonical hinge H-bond anchor (`NH`/`CO`) |
| **TYR171** | TYR155 (IDENT) | 3.71 A (`CD1–N24`) | Hinge flank / stacking ledge |
| **MET169** | MET153 (IDENT) | 3.69 A (`CE–C19`) | Gatekeeper residue |
| **ALA119** | ALA103 (IDENT) | 3.43 A (`CB–C25`) | β3 hydrophobic wall |
| **LEU221** | LEU205 (IDENT) | 3.27 A (`CD1–C21`) | C-lobe hydrophobic floor |
| **VAL106** | VAL90 (IDENT) | 3.74 A (`CG2–C8`) | P-loop hydrophobic ceiling (`98–106`) |
| **ILE98** | ILE82 (IDENT) | 3.63 A (`CD1–C23`) | P-loop lipophilic roof / aryl cap |
| **ARG100** | ARG84 (IDENT) | 3.96 A (`O–C6`) | Solvent-exposed P-loop rim |
| **GLY99** | GLY83 (IDENT) | 5.39 A (`C–C8`) | Flexible P-loop turn |
| **PHE384** | PHE368 (IDENT) | 3.72 A (`CZ–C23`) | AGC C-tail cap (`DSSNFDDIEDD` vs `DTSNFDDLEED`) |

**10/10 contacted residues are identical in ROCK1.** Isoform selectivity (cf. belumosudil `CHEMBL2005186`: ROCK2 `60–105 nM` vs ROCK1 `>10,000–24,000 nM`; netarsudil `CHEMBL4594250`: `10.2–18.0` vs `13.2–64.0 nM`; fasudil `CHEMBL38380`: `400–1,900` vs `300–4,300 nM`) requires distal dynamics. Assay ROCK2 and ROCK1 in parallel.

## 3. Clinical PK, Free-Concentration Math & Safety Margin
- **Delocamten (`NCT05556343`, MERCUTIO Phase 2a oHCM, `n=18`, terminated for business objectives, `hasResults=True`, median 17.55 wk):** Monotherapy geometric mean `Ctrough = 189.11 ng/mL` (`65.6%` GCV) = **`501.1 nM`** total; `C1h = 280.62 ng/mL` (`49.9%` GCV) = **`743.6 nM`** total (`1.48x` ratio). With beta-blockers: `Ctrough = 136.93 ng/mL` (`362.8 nM`, `-27.6%`), `C1h = 199.69 ng/mL` (`529.1 nM`, `-28.8%`). **Human PD:** resting LVOT dropped **`-49.1 ± 30.9 mmHg`** (`61.1%` resting `<30` & Valsalva `<50 mmHg`), LVEF change `+0.1 ± 4.3%` (`0/18` symptomatic LVEF `<50%` Part A; Part B OLE: `3/16` SAEs — epilepsy, presyncope, dyspnoea). Ongoing: **AURORA-HFpEF** (`NCT06122779`, `n=227`, est. `2026-12-14`); completed Phase 1: `NCT05304533` (DDI), `NCT05686096` (ADME), `NCT05405543`, `NCT07248839` (hepatic).
- **Mavacamten comparator (openFDA NDA 214998, MW `273.34`):** PPB **`97–98%` (`fu = 0.02–0.03`)**, `F >= 85%`, `Tmax = 1–2 h`, `t1/2 = 6–9 d` (CYP2C19 NM) / `23 d` (PM; 74% CYP2C19, 18% CYP3A4, 8% CYP2C9). Steady-state `Cmax ≈ 439–452 ng/mL` (`1,606–1,654 nM` total; `Cmax,u ≈ 32.1–49.6 nM`), `Ctrough` target `<700 ng/mL` (`2,561 nM`), h-myosin `IC50 ≈ 711 nM` (`Cmax,tot/IC50 ≈ 2.33`). *Boxed Warning: heart failure / LVEF reduction.*

**Delocamten Free-Exposure Sweep** (`fu` not public; anchored to mavacamten `0.02–0.03`; reported myosin `IC50 ≈ 1.11 uM`):

| `fu` | `Ctrough,u` (nM) | `C1h,u` (nM) | `C1h,u / 100 nM` | `C1h,u / 1 uM` | `C1h,tot / myosin IC50` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0.02` | 10.0 | **14.9** | 0.15x | 0.015x | **0.67x** |
| `0.03` | 15.0 | **22.3** | 0.22x | 0.022x | **0.67x** |
| `0.05` | 25.1 | **37.2** | 0.37x | 0.037x | **0.67x** |
| `0.10` | 50.1 | **74.4** | 0.74x | 0.074x | **0.67x** |
| `0.20` | 100.2 | **148.7** | 1.49x | 0.149x | **0.67x** |

Because safe HCM exposure (`744 nM` total) is already **`0.67x`** of cardiac myosin `IC50` (`C1h,u = 14.9–74.4 nM` for `fu = 0.02–0.10`), repurposing requires **ROCK2 `IC50 <= 15–50 nM`** and **`>30x` selectivity over cardiac myosin**.

## 4. Six-Compound Experimental SAR Panel

| Role | Name | PubChem_CID | CAS | MW | Structural Delta | Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Seed (Anchor)** | **Delocamten** (`CHEMBL6068426`) | `146586175` | `2417411-02-8` | 377.39 | Parent `(6S,7S)-6-F-7-(2-F-5-MePh)-3-THP` bicyclic (`ALogP 2.38`, `TPSA 76.12`, `HBD 2`, `HBA 5`) | Baseline ROCK2/ROCK1/myosin `IC50`; expects weak binding unless `N1-H/C2=O` locks **MET172**. |
| **Analog 1** (Ring-Open) | **Mavacamten** (`CHEMBL4297517`, Ph4) | `117761397` | `1642288-47-8` | 273.34 | Opens ring to `(S)-α-MeBn`; `N3-THP→iPr`; aryl `2-F,5-Me→H` (`dMW -104.05`, `dALogP -0.09`, `dHBA -1`; `Molport-044-649-814`) | Tests bicyclic rigidity & THP oxygen vs flexible monocyclic core at matched lipophilicity; benchmarks myosin `IC50`. |
| **Analog 2** (`N3-Me`) | **`CHEMBL1607739`** (`6-(1-PhEtNH)-3-Me-uracil`) | `496045` | `N/A` | 245.28 | `N3-iPr→Me` vs #1 (`dMW -28.06`, `dALogP -1.04`, `TPSA 66.89`, `QED 0.85`; `Molport-001-946-855`) | Truncates `N3` hydrophobe contacting **VAL106/ILE98/LEU221/ALA119**; matched parent for `#6`. |
| **Analog 3** (`N3-H`) | **`CHEMBL3274239`** (`6-(1-PhEtNH)-uracil`) | `308658` | `21333-20-0` | 231.25 | `N3-Me→H` vs #2 (`dMW -14.03`, `dALogP -0.01`, `dTPSA +10.86`, `HBD 3`; `DTXSID20308979`) | Completes **THP→iPr→Me→H** ladder probing hydrophobic wall vs solvent exit (**GLY99/ARG100**). |
| **Analog 4** (No Linker) | **`CHEMBL1888890`** (`3-Me-6-PhNH-uracil`) | `777246` | `N/A` | 217.23 | Deletes `-CH(Me)-` linker vs #2 (`dMW -28.05`, `dALogP -0.43`, `RtB 2`, `QED 0.78`; `Molport-002-084-712`) | Collapses sp3 exit angle; tests if bent chiral aryl projection is required to reach **ILE98/PHE384/MET169**. |
| **Analog 5** (`m-Me` Aryl) | **`CHEMBL1376575`** (`3-Me-6-(m-tolNH)-uracil`) | `777248` | `N/A` | 231.25 | Adds `meta-Me` vs #4 (`dMW +14.02`, `dALogP +0.31`, `TPSA 66.89`, `QED 0.81`; `Molport-001-946-856`) | Restores delocamten's `5-Me` aryl vector on minimal `N1-H/N3-Me` core; tests **MET169/ILE98** packing. |
| **Neg. Control** (`N1-Me`) | **`CHEMBL1885569`** (`1,3-diMe-6-(1-PhEtNH)-uracil`) | `2865923` | `N/A` | 259.31 | **`N1-H→N1-Me`** vs #2 (`dMW +14.03`, `dALogP +0.01`, `dTPSA -10.86`, `dHBD -1`, `QED 0.90`; `Molport-002-165-681`) | **Abolishes `N1-H` hinge donor** + adds steric clash vs **MET172.O**. Knockout diagnostic for hinge binding. |

**Verified SMILES / InChIKeys (ChEMBL):**
- Seed: `Cc1ccc(F)c([C@@H]2Nc3[nH]c(=O)n(C4CCOCC4)c(=O)c3C[C@@H]2F)c1` | `NPPSFOUMKWFJKX-HOTGVXAUSA-N`
- #1: `CC(C)n1c(=O)cc(N[C@@H](C)c2ccccc2)[nH]c1=O` | `RLCLASQCAPXVLM-NSHDSACASA-N`
- #2: `CC(Nc1cc(=O)n(C)c(=O)[nH]1)c1ccccc1` | `URWIDELBYUBXFQ-UHFFFAOYSA-N`
- #3: `CC(Nc1cc(=O)[nH]c(=O)[nH]1)c1ccccc1` | `QMOZZFOMLNHYTQ-UHFFFAOYSA-N`
- #4: `Cn1c(=O)cc(Nc2ccccc2)[nH]c1=O` | `SSNRJYADPZFASQ-UHFFFAOYSA-N`
- #5: `Cc1cccc(Nc2cc(=O)n(C)c(=O)[nH]2)c1` | `WRCFYUNJRIEFRD-UHFFFAOYSA-N`
- #6: `CC(Nc1cc(=O)n(C)c(=O)n1C)c1ccccc1` | `OUBJGKZYHXUUOH-UHFFFAOYSA-N`

*Tier-2 optional bicyclic control:* `CHEMBL1866881` (CID `5299151`, `Molport-002-737-392`, MW `382.19`, `ALogP 1.46`, `Cn1c2c(c(=O)n(C)c1=O)C(c1cc(Br)ccc1F)CC(=O)N2`; note confounding `N1,N3-diMe` + `C7=O`). *Assay positive controls:* Y-27632 (`CHEMBL559147`, `143 nM`), belumosudil (`CHEMBL2005186`, `60–105 nM`), hydroxyfasudil (`CHEMBL1233300`, `194 nM`). *QC flags:* `CHEMBL1607739` (Nrf2 qHTS `130 nM`) and `CHEMBL1888890` (APEX1 qHTS `843.7 nM`) — mandate detergent (`0.01% Triton X-100`), ATP-competition, and SPR/DSF stoichiometry checks.

## 5. Falsifiable Potency-Cliff Hypothesis & Decision Gate
Because `md_rmsd_mean_A = 3.179 A`, run 10-point `IC50` at ATP `Km` and `10x Km` across ROCK2, ROCK1, and cardiac myosin ATPase:
1. **Hinge Cliff (`#2` vs `#6`, `N1-H→Me`):** True **MET172** binding predicts **`>= 10x` potency loss (`ΔΔG >= +1.4 kcal/mol`)** for `CHEMBL1885569` at identical `ALogP` (`1.26` vs `1.25`). Flat SAR (`<= 2x`) **falsifies canonical hinge binding**.
2. **N3 Vector Cliff (`Seed → #1 → #2 → #3`):** Monotonic drop (`THP > iPr >= Me > H`, `>= 10x`) confirms **VAL106/LEU221/ALA119** packing; `#3 ≈ #1` places `N3` in solvent (**ARG100/GLY99**).
3. **Aryl Geometry Cliff (`#2 → #4 → #5`):** `>= 5x` loss on `#4` rescued `>= 2–3x` by `#5` (`m-Me`) confirms sp3-directed packing against **MET169/ILE98/PHE384**.

**Gate:** **GO** to homochiral `WO2020092208A1` analogs (`des-F`, `(6R,7R)`, `N1-Me`-delocamten) only if `Seed` gives ATP-competitive `ROCK2 IC50 <= 1 uM`, `#6` loses `>= 10x` vs `#2`, and SPR/DSF confirms `1:1` binding. **KILL** if `IC50 > 10 uM`, `#2 ≈ #6`, or myosin selectivity `<10x`.

## 6. Verified Citations
- **DBs:** `CHEMBL6068426`, `CHEMBL2973`/`O75116`, `CHEMBL3231`/`Q13464`, `CHEMBL4297517`, `CHEMBL1607739`, `CHEMBL3274239`, `CHEMBL1888890`, `CHEMBL1376575`, `CHEMBL1885569`, `CHEMBL1866881`, `CHEMBL2005186`, `CHEMBL4594250`, `CHEMBL38380`, `CHEMBL5131572`, `DB21711`, `DB14921`, `CHEBI:760337`, `IE5886BN8T`.
- **Structural:** PDB `7P6N` (`PMID:35816678`, `DOI:10.1021/acs.jmedchem.2c00474`, KLIFS `14314`).
- **Clinical/Lit/Patent:** `NCT05556343`, `NCT06122779`, `NCT05304533`, `NCT05405543`, `NCT05686096`, `NCT07248839`, openFDA NDA 214998, `PMID:39347697` (`DOI:10.1001/jamacardio.2024.3810`), `PMID:40867543`, `PMID:42054462`, `WO2020092208A1` / `US20250034129A1`.