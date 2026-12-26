# OpenAgingLab Tier 1 Primary Audit — Flezurafenib (`JZP815` / `CHEMBL6068010`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## Executive Summary & Verdict

| Field | Value |
| :--- | :--- |
| **Candidate / INN** | Flezurafenib (`JZP815`, `JZP-815`, `compound A-1 [WO2022023450]`) |
| **Identifiers** | `CHEMBL6068010` · PubChem `CID:162772363` · CAS `2760321-00-2` · UNII `P26TTM6U27` · `DB21725` · KEGG `D13132` · NCIt `C206913` · `CHEBI:759928` |
| **Stereochemistry** | `(3S)` enantiomer; InChIKey `TWJSMWXWCWQPRO-QGZVFWFLSA-N` (racemate: `CHEMBL5755515` / `CID:118948896`; `(3R)`: `CID:162772359`) |
| **Target** | Human Soluble Epoxide Hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, `UniProt:P34913`, 555 aa) |
| **Docking Metrics** | Consensus `−12.527 kcal/mol` (`conf1: −12.66`, `conf2: −12.393`) · Max Tanimoto `0.1839` · `QED 0.4509` · 13 contacts / 4 polar · **MD: `null` (unrun)** |
| **Primary Clinical Stage** | Investigational oncology **pan-RAF (A-RAF/B-RAF/C-RAF) inhibitor**; `NCT05557045` (Phase 1 FIH, `ACTIVE_NOT_RECRUITING`, `n=98`, `HAS_RESULTS: FALSE`); ChEMBL `max_phase: 2.0` (WHO INN `PL130`, *Neoplasms*) |
| **Regimen Fit Classification** | **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for chronic daily or intermittent pulse geroprotection)* |
| **Final Audit Verdict** | **`REJECTED_CLINICAL_SAFETY`** |

**Bottom line:** Flezurafenib is an **unapproved, investigational, potent pan-RAF antineoplastic kinase inhibitor** (racemate `CHEMBL5755515` / `CID:118948896`: `BRAF` `IC50 < 4.0 nM`, `CRAF` `IC50 ≤ 4.0 nM` in LanthaScreen binding assays from `US-10183939-B2` / `USRE49361-E1`) currently in Phase 1 oncology testing (`NCT05557045`, Jazz Pharmaceuticals) with **no publicly disclosed human PK, MTD, hERG, or DILI data**. It has **zero** experimental evidence of `EPHX2`/sEH inhibition, **lacks** the canonical 1,3-disubstituted urea sEH pharmacophore, and faces an insurmountable **on-target selectivity/safety inversion**: systemic pan-RAF/MAPK blockade at low-nanomolar free exposure carries unacceptable class toxicities (hepatotoxicity, hemorrhage, dermatologic toxicity/photosensitivity, impaired wound healing, potential paradoxical RAF activation/secondary malignancies) relative to clean, selective, sub-nanomolar clinical sEH inhibitors (`EC5026`, `GSK2256294`, `AR9281`).

---

## 1. Novelty, Target Validation & Structural Chemistry vs. `EPHX2` (`CHEMBL2409`)

* **Literature Novelty (Zero Direct Evidence):** Searches of PubMed and EuropePMC yield **0** publications for `"flezurafenib"` and **0** records linking `JZP815`/`flezurafenib` to `EPHX2`, `sEH`, or epoxide hydrolase. Across EuropePMC full text, `JZP815` appears in only 3 oncology reviews—notably `PMID:38868771` (`PMC11167082`), which classifies `JZP815 (NCT05557045)` alongside next-generation RAF dimer/pan-RAF inhibitors (`BGB-3245`, `KIN-2787`) for thyroid cancer. (`NCT05557045` is also cited in `PMID:39446377`, `DOI:10.1001/jamaoncol.2024.4729`, and EuropePMC indexes `PMID:38986029` and `PMID:38193944`.)
* **ChEMBL & PubChem Bioactivity Audit:** `CHEMBL6068010` itself has **0** bioactivity records, **0** mechanism rows, **0** `drug_warning` entries (reflecting unapproved status, not proven safety), and **0** records on `CHEMBL2409` (which holds `3,544` `IC50` records total). However, 2D-similarity expansion identifies its flat/unspecified-stereochemistry counterpart **`CHEMBL5755515`** (`CID:118948896`, `BDBM322535`, `US-10183939-B2` Example 13, `USRE49361-E1`):
  * **`BRAF` (`CHEMBL5145`, `UniProt:P15056`, B-RAF^V600E):** `IC50 < 4.0 nM` (`AID:1796699`, `CHEMBL5726184`; `0.004 µM` cutoff in `AID:1919219`).
  * **`CRAF` / `RAF1` (`UniProt:P04049`, Y340D/Y341D):** `IC50 = 0.004 µM` (`4 nM` cutoff, `AID:1919219`).
  * Patent series context (`CHEMBL5726184`, `US-10183939-B2`): 28 B-RAF `IC50` entries spanning `0.8–100.0 nM` (21 compounds `≤ 10 nM`). No stereospecific `(3S)` vs. `(3R)` potency split is publicly deposited in ChEMBL/PubChem.
