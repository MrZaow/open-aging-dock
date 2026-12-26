<!-- task_key=red_team_audit:rock2_BROAD_00742 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: BMS-626529 (Temsavir) vs. ROCK2 (`CHEMBL2973`)

**Candidate:** `rock2_BROAD_00742` | `BROAD_00742` | BMS-626529 (**temsavir**, active moiety of **fostemsavir**)  
**Prior Verdict:** `PROMISING_NOVEL` (listed `Phase 3`)  
**Audit Verdict:** **`NEEDS_COUNTER_SCREEN`** (downgraded confidence; gate on biochemical ROCK2/ROCK1 IC50 before any efficacy study)

---

## 1. Critique of `prior_verdict` & `prior_reason`

The prior assessment rightly noted sub-µM human exposure and chronic clinical safety, **but missed five critical gaps**:

1. **Outdated phase:** Task lists `Phase 3` and ChEMBL lists temsavir (`CHEMBL3301620`) as `max_phase = 2.0`. In reality, its phosphonooxymethyl prodrug **fostemsavir tromethamine** (`CHEMBL3301598`, parent `CHEMBL3301594`, BMS-663068, **Rukobia**) is **FDA-approved (July 2, 2020; `NDA 212950`)** and **EMA-approved (Feb 2021; `EMEA/H/C/005011`)** (`max_phase = 4.0`).
2. **No hinge-binding contacts (high false-positive risk):** Mapping the docked residues onto human ROCK2 (`UniProt: O75116`, kinase domain `92–354`) reveals **P-loop (`IGRGAFGEV`, `ILE98–PHE103`)**, `LYS121`, `LEU123`, `PHE136`, catalytic loop `ASP218` (downstream of proton-acceptor `ASP214`), and **DFG (`ASP232`)**—with **zero contacts to the canonical hinge `GLU170–TYR171–MET172–PRO173` (`EYMP`) or gatekeeper `MET169`**. Temsavir is a **6-azaindole** (`1H-pyrrolo[2,3-c]pyridine`), *not* a classic 7-azaindole bidentate hinge-binder. Its `-20.59 kcal/mol` MD interaction energy (`-0.59 kcal/mol` per heavy atom, 35 HA) despite `-10.004 kcal/mol` docking and `1.388 A` RMSD resembles nonspecific packing of an acceptor-rich core (`HBA = 8`, `QED = 0.3448`).
3. **Zero experimental ROCK2/kinase data:** All **171 ChEMBL records** for `CHEMBL3301620` across **37 targets** contain **0 kinase assays** and **0 ROCK1/ROCK2 entries**. Temsavir was optimized strictly for HIV-1 gp120's Phe43 cavity (`Kd = 0.83 nM`, `PDB: 5U7O`, 3.03 A).
4. **Upper `Cmax,u` skew & QTc ceiling:** The prior `~690 nM` upper figure stems from literature `fu = 0.185` (`CHEMBL4007461`), whereas regulatory labels report **`88.4%` bound (`fu = 0.116`)**, yielding **`Cmax,u = 433.6 nM`**, **`Cavg,u = 263.4 nM`**, **`Ctau,u = 117.1 nM`**. Escalation above `600 mg BID` is **blocked by QTcF prolongation** (`PMID:32027457`).
5. **BBB exclusion & IP:** `TPSA = 126.31 A^2` plus **P-gp/BCRP efflux** blocks CNS exposure; US patents extend to **2027–2029**.

---

## 2. Novelty & ChEMBL Off-Target Audit

