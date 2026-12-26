<!-- task_key=deep_red_team:cd38_BROAD_04267:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: TC-O-9311 (`cd38_BROAD_04267`)

## 1. Executive Verdict: **`DOWNGRADE_RISK`**

**TC-O-9311** (`CHEMBL3633893`, `CAS 444932-31-4`, `CID 3376937`, `InChIKey: KPTMSQHTGZMEFU-UHFFFAOYSA-N`) is a **public-domain GPR139 tool agonist** (`C20H19N3O4`, MW `365.39`, ALogP `3.32`, PSA `88.69 Å²`, HBD `3`, HBA `4`, RTB `4`, 3 aromatic rings, QED `0.62`). Round-1 triage rated it `PROMISING_NOVEL` (`PAINS=0`, docking `-10.491 kcal/mol`, MD RMSD `1.405 Å`, interaction `-35.37 kcal/mol`). Deep red-teaming **refutes the "clean scaffold" premise** via five downgrade triggers:

1. **Five ChEMBL structural alerts** (`Glaxo: R17 acylhydrazide`, `Dundee: Oxygen-nitrogen single bond`, `MLSMR: Hetero_hetero / hydrazine / acyl hydrazine`) conferring hydrolysis, DILI, reactive-metabolite, **1-naphthylamine (`CAS 134-32-7`, Ames+/S9)**, and assay-interference risks.
2. **Zero experimental CD38 activity** (`0` records in `CHEMBL4660`), with canonical catalytic nucleophile **`Glu226`** (`UniProt P28907`) absent from the contact list.
3. **Potent off-targets:** `GPR139` (`EC50 = 43.0 nM`, `Emax = 125%`; `CHEMBL3632455`), **newly identified `FFAR4` (`GPR120`) dose-response hit (`EC50 = 3,000.42 nM`, `CHEMBL5442702`)**, and widespread negative `%Inhib` PRESTO-Tango anomalies (`0.4–10 µM`).
4. **Poor CNS exposure (`b/p = 0.03`) and adverse free margin** vs `GPR139` (`1.3–12.9×` above `EC50` at implied rat total plasma `5.56 µM`, `fu,p = 0.01–0.10`).
5. **No AMES, hERG, DILI, QT, CYP, or repeat-dose tox data** for a target requiring **chronic** dosing, plus **no CoM IP**.

---

## 2. Patent / FTO & Prior-Art Audit

| Dimension | Verified Prior Art / Patents | Assignee / Source | FTO & IP Impact |
| :--- | :--- | :--- | :--- |
| **CoM IP** | Compound **1a** (`EC50 = 39 nM`, rat `b/p = 0.03`), *ACS Med. Chem. Lett.* 2011 (`PMID:24900311`, `DOI:10.1021/ml100293q`); 1-step synthesis (3,5-dimethoxybenzohydrazide + 1-naphthyl isocyanate); sold by Sigma, Cayman, Tocris, MCE. | Public domain (Lundbeck / SIMM) | **CoM IP exhausted.** No proprietary composition claim viable on TC-O-9311. |
| **GPR139 Patents** | `WO2014152917`, `US9556130`, `US11173161`, `EP-3221298-B1` (`CHEMBL4742386`); `WO2016081736` (4-oxo-3,4-dihydro-1,2,3-benzotriazines, e.g. `TAK-041`/`CHEMBL4779773`). | Takeda Pharmaceutical / Takeda CA | **No block.** Distinct bicyclic core vs acyclic acylsemicarbazide; TC-O-9311 is background prior art. |
| **CD38 Patents** | `WO2016087975A1`, `US9840496B2` (thiazoloquin(az)olin(on)es incl. `78c`/`CHEMBL3426034`). | GlaxoSmithKline IP (No. 2) Ltd. | **No CoM block** (max Tanimoto `0.2239`). Review broad CD38/NAD+ MoU claims before clinical pursuit. |
| **Aging MoU IP** | `0` PubMed/EuropePMC/CT.gov hits tying `TC-O-9311` to `CD38`, aging, or NAD+. | EuropePMC / CT.gov | Potential MoU IP *only if* validated; low value without a new alert-free CoM scaffold. |

**Conclusion:** **Not a `PATENT_BLOCK`**, but **public-domain tool compound** with poor commercial IP leverage; counsel should confirm WIPO/Espacenet Markush & pre-2011 CN/JP acylsemicarbazide clearance.

