<!-- task_key=red_team_audit:rock2_BROAD_03728 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit — `revaprazan` (`BROAD_03728`) vs. ROCK2 (`O75116`)

**Verdict: `NEEDS_COUNTER_SCREEN`** *(refines `UNCERTAIN_NEEDS_DATA`: resolves `(1R)` chirality via `PDB:7W4A`, flags overlooked Rho/p-MLC evidence in `PMID:33075311`, quantifies BCS II PK limits, and sets Go/No-Go kill gates).*

## 1. Executive Summary

Revaprazan (`YH-1885`, `SB-641257`, `Revanex®`; free base `CHEMBL1618279`, HCl `CHEMBL1257753`, `CAS:199463-33-7`, `CID:204104`, `DB16308`, `UNII:5P184180P5`) is a first-generation P-CAB launched in South Korea/India (~2007; `PMC12115254`; ChEMBL lags at `max_phase:2.0`, `NCT01750437`), **not FDA/EMA-approved** (OpenFDA labels/FAERS: 404). Against human **ROCK2** (`O75116`, `CHEMBL2973`, EC `2.7.11.39`, 23 PDBs e.g. `4L6Q`/`4WOT`/`6ED6`), there are **0 direct binding hits** across ChEMBL (incl. 15 analogs ≥49% sim.) and EuropePMC full text (`ROCK2`/`ROCK1`/`Rho-associated`/`Rho kinase`).

Why **`NEEDS_COUNTER_SCREEN`** (neither `CONFIRMED` nor premature `DOWNGRADE_RISK`)?
- **Overlooked signal (`PMID:33075311`)**: *Biochem Pharmacol* (2020) showed revaprazan—unlike pantoprazole—preserved tight junctions and **inactivated Rho-GTPase, p-MLC, and p-ERK** in Caco-2 cells and rat indomethacin enteropathy. As p-MLC is the canonical ROCK1/2 substrate, direct inhibition requires testing (indirect barrier protection remains plausible).
- **Weak docking pose**: Despite its 2,4-diaminopyrimidine core, steric bulk (`4,5-dimethyl`/`1-Me-THIQ`), `ALogP 5.10`, **1 polar contact**, and **no MD** risk lipophilic-burial artifact in `-9.852 kcal/mol` docking.
- **No fatal safety flag**: Benign short-term ALT/AST/`miR-122` (`PMID:33131095`), spared elderly bone turnover vs PPIs (`PMID:25473078`), no black-box/withdrawn flags.
- **Hard kill risk**: BCS II insolubility (`~5.3 µM`), unknown `fu,p`, `t1/2 2.2–2.4 h`, **warfarin PT shortening (`PMID:21799301`)**, and acid suppression. **Downgrade to `DOWNGRADE_RISK` if ROCK2 `IC50 > 100 nM` or `Cmax,u/IC50 < 0.3`.**

*(Note: `search_web`/PubChem returned HTTP 429; all IDs verified via ChEMBL, EuropePMC, ClinicalTrials.gov v2, RCSB PDB, UniProt, Wikidata, Open Targets & Wikipedia APIs.)*

## 2. Identity, Stereochemistry & SAR Critique

| Property | Task SMILES | `CHEMBL1618279` | `CHEMBL531446` (`1S`) | `belumosudil` (`CHEMBL2005186`) |
| :--- | :--- | :--- | :--- | :--- |
| **Chirality** | **`(1R)`** (`[C@H]`, `CCD:8CK`) | Unspec. (`0`) | **`(1S)`** (`[C@@H]`; HCl `CHEMBL587878`) | Achiral |
| **InChIKey** | `LECZXZOBEZITCL-MRXNPFEDSA-N` | `...UHFFFAOYSA-N` | *(isomer)* | — |
| **Formula / MW** | `C22H23FN4` / `362.45` | `C22H23FN4` / `362.45` *(HCl `398.91`)* | `C22H23FN4` / `362.45` | `C26H24N6O2` / `452.52` |
| **ALogP / TPSA** | `5.10` / `41.05 Å²` | `5.10` / `41.05 Å²` | `5.10` / `41.05 Å²` | `4.82` / `104.82 Å²` |
| **HBD/HBA/RTB/Ar** | `1/4/3/3` | `1/4/3/3` (Ro5:1, QED `0.70`) | `1/4/3/3` | `3/6/7/5` (Ro5:0) |
| **Potency (nM)** | In `PDB:7W4A` | H⁺/K⁺-ATPase `IC50 350–950`* | *P. falc.* HTS (`IFI 3.7%`) | **ROCK2 `IC50 60–105`, `Ki 100–105`** |