* **EuropePMC / PubMed:** Contrary to the pre-fetch 429 error, EuropePMC returned **3 co-occurrence hits** (`temsavir/BMS-626529/fostemsavir` + `ROCK2/ROCK1/Rho kinase`), **none** reporting experimental ROCK2 activity: `PMID:33161343` (Motati et al., *Bioorg Med Chem* 2020; azaindole review), `PMID:30317409` (Peterson & MacLean, *J Neuroimmune Pharmacol* 2019; macrophage reservoirs), and `PMC9585422` (HIV Glasgow 2022 supplement).
* **ChEMBL (`CHEMBL3301620`, 171 rows / 37 targets):**
  * **Primary viral target:** HIV-1 gp120 (`CHEMBL1293311`: `Kd = 0.83 nM`, `t1/2,dissoc = 7.63 h`, `PMID:29920093`; `CHEMBL378`: `EC50 = 0.4–16.2 nM`; `PMID:22547625` reports `<10 nM` for most isolates, >6-log spread).
  * **Host enzymes:** `CYP1A2/2B6/2C8/2C9/2C19/2D6/3A4` `IC50 >= 25 uM` (`CHEMBL4007461`, `PMID:28266845`; `CHEMBL4715822`, `PMID:29860061`); earlier `CHEMBL4130629` (`PMID:29920093`) notes `CYP3A4 IC50 >= 1 uM` and a `PXR` (`CHEMBL3401`) entry. `HDAC6` (`CHEMBL1865`) **inactive** (`12.79%`, `-1.39%`; `CHEMBL4808148`). SARS-CoV-2 3CL-Pro `4.19%` at `20 uM` (`CHEMBL4495564`).
  * **hERG (`CHEMBL240`):** `17.4%` inhibition (CHO, `CHEMBL4007461`); **`IC50 = 21.9 uM`** (HEK293, `CHEMBL4715822`, `PMID:29860061`); EMA `EMEA/H/C/005011` RMP nominal **`IC50 = 27 uM` (`12.8 ug/mL`)**.
  * **Cytotoxicity:** `CC50 > 200 uM` across 10 human cell lines (incl. HepG2, HEK293, HeLa); `PBMC CC50 = 192 uM` (`CHEMBL4033779`, `PMID:29271653`).
  * **Kinases / ROCK:** **0 entries.** Regulatory summaries note clean off-target profiling, yet no quantitative public ROCK2 IC50 exists—hence a true experimental gap.

---

## 3. SAR & Structural Benchmark

| Metric | **BMS-626529** | **Fasudil** (`CHEMBL541388`) | **Y-27632** (`CHEMBL1994526`) | **Belumosudil** (`CHEMBL2005186`) |
| :--- | :--- | :--- | :--- | :--- |
| CAS / Salt | `701213-36-7` | — | — | Mesylate `CHEMBL4802130` |
| Core | `4-OMe-7-(3-Me-1,2,4-triazol-1-yl)-6-azaindole` | Isoquinoline-sulfonamide | 4-Aminopyridine amide | Quinazolinone indazole |
| MW / TPSA (`A^2`) | **473.49 / 126.31** | 327.84 / 62.30 | 247.34 / 68.01 | 452.52 / 104.82 |
| ALogP / HBD / HBA / QED | 1.63 / 1 / 8 / **0.34** | — / — / — / 0.90 | — / — / — / 0.86 | — / — / — / 0.33 |
| ROCK2 Potency | **Unknown (0 assays)** | `IC50 = 508.8 nM` (ChEMBL) | `Ki = 79.4 nM` (ChEMBL) | `IC50 = 100 nM` (FDA; `~30x` vs ROCK1 `3 uM`) |
| Hinge (`EYMP 170–173`) | **Absent** (P-loop/DFG) | Yes (M172) | Yes (M172) | Yes (hinge dyad) |

The `3-Me-1,2,4-triazole` (added to mitigate early analog hERG/CYP3A4 liability, `PMID:29271653`), `4-OMe`, and bulky `3-glyoxamide benzoylpiperazine` enforce a gp120-tuned coplanar geometry (`Tanimoto = 0.2247`). Lacking `EYMP` hinge H-bonds (cf. ROCK2 PDBs `4L6Q`, `6ED6`, `7JNT`), potent ATP-competitive inhibition is **structurally unlikely**.

---

## 4. Human PK, Free-Concentration Math & Formulation

Temsavir steady-state PK after **fostemsavir ER `600 mg BID`** (`NDA 212950`, HTE HIV-1; `PMID:38395761`, `PMID:40320754`; MW `473.49`):