* **RAF-Inhibitor / sEH Dual-Pharmacology Precedent (Why Scaffold Matters):** Two approved *diaryl-urea* multi-kinase/RAF inhibitors genuinely inhibit human sEH (`CHEMBL2409`)—**sorafenib** (`CHEMBL1336`, `IC50 = 12.0 nM`, `CHEMBL2396585` / `PMID:23726028`, `CHEMBL3638864`) and **regorafenib** (`CHEMBL1946170`, `IC50 = 0.5 nM`, `CHEMBL2396585` / `PMID:23726028`)—and experimental 1,3-dichloroadamantyl ureas achieve triple sEH/p38/c-Raf inhibition (`PMID:38203510`). By contrast, **all seven** non-urea RAF/pan-RAF inhibitors checked in ChEMBL (`vemurafenib` `CHEMBL1229517`, `dabrafenib` `CHEMBL2028663`, `encorafenib` `CHEMBL3301612`, `tovorafenib` `CHEMBL3348923`, `naporafenib` `CHEMBL4583691`, `lifirafenib` `CHEMBL4209157`/`CHEMBL4298146`, `belvarafenib` `CHEMBL3977543`, `exarafenib` `CHEMBL5095099`/`CHEMBL5095247`) have **0** `CHEMBL2409` records.
* **Active-Site Mapping (`UniProt:P34913`) & Docking Caution:** In human sEH, the C-terminal α/β-hydrolase catalytic machinery centers on `Asp335` (nucleophile), `His524` (proton acceptor), `Asp496` (charge-relay partner; `PMID:39195489`), and the epoxide-activating oxyanion-hole pair `Tyr383` (substrate binding) / `Tyr466` (proton donor; `UniProt:P34913`). Flezurafenib's docked contacts (`ASP335_A`, `ASP496_A`, `GLN384_A`, `THR360_A`, `PHE381_A`, `MET339_A`, `LEU417_A`, `MET419_A`, `PHE497_A`, `LEU499_A`) sit in the hydrophobic L-shaped hydrolase tunnel, **but**: (1) the molecule is a **cyclic lactam (3,4-dihydro-1,8-naphthyridin-2-one) + chroman + 4-fluorophenyl-imidazole**, lacking an acyclic `NH-C(=O)-NH` urea transition-state mimic (`max_tanimoto = 0.1839`); (2) **`Tyr383`, `Tyr466`, and `His524` are absent** from the listed contact set; and (3) docking scores (`−12.53 kcal/mol`) for rigid, lipophilic, 4-aromatic-ring hinge binders (`ALogP = 5.01`, `Complexity = 720`) are prone to false-positive hydrophobic enrichment without MD (`md_verdict: null`) or biochemical `IC50` testing.

---

## 2. Human Oral Bioavailability, PK & Free-Concentration (`Cmax,u`) Analysis

