<!-- task_key=deep_red_team:nlrp3_CHEMBL11988:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL11988` (`nlrp3_CHEMBL11988`) — NLRP3

**Verdict: `DOWNGRADE_RISK`** | **Round:** 3 (`tier_c_promising_followup`, prior: `PROMISING_NOVEL`)  
**Chemical Identity:** `CHEMBL11988` | PubChem `CID 10994144` | `BDBM50474012` | InChIKey `DCDFECYBRFGHIX-UHFFFAOYSA-N`  
**IUPAC:** `1-cyclohexyl-3-[2,2-dimethyl-4-(2-oxo-1-pyridinyl)chromen-6-yl]sulfonylurea`  
**SMILES:** `CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)NC(=O)NC3CCCCC3)ccc2O1`  
**PhysChem (ChEMBL / PubChem):** `C23H27N3O5S`, MW `457.55 Da`, ALogP `3.23` (`XLogP 3.5`), TPSA `106.50 Å²` (PubChem `113 Å²`), HBD `2`, HBA `6` (PubChem `5`), RotB `4`, QED `0.73` (`0.7332` input), `0` Ro5 violations, achiral.  
**Target & Modeling:** Human NLRP3 (`CHEMBL1741208`, `UniProt Q96P20`, 1,036 aa); docking `-9.845 kcal/mol`, MD `STABLE_BINDER` (`RMSD 1.407 Å`, interaction `-41.41 kcal/mol`) spanning canonical CRID3/MCC950 NACHT pocket residues (`ALA227`, `ALA228`, `ARG578`, `ASP662`, `ILE411`, `MET408`, `MET661`, `PHE575`, `PRO352`, `TYR443`; cf. `PDB:7PZC` [`3.9 Å`, `PMID:35114687`], `PDB:7ALV` [`2.835 Å`, `PMID:34687713`], `PDB:8EJ4` [`PMID:36442502`], `PDB:8WSM` [`PMID:38116417`]).

---

## Executive Red-Team Thesis

Prior review rated `CHEMBL11988` `PROMISING_NOVEL` based on low fingerprint similarity (`max_tanimoto 0.2632`), `QED 0.73`, stable MD, and rat `SUR2A Kd = 5.62 µM` (`>1 µM`). **Tier 6 audit overturns that reassurance.** `CHEMBL11988` is a **mechanistic chimera** fusing **bimakalim's** (`CHEMBL12552`, Phase 2) `4-(2-oxo-1-pyridyl)-2,2-dimethyl-2H-chromene` **K_ATP-channel opener** core (`PMID:11855989`) directly onto **glyburide's** (`CHEMBL472`) `N-cyclohexylsulfonylurea` **SUR1-binding pharmacophore** (`PMID:19805629`) — with **zero experimental NLRP3 data**, **zero hERG data**, **untested vascular SUR2B binding**, and **two severe structural/class toxicity liabilities** (precocene-like `3,4-epoxide` bioactivation and sulfonylurea DILI). It is **not** a patent block on currently searchable records, but carries **high translational downgrade risk** for chronic inflammaging dosing.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Record / Family | Date / Status | Assignee / Inventors | Scope & Relevance to `CHEMBL11988` | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| `CID 10994144` (`CHEMBL11988`) | **0** PubChem patent xrefs | — | No direct compound-level patent hits indexed in PubChem (`DCDFECYBRFGHIX-UHFFFAOYSA-N`) or EuropePMC `SRC:PAT`. | No direct hit indexed |
| `WO9637490` / `US5905156` (`EP-0828733-A1`, `CN-1077888-C`, `CN-1185153-A`) | PCT filed `1996-05-24`; granted `1999` (**likely expired ~2016**, verify PTE/PTA) | Manley P.W. | *"Benzopyrans and pharmaceutical compositions containing them"* — covers `CID 10025258` (`CHEMBL12305`, 15 PubChem patents), `2,2-di(C1-5alkyl)-...6-(N-arylsulfonamido)-2H-1-benzopyrans` as K⁺-channel openers. Adjacent core; `CHEMBL11988` replaces sulfonamide with **sulfonylurea**. | Low / expired prior art |
| `US2007026079` (`US-20070026079-A1`) & `US2009012067` (`US-20090012067-A1`) | `2007` / `2009` (linked to `CID 10025258`, `10454180`, `11742187`) | Herlands L., Rossetti L., Pocai A. | Methods of modulating **hypothalamic K_ATP channels** (intranasal/glucose/lipid control). Unrelated to NLRP3/inflammaging. | Low (off-indication) |
| `WO9301776` / `US5246706` | `1993` (expired) | Chiang C.-M., Chen T.-F. | Transdermal device for **bimakalim** (`CHEMBL12552`). | None (expired device) |
| 2018–2026 NLRP3 sulfonylurea / second-gen patent landscape | **Active** (not claim-charted) | Pfizer, Inflazome, NodThera, Ventyx, Novartis, Genentech/Roche, Zydus | Crowded genus claims around diaryl/heteroaryl sulfonylureas & acylsulfamides (`PMID:40374417`, `PMID:41799937`, `PMID:42515785`, `PMID:39585325`). | **Unresolved genus risk** |

**FTO Limitation:** Direct Google Patents HTTP retrieval returned `503 Service Unavailable`; EuropePMC `SRC:PAT` returned `0` hits for `NLRP3 + chromene + sulfonylurea`. Formal counsel Markush claim-charting is required to confirm that active NLRP3 sulfonylurea patents do not capture `2,2-dimethyl-4-(2-oxo-1-pyridinyl)-2H-chromen-6-yl` under fused-heterocycle R-group definitions. **Competitive landscape** (ClinicalTrials.gov v2 verified): ≥7 clinical-stage NLRP3 competitors already exist — `VTX2735` (`NCT05812781`, `NCT06836232`), `VTX3232` (`NCT06556173`, `NCT06771115`, `NCT07867340`), `NT-0796` (`NCT06129409`, `NCT07055516`, `NCT07220629`), `DFV890` (`NCT04868968`, `NCT06097663`, `NCT04382053`, `NCT05552469`), `selnoflast` (`NCT07448038`), `inzomelid` (`NCT04015076`), `ZYIL1`/usnoflast (`NCT05186051`, `NCT05981040`, `NCT07023835`), and `dapansutrile` (`NCT05658575`) — alongside sub-nM ChEMBL leads (`CHEMBL5419955`, `IC50 0.07 nM`; `CHEMBL5408007`, `0.15 nM`).

---

## 2. ChEMBL Close-Analog SAR (`>= 0.70` Tanimoto) & `CHEMBL1135733` Series

Only **2** ChEMBL analogs pass `>= 70%` Tanimoto (plus `CHEMBL11988` at 100%), all from **Salamon et al., *J. Med. Chem.* 2002; 45:1086–1097 (`PMID:11855989`, `DOI:10.1021/jm010999g`, `CHEMBL1135733`)** — 27 compounds, **0 NLRP3 data, 0 hERG (`CHEMBL240`) data**:

| ChEMBL ID | Tanimoto | 6-Substituent / Analog Role | Rat `SUR2A` `Kd` (`pKD`) | Rat `SUR2B` `Kd` (`pKD`) | `SUR2B/2A` Ratio | Rat Aorta `EC50` (`Emax`) | Aorta Shift vs `SUR2A Kd` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`CHEMBL11988`** | 100.0% | `-SO2NHCONH-cHex` (**candidate**) | **5.62 µM** (`5.25`) | **NT** (`AID 208990`) | **—** | **NT** | **Est. `0.47–2.5 µM`** |
| `CHEMBL268972` | **76.6%** | `-SO2NH-cPent` (sulfonamide) | 1.41 µM (`5.85`) | **537 nM** (`6.27`) | **0.38× (2.6× tighter)** | NT | — |
| `CHEMBL12139` | **71.6%** | `-SO2NHCONH-Ph` (sulfonylurea) | 3.16 µM (`5.50`) | NT | — | **1.41 µM** (`90.8%`) | **0.45× (2.2× left-shift)** |
| `CHEMBL12778` | 65.2% | `-SO2NH-iPr` | 6.61 µM (`5.18`) | 8.32 µM (`5.08`) | 1.26× | **676 nM** (`76.9%`) | **0.10× (9.8× left-shift)** |
| `CHEMBL12698` | 58.3% | `-SO2NH-(4-NO2-Ph)` | 4.47 µM (`5.35`) | **1.58 µM** (`5.80`) | **0.35× (2.8× tighter)** | **2.09 µM** (`82.2%`) | **0.47× (2.1× left-shift)** |
| `CHEMBL12380` | 57.5% | `-SO2NH-(4-CN-Ph)` | 3.16 µM (`5.50`) | **759 nM** (`6.12`) | **0.24× (4.2× tighter)** | **263 nM** (`84.0%`) | **0.083× (12.0× left-shift)** |
| `CHEMBL12552` | parent | `-CN` (**bimakalim**, Phase 2) | **56.2 nM** (`7.25`) | **10.5 nM** (`7.98`) | **0.19× (5.4× tighter)** | **16.2 nM** (`92.3%`) | **0.29× (3.5× left-shift)** |
| `CHEMBL12305` | core | `-SO2N(Me)Ph` (15 patents) | 20.4 nM (`7.69`) | 13.5 nM (`7.87`) | 0.66× | 1.74 nM (`64.2%`) | 0.085× (11.7× left-shift) |
| `CHEMBL11983` | core | `-SO2OPh` | 16.6 nM (`7.78`) | 2.82 nM (`8.55`) | 0.17× | 2.51 nM (`67.9%`) | 0.15× (6.6× left-shift) |

**Key Red-Team Finding #1 (False Reassurance):** Radioligand `SUR2A Kd = 5.62 µM` severely *underestimates* vascular K_ATP-opening risk. In this exact series, `SUR2B` (vascular smooth muscle, `ABCC9`/`Q63563`) binds **2–6× tighter** than `SUR2A`, and functional aortic vasodilation exhibits **2.1–12.0× left-shift** (spare-receptor amplification). Applying the matched sulfonylurea ratio (`CHEMBL12139`: `0.45×`) projects `CHEMBL11988` aortic **`EC50 ≈ 2.51 µM`** (range **`0.47–2.6 µM`** across `CHEMBL12380`–`CHEMBL12698` scaling) and **`SUR2B Kd ≈ 0.9–3.7 µM`**. Tracheal `EC50` in `CHEMBL12139` is `10.0 µM` (`Emax 99.5%`, `ΔpEC50 = 0.85`), confirming broad smooth-muscle K_ATP agonism.

**Key Red-Team Finding #2 (Bidirectional K_ATP Paradox):** `CHEMBL11988` retains glyburide's **`N-cyclohexylsulfonylurea`**, which drives **SUR1/K_ATP closure → insulin release → hypoglycemia** (`CHEMBL472` glyburide: `SUR1 IC50 = 4.3 nM`, `SUR2 IC50 = 220 nM` [`Ki 130 nM`], vs `NLRP3 IC50 = 10,000–12,000 nM` [`CHEMBL3779837`/`CHEMBL5532640`], a **2,300–2,800× inverted selectivity**). Crucially, Lamkanfi et al. (`PMID:19805629`) proved the cyclohexylurea group is *dispensable* for NLRP3 inhibition yet essential for K_ATP/SUR1 binding. Thus `CHEMBL11988` risks unpredictable **SUR1 closure vs SUR2A/2B opening** (or tissue-selective mixed modulation) until directly profiled.

**Benchmark Comparison & Novelty Caveat:** Although `max_tanimoto = 0.2632` vs NLRP3 references, the **central pharmacophore is still an arylsulfonylurea** — identical in warhead to `MCC950` (`CHEMBL3183703`: MW `404.49`, ALogP `2.99`, TPSA `108.64 Å²`, QED `0.73`, `NLRP3 IC50 = 5.0–8.1 nM` [mBMDM `7.5 nM`], `hERG IC50 > 30 µM`, mouse `T1/2 = 3.0 h` iv, `F = 68%` po) and `F34` (`PMID:43095978`: `IC50 = 38.81 nM`, SPR `Kd = 2.12 µM`, `hERG > 40 µM`, mouse `T1/2 = 11.89 h`, `F = 91.36%`). `CHEMBL11988` is **+53 Da heavier** and **+0.24 more lipophilic** than MCC950, with unmeasured NLRP3 potency.

---

## 3. Structural Alerts, Reactive Metabolites & Assay Interference

- **2,2-Dimethyl-2H-chromene `C3=C4` alkene (HIGH bioactivation/DILI alert):** Classic **precocene II** (`6,7-dimethoxy-2,2-dimethyl-2H-benzo[b]pyran`, `PMID:7157406`) undergoes CYP-mediated **3,4-epoxidation** yielding `cis/trans-3,4-dihydrodiols` and **GSH/mercapturic acid conjugates** associated with centrilobular hepatic necrosis. While `CHEMBL11988`'s electron-withdrawing `6-sulfonylurea` and `4-(2-oxopyridin-1-yl)` substituents should *reduce* epoxidation kinetics versus electron-rich precocene II, the `C3=C4` alkene remains a **metabolically labile soft spot** (and N-vinyl-2-pyridone motif warrants GSH-trapping verification).
- **Arylsulfonylurea class DILI & CYP2C9:** `MCC950` (`CP-456,773`) suffered clinical failure linked to **hepatotoxicity** (`PMID:39585325`, `PMID:42422090`, `PMID:41983452`, `PMID:43107063`). FDA labeling for `glyburide` (`CHEMBL472`) warns of **rare cholestatic jaundice, hepatitis, and liver failure**. Recombinant CYP profiling of `MCC950` (`CHEMBL3183703`) peaks at **`CYP2C9` (`4.9%`)** (vs `2A6 2.5%`, `2C18 1.3%`, `2C19 1.1%`, `1A2 0.6%`, `2B6 0.1%`), highlighting elderly polypharmacy DDI risk (warfarin, NSAIDs, losartan) typical of acidic arylsulfonylureas.
- **PAINS / Interference:** Visual functional-group inspection shows **no classic PAINS** (no rhodanine, catechol, quinone, Michael-acceptor enone, or diazo moiety); note automated RDKit FilterCatalog was unavailable in this environment (`No module named 'rdkit'`). Moderate lipophilicity (`ALogP 3.23`, `XLogP 3.5`) and `2-pyridone`/`sulfonylurea` acidity imply low-to-moderate colloidal aggregation risk at `>10–30 µM` (mitigate with `0.01%` Tween-20/Triton X-100 + orthogonal SPR/DSF), and negligible visible-wavelength fluorescence quenching.

---

## 4. Safety, Pro-Arrhythmia & Free-Concentration (`Cmax,u`) Margin Math

### Cardiac K_ATP / Electrophysiology Hazard (Not Captured by hERG Alone!)
- **hERG / QT prolongation:** Unmeasured across all 27 `CHEMBL1135733` compounds. Benchmark sulfonylureas show weak hERG (`glyburide IC50 = 74 µM`, `MCC950 > 30 µM`, `F34 > 40 µM`), but `CHEMBL11988`'s lipophilic chromene-pyridone requires direct patch-clamp (`IC50 > 30 µM`).
- **QT-Shortening / Pro-Arrhythmia (CRITICAL parent-scaffold risk):** Parent **bimakalim** (`CHEMBL12552`) shortened **human atrial `APD90` (`EC50 = 0.54 µM` at 37°C; `0.39 µM` at 31°C)** and **human ventricular `APD90` (`EC50 = 2.74 µM` at 37°C)** — **~500-fold more potent than nicorandil (`210 µM`)** (`PMID:10028934`). In 4-day post-LAD-infarct pigs (`PMID:19587223`), IV bimakalim accelerated sustained VT rate by **+6%, +14% (`p < 0.01`), and +47% (`p < 0.001`)**, shortened ventricular ERP/MAP duration, and triggered **polymorphic VT degenerating to VF in 3/14 (21.4%) animals**!
- **Vascular / Systemic SUR2B effects:** Vasodilatory K_ATP opening (cf. `levcromakalim`, `PMID:41930571`, `PMID:40624944`, `PMID:39161224`) induces **hypotension, reflex tachycardia, and migraine**. Chronic Cantú-like SUR2 gain-of-function produces edema, pericardial effusion, hypertrichosis, and cardiomegaly (`PMID:42511666`). Note also structural cryo-EM confirmation of the SUR2 TMD opener pocket (`PMID:35562524`).

### Scenario-Based Unbound Exposure (`Cmax,u`) vs Off-Target Safety Margin
*Human PK and `fu` for `CHEMBL11988` are unmeasured.* Calculations assume acidic arylsulfonylurea high albumin binding (illustrative `fu = 0.02`; OpenFDA glyburide label confirms extensive serum protein binding) and target `Cmax,u` covering `3–10×` cellular `NLRP3 IC50` (75–91% target occupancy).

| NLRP3 Potency Scenario | Target `Cmax,u` (`3–10× IC50`) | Est. Total `Cmax` (`fu=0.02`, MW `457.55`) | Margin vs `SUR2A Kd` (`5.62 µM`) | Margin vs Proj. Aorta `EC50` (`2.51 µM` [`0.47 µM` worst]) | Chronic Aging Feasibility |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **A. Glyburide-like (`10 µM`)** | `30–100 µM` (`10 µM` at `1×`) | `686–2,288 mg/L` (unachievable) | **`0.06–0.56×` (inverted)** | **`0.03–0.25×`** (`0.005–0.05×`) | **FAIL** |
| **B. Dapansutrile-like (`1 µM`)** | `3.0–10 µM` | `68.6–229 mg/L` (high DILI burden) | **`0.56–1.9×`** | **`0.25–0.84×`** (`0.05–0.16×`) | **FAIL** |
| **C. MCC950-like (`8 nM`)** | `24–80 nM` | `549–1,830 ng/mL` (plausible PO) | **`70–234×`** | **`31–105×`** (`5.9–19.6×` worst) | **CONDITIONAL** (only if `IC50 ≤ 8–25 nM` + DILI cleared) |

**Chronic vs Pulse Dosing:** **Not suitable for chronic aging/inflammaging dosing** as-is due to silent CAD/post-MI VT/VF risk, migraine/hypotension, precocene-like epoxide bioactivation, and sulfonylurea DILI. Even **pulse/acute dosing** requires verifying `NLRP3 IC50 ≤ 25 nM` AND `≥100×` margin over human K_ATP/APD90 shortening.

---

## 5. Consolidated FTO & Liability Matrix

| Liability Domain | Status / Severity | Key Evidence & Citations | Required Gatekeeping Assay / Action |
| :--- | :---: | :--- | :--- |
| **Patent / FTO (exact & core)** | **Moderate (Unresolved Genus)** | `0` PubChem patents for `CID 10994144`; adjacent `WO9637490`/`US5905156` (1996, expired ~2016); active 2018–2026 NLRP3 genera | Formal Markush claim-charting vs active NLRP3 sulfonylurea families |
| **Primary target potency** | **CRITICAL GAP** | `0` wet-lab NLRP3 data; only docking/MD vs `7PZC`/`7ALV` | Human PBMC & whole-blood IL-1β `IC50` (LPS/nigericin) + SPR `Kd` (`target ≤ 25 nM`); NLRC4/AIM2 counter-screen |
| **SUR2A/2B K_ATP opening & VT/VF** | **HIGH (Red Flag)** | `SUR2B = NT`; analogs left-shifted 2.1–12× (`CHEMBL12139` `1.41 µM`); bimakalim human `APD90` `0.54/2.74 µM` (`PMID:10028934`) & pig VF 21% (`PMID:19587223`) | Functional human `Kir6.2/SUR2A` & `Kir6.1/SUR2B` patch-clamp + hiPSC-CM/ex-vivo `APD90` (`EC50 > 5–10 µM`, `≥100×` margin) |
| **SUR1 / hypoglycemia** | **HIGH** | Bears glyburide's exact `N-cyclohexylsulfonylurea` (`CHEMBL472` `SUR1 IC50 4.3 nM`, `PMID:19805629`) | Human `Kir6.2/SUR1` functional assay (closure **and** opening) |
| **hERG / QT prolongation** | **Moderate (Untested)** | `0/27` `CHEMBL1135733` mols tested at `CHEMBL240` | Manual/automated hERG patch-clamp (`IC50 > 30 µM`) |
| **AMES / Genotoxicity / Epoxide** | **HIGH (Structural Alert)** | `2,2-dimethyl-2H-chromene` `C3=C4` alkene (`PMID:7157406` precocene II `3,4-epoxide`/GSH conjugates) | AMES ± S9, micronucleus, HLM/hepatocyte **GSH/KCN trapping** |
| **DILI / Hepatotoxicity & CYP2C9** | **HIGH (Class Liability)** | MCC950 hepatotoxicity (`PMID:39585325`, `PMID:42422090`); glyburide cholestatic jaundice/hepatitis (OpenFDA); CYP2C9 class turnover | Human hepatocyte cytotoxicity, BSEP inhibition, mitochondrial tox, CYP2C9/2C19/3A4 IC50 + TDI |
| **Competitive positioning** | **Weak** | ≥7 Phase 1–3 assets (`VTX3232`, `VTX2735`, `NT-0796`, `DFV890`, `selnoflast`, `ZYIL1`, `dapansutrile`) + `0.07 nM` ChEMBL hits | Scaffold-hop: saturate `C3=C4` (chromane) & test non-sulfonylurea bioisosteres if NLRP3 confirmed |

**Bottom-Line Decision:** **Downgrade (`DOWNGRADE_RISK`)** from `PROMISING_NOVEL`. Prioritize direct NLRP3 IC50, bidirectional `SUR1`/`SUR2A`/`SUR2B` functional panels, `APD90` shortening, and HLM GSH-trapping **before** any in vivo aging investment. If active only at `≥100 nM`, **terminate** rather than compete against clinical sub-10 nM NLRP3 assets lacking K_ATP and chromene-epoxide liabilities.