---

## 3. Structural Alerts, Reactive Metabolites & Assay Interference

Despite `PAINS=0`, `CHEMBL3633893` triggers **5 structural alerts** (vs **`0`** on `CHEMBL1730500` and `TAK-041`/`CHEMBL4779773`, and `2` MLSMR alerts on `JNJ-63533054`/`CHEMBL3633720`):
- `Glaxo` (priority 8): **`R17 acylhydrazide`** `[N;R0][N;R0]C(=O)`
- `Dundee` (priority 4): **`Oxygen-nitrogen single bond`** `[OR0,NR0][OR0,NR0]`
- `MLSMR` (priority 3): **`Hetero_hetero`**, **`hydrazine`** `[#6]-[NH]-[NH]-[#6]`, and **`acyl hydrazine`** `[N;R0][N;R0]C(=O)`

**Metabolic / Genotox Hazards:** Enzymatic/oxidative cleavage of the **acylsemicarbazide** (`3,5-(MeO)2Ph-C(=O)-NH-NH-C(=O)-NH-naphthalen-1-yl`) can release (i) **3,5-dimethoxybenzohydrazide** (hydrazine/DILI alert via reactive acyl/radical species) and (ii) **1-naphthylamine** (`CAS 134-32-7`, IARC **Group 3**, **Ames+ with S9 in TA98/TA100** via CYP1A2 *N*-hydroxylation). Unlike **2-naphthylamine** (IARC **Group 1** bladder carcinogen), pure 1-naphthylamine is not classified as carcinogenic in humans, but ICH M7 impurity control against trace 2-naphthylamine regioisomer is mandatory. *O*-Demethylation of the 3,5-dimethoxyphenyl ring yields resorcinol-like metabolites (rapid Phase II clearance/redox risk).

**Assay Interference:** Acylhydrazides cause **metal chelation, redox cycling, reporter perturbation, and aggregation** (`ALogP 3.32`, planar 1-naphthyl). Reported DMSO solubility (`~11–18 mg/mL`) demands freshly prepared aqueous dilutions (no ChEMBL buffer solubility; cf. `JNJ-63533054 >35 µM` at pH 2/7).

---

## 4. ChEMBL Bioactivity (`1,044` Records) & Close-Analog SAR

| Target / Panel | Key Results | Source | Red-Team Assessment |
| :--- | :--- | :--- | :--- |
| **CD38** (`CHEMBL4660`) | **0 records** (untested) | ChEMBL | Unproven; docking/MD insufficient. |
| **GPR139** (`CHEMBL3632455`) | **`EC50 = 43.0 nM`** (`pChEMBL 7.37`), **`Emax = 125%`** vs L-Trp; **`39 nM`** (CHO-K1) | `CHEMBL3637279`/`3637280` (`PMID:26396690`); `PMID:24900311` | Dominant super-agonist off-target. Older 90-target panel (`PMID:24900311`) clean, but narrower than modern 400+ panels. |
| **FFAR4 / GPR120** (`CHEMBL5339`) | DRC antag. mode: **`EC50 = 3,000.42 nM`** (`pChEMBL 5.52`); single-pt `%Inhib = -228.2%/-161.5%` (`10 µM`), `-140.6%` (`2 µM`), `-107.3%` (`0.4 µM`) | `CHEMBL5442702` / `CHEMBL5209801` | **NEW hit (missed in r1).** Negative `%Inhib` down to `0.4 µM` signals **PAM/potentiation OR firefly luciferase interference**; orthogonal Ca²⁺ assay required. |
| **Other PRESTO-Tango GPCRs** | `APLNR` `-107.0%` (`10 µM`, `IC50 >10 µM`); `ADGRF1` `-98.0%` / `+23.2%`; `S1PR1` `+46.1%` (rep. `5.3%`); `AT1R` `-61.4%`; `CHEMBL5652` (assay label `GPR119`) `-76.7%` (`0.4 µM`) | `CHEMBL5209801` / `CHEMBL5442699` | Systematic β-arrestin/luciferase readout shift or polypharmacology; refutes "clean" claim at `0.4–10 µM`. |
| **Enzymes / Antiviral** | HDAC6 (`9.4%`/`-0.3%`), 3CL-Pro (`17.4%`, `20 µM`), SARS-CoV-2 (`0.3–11.8%`, `10 µM`), 10 DNA glycosylases (`-8.6%` to `+11.6%`) | `CHEMBL4808148`, `4495564`, `4303101`, `4495565`, `5665443` | Clean against these non-GPCR screens. |
| **Incucyte (`10 µM`) & Multiplex** | Growth rate (`12–24 h`): U2OS `0.77–1.00`, Fib. `0.93`, HEK-293T `0.97` (`0.01/0.45/-1.0` were `t=0 h` baselines). `Normal 90–100%`; median `Healthy Nuclei` vs DMSO: `84/84%` (HEK), `77/68%` (Fib.), `80/81%` (U2OS); `Memb. Perm. 2–3%` vs `2–5%`. | `CHEMBL5058564`, `CHEMBL5303300` | No overt acute cytotoxicity (note HEK median cell count `709 vs 1,046` DMSO & U2OS `6 h` GR `0.36`; raw `Apoptotic %` lacked matched DMSO field). |