* **Clinical Trial Status (`NCT05557045`):** Open-label, non-randomized Phase 1 FIH study in advanced/metastatic solid tumors with MAPK alterations (melanoma, NSCLC, CRC, anaplastic thyroid cancer); oral capsules starting at **20 mg BID** (~12 h apart; QD optional if PK supports), Part A dose exploration + Part B expansion at RP2D. Actual enrollment `98` across `15` US sites; started `2022-10-10`; last update `2026-09-04`; estimated primary completion `2028-04-01`; **`HAS_RESULTS: FALSE`**. Note: ChEMBL lists `max_phase: 2.0` citing WHO INN `PL130` (`Neoplasms`), but no separate Phase 2 trial appears on ClinicalTrials.gov under `flezurafenib`/`JZP815`.
* **Measured Human PK Parameters:** **None publicly disclosed** — `%F`, `Cmax`, `Tmax`, `AUC`, `t1/2`, `fu`, Vd, clearance, CYP/UGT metabolism, DDI liabilities, and human BBB/CNS penetration are all **NR (Not Reported)**. Because `ALogP = 5.01` (`XLogP3 = 3.6`, `TPSA = 89.13 Å²`, `HBD = 2`, 1 Ro5 violation in ChEMBL), flezurafenib is lipophilic and expected to exhibit **high plasma protein binding** (`>97–99.5%`, consistent with class comparators below) and likely hepatic oxidative clearance, though this remains **unverified** experimentally.

### Physicochemical & Clinical PK Comparison vs. Class Comparators and sEH Benchmarks

