# Primary Audit: Linsitinib (`OSI-906`, `BROAD_02527`) × NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Fit:** `REJECTED_CLINICAL_SAFETY`
**IDs:** `CHEMBL1091644` | CID `11640390` | CAS `867160-71-2` *(alt.: `1356958-77-4`, `867160-72-3`)* | UNII `15A52GPT8T` | InChIKey `PKCDDUHJAFVJJB-VLZXCDOPSA-N`

## 1. Executive Summary

Linsitinib (`OSI-906`, `ASP-7487`) is an **unapproved, investigational** oral dual **IGF-1R/IR** kinase inhibitor (`max_phase = 3`; failed Phase 3 ACC GALACCTIC `NCT00924989`, active Phase 3 only for severe Thyroid Eye Disease `NCT07753603`). While computationally novel vs MCC950 (`max_tanimoto = 0.165`) with zero direct NLRP3 bioassay data, **it is rejected on clinical safety and PK/PD selectivity**:
- **Recurrent QTc, dysglycemia & hepatotoxicity** across continuous *and* intermittent dosing: QTc prolongation (`37.5%` on intermittent 600 mg, `NCT02546544`; `29.4%` continuous, `NCT01533246`), Grade 3–4 hyperglycemia (up to `64.7%`), and dose-dependent **ALT/AST rises even in non-oncology TED** (`10.0–13.8%` / `6.7–10.3%` vs `0%` placebo, `NCT05276063`), plus ECG T-wave abnormality SAE.
- **Zero therapeutic window:** At 150 mg PO (`Cmax = 4,244 nM`; human `fu ≈ 0.033`, **`Cmax,u ≈ 140.1 nM`**), free peak barely reaches predicted NLRP3 `Kd` (`114.4 nM`, **`1.22×`**) while **saturating IGF-1R (`4.0–5.8×`), IR (`1.9–8.8×`), INSRR (`1.9–6.7×`), and Kinobeads p38β/MAPK11 (`14.0×`)**; short `t1/2` (`2.4–5 h`) precludes sustained coverage.
- **CYP DDIs & hepatic lethality risk:** Competitive **CYP2C9** (`Ki = 1.4 µM`), time-dependent **CYP3A/1A2** inhibition (**`3.10×` (R)-warfarin PBPK AUC**, `PMID:39218046`), **HepG2 cytotoxicity** (`CC20 = 4.67 µM`, `5.3 µM`), and lethal blockade of liver regeneration in mice (`PMID:35862186`).
- **Weak pose confidence & no drug access:** `1` polar contact (`ALogP = 4.82`, 5 aromatic rings), no wet-lab NLRP3 confirmation, **not approved, not OTC, not generic**.

## 2. Novelty & Structural Assessment

- **Novelty check:** `0` direct NLRP3 binding/ATPase/inflammasome studies in PubMed/EuropePMC, `0/2,372` ChEMBL activities on `CHEMBL1741208`, and `0/2,264` PubChem bioassays (CID `11640390`). The sole PubMed hit mentioning IL-1β (`PMID:35197754`) tested **linsitinib + aspirin + regorafenib** in colon-cancer mice and measured downstream cytokines—no evidence of direct NLRP3 inhibition. In aging models, linsitinib acted solely as an IGF-1R blocker (`PMID:36443251`, `PMID:39759002`) and poorly inhibited *C. elegans* DAF-2 (`PMID:39428852`).
- **Pocket & SAR critique:** All 10 docked residues verify 1:1 on human NLRP3 (`Q96P20`): `ALA227`, `ALA228` (**Walker A P-loop, aa 226–234, `GAAGIGKTI`**), `PRO352`, `MET408`, `ILE411` (NACHT, aa 220–536), `PHE575`, `ARG578`, `LEU628`, `GLU629`, `MET661`—matching the **MCC950/CRID3 allosteric pocket** (PDB `7ALV`, 2.835 Å, ligand `RM5`; `7PZC`, 3.9 Å, CRID3/ADP; `8ETR`, 3.5 Å). Compared to MCC950 (`CHEMBL3183703`, macrophage `IC50 = 5.0–8.1 nM`, acidic sulfonylurea engaging `ARG578`/Walker A NHs), linsitinib is neutral/lipophilic (`TPSA = 89.3 Å²`, `XLogP = 4.2`, `RotB = 3`, `QED = 0.4358`) with **`12` contacts but only `1` polar H-bond**—classic hydrophobic/π-stacking false-positive risk despite MD RMSD `1.23 Å` (`-45.72 kcal/mol`).

