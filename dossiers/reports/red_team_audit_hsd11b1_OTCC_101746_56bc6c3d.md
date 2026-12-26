<!-- task_key=red_team_audit:hsd11b1_OTCC_101746 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Sesamolin (`OTCC_101746` / `CHEMBL2059646`) vs 11β-HSD1 (`P28845` / `CHEMBL4235`)

## Verdict: `DOWNGRADE_RISK` (superseding `UNCERTAIN_NEEDS_DATA`)

Sesamolin should **not** remain in `UNCERTAIN_NEEDS_DATA`. Two points in `prior_reason` overstate barriers: rat intact sesamolin accumulates **33–46× higher in serum** than sesamin (`PMID:17217563`) with high permeability (`Papp = 20.53×10⁻⁶ cm/s`, `PMID:36483743`), and `CYP46A1` inhibition (`IC50 3.34 µM`) is unlikely to engage CNS at expected human `Cmax,u`. However, **stronger disqualifiers** were missed:
1. **Failed catalytic anchoring**: `HBD=0`, `RMSD=3.11 Å`, and **zero contact with `SER170`/`TYR183`/`LYS187`** (vs PDB `2RBE`, 1.9 Å), undermining plausibility of potent (`<20 nM`) 11β-HSD1 inhibition.
2. **Labile/reactive chemotype**: ChEMBL **`acetal` alert** (`[#6]-O[CH1](-[#6])O-[#6]`) driving acid cleavage to sesamol/sesaminol (`Ea 35.78±1.21 kJ/mol`, `PMID:39855136`) plus **dual 1,3-benzodioxole (MDP) rings**—classic CYP mechanism-based inactivation (MBI) alerts confirmed in congeners sesamin (`CYP4F2`, `CYP2C9`) and sesaminol (`CYP2C19`/`3A4`/`2D6`).
3. **New tox flags**: Zebrafish `10–50 µM` causes malformations, **bradycardia**, suppressed angiogenesis/erythropoiesis, and **162 downregulated proteins** (`PMID:35227877`, `PMID:40819700`); cleavage product sesamol (`CHEMBL1517998`) undergoes tyrosinase bioactivation to reactive `sesamol-5,6-quinone` (`PMID:42883844`).
4. **Missing core evidence**: 0 `CHEMBL4235`/`CHEMBL3746` records, no isolated human PK/`fu`, and no `hERG`/`Ames`/`DILI`/GLP tox (`PMID:34641392`).

## 1. Challenge to `prior_verdict` & `prior_reason`

| Prior Claim | Audit Finding | Shift |
| :--- | :--- | :--- |
| Novel vs `HSD11B1` (`P28845`) | Confirmed: `CHEMBL2059646` has 9 ChEMBL acts (0 on `CHEMBL4235`/`3746`); 10 ≥57%-sim. analogs (sesamin `CHEMBL252915`, asarinin `CHEMBL43469`, fargesin `CHEMBL2442732`, piperitol `CHEMBL2011540`) have **0** `HSD11B1/2` acts; 3 narrow EuropePMC hits lack enzymatic `IC50`/`Ki`. | Confirmed; weak class prior. |
| Marginal MD (`RMSD 3.11 Å`) | Understated: `-10.27 kcal/mol` (`LE 0.380 kcal/mol/HA`, 27 HA) lacks `SER170`/`TYR183` H-bonds; likely hydrophobic-burial bias of a rigid `HBD=0` polycycle. | **Worsened** |
| Low human `%F`/`Cmax` | Nuanced: ~75% of 1% dietary sesamolin exits unmetabolized in rat feces (`PMID:9614163`), yet intact serum accumulation is **33–46× sesamin** (liver **7–10×**; `PMID:17217563`, `PMID:19352061`) with MDCK-MDR1 `Papp=20.53×10⁻⁶ cm/s`, efflux `<1` (`PMID:36483743`). Poor PK is dissolution/acid-driven, not proven zero. | **Reframed** |
| `CYP46A1 IC50 3.34 µM` | Verified (`Ki 4.02 µM`, mixed partial competitive, `PMC9722955`/`PMID:36483743`), but `Cmax,u/IC50` is `0.00002–0.005` (`<<0.02`). Hepatic/gut `CYP2C9/2C19/3A4/4F2` MBI poses higher DDI risk. | **Rebalanced** |
| Missing `hERG`/`Ames`/`DILI` | Still absent, plus **unflagged zebrafish developmental/cardiac tox** (`PMID:35227877`, `40819700`) and **sesamol quinone bioactivation** (`PMID:42883844`). | **Worsened** |