| Parameter | Total | Free (`fu = 0.116`, Label `88.4%`) | Free (`fu = 0.185`, ChEMBL) | Source / Note |
| :--- | :--- | :--- | :--- | :--- |
| Oral `%F` | **`26.9%`** | — | — | Via prodrug; parent dissolution-limited (`PMID:29920093`) |
| `Cmax` (ss) | `1,770 ng/mL` (`3.74 uM`) | **`433.6 nM`** | `691.6 nM` | CV `~39.9%`, `NDA 212950` |
| `Cavg` (`AUC_tau/12`) | `1,075 ng/mL` (`2.27 uM`) | **`263.4 nM`** | `420.0 nM` | `AUC_tau = 12,900 ng*h/mL` |
| `Ctau` (12 h) | `478 ng/mL` (`1.01 uM`) | **`117.1 nM`** | `186.8 nM` | `t1/2 ~ 11 h` |
| High-fat (`1.81x` AUC) | `Cavg ~ 4.11 uM` | `~476.7 nM` | `~760.2 nM` | With or without food |
| `2,400 mg BID` (`4x`) | `~14.95 uM` (est.) | **`~1,735 nM`** | `~2,766 nM` | QTcF `>10 ms` (`PMID:32027457`) |

**Occupancy vs. hypothetical ROCK2 `IC50`** (`fu = 0.116`, `Occ = C_u / (C_u + IC50)`):

| Hypoth. `IC50` | `Cmax,u / IC50` | `Cavg,u / IC50` | `Ctau,u / IC50` | Occ. `Cmax / Cavg / Ctau` |
| :--- | :--- | :--- | :--- | :--- |
| `50 nM` | `8.67x` | `5.27x` | `2.34x` | `89.7% / 84.0% / 70.1%` |
| `100 nM` | `4.34x` | `2.63x` | `1.17x` | `81.3% / 72.5% / 53.9%` |
| `200 nM` | `2.17x` | `1.32x` | `0.59x` | `68.4% / 56.8% / 36.9%` |
| `500 nM` | `0.87x` | `0.53x` | `0.23x` | `46.4% / 34.5% / 19.0%` |
| `1,000 nM` | `0.43x` | `0.26x` | `0.12x` | `30.2% / 20.8% / 10.5%` |
| `5,000 nM` | `0.09x` | `0.05x` | `0.02x` | `8.0% / 5.0% / 2.3%` |
| `10,000 nM` | `0.04x` | `0.03x` | `0.01x` | `4.2% / 2.6% / 1.2%` |

**Cheng-Prusoff reality:** At `[ATP] = 1 mM` (illustrative ROCK2 `Km,ATP = 15–40 uM`), `IC50,cell` shifts **`26–68x` above `Ki`**. Sustained 50% occupancy at `Cavg,u = 263 nM` demands `Ki <= 263 nM` (biochem `IC50` at `10 uM` ATP `~329–439 nM`; cellular `IC50` up to `~17.8 uM` at `68x` shift). By comparison, **belumosudil** (`Cmax,total = 2.39 ug/mL = 5.28 uM`; `99.9% HSA`/`98.6% AAG` → `Cmax,u ~ 5.3–74 nM`) succeeds clinically with **`ROCK2 IC50 = 100 nM`**. Unmodified BMS-626529 is dissolution-limited orally (`PMID:29920093`), requiring **fostemsavir ER** (GI alkaline-phosphatase cleavage).

---

## 5. Chronic Safety, DDIs, BBB & IP/FTO

