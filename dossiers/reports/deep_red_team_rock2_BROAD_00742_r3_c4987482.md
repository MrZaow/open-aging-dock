<!-- task_key=deep_red_team:rock2_BROAD_00742:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: BMS-626529 (Temsavir) → Human ROCK2 (`CHEMBL2973`)

**Candidate:** `rock2_BROAD_00742` | **Active Moiety:** BMS-626529 / **Temsavir** (`CHEMBL3301620`, CAS `701213-36-7`, InChIKey `QRPZBKAMSFHVRW-UHFFFAOYSA-N`) | **Oral Prodrug:** Fostemsavir / BMS-663068 (`CHEMBL3301594`, CAS `864953-29-7`, PubChem CID `11319217`; tromethamine salt `CHEMBL3301598`, CAS `864953-39-9`, **Rukobia**, NDA `212950`)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`) | **Prior Round:** `PROMISING_NOVEL` (r2)  
**Verdict:** **`DOWNGRADE_RISK`** *(Note: Parent CoM `US7354924` is expired and no ROCK2/aging patent block exists, avoiding a pure `PATENT_BLOCK`; however, required prodrug FTO friction through 2029–2031, zero experimental ROCK2 activity, missing hinge contact, tighter hERG margin, QTcF ceiling, geriatric DDIs, and HIV stewardship risk preclude `CONFIRMED`.)*

---

## 1. Executive Red-Team Summary & Metadata Correction

- **Regulatory Phase Correction:** The task record tags BMS-626529 as `Phase 3` (`CHEMBL3301620` lists `max_phase = 2.0`), but its required clinical prodrug **fostemsavir tromethamine (Rukobia)** is **Phase 4 / Marketed** — FDA-approved **July 2, 2020** and EMA-approved **February 4, 2021** (600 mg ER tablet BID) for heavily treatment-experienced multidrug-resistant HIV-1 (`BRIGHTE`, `NCT02362503`; `PMID:32212519`, `PMID:33128903`, `PMID:37751019`).
- **Chemical Identity Check:** SMILES `COc1cnc(-n2cnc(C)n2)c2[nH]cc(C(=O)C(=O)N3CCN(C(=O)c4ccccc4)CC3)c12` (`C24H23N7O4`, `MW = 473.49 Da`, `ALogP = 1.63`, `TPSA = 126.31 Å²`, `HBA = 8`, `HBD = 1`, `RotB = 5`, `QED = 0.34`, Ro5 violations `0`) is a **6-azaindole** (`1H-pyrrolo[2,3-c]pyridine`) bearing `C4-OMe`, `C7-(3-methyl-1,2,4-triazol-1-yl)`, and a `C3` **α-ketoamide / oxoacetamide** piperazine-benzamide.
- **Core Kill/Gate Findings:**
  1. **Zero wet-lab ROCK2 evidence** across PubMed/EuropePMC and all **36 ChEMBL close analogs (`≥0.70` Tanimoto)**, plus **no hinge residue (`MET172`/`GLU170`) contact** reported in the docked pose.
  2. **Prodrug FTO barrier:** Parent temsavir patent `US7354924` is **expired**, yet oral delivery of clinical `Cmax,u` relies on poor-solubility-bypassing **fostemsavir** (`22 µg/mL` crystalline temsavir solubility at pH 7.4), which is actively blocked by `US7745625` (Nov 19, 2027) and `US8168615` (Jul 13, 2029, PTE) plus EMA exclusivity (Feb 2031).
  3. **Tighter cardiac margin than Round 2 assumed:** ChEMBL `CHEMBL4715822` (`PMID:29860061`) reports **hERG `IC50 = 21.9 µM`** (vs EMA nominal `27 µM`), compressing `hERG IC50 / Cmax,u` to **50.5×** (`fu=0.116`) or **31.7×** (`fu=0.185`) — near the 30× Redfern flag boundary — with only **4.24× total `Cmax` headroom** to the clinical QTcF threshold (`7,500 ng/mL`, `PMID:32027457`).
  4. **Repurposing mismatch for healthy aging:** Chronic use of a salvage HIV-1 gp120 attachment inhibitor carries antiretroviral resistance stewardship risk, geriatric CYP3A4/OATP1B1/1B3/BCRP drug-drug interactions (DDIs), and HBV/HCV transaminase risks.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit *(as of Dec 26, 2026)*

| Jurisdiction / Asset | Patent / Exclusivity ID | Scope / Claims | Assignee / Holder | Status & Expiry Date | Time Remaining (from Dec 2026) | FTO Impact for ROCK2 / Aging |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **US (Parent CoM)** | **`US7354924`** *(pri. Feb 2001; filed Oct 2004; granted Apr 2008)* | Substituted azaindoleoxoacetic piperazine derivatives (temsavir) | Bristol-Myers Squibb | **Expired** (lifetime / fee-related lapse; *not* in Orange Book) | **Expired** | Clear for temsavir free-base API; *poor oral dissolution limits direct use* |
| **US (Drug Substance)** | **`US7745625`** *(Orange Book, NDA `212950`, granted Jun 2010)* | Prodrugs of piperazine/piperidine antiviral agents (**fostemsavir**) | BMS / ViiV Healthcare | **Active** — **Nov 19, 2027** | **~11 months** | **Blocks** fostemsavir API manufacture/use until late 2027 |
| **US (Drug Product)** | **`US8168615`** *(Orange Book, NDA `212950`, 1,599-day PTE, 35 U.S.C. §156)* | Prodrug antiviral composition / ER product (**Rukobia**) | BMS / ViiV Healthcare | **Active** — **Jul 13, 2029** | **~2.5 years** | **Blocks** commercial ER fostemsavir product until mid-2029 |
| **US (Salt/Polymorph)** | **`US8461333`** | Salts/polymorphs/hydrates of antiviral prodrugs | BMS / ViiV Healthcare | **Expired / delisted** (Feb 25, 2025) | **Expired** | No remaining barrier |
| **US Regulatory** | **FDA NCE Exclusivity** (NDA `212950`) | 5-year NCE exclusivity | ViiV Healthcare | **Expired Jul 2, 2025** | **Expired** | Generic ANDA filing no longer blocked by NCE |
| **PCT / Process** | **`WO2007002308`** *(2006)*; `WO2005090367` | Synthesis/salt forms & prodrug family | BMS | Nominal 20-yr term ending **2025–2026** | **Expired / expiring** | Check national-phase SPCs before EU/ROW API sourcing |
| **EU Regulatory** | **EMA Centralized MA** (`8+2` data/market exclusivity, Feb 4, 2021) | Data exclusivity (Feb 2029) + market protection (**Feb 2031**) | ViiV Healthcare | **Active** — **Feb 2031** *(potential national SPC/PIP extensions)* | **~4.1 years** | Blocks generic reliance on Rukobia dossier in EU through 2031 |
| **Prior Art (ROCK2/Aging)** | Google Patents / EuropePMC | Method-of-use for `BMS-626529` / temsavir in ROCK2 or aging | — | **No claims found** | N/A | **White space** for novel repurposing/use IP *if* ROCK2 potency is validated |

**FTO Conclusion:** Pure chemical access to **temsavir** is feasible (`US7354924` expired), and no `ROCK2`/aging use patents block repurposing. However, **off-label or reformulated commercial translation via fostemsavir ER (`Rukobia`) is patent- and exclusivity-blocked until July 2029 (US) / February 2031 (EU)** — requiring either ViiV licensing, waiting for generic entry, or developing a **new non-infringing oral salt/amorphous dispersion/prodrug** (which triggers fresh CMC/Phase 1 bioequivalence cost).

---

## 3. Prior Art, Structural Biology & ChEMBL Close-Analog Selectivity (`≥0.70` Tanimoto)

### 3.1 Literature Novelty & False-Positive Check
- Pre-fetched PubMed novelty query returned `0` hits. EuropePMC query `("BMS-626529" OR "temsavir" OR "fostemsavir") AND ("ROCK2" OR "ROCK1" OR "Rho kinase" OR "Rho-associated")` returned **`3` non-direct hits**:
  - `PMID:33161343` (*Bioorg Med Chem* 2020; DOI `10.1016/j.bmc.2020.115830`): broad review *"Azaindole therapeutic agents"* covering temsavir/fostemsavir and distinct azaindole kinase inhibitors separately.
  - `PMID:30317409` (*J Neuroimmune Pharmacol* 2019; DOI `10.1007/s11481-018-9814-5`): HIV lentiviral eradication from macrophage reservoirs review.
  - 2022 HIV Glasgow conference abstract compendium (*J Int AIDS Soc*).
- **Aging literature (`133` EuropePMC hits)** reflects HIV-1 aging cohorts, telomeres, and polypharmacy DDIs (e.g., `PMID:38753455`, `PMID:41357888`, `PMID:38953894`) — **zero** mechanistic geroprotection or senescence studies.

### 3.2 Structural Biology Red-Flag (Docking Pose vs ROCK2 `O75116`)
- **Reported contacts:** `ALA102_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLY101_A`, `ILE98_A`, `LEU123_A`, `LYS121_A`, `PHE103_A`, `PHE136_A`.
- **Critical medicinal-chemistry gap:** While `ILE98–PHE103` (P-loop), `LYS121` (catalytic Lys), `ASP218` (catalytic loop), and `ASP232` (DFG motif) confirm docking inside the **ROCK2 ATP pocket (`O75116`)**, **no contact is listed with the canonical hinge residues `MET172` or `GLU170`**. Nearly all potent ATP-competitive ROCK2 inhibitors (e.g., **belumosudil** `CHEMBL2005186`, `IC50 ≈ 105 nM` ROCK2 vs `24 µM` ROCK1, `PMID:25385601`) form essential H-bonds to `MET172` NH. A pose anchored solely to the P-loop/Lys121/DFG without hinge engagement frequently over-scores in docking (`-10.004 kcal/mol`) and MM/GBSA/MD interaction energy (`-20.59 kcal/mol`, RMSD `1.388 Å`) because polar desolvation of the `C3` α-ketoamide and `C7` triazole is under-penalized. Furthermore, the **6-azaindole `N6`** is flanked by a **bulky C7 3-methyl-1,2,4-triazole and C4-OMe**, sterically hindering canonical bidentate hinge binding (unlike unsubstituted 6/7-azaindole kinase cores).

### 3.3 ChEMBL Close-Analog Audit (`≥0.70` Tanimoto, `n = 36` Molecules)
- Exact query against `CHEMBL` returned **`36` molecules ≥0.70 Tanimoto** (`CHEMBL3301620` at 100%, next closest `CHEMBL4159942` at `84.6%`, `CHEMBL3746691` at `84.1%`, `CHEMBL3353051` at `83.6%`, down to `CHEMBL2311650` at `70.1%`). *(Note: ChEMBL text search for `"BMS-626529"` also returns unrelated `CHEMBL3545396` [BMS-690514, EGFR/HER2 kinobeads] and `CHEMBL5723322`; both are <0.70 Tanimoto and excluded.)*
- **Direct `CHEMBL2973` (ROCK2) hits across all 36 analogs:** **`0 / 36`**.
- **Human single-protein / kinase hits across the 35 non-temsavir analogs (`≥0.70` Tanimoto):**
  - **Kinases:** **`0` measured hits** (no kinase selectivity signal or kinome liability history, *also* no SAR proof that this chemotype inhibits any human kinase).
  - **Primary / known target (`CHEMBL3301620`, 171 activities):** Potent **HIV-1 gp120** binding (`Kd = 0.83 nM`, `t1/2,off = 7.63 h`, `sCD4 ELISA IC50 = 14 nM`, `CHEMBL4033779`/`PMID:29271653`), cellular antiviral `EC50 = 0.1–16.2 nM` (JR-FL `0.1–0.4 nM`, CRF01_AE `>100 nM`, `RF >2,000 nM`; `PMID:22547625`).
  - **Off-target / ADMET analogs:**
    - `CHEMBL238103` (`70.8%` sim, BMS-488043, `CHEMBL1156066`/`PMID:19769332`): `hERG IC50 > 80 µM` (flux assay), hepatocyte tox negative up to `200 µM` (±CYP), PBMC `CC50 ≥ 120 µM`, `CYP2C9 IC50 = 30 µM`, `CYP1A2/2C19/2D6/3A4 > 40 µM`; clinical high-fat 800 mg `Cmax = 9.71 µM`.
    - `CHEMBL4104608` (`77.6%` sim): discordant `CYP3A4 IC50 = 1.0 µM` (`CHEMBL4033779`) vs `>40 µM` (`CHEMBL4130629`).
    - `CHEMBL2332338` (`78.8%` sim): HIV-1 BRU `EC50 = 3.01–24.2 nM`, `HLM CL < 21 mL/min/kg`.
  - **Broad nonclinical safety panel (EMA EPAR):** Temsavir, fostemsavir, and metabolite `BMS-646915` showed **no clinically relevant off-target activity at `10 µM`** (~`23×` `Cmax,u` of `0.42 µM`). *(Caveat: standard Eurofins/Cerep safety panels rarely include ROCK2.)*
  - **Additional weak off-targets for `CHEMBL3301620`:** `HDAC6` `12.8%` inhibition; `SARS-CoV-2 3CL-Pro` `4.2%` inhibition at `20 µM`; `hERG` `17.4%` inhibition (CHO patch clamp, `CHEMBL4007461`/`PMID:28266845`) and **`IC50 = 21.9 µM`** (HEK293 patch clamp, −80 mV, `CHEMBL4715822`/`PMID:29860061`).

### 3.4 Structural Alerts, Reactive Metabolites & Assay-Interference Risk
- **ChEMBL Structural Alerts (`CHEMBL3301620`):** Flags **`diketo group`** (`[C,c](=O)[C,c](=O)`), **`alpha_dicarbonyl`** (`C(=O)!@C(=O)`), **`Ketone`** (`[#6]-C(=O)-[#6]`), and **`Oxalyl`** (`O=C-&!@C=O`) — all arising from the single **α-ketoamide / oxoacetamide** linker. (`CHEMBL3301594` additionally flags `phosphor`, `Phosphoric acid`, `Phosphoric ester` from its intentional promoiety.)
- **Translational chemistry assessment:** Unlike reactive aldehydes, quinones, or classic PAINS scaffolds, this sterically flanked aryl-α-ketoamide is **not a pan-assay promiscuity driver** — validated by clean cytotoxicity (`CC50 > 200 µM` across HEK293, HepG2, HeLa, MT-2, HCT-116, MCF7, SK-N-MC, HOS, NCI-H292; `PBMC = 192 µM`, `PM1 = 105 µM`), negative Ames/carcinogenicity, and high microsomal stability (`87–98%` remaining in HLM; `CL < 10 mL/min/g`). Still, two assay risks warrant controls: (i) potential **1,2-dicarbonyl metal chelation** (ATP/Mg²⁺-dependent kinase assays — run orthogonal ADP-Glo/LanthaScreen/SPR/ITC + EDTA/Mg²⁺ check) and (ii) **extended conjugated chromophore UV/inner-filter interference** (verify absorbance >340 nm in TR-FRET/fluorescence kinase readouts) plus **non-ionic detergent / dynamic light scattering** check for aggregation at `≥10–50 µM` (aqueous solubility `22 µg/mL` ≈ `46 µM` at pH 7.4).

---

## 4. Clinical PK, Unbound Exposure Math & Toxicity Liability Audit

### 4.1 Human Pharmacokinetics (Rukobia 600 mg ER BID, FDA Label & `PMID:40320754`)
- **Absolute bioavailability:** `26.9%` (single 600 mg ER; fostemsavir hydrolyzed in gut lumen by alkaline phosphatase; prodrug negligible in plasma).
- **Food effect (`NCT02164045`):** Standard meal AUC ratio `1.10`; **high-fat meal increases AUC by `+81%` (`1.81×`)** (labeled with/without food, but **relevant for QTc margin**).
- **Distribution / Clearance:** `Vss = 29.5 L`; `t1/2 ≈ 11 h`; IV `CL = 17.9 L/h`, oral `CL/F ≈ 66.4–66.6 L/h`, renal `CL ≈ 0.39 L/h` (`<2%` unchanged); blood/plasma ratio `0.74`. **CNS:** Preclinical radiolabeled studies show fetal/brain tissue distribution, but quantitative human `CSF/plasma` unbound ratio (`Kp,uu,brain`) is uncharacterized.
- **Mass balance & metabolism (`PMID:36083110`):** Recovery `78–89%` (`44–58%` urine, `20–36%` feces, `5%` bile). **36.1%** esterase hydrolysis → **`BMS-646915` (M4)**; **21.2%** CYP3A4 N-dealkylation → **`BMS-930644` (M28)**; UGT `<1%`.
- **Special populations:** **Renal impairment** (`NCT02674581`) — no clinically meaningful shift. **Hepatic impairment** (`NCT02467335`) — modest **`1.2–2.2×`** total/unbound increase in severe impairment (compounds QTcF risk!).

### 4.2 Free-Concentration Math (`MW = 473.49 Da`) & Hypothetical ROCK2 Engagement

| Parameter / Scenario | Total Conc. (ng/mL) | Total Conc. (µM) | Unbound `C,u` (`fu = 0.116`, FDA 88.4% PPB) | Unbound `C,u` (`fu = 0.185`, ChEMBL `CHEMBL4007461`) | Margin vs `hERG IC50` `21.9 µM` (`27 µM` EMA) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Cmax` geom. mean (CV 39.9%)** | `1,770` | `3.74` | **`434 nM`** | **`692 nM`** | **`50.5×` / `31.7×`** (`62.2×` / `39.0×`) |
| **`Ctau` / `C12` geom. mean (CV 81.5%)** | `478` | `1.01` | **`117 nM`** | **`187 nM`** | `187×` / `117×` |
| **`AUCτ` (CV 46.4%)** | `12,900 ng·h/mL` | — | — | — | — |
| **Clinical QTcF threshold** (`ΔΔQTcF` upper 90% CI = `10 ms`, `PMID:32027457`) | **`7,500`** | `15.84` | **`1.84 µM`** | **`2.93 µM`** | **`4.24×` above `Cmax`** *(shrinks with high-fat meal / hepatic impairment)* |

**Required ROCK2 Potency Stress-Test** *(ignoring ATP competition; actual intracellular biochemical `Ki` must be tighter by `1 + [ATP]/Km,ATP`, typically ≥20–50× for ATP-competitive AGC kinases!)*:

| Hypothetical Cellular `ROCK2 IC50` | Peak Occupancy at `Cmax,u` (`434 nM`) | Trough Occupancy at `Ctau,u` (`117 nM`) | Total `Cmax` Needed for `80%` Occupancy (`4× IC50` free, `fu=0.116`) | QTcF & hERG Status at `80%` Occupancy |
| :---: | :---: | :---: | :---: | :--- |
| **`100 nM`** *(belumosudil-like)* | `81.3%` | `53.9%` | `1,633 ng/mL` (`0.92×` clinical) | Safe (`4.6×` below QTcF; hERG `54.8×`) |
| **`250 nM`** | `63.5%` | `31.9%` | `4,082 ng/mL` (`2.3×` clinical) | **Borderline** (hERG drops to **`21.9×` < 30×!**) |
| **`500 nM`** | `46.5%` | `19.0%` | `8,164 ng/mL` (`4.6×` clinical) | **FAIL** (**exceeds** `7,500 ng/mL` QTcF; hERG `11.0×`) |
| **`1,000 nM` (`1 µM`)** | `30.3%` | `10.5%` | `16,327 ng/mL` (`9.2×` clinical) | **FAIL** (**`2.18×` above** QTcF; hERG **`5.5×`**) |

*(Takeaway: Unless temsavir exhibits an extraordinary **≤100 nM cellular ROCK2 `IC50`** — i.e., **low-single-digit nM biochemical `Ki`** under physiological ATP — clinical exposure cannot safely reach ≥80% ROCK2 target occupancy without breaching the QTcF and hERG safety ceilings.)*

---

## 5. Comprehensive FTO & Liability Matrix

| Risk Domain | Observed Data / Citation | Risk Rating | Mitigation / Required Gate |
| :--- | :--- | :---: | :--- |
| **FTO — Parent Compound** | `US7354924` (temsavir) **Expired**; no ROCK2/aging patent claims | **LOW** | Confirm freedom from `WO2007002308` national-phase process claims |
| **FTO — Clinical Prodrug** | **`US7745625`** (DS, Nov 2027) & **`US8168615`** (DP/PTE, **Jul 2029**); EMA **`Feb 2031`** | **HIGH** | Licensing required for Rukobia/fostemsavir before 2029–2031, or novel non-infringing oral formulation |
| **Target Validation (ROCK2)** | `0` PubMed/ChEMBL `CHEMBL2973` hits; missing **`MET172`** hinge contact; EMA `10 µM` panel negative | **CRITICAL** | Run biochemical **ROCK2 + ROCK1** `IC50`/`Ki` (with ATP titration) + SPR/DSF + 400-kinase panel |
| **hERG / QTc Prolongation** | `hERG IC50 = 21.9 µM` (`CHEMBL4715822`, `PMID:29860061`) / `27 µM` (EMA); dog QT prolongation; TQT `2,400 mg BID` **`ΔΔQTcF = +11.2 ms`** (upper 90% CI `13.2–13.3 ms`); `<2%` BRIGHTE QT discontinuations; **`4.24×`** `Cmax` margin to `7,500 ng/mL` | **MODERATE-HIGH** | Avoid supratherapeutic dosing, high-fat food spike + severe hepatic impairment, and QT-prolonging comedications; repeat hERG/Nav1.5/Cav1.2 if scaffold modified |
| **DILI / Hepatic** | BRIGHTE Grade 3/4 **ALT `3%` / AST `2%`** (HIV mono-infected) vs **`14%`** (HBV/HCV co-infected); FDA label monitoring warning; analog hepatocyte tox negative to `200 µM` | **MODERATE** | Baseline/serial LFTs + screen HBV/HCV before any chronic human trial |
| **AMES / Genotox / Carc.** | **Negative** Ames (*S. typhimurium* / *E. coli*), chromosomal aberration, 2-yr rat & 26-wk transgenic mouse carcinogenicity (up to `5×` M / `16×` F MRHD) | **LOW** | Acceptable for chronic dosing if new formulation/salts introduce no genotoxic impurities (ICH M7) |
| **DDIs (Geriatric Polypharmacy)** | **Contraindicated** w/ strong CYP3A4 inducers (rifampin, carbamazepine, phenytoin, St. John's wort); inhibits **`OATP1B1` (`IC50 32 µM`)**, **`OATP1B3` (`16 µM`)**, **`BCRP`** (`12.4 µM` metabolite) → statin/TAF dose limits; `P-gp`/`BCRP` substrate (ER `3.1–4.9`) | **HIGH** | Unfavorable chronic polypharmacy profile in older adults (`PMID:38753455`, `PMID:41357888`) |
| **Structural Alert / Assay** | α-ketoamide (`diketo`/`alpha_dicarbonyl`/`Oxalyl`); low solubility (`22 µg/mL`, pH 7.4); `QED 0.34` | **LOW-MODERATE** | Include Mg²⁺/detergent/redox & orthogonal biophysical controls (SPR/ITC); confirm no covalent Cys/protease reactivity |
| **Primary Target / Stewardship** | Potent HIV-1 gp120 inhibitor (`Kd = 0.83 nM`, `EC50 = 0.1–16 nM`); chronic non-HIV use risks selecting gp120 resistance in undiagnosed HIV-1 & restricts salvage drug reserve | **MODERATE-HIGH** | Mandatory HIV screening if tested clinically; **pulse/localized** or **non-gp120 analog** strongly preferred over chronic systemic dosing |

---

## 6. Recommended Next Experimental Gates (Go / No-Go)

1. **Gate 1 (Immediate, Low-Cost — Kill/Advance):** Biochemical **ROCK2 (`O75116`) & ROCK1 (`Q13464`)** dose-response (`10 nM–50 µM`, `Km,ATP` and `1 mM ATP`) alongside **belumosudil** (`positive control`) and **fasudil**, plus orthogonal **SPR or nanoDSF** to rule out α-ketoamide metal chelation / optical artifacts.
   - **Go criterion:** `ROCK2 IC50 ≤ 100 nM` at `1 mM ATP` (or cellular p-MYPT1 `IC50 ≤ 150 nM`), `≥10×` selectivity over ROCK1, and confirmed thermal shift (`ΔTm ≥ 2 °C`). **Kill immediately if `ROCK2 IC50 > 1 µM`.**
2. **Gate 2 (If Gate 1 Passes):** Co-crystal / cryo-EM structure or re-docking with explicit hinge **`MET172`** constraints + `400+` kinome selectivity panel + re-assess **chronic vs pulse** anti-fibrotic/geroprotective dosing (and design **de-risked non-gp120, non-prodrug analogs** to escape both HIV stewardship and `US8168615`/`EMA` exclusivity).
3. **Gate 3 (Primary-Target Counter-Screen & Safety):** Parallel HIV-1 gp120 binding counter-screen (`Kd`), CYP3A4/OATP1B1/1B3/BCRP DDI check (especially resolving `CHEMBL4104608` discordant CYP3A4 `IC50`), and automated patch-clamp **hERG / Nav1.5 / Cav1.2** profiling in any redesigned analog.

**Final Red-Team Call:** **`DOWNGRADE_RISK`** — Retain strictly as a low-priority wet-lab screening probe pending Gate 1 ROCK2 `IC50` verification; **do not advance** into translational aging/in vivo studies on docking/MD evidence alone.