*\*`CHEMBL1257753` (HCl): `350 nM`; `CHEMBL1618279`: `950 nM` (vesicles) & `1,100–11,000 nM` (mutants, `CHEMBL612545`).*

**Chirality resolution:** In cryo-EM gastric H⁺/K⁺-ATPase (`PDB:7W4A`, 2.76 Å, `PMID:35604136`), ligand `CCD:8CK` is **`(1R)`-revaprazan** (`Cc1c(nc(nc1N2CCc3ccccc3[C@H]2C)Nc4ccc(cc4)F)C`, `LECZXZOBEZITCL-MRXNPFEDSA-N`), matching the task SMILES (`...c3ccccc3[C@H]2C`) exactly—unlike `(1S)` `CHEMBL531446`/`CHEMBL587878`. Verify `CAS:199463-33-7` CoA: if commercial `Revanex®` is racemic and binding is stereospecific, `(1R)` `Cmax,u` drops **50%**.

**SAR vs. benchmarks:** Belumosudil (ROCK2 `IC50 60–105 nM`, ROCK1 `CHEMBL3231` `IC50 10–24 µM` [ChEMBL `Ki` outlier `40 nM`]), ripasudil (`CHEMBL3426621`, `IC50 19 nM` typ., `3.8–197 nM`), and fasudil (`CHEMBL541388`, `508.8 nM`) rely on bidentate hinge + polar anchors. `ALogP 5.10` resembles belumosudil (`4.82`)/netarsudil (`CHEMBL4594250`, `4.89`), but **`TPSA 41.05 Å²` and 1 HBD** severely limit polar anchoring. Naive $\Delta G = -9.852$ kcal/mol maps to $K_d \approx 60\text{ nM}$ (298 K) / $114\text{ nM}$ (310 K), likely inflated by hydrophobic burial.

**Analogs & off-targets:** 0/15 closest ChEMBL analogs (`49–77%` sim., incl. `CHEMBL535012`/`CHEMBL588904`) have kinase/ROCK hits; GSK TCMDC (`PMID:20485427`) shows low non-kinase `IFI` (`3.52–8.63%`) and `0–12%` HepG2 inhib. at `10 µM`. Published cellular effects: **5-HT₄b agonism** (`PMID:31714751`), **Akt/IκBα/COX-2 inhibition** (`PMID:22962522`), **Rho/p-MLC/p-ERK suppression** (`PMID:33075311`), and **fungal MFS synergy** (`PMID:41194018`). `HDAC6` (`CHEMBL1865`) was noisy (`-65.3%` vs `5.0%`); SARS-CoV-2 Vero E6 `IC50 10.5 µM` (`CHEMBL4303835`) reflects toxicity (`CC50 11.5 µM`, `CHEMBL4303840`, SI `1.1`).

## 3. Oral Bioavailability, Formulation & PK/PD Math