| Compound (ChEMBL ID) | MW (Da) | ALogP / TPSA (Å²) | QED (Ro5v) | Regimen / Phase | Oral `%F` / Metabolism | `fu` (Human) | `Cmax,tot` / `Cmax,u` | `t1/2` | Target Potency (`IC50`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Flezurafenib** (`CHEMBL6068010`) | 456.48 | 5.01† / 89.13 | 0.45 (1) | 20 mg BID start (Ph 1 `NCT05557045`) | **NR** (oral caps; unposted) | **NR** | **NR** / **NR** | **NR** | BRAF/CRAF `<4.0 nM`*; sEH: **NR** |
| **Tovorafenib** (`CHEMBL3348923`) | 506.30 | 3.98 / 135.78 | 0.48 (1) | 380 mg/m² QW, max 600 mg (FDA Ph 4) | AO + CYP2C8; CYP3A4 inducer | 0.025 (97.5% bnd) | 6.9 µg/mL (`13.6 µM`) / **`340.7 nM`** | ~56 h | sEH: 0 records |
| **Regorafenib** (`CHEMBL1946170`) | 482.82 | 5.69 / 92.35 | 0.41 (1) | 160 mg QD, 21/28 d (FDA Ph 4) | rel 69–83%; CYP3A4 + UGT1A9 | 0.005 (99.5% bnd) | 3.9 µg/mL (`8.08 µM`) / **`40.4 nM`** | M-5: 51 h (32–70 h) | sEH **`0.5 nM`** (`Cmax,u/IC50 = 80.8×`) |
| **Sorafenib** (`CHEMBL1336`) | 464.83 | 5.55 / 92.35 | 0.46 (1) | 400 mg BID (FDA Ph 4) | rel 38–49%; CYP3A4 + UGT1A9 | 0.005 (99.5% bnd) | Label NR in snippet | 25–48 h | sEH **`12.0 nM`** |
| **EC5026** (`CHEMBL4752759`) | 405.39 | 3.88 / 70.67 | 0.73 (0) | Oral Ph 1/2 (`NCT07142044` PD) | Selective sEH candidate | — | — | — | sEH `0.4–1.73 nM` |
| **GSK2256294** (`CHEMBL3818875`) | 447.47 | 3.40 / 115.62 | 0.62 (0) | Oral Ph 1/2 (`NCT03318783`) | Selective sEH candidate | — | — | — | sEH `0.027–1.59 nM` (110 nM outlier) |
| **AR9281** (`CHEMBL436774`) | 319.45 | 2.27 / 61.44 | 0.82 (0) | Oral Ph 2 (`NCT00847899`) | Selective sEH candidate | — | — | — | sEH `7.0–57.0 nM` |

*`*` Measured on racemate `CHEMBL5755515` (`CID:118948896`). `†` ChEMBL ALogP = 5.01 (PubChem XLogP3 = 3.6; HBA 5 in ChEMBL vs 6 in PubChem). FDA label values extracted from openFDA (`tovorafenib`, `regorafenib`, `sorafenib`).*

### Illustrative `Cmax,u` Sensitivity & Selectivity-Window Math (Hypothetical — NOT Measured JZP815 Data)

Using `MW = 456.48 g/mol` and bracketing `fu = 0.005–0.025` (from regorafenib and tovorafenib FDA labels; `fu = 0.10` upper sensitivity check):

* At `Cmax,tot = 100 ng/mL` (`219.1 nM`): `Cmax,u = 1.10 nM` (`fu=0.005`), `5.5 nM` (`fu=0.025`), or `21.9 nM` (`fu=0.10`).
* At `Cmax,tot = 500 ng/mL` (`1,095.3 nM`): `Cmax,u = 5.48 nM` (`fu=0.005`), `27.4 nM` (`fu=0.025`), or `109.5 nM` (`fu=0.10`).
* At `Cmax,tot = 1,000 ng/mL` (`2,190.7 nM`): `Cmax,u = 10.95 nM` (`fu=0.005`), `54.8 nM` (`fu=0.025`), or `219.1 nM` (`fu=0.10`).

**Translational takeaway:** Because pan-RAF engagement occurs at `IC50 < 4.0 nM` (`CHEMBL5755515`), **any** unbound concentration sufficient to inhibit a non-urea sEH off-target (even optimistically `IC50 = 10–100 nM`, let alone `1–10 µM`) drives **`>70%` to `>99%` systemic pan-RAF/MAPK blockade** (`Cmax,u / IC50,RAF ≥ 2.5× to 2,500×`). By contrast, a sub-therapeutic micro-dose targeting `Cmax,u < 0.4 nM` (to spare RAF kinases) would fail to meaningfully engage sEH unless flezurafenib possessed sub-nanomolar sEH potency—an implausible property given the missing urea pharmacophore and absent `Tyr383`/`Tyr466`/`His524` contacts.

---

## 3. Clinical Safety, Toxicity & Regimen Fit Assessment

| Safety Dimension | Flezurafenib-Specific Data | RAF / Pan-RAF Class Precedent (FDA Labels & Literature) |
| :--- | :--- | :--- |
| **Boxed Warnings / DILI** | **NR** (unapproved; `0` ChEMBL warnings) | **Regorafenib:** **FDA Boxed Warning** for severe/fatal **hepatotoxicity**. **Tovorafenib:** **Hepatotoxicity** (LFT monitoring required). |
| **Hemorrhage / Vascular / Wound Healing** | **NR** | **Tovorafenib** & **Sorafenib:** Major **hemorrhage**; **Sorafenib:** hypertension, CV events, GI perforation, **impaired wound healing**. |
| **Dermatologic / Secondary Malignancies** | **NR** | **Tovorafenib:** skin toxicity / photosensitivity. **Sorafenib:** SJS/TEN risk. **Vemurafenib/Dabrafenib/Encorafenib:** new cutaneous/non-cutaneous malignancies; BRAF WT tumor promotion; paradoxical RAF dimer transactivation (`PMID:20179705`, `PMID:20141835`). |
| **hERG / QTc Prolongation** | **NR** (no hERG assay disclosed) | **Encorafenib:** dose-dependent ΔQTcF `18 ms` (90% CI `14–22 ms` w/ binimetinib). **Vemurafenib:** conc.-dependent QTc prolongation. **Sorafenib:** ECG monitoring warning. |
| **Endocrine / Repro / Growth** | **NR** (`NCT05557045` requires contraception) | **Tovorafenib:** **embryo-fetal toxicity**, reduced **growth velocity**, NF1-associated tumor growth. |
| **DDI / CYP Liabilities** | **NR** | **Tovorafenib:** CYP2C8/AO substrate, CYP3A4 inducer. **Regorafenib:** inhibits CYP2C8/2C9/2B6/3A4/2C19; **Sorafenib:** CYP3A4/UGT1A9. |
| **On-Target Cytostasis / Cytotoxicity** | **YES** (engineered pan-RAF antineoplastic) | Essential homeostatic MAPK suppression across skin, GI, endothelium, liver, and CNS tissues. |

* **Why NOT `CHRONIC_DAILY_CANDIDATE`:** Unacceptable on-target pan-RAF/MAPK toxicity, no disclosed human safety/PK baseline, and zero therapeutic window over validated, non-cytotoxic clinical sEH inhibitors (`EC5026`, `GSK2256294`, `AR9281`; e.g., `PMID:28642117`, `PMID:33369424`, `PMID:41007636`, `PMID:39503424`, `PMID:43101376`).
* **Why NOT `INTERMITTENT_PULSE_ONLY`:** sEH geroprotection requires sustained preservation of endogenous EET/EpFA signaling rather than brief pulsatile hits; furthermore, intermittent pan-RAF exposure in healthy aging adults retains unacceptable risks of paradoxical MAPK signaling in occult RAS-mutant premalignant clones, hepatotoxicity, and hemorrhage.
* **Classification:** **`REJECTED_CLINICAL_SAFETY`**.

---

## 4. Access, IP Landscape & Recommendation

* **CAS / Commercial & OTC Status:** CAS **`2760321-00-2`** is **not approved, not OTC, and not available as a generic**. It is strictly a **controlled investigational oncology reagent** sold by specialty biochemical vendors (`MedChemExpress HY-159534`, `TargetMol T89252`, `Adooq BioScience A40689`, `Biorbyt`, `Molport`, `DempoChem`, `Arctom Scientific`).
* **Patent / FTO Footprint:** `CID:162772363` maps to **13** patent publications including `WO-2022023450-A1`, `US-2022041595-A1`, `EP-4188923-A1`, `CN-116348465-A`, `KR-20230058630-A`, `WO-2024115583-A1`, `WO-2024173931-A2`, `EP-4626551-A1`, `EP-4665725-A2`, `US-20260049079-A1`, `US-20260209217-A1`, `US-20260232643-A1`, and `CN-120584112-A` (racemate: `US-10183939-B2`, `USRE49361-E1`).
* **Strategic Recommendation:** **Do not advance flezurafenib (`JZP815`) for sEH aging repurposing or MD follow-up.** Redirect OpenAgingLab resources to selective, non-kinase, non-cytotoxic sEH benchmarks (e.g., `EC5026`, `GSK2256294` scaffolds) or, strictly as medicinal chemistry curiosity, profile a kinase-ablated fragment lacking the `3,4-dihydro-1,8-naphthyridin-2-one` ATP-hinge binder if a novel non-urea sEH chemotype is desired.

---

## Key Verified Citations

* ClinicalTrials.gov: `NCT05557045` (Jazz Pharmaceuticals, JZP815 FIH); `NCT04228302`, `NCT04908995`, `NCT07142044` (`EC5026`); `NCT01762774`, `NCT02262689`, `NCT03318783` (`GSK2256294`); `NCT00847899` (`AR9281`).
* ChEMBL / PubChem / Registries: `CHEMBL6068010`, `CHEMBL5755515`, `CHEMBL5726184`, `CHEMBL2409`, `CHEMBL2396585`, `CHEMBL3638864`, `CID:162772363`, `CID:118948896`, `AID:1796699`, `AID:1919219`, `UniProt:P34913`, `P15056`, `P04049`, `DB21725`, `D13132`, `C206913`, `P26TTM6U27`.
* PubMed / EuropePMC: `PMID:23726028` (`DOI:10.1016/j.bmcl.2013.05.011`); `PMID:38868771` (`PMC11167082`); `PMID:39446377` (`DOI:10.1001/jamaoncol.2024.4729`); `PMID:38203510` (`DOI:10.3390/ijms25010338`); `PMID:20179705` (`DOI:10.1038/nature08902`); `PMID:20141835` (`DOI:10.1016/j.cell.2009.12.040`); `PMID:22168898`; `PMID:28642117`; `PMID:33369424`; `PMID:39195489`; `PMID:39503424`; `PMID:41007636`; `PMID:43101376`.
* OpenFDA Drug Labels: `tovorafenib` (`OJEMDA`), `regorafenib` (`STIVARGA`, Boxed Warning), `sorafenib`, `encorafenib` (`BRAFTOVI`), `dabrafenib` (`TAFINLAR`), `vemurafenib` (`ZELBORAF`).