## 3. Pharmacology & Off-Target Profile

| Target (`ChEMBL ID`) | Readout | Potency | Source | `Cmax,u/Potency`* |
| :--- | :--- | :--- | :--- | :--- |
| **NLRP3** (`CHEMBL1741208`) | Docked `ΔG` `-9.47 kcal/mol` | `114.4 nM` *(pred `Kd`)* | In silico only (**0 wet-lab**) | **`1.22×`** *(unverified)* |
| **IGF-1R** (`CHEMBL1957`) | `IC50` (n=21) / `Kd` | `2–24 nM` (med `24`, ChEBI `35`); `Kd=138 nM` | `CHEMBL3407404`, `CHEMBL3991601` | **`4.0–5.8×`** |
| **IR** (`CHEMBL1981`) | `IC50` (n=8) / `Kd` | `16–75 nM` (med `75`); `Kd=202 nM` | `CHEMBL3785066`, `CHEMBL5661980` | **`1.87–8.8×`** |
| **INSRR** (`CHEMBL5483`) | `IC50` / HotSpot `@18.6 nM` | `21–75 nM`; `100.3%` inhib | `CHEMBL5209897`, `CHEMBL5653615` | **`1.87–6.7×`** |
| **MAPK11/p38β** (`CHEMBL3961`) | Kinobeads `Kd`† | **`10.0 nM`** *(†HotSpot `-4.2%`)* | `CHEMBL3991601` (`PMID:29191878`) | **`14.0×`** *(†)* |
| **MAP4K2/GCK** (`CHEMBL5330`) | Kinobeads `Kd` | `67.0 nM` | `CHEMBL3991601` (`PMID:29191878`) | **`2.09×`** |
| **GSK3β** *(HotSpot)* | % Inhib `@18.6 nM` | **`67.1%`** *(NEK7 `-10.7%`)* | `CHEMBL5653615` (`PMID:23935097`) | **Likely >1×** |
| **ABCG2/BCRP** (`CHEMBL5393`) | MDCK2 `EC50` | `104 nM` | `CHEMBL4422621` | **`1.35×`** |
| **LATS1 / FLT3 / MAP2K1 / MET** | Kinobeads `Kd` | `195 / 308 / 352 / 395 nM` | `CHEMBL3991601` | `0.35–0.72×` |
| **ABCB1/P-gp** (`CHEMBL4302`) | A2780/ADR `EC50` | `2,090 nM` | `CHEMBL4422621` | `0.07×` |
| **FECH** (`CHEMBL3879831`) | Kinobeads `Kd` | `4,213 nM` *(heme depletion)* | `CHEMBL3991601`, `PMID:42587334` | `0.03×` |
| **CYP2C9** | Competitive `Ki` / qHTS | **`1.4 µM`** (`0.95–2.13 µM`) | `PMID:39218046`, `AID 1645842` | `0.10×` *(gut higher)* |
| **CYP3A / CYP1A2** | TDI `KI` (`kinact`) | `26.5` (`0.060`) / `13.9 µM` (`0.018 min⁻¹`) | `PMID:39218046` | **`3.10×` (R)-warfarin** |
| **MCC950** (`CHEMBL3183703`, *ref*) | Human Mφ/THP-1 `IC50` | **`5.0–8.1 nM`** | `CHEMBL4184214`, `CHEMBL4321841` | Benchmark |

*\*Using `Cmax,u = 140.1 nM` (`fu=0.033`). †Kinobeads vs HotSpot discrepancy suggests conformation-dependent binding.*

## 4. Human Oral PK, Metabolism & Free-Concentration Math