| Parameter | Value | Source |
| :--- | :--- | :--- |
| **BCS / Solubility** | **BCS Class II**; `~5.3 µM` (`~1.9 µg/mL`) | `PMC7901570`, `PMID:11124230` |
| **Caco-2 Transport** | Saturable A→B (`Km 1.47 ± 0.21 µM`, nucleobase carrier) | `PMID:11124230` |
| **Rat `%F` / 1st-Pass** | **`~40%`** (50–100 mg/kg): ~30% hepatic, ~15% gut/degrad., ~15% GI unabs. (42.8% at 200 mg/kg) | `PMID:9840211` |
| **Dog Ceiling** | Flat `AUC0–10h`: `96.8` vs `98.2 µg·min/mL` (0.5 vs 2 g) | `PMID:9840211` |
| **Rat Formulations (20 mg/kg)** | Raw `Cmax 195.5 ng/mL` (`539 nM`), `AUC 1,662 ng·h/mL`; `Revanex®`: `339.5` (`937 nM`, 173%); **SSuM: `987.5 ng/mL` (`2,725 nM`, 478% vs raw / 276% vs `Revanex®`)**. Solid disp.: 9,500× sol./10× BA; SMSD: 6,000×/5.3×; gelatin MS: 150×/2.3× | `PMC7901570` Tbl. 6, `PMID:29248606`, `PMID:30885016`, `PMID:30136606` |
| **Human PK (≤200 mg)** | `Tmax 1.3–2.5 h`, **`t1/2 2.2–2.4 h`**, **0% urine parent**; linear, low accum. | `PMID:14681344`, `PMID:9840211` |
| **Human `Cmax`, `fu,p`, `%F`** | **Not openly published** (paywalled `PMID:14681344`/`20880169`) | Gap |
| **Tissue / BBB** | Rat `logP(lung) 1.34` (**~21.9×** lung:blood); high passive BBB predicted (`TPSA 41.1`, `HBD 1`) | `CHEMBL612558`, `PMID:17544548` |

**Free-concentration grid (`1 ng/mL = 2.759 nM`, `MW 362.45`):** `prior_reason`'s `1.1–55.5 nM` matches illustrative `Cmax,total 200 ng/mL` (`552 nM`, `fu 0.002–0.10`) or `400 ng/mL` (`1,104 nM`, `fu 0.001–0.05`):

| Illustrative `Cmax,total` | `fu,p` | `Cmax,u` (nM) | / **100 nM** | / **500 nM** | / **1,000 nM** | / **5,000 nM** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `200 ng/mL` (`552 nM`) | `0.005` *(likely)* | **`2.8`** | `0.028×` | `0.006×` | `0.003×` | `0.001×` |
| `200 ng/mL` (`552 nM`) | `0.010` | **`5.5`** | `0.055×` | `0.011×` | `0.006×` | `0.001×` |
| `200 ng/mL` (`552 nM`) | `0.050` | **`27.6`** | `0.276×` | `0.055×` | `0.028×` | `0.006×` |
| `200 ng/mL` (`552 nM`) | `0.100` *(optimistic)* | **`55.2`** | `0.552×` | `0.110×` | `0.055×` | `0.011×` |
| `400 ng/mL` (`1,104 nM`) | `0.010` | **`11.0`** | `0.110×` | `0.022×` | `0.011×` | `0.002×` |
| `400 ng/mL` (`1,104 nM`) | `0.050` | **`55.2`** | `0.552×` | `0.110×` | `0.055×` | `0.011×` |

**Coverage decay:** At `t1/2 = 2.2–2.4 h` ($k_e = 0.289\text{–}0.315\text{ h}^{-1}$, `Tmax 2 h`), $R_{acc}$ is `1.001` (QD) / `1.023–1.032` (BID). Time `>50% Cmax` is `2.2–2.4 h`; trough falls **`18–23×` at 12 h** (`4.3–5.6%`) and **`575–1,024×` at 24 h** (`0.10–0.17%`). Oral repositioning needs SSuM/solid-dispersion or gastro-retentive SLNs (`PMID:37832620`), which also raise acid-suppression/DDI exposure; sublingual is unstudied.

## 4. Safety, DDI & Regimen Fit