**Close Analogs (`≥0.70` & `0.55–0.69` Tanimoto):** Only **1 analog `≥0.70`** exists: **`CHEMBL1730500`** (`78.57%`, simple amide `COc1cc(OC)cc(C(=O)Nc2cccc3ccccc23)c1`, MW `307.35`, ALogP `4.11`, PSA `47.56 Å²`, QED `0.79`, **`0` alerts**), with 4 inconclusive HTS hits (`3.98–23.1 µM`: ATAD5, TDP1, TDP-43, Unchecked) and **0 CD38/GPR139/hERG/CYP data**. Among 14 analogs at `0.55–0.67`, **`CHEMBL1510298`** (`58.0%`, retains acylsemicarbazide) flags inconclusive **`CYP1A2` (`AC50 = 14.1 µM`)** and **`CYP2C19` (`AC50 = 28.2 µM`)**; `CHEMBL1471948` (`56.3%`, Hsp82 `EC50 = 9.18 µM`) and `CHEMBL1555624` (`55.0%`, ATAD5 active `11.58 µM`) show µM HTS promiscuity.

**Pocket Verification (`UniProt P28907`):** All 9 protein residues (`W125, K129, E146, D155, S186, W189, K190, T221, S224`) map to the CD38 nicotinamide cleft, **but catalytic nucleophile `Glu226` is absent** and `NA7402_A` is a likely `Na⁺`/HETATM prep artifact.

---

## 5. PK, Free-Concentration Math (`Cmax,u` vs `IC50`/`EC50`) & Benchmarks

| Compound (`ChEMBL`, MW) | Potency | Exposure (`Cmax` / Brain) | `fu` & Free Exposure (`Cmax,u`) | Margin / Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-O-9311** (`CHEMBL3633893`, `365.39`) | CD38: **untested**; GPR139 `EC50=43 nM`; FFAR4 `3.0 µM` | Rat (`PMID:24900311`): brain `61 ng/g` (`166.9 nM`), `b/p=0.03` ⇒ implied plasma **`2,033 ng/mL` (`5.56 µM`)** | `fu,p` unmeasured: `0.01→55.6 nM`; `0.03→166.9 nM`; `0.05→278.2 nM`; `0.10→556.5 nM`. Brain (`fu,b 0.02–0.09`): `3.3–15.0 nM` | Plasma `Cmax,u/GPR139` = **`1.3–12.9×`**; `Cmax,u/FFAR4` = **`0.02–0.19×`**. Brain `C_u` too low for CNS CD38! |
| **JNJ-63533054** (`CHEMBL3633720`, `316.79`) | GPR139 `EC50=16 nM` (`Emax=138%`) | Rat `5 mg/kg PO`: `Cmax=1,001 nM`, `F=49%`, `t1/2=2.5 h`, `BPR=1.2` | `h-fu,p=0.10`, `r-fu,p=0.25`, `r-fu,b=0.09` (`Cmax,u=250.2 nM`) | Replaced acylsemicarbazide (`BPR 0.03→1.2`, `0` Glaxo/hydrazine alerts). |
| **TAK-041** (`CHEMBL4779773`, `392.34`) | GPR139 `EC50=22 nM`, `Ki=119 nM` | Human Ph1 (`NCT02748694`, `PMID:35277995`): `40 mg` **`1.40 µM`** (`549 ng/mL`); `160 mg` **`3.88 µM`** (`1,523 ng/mL`); `t1/2z=170–302 h` | `fu,p` undisclosed; no Ph1 SAEs; **Ph2 TERPSIS (`NCT05165394`) failed** | Short-term GPR139 agonism tolerated, **program discontinued** (`PMID:33273044`: β-lyase thiol metabolites). |
| **78c** (`CHEMBL3426034`, CD38 ref.) | rhCD38 **`IC50=7.3 nM`**, **`Ki=0.3 nM`** (`PMID:25828863`) | Mouse `10 mg/kg`: liver NAD+ >5×, muscle >1.2×; extends lifespan (`PMID:29719225`, `35263032`) | Validated chronic benchmark (`77a`/`CHEMBL3426065` `IC50=1.4 nM`; Li 2023 cmpd 1 `11 nM`, `PMID:37696000`) | Target bar: low-nM CD38 `IC50` and **`CD38/GPR139 ≥100×`**. |