| PK Parameter | Value & Source |
| :--- | :--- |
| **Clinical dose / MTD** | `150 mg PO BID` (RP2D/continuous), `400 mg QD` (`NCT00514007`, `PMID:25212606`); `600 mg QD` d1–3/d1–7 q14d (`NCT00514306`, `PMID:25208878`); TED: `75` & `150 mg BID` (`NCT05276063`) |
| **Oral `%F` / Food** | **Human `%F` not reported** *(no IV arm in `NCT01529684`)*; preclinical `%F`: mouse `84–100%`, rat `74–92%`, dog `64%` (`CHEMBL5661980`, `PMID:21425998`). Moderate high-fat food effect (`PMID:25208878`). |
| **`Tmax`, `t1/2`, `CL/F`** | `Tmax = 3.0 h`, **`t1/2 = 2.4 h`** (SD; `2–6 h` MD), `CL/F = 12.45 L/h` (`14C`-linsitinib 150 mg PO, n=5, `NCT01529684`, `PMID:26972330`); steady state by Day 8 (`PMID:25212606`). |
| **Metabolism / Excretion** | **`76.4%` feces, `5.44%` urine** (`81.8%` recovery); **18 metabolites (`M1–M18`)**: **oxidation + sulfation** (not glucuronidation-dominant; `PMID:26972330`). |
| **PPB (`fu`) — QA catch** | **Human ~`96.7%` bound (`fu ≈ 0.033`)**; mouse `98.4%`; **rat `>99.0%` RED** (`CHEMBL3785066`). *Note: ChEMBL `CHEMBL5661980` mis-tags raw `96.7%` bound as `Fu = 0.967`.* |
| **Total & free `Cmax`** | **`1,789 ng/mL = 4,244 nM`** (MW `421.50`, `PMID:26972330`) → **`Cmax,u = 140.1 nM`** (`fu=0.033`) or **`42.4 nM`** (`fu=0.010` floor). |
| **CNS / BBB** | **Human CSF / `Kp,uu` unknown**; orthotopic DIPG combo activity (`PMID:34964902`), `ABCG2` inhib `104 nM`; efflux limits predictable brain dosing. |

**Target-engagement math (298.15 K, $RT = 0.5925\text{ kcal/mol}$):**

$$K_{d,\text{pred}} = \exp\!\left(\frac{\Delta G}{RT}\right) = \exp\!\left(\frac{-9.47}{0.5925}\right) = 114.4\text{ nM}$$

*(Conf1 `-9.683` → `79.9 nM`; Conf2 `-9.258` → `163.6 nM`.)* At `fu = 0.033`, **`Cmax,u / Kd,pred = 140.1 / 114.4 = 1.22×`** (~55% peak occupancy, collapsing <10% by 12 h with `t1/2 = 2.4–5 h`); at `fu = 0.010`, **`0.37×`** (~27% peak). Simultaneously, **IGF-1R (`5.84×`, ~85% occ.) and IR (`1.87×`, ~65% occ.)** are heavily engaged, eliminating any selective NLRP3 window.

## 5. Clinical Trials, Safety & Regimen Fit

| Trial / Study | Design & Regimen | Outcome / Status | Key Toxicity (AE / SAE / DLT) |
| :--- | :--- | :--- | :--- |
| **`NCT00924989`** (`PMID:25795408`) | Ph3 GALACCTIC, ACC `n=139`, `150 mg BID` | **FAILED** (futility): OS `323 vs 356 d`, HR `0.94` (`p=0.77`) | Gr ≥3 fatigue `3%` vs `0%` (full AE table unposted) |
| **`NCT05276063`** (TED, Sling) | **Non-oncology** Ph2b, `n=90`, 24 wk: Pbo / `75` / `150 mg BID` | Proptosis Wk24: `18.8%` / `38.9%` / `51.7%`; Ph3 `NCT07753603` recruiting | **ALT ↑: `0%`/`10.0%`/`13.8%`**; **AST ↑: `0%`/`6.7%`/`10.3%`**; SAEs (`150 mg`): **ECG T-wave abn. (`1/29`)**, **Guillain-Barré (`1/29`)**†; alopecia `10%` (`75 mg`) |
| **`NCT01533246`** (mCRPC) | Ph2 continuous BID, `n=17` | Completed (`HasResults`) | **Hyperglycemia `64.7%`**, **AST ↑ `64.7%`**, **ALT ↑ `41.2%`**, **QTc prol. `29.4%`** |
| **`NCT02546544`** (Ewing) | Ph2 **intermittent `600 mg` d1–3/wk**, `n=16` | Completed (`HasResults`) | **ECG QT prolonged `37.5%` (`6/16`)**, hyperglycemia `12.5%`, SAEs `3/16` |
| **`NCT01533181`** (SCLC) | Ph2 daily vs topotecan, `n=28` vs `14` | Completed (`HasResults`) | **Hyponatremia `39.3%`**, hyperglycemia `28.6%`, **AST `28.6%` / ALT `25.0%`** |
| **`NCT01560260`** (GIST) | Ph2 `150 mg BID`, `n=20` | Completed (`HasResults`) | **SAE Gr3 hyperglycemia (def. related) `1/20`**; ALT/AST ↑ `10%` |
| **`NCT01672736`** (`PMID:33509009`) | Ph1 MM + bortezomib/dex, `n=19` | Terminated; MTD `125 mg BID` | Gr3/4 thrombocytopenia `53%`; **SAE ALT ↑ `1/19`**, SAEs `8/19` |
| **`NCT00514007`/`00514306`/`00739453`** | Ph1 cont., interm., +erlotinib (`PMID:25212606`, `25208878`, `26831715`) | Completed | **Recurrent DLTs:** **QTc prolongation**, **Gr3–4 hyperglycemia**, **Gr3 AST/ALT↑** |
| **Non-clinical / DDI** | HepG2, Sanger, mouse PHx, CYP | — | **HepG2**: `CC20=4.67 µM` (`AID 1314442`), `5.3 µM` (`AID 1962016`), `CC50=10 µM` (`AID 1314447`). **Mouse PHx**: **lethal (12–14 d)** (`PMID:35862186`). **Cytotox**: `IC50=28–338 nM` (`CHEMBL1201861`). **hERG**: *no direct `IC50` in ChEMBL/PubChem (data gap).* |