- **Classification**: **`INTERMITTENT_PULSE_ONLY`** *(provisional; lacks >1 yr chronic data)*.
- **Acid confounder**: `200 mg QD` yields `%Time pH ≥ 4 = 25.3%` vs `68.2%` tegoprazan 50 mg (`PMID:33131095`), limiting GERD use (`PMC12115254`). Lower blockade tempers hypergastrinemia vs vonoprazan, yet **200 mg/d still raised gastrin** (`PMID:20880169`), confounding microbiome/B12/infection endpoints.
- **Warfarin DDI (`PMID:21799301`)**: In `n = 15` patients, **73.3% (11/15) had >30% anticoagulation reduction**, with duration-linked PT shortening (**`R = −0.632, P < 0.05`**)—opposite to omeprazole. **Itopride** was bioequivalent (`Cmax,ss GMR 0.92`, `AUCτ,ss GMR 0.96`; `PMID:22858177`, `NCT01332890`).
- **Tox / hERG gap**: Benign 7d liver (`ALT`/`AST` normal, slight `miR-122`; `PMID:33131095`) and 8wk elderly bone markers (`PMID:25473078`). `HEK293 CC50 > 20 µM` (`CHEMBL614818`); `Vero E6 CC50 11.5 µM` (`CHEMBL4303840`). **No published hERG `IC50`/QTc data** despite lipophilic-amine trapping risk (`logP(lung) 1.34`). Zero FAERS reports limit pharmacovigilance.

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Novelty** | 0 direct ROCK2/1 hits; indirect Rho/p-MLC effect | **HIGH** | `CHEMBL2973`, `PMID:33075311` |
| **Docking / SAR** | 1 polar contact, no MD, `ALogP 5.10`, `TPSA 41.1 Å²` | **HIGH** | `CHEMBL1618279`, `CHEMBL2005186` |
| **Chirality** | Task=`(1R)` (`8CK`); `CAS:199463-33-7` racemic (2× loss) | **MEDIUM** | `PDB:7W4A`, `PMID:35604136` |
| **Free Exposure** | Unknown `fu,p`; likely `2.8–11 nM` (`<0.11×` @100 nM) | **HIGH** | `PMID:14681344`, Sec. 3 |
| **Oral `%F`/BCS II** | `~5.3 µM` sol., ~40% rat `%F`, ~30% hepatic 1st-pass | **HIGH** | `PMID:11124230`, `PMID:9840211` |
| **Half-Life** | `2.2–2.4 h` → 575–1,024× QD drop, `R_acc 1.001` | **HIGH** | `PMID:14681344` |
| **Warfarin DDI** | 73.3% (11/15) >30% PT/INR drop (`R = −0.632`) | **HIGH** | `PMID:21799301` |
| **Acid Confounder** | `%Time pH ≥ 4 = 25.3%`; 200 mg gastrin rise | **MEDIUM** | `PMID:33131095`, `PMID:20880169` |
| **hERG / Trapping** | No hERG/QTc data; rat `logP(lung) 1.34` (~21.9×) | **MEDIUM** | `CHEMBL612558`, `PMID:17544548` |
| **Acute Safety** | Benign 7d–8wk liver/bone; no >1 yr/FAERS data | **LOW–MED** | `PMID:33131095`, `PMID:25473078` |
| **Access / FTO** | Rx Korea/India only; `AD-115A` & formulation patents | **MEDIUM** | `PMC12115254`, `WO2008078922` |

## 6. Access, FTO & Counter-Screen Plan

- **Access/FTO**: `CAS:199463-33-7` is **Rx-only** in Korea/India (`Revanex®` 200 mg; Addpharma PK trials `NCT06902818`/`NCT07385235`), non-OTC in US/EU. Formulation/GI patents (`WO2008078922`/`EP2101737`/`US2010041688`, `WO2007064128`) require legal FTO check before new delivery IP.
- **Go/No-Go Counter-Screens**:
  1. **Kinase panel**: Human ROCK2 (`O75116`, `CHEMBL2973`) & ROCK1 (`CHEMBL3231`) `IC50` (belumosudil control) on **racemate, `(1R)`, and `(1S)`** (chiral HPLC QC). *Kill if `IC50 > 100 nM` or <3× selective vs H⁺/K⁺-ATPase (`350–950 nM`).*
  2. **ADME/Safety**: Human `fu,p` (equilibrium dialysis), hepatocyte `CLint` (CYP3A4/2C9/UGT), `hERG` patch-clamp (`>10 µM`), CYP2C9/VKORC1 warfarin assay (`PMID:21799301`).
  3. **Follow-up (only if Gate 1 passes)**: p-MYPT1/p-MLC assay in H⁺/K⁺-ATPase-free cells (`PMID:33075311` deconvolution) + 3× 200 ns MD of `(1R)`/`(1S)` in `PDB:4WOT`/`6ED6`.