## 2. Structural Biology, SAR & Benchmarks

**Properties (`CHEMBL2059646`, CAS `526-07-8`, InChIKey `ZZMNWJVJUKMZJY-AFHBHXEDSA-N`)**: `C20H18O7`, MW `370.36`, ALogP `2.88`, TPSA `64.61 Å²`, HBA `7`, **HBD `0`**, RB `3`, QED `0.82`, NP-likeness `1.16`, Ro5 `0`, MP `94–95 °C`, aq. sol. `<0.1 mg/mL` (`<270 µM`, `PMID:34641392`).

**Active-site audit vs PDB `2RBE` (`P28845`, 1.9 Å, ligand `ZMG`, ≤4.0 Å Chain A contacts)**:
- Overlap (6/13): `ILE121_A`, `LEU126_A`, `LEU171_A`, `ALA172_A`, `LEU217_A`, `ALA223_A` (lipophilic tunnel).
- Missing (7/13): **`SER170_A`**, **`TYR183_A`** (catalytic proton acceptor), `TYR177_A`, `VAL180_A`, `LEU215_A`, `GLY216_A`, `VAL227_A`. Extra docked contacts: `THR124_A`, `THR222_A`, `ALA226_A`, `NDP501_A`.

| Compound | ChEMBL | Phase | MW/ALogP/TPSA/HBD | `11β-HSD1` (`CHEMBL4235`) | `11β-HSD2` (`CHEMBL3746`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sesamolin** | `CHEMBL2059646` | OTC | 370.4/2.88/64.6/**0** | No data (dock `-10.27`) | No data |
| **AZD8329** | `CHEMBL2177609` | Clin | 421.5/4.42/84.2/**2** | `IC50 2.0, 9.0 nM` | `IC50 >30,000 nM` |
| **BI-187004** | `CHEMBL3669417` | Ph2 | — | `IC50 26.0 nM` | — |
| **Emestedastat** | `CHEMBL6068050` | Ph2 | 381.5/2.58/95.0/**2** | 69–80% CNS PET occ. (10 mg/d) | Selective (`PMID:38250767`) |
| **Carbenoxolone** | `CHEMBL499915` | Ph4 | 570.8/6.83/118/**2** | `IC50 40–1,630 nM`; `Ki 62 nM` | `IC50 170 nM` (non-sel.) |

Every benchmark has `HBD=2` and polar triad anchoring. For sesamolin (`max_tanimoto=0.1446`), `10 nM`/`1 µM`/`10 µM` map to `ΔG -10.91/-8.18/-6.82 kcal/mol` (`LLE 5.12/3.12/2.12`). While sesamolin binds bacterial *H. pylori* HsrA (`KD 17.08 nM`, `PMID:41322602`, noting microbiome off-target risk), docking `-10.27 kcal/mol` implies unverified `<30 nM` affinity.

## 3. Quantitative PK, Free-Concentration Math & Formulation

- **Human data**: No isolated sesamolin PK or `fu`. Completed trials `NCT05396079` (n=12 T2DM) and `NCT04608747` (n=20 healthy) dosed whole **tahini** (oxidative/endothelial endpoints; no cortisol/ACTH/HSD11B1). Dietary lignan intake: `13.3–18.4 mg/d` (Korea, `PMID:32235516`); seed content `1.52–3.76 mg/g` (`PMID:30906055`).
- **Congener benchmark — Sesamin (`PMID:24014208`)**: 50 mg/d 1:1 sesamin/episesamin ×28 d (n=48 safety, n=10 PK): `Tmax 5.0 h`, steady state d7, no accumulation/SAEs; SC-1 `t1/2 2.4 h`, episesamin `7.1 h`, EC-1 `3.4 h`. Secondary reviews cite `Cmax ≈7.6 nM` sesamin / `54 nM` episesamin (*indicative; not in abstract*).

**Free-Concentration Model** (70 kg, `Vd=200 L`, slow-absorption factor `0.5`, MW `370.36`, assumed `fu=0.05` / `0.01`):

| Scenario | `Cmax,tot` (nM) | `Cmax,u` (`fu` 0.05/0.01, nM) | Req. `IC50` (50%/80% occ., `fu=0.05`) | `Cmax,u/CYP46A1` (`3,340 nM`) |
| :--- | :---: | :---: | :---: | :---: |
| Sesamin-like (`1×`) | 7.6 | 0.38 / 0.08 | ≤0.38 / ≤0.10 nM | 0.00011 / 0.00002 |
| `33×` rat (`PMID:17217563`) | 250.8 | 12.5 / 2.51 | ≤12.5 / ≤3.1 nM | 0.0037 / 0.00075 |
| `46×` rat (`PMID:17217563`) | 349.6 | 17.5 / 3.50 | ≤17.5 / ≤4.4 nM | 0.0052 / 0.0010 |
| 25 mg, `F=5%` | 8.4 | 0.42 / 0.08 | ≤0.42 / ≤0.11 nM | 0.00013 / 0.00002 |
| 100 mg, `F=20%` | 135.0 | 6.75 / 1.35 | ≤6.75 / ≤1.69 nM | 0.0020 / 0.00040 |
| 500 mg, `F=20%` | 675.0 | 33.8 / 6.75 | ≤33.8 / ≤8.44 nM | 0.010 / 0.0020 |
| 500 mg, `F=50%` | 1,687.5 | 84.4 / 16.9 | ≤84.4 / ≤21.1 nM | 0.025 / 0.0051 |

At `25–100 mg`, reaching 30–60% occupancy (`PMID:38250767`) requires **`IC50 ≤0.4–17 nM`**; a `1–10 µM` hit misses by **60–25,000×**. Theoretical gut `[I]gut` at 25 mg reaches `270 µM` (near `<270 µM` sol. ceiling), giving `[I]gut/IC50(CYP3A4 surrogate 0.86 µM) >100` (FDA `R1,gut ≥11`). **Formulation**: Enteric lipid/SNEDDS or nanocellulose Pickering emulsions (`PMID:39732237`) can address poor solubility (`<0.1 mg/mL`) and gastric cleavage (`PMID:39855136`), but cannot fix weak potency or dual-MDP hepatic MBI—and increase systemic tox/DDI exposure.

## 4. Safety, CYP/MBI & Translational Context

- **CYP/DDI**: Direct `CYP46A1` inhibition (`IC50 3.34 µM`, `Ki 4.02 µM`, `PMID:36483743`). Congener **sesamin** causes NADPH-dependent `CYP4F2` MBI (`IC50 0.381 µM`, `KI 1.12 µM`, `kinact 0.354 min⁻¹`, `PMID:32238710`; drives γ-tocopherol elevation), forms an unstable 459 nm `CYP2C9` MI complex (no rat diclofenac DDI at 10–100 mg/kg ×3 d, `PMID:26516586`; S-warfarin `Ki 13.1–15.7 µM`, `PMID:32601017`; `CHEMBL3525932`/`PMID:22752007`: `CYP2C9 Km 5.4 µM`, `CYP1A2 Km 15 µM`), and poses high-dose `CYP2C9`/`2C19` FDI risk (e.g., phenytoin, `PMID:41799916`). **Sesaminol** inhibits `CYP2C19` (`0.69`), `CYP3A4` (`0.86`), `CYP2D6` (`1.33`), `CYP1A2` (`3.57`), and `CYP2C9` (`3.93 µM`, `PMID:22894606`).
- **Chronic/acute tox**: Zebrafish `10–50 µM` (72 h) induces malformations, **bradycardia**, anti-angiogenesis, erythropoiesis defects, and downregulated `sod1`/`cat`/`gstp2` (`PMID:35227877`); `25–50 µM` causes yolk edema, spinal curvature, clots, and **162 downregulated proteins** incl. ATP synthase/HSPs (`PMID:40819700`). Margin vs est. human `Cmax,u` (`~0.1–17 nM`) is `>500×`, yet pregnancy/high-dose chronic use lacks safety data. Metabolite **sesamol** (`CHEMBL1517998`, `CYP3A4` `15.85 µM`, `CHEMBL1201862`) induces rat forestomach ulcers/hyperplasia at 2% diet (`PMID:3108210`, species-specific non-genotoxic high-dose effect) and **tyrosinase-mediated `sesamol-5,6-quinone` bioactivation** (NAC adducts, H₂O₂, GSH depletion, cytotoxicity in human tyrosinase-293T/B16BL6 cells, `PMID:42883844`).
- **Gaps & class risks**: Isolated sesamolin lacks `hERG`/QT, `Ames`, `DILI`, and GLP tox (sesamin mouse `LD50 >2,000 mg/kg`, 600 mg/kg NOAEL, `PMID:43151465`, does not substitute). Selective `11β-HSD1` inhibition elevates compensatory **ACTH** while sparing cortisol (`PMID:39748632`); unselective `11β-HSD2` blockade causes hypertension/hypokalemia. High `Papp` (`TPSA 64.6 Å²`, `HBD=0`) favors BBB entry. **IP/FTO**: No `HSD11B1`/`CYP46A1` patent claims found; natural-product composition-of-matter is unpatentable (weak formulation/use moat).

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| Target Validation | 0 `HSD11B1` data for sesamolin or 10 ≥57%-sim. lignans | **HIGH** | `CHEMBL2059646`, `CHEMBL4235` (0/6,441) |
| Structural/MD Fit | `HBD=0`, `RMSD 3.11 Å`, misses `SER170`/`TYR183` (6/13 `2RBE`) | **HIGH** | PDB `2RBE`, `P28845`, task MD |
| Acid Stability | ChEMBL `acetal` alert; cleavage `Ea 35.8 kJ/mol` | **HIGH** | ChEMBL alerts, `PMID:39855136` |
| Human PK / Potency Bar | No human PK/`fu`; needs `IC50 ≤0.4–17 nM`; 75% rat fecal loss | **HIGH** | `PMID:9614163`, `17217563`, `24014208` |
| CYP/MBI & Gut DDI | Dual MDP; `CYP46A1 3.34 µM`; congener `CYP4F2`/`2C9`/`3A4`/`2C19` | **HIGH** | `PMID:36483743`, `32238710`, `22894606`, `41799916` |
| Dev./Cardiac Tox | Zebrafish `10–50 µM` bradycardia, 162 proteins down | **MED–HIGH** | `PMID:35227877`, `PMID:40819700` |
| Metabolite Reactivity | Sesamol `5,6-quinone` bioactivation; rat forestomach ulcers | **MEDIUM** | `PMID:42883844`, `PMID:3108210` |
| `hERG`/`Ames`/`DILI` | No isolated sesamolin experimental data | **MEDIUM** | `PMID:34641392`, ChEMBL |
| `HSD11B2` Selectivity | Unmeasured; non-selectivity causes mineralocorticoid excess | **MEDIUM** | `CHEMBL3746`, `CHEMBL499915` |
| CNS/BBB & `CYP46A1` | High `Papp` (non-P-gp), but `Cmax,u/IC50 <0.006` | **LOW–MED** | `PMID:36483743`, PK math |
| IP / FTO Moat | Unpatentable NP; no `HSD11B1` claims; weak use-only moat | **MEDIUM** | Patent/literature search |

## 6. Kill-Switch Protocol (Only If Rescue Considered)

Do **not** advance in vivo unless Gate 1 passes:
1. **Gate 1**: Recombinant human `11β-HSD1`/`11β-HSD2` `IC50` (controls: `AZD8329`, `carbenoxolone`). **Kill if `HSD11B1 IC50 >100 nM` or selectivity `<100×`.**
2. **Gate 2**: SGF (`pH 1.2`, 37 °C, 2 h) stability, human `fu` (equilibrium dialysis), `CYP2C9`/`2C19`/`3A4`/`4F2` ±NADPH TDI (`KI`/`kinact`).
3. **Gate 3**: Manual patch-clamp `hERG`, `Ames` ±S9, primary human hepatocyte tox + GSH trapping.