**Hypothetical Dosing Math (`fu,p = 0.05`):** Even if CD38 `IC50 = 100 nM`, hitting `Cmax,u = IC50` demands `C_plasma,tot = 2.0 µM` (`731 ng/mL`) ⇒ **`2.3×` GPR139 `EC50`**. At a realistic `1,000 nM` `IC50`, required `C_plasma,tot = 20 µM` (`7,308 ng/mL`) ⇒ **`23.3×` GPR139 `EC50`** and **`0.33×` FFAR4 `EC50`**. Because CD38 inhibition requires **chronic exposure** (unlike pulse senolytics) and spans both periphery and brain (`UniProt P28907`), `b/p = 0.03` misses CNS CD38 while chronically driving low-level peripheral GPR139 (`Q6DWJ6`) and acylsemicarbazide toxicity risks.

---

## 6. FTO & Liability Matrix + Recommendation

| Domain | Risk | Evidence | Required Gate |
| :--- | :--- | :--- | :--- |
| **Patent / FTO** | **LOW–MOD** | Public since 2011 (`PMID:24900311`); distinct from Takeda/GSK cores | Review `US9840496B2` MoU claims; scaffold-hop for CoM IP |
| **CD38 Efficacy** | **CRITICAL** | `0` wet-lab data; `Glu226` missing from contact list | rhCD38 NADase/cyclase `IC50` (+0.01% Triton, chelator/redox controls vs `78c`) |
| **GPR139** | **HIGH** | `EC50=43 nM`, `Emax=125%`; D2 interplay (`PMID:30971885`, `27445691`) | Require `CD38/GPR139 ≥100×` selectivity |
| **FFAR4 / GPCRs** | **MOD–HIGH** | `FFAR4 EC50=3.0 µM` + `-61%` to `-228%` PRESTO-Tango flags | Orthogonal Ca²⁺ + firefly luciferase interference assay |
| **Alerts / DILI** | **HIGH** | 5 alerts (`Glaxo R17`, `hydrazine`, `Dundee`); 1-naphthylamine cleavage | Hepatocyte `t1/2`, GSH trapping, 3D DILI; replace linker |
| **AMES / Genotox** | **HIGH (untested)** | `0` AMES data; 1-naphthylamine (`Ames+/S9`); 2-isomer risk | Mini-Ames (±S9, TA98/TA100) + ICH M7 2-naphthylamine LC-MS |
| **hERG / QT / CYP** | **HIGH (untested)** | `0` data; `CHEMBL1510298` (`58%`) inconclusive `CYP1A2/2C19` | Patch-clamp hERG (`>30× Cmax,u`), Nav1.5/Cav1.2, CYP/TDI panel |
| **PK / Stability** | **HIGH** | Rat `b/p=0.03` (`61 ng/g`); `fu,p`/plasma `t1/2` unknown | Plasma/microsomal hydrolysis, `fu,p`/`fu,b`, MDCK efflux, rodent PK |

**Recommendation:** **Do NOT advance TC-O-9311 as a CD38 aging lead.** At most, run a minimal biochemical gate testing **TC-O-9311** and alert-free analog **`CHEMBL1730500`** (`78.6%` Tanimoto, `0` alerts) on **rhCD38** (+ detergent/chelator controls, `78c` ref.) and **hGPR139**. **Terminate if `CD38 IC50 > 1 µM` or selectivity `<10×`**; if active, immediately scaffold-hop off both the acylsemicarbazide linker and 1-naphthylamine ring.