* **Long-term safety (`BRIGHTE`, `NCT02362503`):** 48-wk (`PMID:32212519`) and **240-wk (~5-yr)** data (`PMID:37751019`, `n = 371`) show **8% (`30/371`)** AE discontinuations; 35 deaths (`9%`) reflected advanced AIDS/infections. No adjustment for Child-Pugh A/B or renal impairment (`NCT02674581`, `NCT02467335`).
* **QTc ceiling:** TQT study (`PMID:32027457`): `1,200 mg` `ddQTcF = 4.3 ms` (upper 90% CI `<10 ms`), whereas **`2,400 mg BID` hit `11.2 ms` (upper 90% CI `13.2 ms`)**. hERG margin (`21.9–27 uM`) is **`50.5–62.3x`** over `Cmax,u = 434 nM` (`31.7–39.0x` at `fu = 0.185`), falling to **`12.6–15.6x`** at `4x`—**blocking dose escalation**.
* **Clearance & DDIs:** Esterase hydrolysis (**~36.1%** → `BMS-646915`) + CYP3A4 (**~21.2%** → `BMS-930644`). **Rifampin** cuts AUC **`~82%`** (**contraindicated**). Inhibits **OATP1B1 (`32 uM`), OATP1B3 (`16 uM`), BCRP (`12.4 uM`)**: **rosuvastatin** `AUC +69%`/`Cmax +78%`; **ethinyl estradiol** `AUC +39%`/`Cmax +40%` (cap `<=30 ug/day`). Low OCT1/OCT2/MATE1/2K risk (`PMID:38988092`).
* **DILI:** Mild/moderate ALT/AST flares mostly in HBV/HCV+IRIS; dog biliary pigment/ALP/AST changes. Monitor LFTs chronically.
* **Primary pharmacology:** gp120 blockade spares host receptors, **but** monotherapy in undiagnosed HIV-1+ individuals risks resistance selection—screen HIV pre-dosing.
* **BBB / CNS:** `TPSA 126.3 A^2`, **P-gp/BCRP substrate**, very low rat brain penetration (`EMEA/H/C/005011`). **No CNS aging fit.**
* **IP / FTO:** Orange Book (`NDA 212950`): **`US 7,745,625` (DS, exp. Nov 19, 2027)** and **`US 8,168,615` (DP, exp. July 13, 2029)**; high-cost ViiV specialty ARV, no MPP generic license.

---

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Target Validation / Docking** | 0 ROCK2/kinase assays; misses hinge `EYMP 170–173`; 6-azaindole | **HIGH** | `CHEMBL3301620` (171 rows, 0 kinases); `UniProt: O75116`; MD `-20.59 kcal/mol` |
| **BBB / CNS Access** | `TPSA 126.3 A^2`; P-gp/BCRP efflux; minimal rat brain uptake | **HIGH** | `CHEMBL3301620`; `EMEA/H/C/005011` |
| **Free Exposure vs. Potency** | `Cavg,u = 263 nM` / `Ctau,u = 117 nM`; needs sub-`300 nM` Ki | **MEDIUM–HIGH** | `NDA 212950` (`fu = 0.116`); Cheng-Prusoff |
| **QTc Escalation Ceiling** | `ddQTcF = 11.2 ms` (CI `13.2 ms`) at `2,400 mg BID` | **MEDIUM** | `PMID:32027457`; hERG `21.9–27 uM` |
| **DDIs / Transporters** | Rifampin `-82%` AUC; OATP1B1/1B3/BCRP (statins, EE) | **MEDIUM** | `NDA 212950`; `EMEA/H/C/005011` |
| **Formulation / IP** | Prodrug required (`F = 26.9%`); US patents to 2027–2029 | **MEDIUM** | `PMID:29920093`; `US 7,745,625`, `US 8,168,615` |
| **DILI / Hepatic** | ALT/AST mostly HBV/HCV+IRIS; dog biliary tox | **LOW–MEDIUM** | `PMID:37751019`; `EMEA/H/C/005011` |
| **HIV Resistance** | Monotherapy in undiagnosed HIV-1+ selects escape | **LOW–MEDIUM** | `Kd = 0.83 nM` (`CHEMBL1293311`); `PMID:22547625` |

---

## 7. Counter-Screen Protocol & Go/No-Go Gates

1. **Tier 1 Biochemical Gate:** 10-point `ROCK2` (`O75116`) + `ROCK1` enzymatic IC50 with **temsavir (`BMS-626529`)** at `10 uM` and `1 mM` ATP (fasudil/belumosudil controls, `0.01–30 uM`). **NO-GO:** `IC50 > 1 uM` (kill immediately; QTc blocks escalation). **GO:** `IC50 <= 300 nM` (+ ATP-competition check).
2. **Tier 2 Cellular / Kinome Gate:** Human fibroblast `pMYPT1 (Thr853)` in 10% serum (`IC50,cell <= 1–2 uM`) + `20–50` AGC/kinase panel.
3. **If Positive:** Peripheral non-CNS fibrosis/aging only, via **fostemsavir ER** (`<=600 mg BID`), baseline HIV-1 screen, LFT & statin-DDI monitoring.