*†Causality of single Guillain-Barré SAE not adjudicated in registry summary. Note: time-limited 24-wk use in severe TED (`NCT07753603`, extension `NCT06112340`) carries a distinct disease risk–benefit bar.*

**Classification — `REJECTED_CLINICAL_SAFETY`:** Intermittent pulse dosing fails to eliminate QTc risk (`37.5%` in `NCT02546544`, QTc/hyperglycemia DLTs in `PMID:25208878`). Combined with dose-dependent transaminase rises in non-oncology TED, `3.10×` warfarin/CYP DDI risk, HepG2 toxicity at `Cmax`, impaired hepatic regeneration, and complete absence of selectivity over IGF-1R/IR, linsitinib is rejected for anti-aging NLRP3 repurposing.

## 6. Chemical Access & Regulatory Status

`C26H23N5O`, MW `421.50`, `XLogP = 4.2`, `ALogP = 4.82`, `TPSA = 89.3 Å²`, `HBD = 2`, `HBA = 5–6`, `RotB = 3`, `QED = 0.4358`, Ro5 violations `0`. **First approval: None** (`black_box_warning = 0` solely because never FDA/EMA-approved). **Not OTC and not a cheap generic**; research-chemical vendor supply only (CAS `867160-71-2`) or active TED trials (`NCT07753603`).

## 7. Verified References

- **ChEMBL/UniProt/PDB:** `CHEMBL1091644`, `CHEMBL1741208`, `CHEMBL3183703`, `CHEMBL3991601`, `CHEMBL5653615`, `CHEMBL5661980`, `CHEMBL3785066`, `CHEMBL4422621`, `CHEMBL1201861`, `CHEMBL4184214`, `CHEMBL4321841`, `CHEMBL5209897`, `CHEMBL3407404`; `Q96P20`; PDB `7ALV`, `7PZC`, `8ETR`.
- **PubMed/DOIs:** `PMID:21425998`, `23935097`, `25208878`, `25212606`, `25795408`, `26831715`, `26972330`, `29191878`, `33509009`, `34964902`, `35197754`, `35862186`, `36443251`, `39218046`, `39428852`, `39759002`, `42587334`. Key DOIs: `10.1016/S1470-2045(15)70081-1` (GALACCTIC); `10.1007/s00280-016-2999-5` (14C-PK); `10.1016/j.ejps.2024.106884` (CYP DDI); `10.1002/hep.32680` (PHx lethality).
- **ClinicalTrials.gov:** `NCT00514007`, `NCT00514306`, `NCT00739453`, `NCT00924989`, `NCT01529684`, `NCT01533181`, `NCT01533246`, `NCT01560260`, `NCT01672736`, `NCT02546544`, `NCT05276063`, `NCT06112340`, `NCT07753603`.