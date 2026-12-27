<!-- task_key=deep_red_team:15pgdh_CHEMBL3310767:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL3310767` (Round 3)

**Verdict: `DOWNGRADE_RISK`** (downgraded from Round 2 `PROMISING_NOVEL`)  
**Target:** Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt: P15428`, `HGNC:5154`)  
**Candidate:** `CHEMBL3310767` (`PubChem CID: 118706786`, `BDBM50047377`) — racemic `2-(phenoxymethyl)-N-(pyridin-4-ylmethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine`  
**SMILES / InChIKey:** `c1ccc(OCc2cc3n(n2)CCCC3NCc2ccncc2)cc1` / `YIQPFUPYLOVAHI-UHFFFAOYSA-N` (`chirality: -1`, stereocenter at C4)  
**Computational Prior:** Consensus `-10.024 kcal/mol` (`NAD302_A`, `SER138_A`, `GLN148_A`, `GLY184_A`, `LEU139_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`); MD `STABLE_BINDER` (`RMSD 2.524 Å`, interaction `-34.72 kcal/mol`); `max_tanimoto = 0.2027` vs known `15-PGDH` inhibitors.

---

## 1. Executive Summary & Why Round 2 Is Overturned

Round 2 (`PROMISING_NOVEL`) characterized `CHEMBL3310767` as an alert-free binder with "~9× reduced mGlu5 off-target (`2,570 nM`)". Deep primary-source inspection of ChEMBL (`CHEMBL3351812`), PubMed (`PMID:24961642`, Turlington et al., *Bioorg Med Chem Lett* 2014;24:3641–3646, Vanderbilt/Janssen), PubChem, UniProt, and ClinicalTrials.gov overturns that benign interpretation on **five converging failure axes**:

1. **Zero experimental `15-PGDH` potency** vs sub-nanomolar validated chemotypes (`SW033291` `Ki = 0.1 nM`; `CHEMBL6170291` cellular `IC50 = 0.05 nM`) and a clinical Phase 2b benchmark (`MF-300`, `NCT07921420`).
2. **Mechanism-based CNS neurotoxicity/seizure risk from mGlu5 PAM activity** — `CHEMBL3310767` is a CNS-penetrant (`TPSA 51.97 Å²`, `MW 334.42`, `HBD 1`) **rat mGlu5 positive allosteric modulator (PAM)** (`EC50 = 2,570.4 / 2,573.0 nM`, `Emax = 68.0%` vs glutamate), NOT a neutral binder or NAM. Selective mGlu5 PAMs induce hippocampal/auditory-cortex neuronal necrosis (`PMID:23291536`) and epileptiform convulsions (`PMID:23140665`). Because it is a **racemate**, the eutomer may exhibit **`EC50 ≈ 1,285 nM`** (or more potent activity at untested **human** mGlu5).
3. **Catastrophic scaffold-class plasma protein binding (`Fu`) and clearance (`CL`)** — In `CHEMBL3351812`, the single-atom `N → CH` analog `CHEMBL3310759` (`Tanimoto 0.880`) exhibits **`Fu,human = 0.0002` (99.98% bound) and `Fu,rat = 0.0003` (99.97% bound)**. The ketone lead `CHEMBL3309851` exhibits **`CL,rat = 120.0 mL·min⁻¹·kg⁻¹`** (exceeding rat hepatic blood flow), and the authors explicitly conclude that *"oxidative metabolism and in vivo clearance remained problematic for the series."*
4. **DDI liability directly relevant to elderly aging cohorts** — Ketone leads in the same paper inhibit **CYP1A2** (`CHEMBL3309848` `IC50 = 6.2 µM`; `CHEMBL3310738` `IC50 = 7.3 µM`). Furthermore, the near-isostere `VU0448187` (`2-((3-fluorophenoxy)methyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyrazine`, `PMID:24003250`) causes **`>100%` heterotropic activation of CYP3A4 midazolam hydroxylase** in vitro and in vivo in rats. Adding a `4-pyridylmethyl` amine introduces unquantified **Type II CYP heme-coordination** risk.
5. **On-target chronic aging safety liabilities** — `HPGD` is an established colorectal tumor suppressor (`7.6×` tumor increase in `ApcMin` knockout mice, `PMID:16880406`) and human LoF causes **PHOAR1/cranioosteoarthropathy** (`OMIM:259100`, `PMID:18500342`), complicating chronic QD systemic regimens.

**Verdict distinction:** Classified as **`DOWNGRADE_RISK`**, NOT `PATENT_BLOCK`, because no exact composition-of-matter patent match was found for `CID:118706786` in indexed PubChem/ChEMBL patent records (though unverified method-of-use and Markush FTO risk remains — see Section 2 & Disclosure).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

> **API Limitation Disclosure:** Web search (`search_web`) returned HTTP 429 quota exhaustion and SureChEMBL API returned non-JSON payloads during this run. Therefore, FTO findings below rely exclusively on verified **PubChem PatentID cross-references** (exact + 2D similarity `≥85%`, top 50 CIDs), **ChEMBL patent documents**, and **EuropePMC `SRC:PAT`**. Legal counsel must complete live Google Patents / WIPO / USPTO / EPO Markush claim searches (especially for Vanderbilt/Janssen filings related to `PMID:24961642` and Epirium Bio `MF-300` filings) before any synthesis/IND commitment.

- **Exact compound (`CID:118706786` / `YIQPFUPYLOVAHI-UHFFFAOYSA-N`):** Zero PubChem `PatentID` cross-references (`HTTP 404`); `CHEMBL3351812` reports `patent_id: None`. Prior art is openly published in *Bioorg Med Chem Lett* (`PMID:24961642`, 2014), barring *novelty* of the racemate itself.
- **PubChem `≥85%` similarity neighbors (`50` CIDs, `10` with patents):** All inspected patented neighbors are **structurally distinct scaffolds**, NOT `2-(phenoxymethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amines`:
  - `CID:25072633` / `25093832` (`WO2008113559`, Gmeiner/Huebner): `pyrazolo[1,5-a]pyridine` piperazine CNS ligands.
  - `CID:51353528` (`WO2011051324`, Janssen): radiolabeled `PDE10` pyrazole ligands.
  - `CID:119058124` (`US-11648251-B2`, `EP-3807637-B1`), `CID:9901964` (`EP-1355903-B1`, `US-11583593-B2`), `CID:11604319` (`US-11583593-B2`, `EP-2409708-A1`), `CID:71253513` (`US-9260425-B2`, `WO-2013024002-A1`): distinct `pyrazolylpyridine` / `pyrazolo[3,4-c]pyridine` chemotypes.
  - `EuropePMC SRC:PAT` returned only herbicidal `1-(3-chloro-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridine)` mixtures (`US6013605` / `WO97/17852`).
- **15-PGDH Composition & Method-of-Use Landscape:** `SW033291` (`CID:3337839`) carries `183` linked patent publications across its family. Active ChEMBL-indexed US patents include `US-9790233-B2` (2017, `CHEMBL5726509`), `US-9789116-B2` (2017, `CHEMBL5726493`), `US-10301320-B2` (2019, `CHEMBL5727011`), `US-10869871-B2` (2020, `CHEMBL5728183`), and `US-11345702-B1` (2022, `CHEMBL5729136`). Earlier cosmetic/hair/pigmentation target-use patents cover generic 15-PGDH inhibition (`US2008206320`, `US2008249117`, `EP1358868`, `WO2004073594`, `EP1594438`). While `CHEMBL3310767` (`max_tanimoto = 0.2027`) appears **structurally orthogonal** to known thienopyridine/quinoxaline/bicyclic-amide 15-PGDH chemotypes (`PMID:28398755`, `PMID:36322935`, `PMID:40104792`), **broad target-use/method-of-use claims** (tissue regeneration, sarcopenia, OA, alopecia) and **potential single-enantiomer claims** require formal FTO claim mapping.

---

## 3. ChEMBL Close-Analog SAR & Selectivity Audit (`≥0.70` Tanimoto)

All `7` ChEMBL compounds at `≥0.70` Tanimoto (and all `17` at `≥0.55`) originate exclusively from **`CHEMBL3351812` (`PMID:24961642`)**. Zero `15-PGDH`, `hERG`, `AMES`, `DILI`, or **human** `mGlu5` activities exist in this cluster.

| ChEMBL ID | R-group on C4 `-NH-CH2-R` | Tanimoto | MW / ALogP | TPSA (Å²) | Rat mGlu5 PAM `EC50` (nM) | `Emax` (% Glu) | Fold vs `3310767` | Measured ADME / Off-Target (`CHEMBL3351812`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL3310767`** | **4-pyridyl (target, rac)** | **1.000** | 334.42 / 3.48 | 51.97 | **2,570.4 / 2,573.0** (`pEC50 5.59`) | **68%** | 1.0× | **None** (`Fu`, `CL`, `CYP`, `hERG`, `15-PGDH` missing) |
| `CHEMBL3310766` | 3-pyridyl (regioisomer) | 0.804 | 334.42 / 3.48 | 51.97 | 2,818.4 / 2,840.0 (`pEC50 5.55`) | 59% | 0.9× | None |
| `CHEMBL3310759` | phenyl (benzyl) | **0.880** | 333.44 / 4.09 | 39.08 | 631.0 / 632.0 (`pEC50 6.20`) | 74% | **4.1× more potent** | **`Fu,rat = 0.0003`; `Fu,human = 0.0002`** |
| `CHEMBL3310764` | 4-Cl-phenyl | 0.800 | 367.88 / 4.74 | 39.08 | 631.0 / 637.0 (`pEC50 6.20`) | 65% | **4.1× more potent** | None |
| `CHEMBL3310763` | 4-F-phenyl | 0.800 | 351.43 / 4.23 | 39.08 | 316.0 / 316.2 (`pEC50 6.50`) | 69% | **8.1× more potent** | None |
| `CHEMBL3310765` | 4-OMe-phenyl | 0.786 | 363.46 / 4.10 | 48.31 | 288.4 / 290.0 (`pEC50 6.54`) | 60% | **8.9× more potent** | None |
| `CHEMBL3310762` | 3-F-phenyl | 0.741 | 351.43 / 4.23 | 39.08 | **275.0 / 275.4** (`pEC50 6.56`) | **75%** | **9.4× more potent** | None |
| *`CHEMBL3309851`* | *Ketone lead (4-F-Ph)* | *<0.55* | *—* | *—* | ***35.0 / 35.5*** (`pEC50 7.46`) | *—* | ***73× more potent*** | **`CL,rat = 120 mL/min/kg` (0.2 mg/kg IV); `Fu,r=0.032`, `Fu,h=0.008`** |
| *`CHEMBL3309848`* | *Ketone core (`VU0462054`)* | *<0.55* | *—* | *—* | *128.8 / 129.0 (`pEC50 6.89`)* | *—* | *20× more potent* | **`CYP1A2 IC50 = 6,200 nM`; `Fu,r=0.21`, `Fu,h=0.23`; mGlu1-3,6-8 >10 µM** |
| *`CHEMBL3310738`* | *gem-diMe ketone* | *<0.55* | *—* | *—* | *86.0 / 87.1 (`pEC50 7.07`)* | *—* | *30× more potent* | **`CYP1A2 IC50 = 7,300 nM`; `Fu,r=0.07`, `Fu,h=0.10`** |

**Key SAR takeaway:** The pyridyl swap reduces *rat* mGlu5 potency `4.1–9.4×` relative to substituted benzyl analogs, **not** selectively eliminating it (`EC50 = 2.57 µM`, `68%` Glu efficacy, `LE = 0.31`, `LLE = 2.11`). Worse, **chiral resolution** has not been performed: one enantiomer likely accounts for the majority of mGlu5 modulation (`EC50,eutomer ≈ 1.29 µM` if 1:1 potency split, or lower).

---

## 4. Physicochemical, Structural Alert, Reactive Metabolite & Assay-Interference Audit

- **Physicochemistry & CNS Penetration:** `MW 334.42`, `C20H22N4O`, `ALogP 3.48` (`XLogP 2`), `TPSA 51.97 Å²`, `HBD 1`, `HBA 5` (ChEMBL) / `4` (PubChem), `RTB 6`, `3` aromatic rings, `Fsp3 = 0.30` (`6/20` sp³ carbons), `QED = 0.75`, `0` Ro5 violations. Low `MW` + `TPSA < 60 Å²` + single HBD + basic secondary amine predict **high BBB permeability** (`Kp,uu,brain` likely significant), directly magnifying CNS mGlu5 PAM exposure.
- **Structural Alerts / PAINS / Interference:** Consistent with Round 2, no classic PAINS/Brenk/NIH reactive electrophile flags are evident on inspection (note: RDKit `FilterCatalog` was unavailable locally; ChEMBL `molecule_alert` returned `404`). However, three **medicinal-chemistry soft spots** are NOT captured by PAINS filters:
  1. **Benzylic `4-pyridylmethyl` amine & `phenoxymethyl` ether:** oxidative `N`-dealkylation (generating `pyridine-4-carbaldehyde` / primary C4-amine metabolite), `O`-dearylation (releasing phenol + alcohol), and pyridyl `N`-oxidation. Pyrazole/tetrahydropyridine ring oxidation is strongly implied by `PMID:24961642` (*"oxidative metabolism and in vivo clearance remained problematic"*).
  2. **Type II CYP coordination:** the terminal `4-pyridyl` nitrogen (`sp²` lone pair unhindered at para position) is a textbook heme-iron ligand driving potent `CYP3A4`/`CYP2C9`/`CYP2D6` inhibition (and/or atypical CYP3A4 heterotropic activation as in `VU0448187`, `PMID:24003250`).
  3. **NADH-fluorescence assay artifacts:** Standard `15-PGDH` biochemical screens read `NADH` fluorescence (`ex/em 340/485 nm`, per `US-11345702-B1` / `CHEMBL5738135`). Aromatic heterocycles can quench/interfere optically or aggregate at `≥10 µM`. Mandatory controls: `0.01% Tween-20`, counter-screen with **non-fluorescent orthogonal format** (e.g., `LC-MS/MS` `PGE2`/`15-keto-PGE2` or `SPR`/`ITC`), and `AmpC`/redox interference check.
- **Binding-Site Structural Check:** UniProt `P15428` (`PDB:2GDZ`, `1.65 Å` w/ `NAD+`; `PDB:9PFL`, `1.65 Å`; `PDB:8CVN`, `2.4 Å` w/ `SW209415`) places catalytic `TYR151` (proton acceptor), `SER138` (substrate), `GLN148` (substrate), and `NAD+` (`12–20`, `36–37`, `63–65`, `91`, `151–155`, `186–188`) at the active cleft. Docking contacts (`SER138_A`, `GLN148_A`, `NAD302_A`) imply reversible **substrate-site / NAD⁺-adjacent** binding. Inside cells, `NAD+` (`~0.3–1 mM`) and `PGE2` compete against weak inhibitors, whereas `SW033291` (`CHEMBL4061483`) achieves **`Ki = 0.1 nM`** (`ALogP 6.18`, `MW 412.61`, `QED 0.38`) and 2025 bicyclic patents hit **`IC50 = 0.05 nM`** cellular / `0.22 nM` enzymatic (`CHEMBL6170291`, `PMID:40104792`).

---

## 5. Quantitative Free-Concentration (`Cmax,u`), Safety-Margin & PK Feasibility Math

Because `15-PGDH IC50` and `Fu,h` are unmeasured for `CHEMBL3310767`, we model required **`Cmax,u = 4 × IC50`** (`~80%` target occupancy) across three `Fu,h` scenarios anchored to **`CHEMBL3310759`** (`Fu,h = 0.0002`, `ALogP 4.09`), applying a `ΔALogP = -0.61` (`3.48 - 4.09`) correction of `2–4×` (`Fu,h,est ≈ 0.0004–0.0008`), plus an optimistic `0.01` sensitivity case. Unbound selectivity index (`SI`) is referenced to HEK293 **rat mGlu5 PAM** `EC50` (`2,570.4 nM` racemate; `1,285.2 nM` estimated eutomer).

| Hypothetical `15-PGDH IC50` | Required `Cmax,u` (`4× IC50`) | `Cmax,tot` if `Fu,h = 0.0002` (exact analog) | `Cmax,tot` if `Fu,h = 0.0008` (`ΔALogP`-adj) | `Cmax,tot` if `Fu,h = 0.01` (optimistic) | Unbound `mGlu5` SI (rac / eut) | CYP1A2 Analog Flag (`Cmax,u / 6,200 nM`, FDA ≥0.02) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 nM** | 40 nM | 200 µM (66.9 µg/mL) | 50 µM (16.7 µg/mL) | 4.0 µM (1.34 µg/mL) | 64× / 32× | 0.006 (Pass) |
| **50 nM** | 200 nM | 1,000 µM (334 µg/mL) | 250 µM (83.6 µg/mL) | 20 µM (6.69 µg/mL) | **12.9× / 6.4× (FAIL)** | **0.032 (DDI Trigger!)** |
| **100 nM** | 400 nM | 2,000 µM (669 µg/mL) | 500 µM (167 µg/mL) | 40 µM (13.4 µg/mL) | **6.4× / 3.2× (FAIL)** | **0.065 (DDI Trigger!)** |
| **500 nM** | 2,000 nM | 10 mM (3.34 mg/mL) | 2.5 mM (836 µg/mL) | 200 µM (66.9 µg/mL) | **1.3× / 0.6× (SEVERE)** | **0.323 (SEVERE)** |
| **1,000 nM** | 4,000 nM | 20 mM (6.69 mg/mL) | 5.0 mM (1.67 mg/mL) | 400 µM (134 µg/mL) | **0.6× / 0.3× (ACTIVE PAM)** | **0.645 (SEVERE)** |

**Critical quantitative conclusions:**
- Unless `CHEMBL3310767` achieves **`IC50 ≤ 10 nM`** AND improves `Fu,h` by **`>50×`** relative to `CHEMBL3310759` (`Fu,h = 0.0002`), it **cannot** achieve `80%` `15-PGDH` coverage at realistic oral exposures without engaging **`mGlu5` PAM (`<30×` SI)** and triggering **FDA CYP1A2 DDI thresholds (`Cmax,u ≥ 124 nM`)**.
- **Clinical Benchmark & Dosing Regime Reality:** Epirium Bio's **`MF-300`** completed Phase 1 (`NCT07613684`, `n=100`, SAD/MAD/food effect, Oct 2025) and is entering Phase 2b **chronic oral QD dosing (`75 mg` and `200 mg × 24 weeks`)** in **elderly sarcopenia patients (`≥65 y`, `NCT07921420`, `n=225`, 5×CST primary endpoint)**. An unstable, high-CL (`120 mL/min/kg` analog), CYP-perturbing, CNS-penetrant mGlu5 PAM cannot compete with that chronic geriatric profile. **Pulse / local-depot** delivery (e.g., intra-articular OA, `PMID:41308124`, or acute post-injury regeneration, `PMID:26068857`) reduces systemic `HPGD` carcinogenesis exposure but would NOT fix missing potency or mGlu5/hERG hazards during peak exposure unless `Cmax,u` stays strictly `<43 nM` (eutomer `30×` SI).

---

## 6. Consolidated FTO & Liability Matrix

| Risk Domain | Severity | Evidence Base (Verified IDs) | Key Red-Team Finding |
| :--- | :---: | :--- | :--- |
| **Target Validation / Potency** | **HIGH** | `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL6170291`, `NCT07921420` | Zero measured `15-PGDH` activity; benchmark leads are `0.05–0.97 nM`. |
| **mGlu5 PAM Neurotoxicity / Seizures** | **HIGH** | `CHEMBL3374988`/`3374989`, `PMID:24961642`, `23291536`, `23140665` | Racemic CNS-penetrant mGlu5 PAM (`2,570 nM`, `68%` Emax); eutomer likely `~1.3 µM`. Class causes neuronal necrosis & convulsions. |
| **PPB (`Fu`) & Clearance (`CL`)** | **HIGH** | `CHEMBL3310759`, `CHEMBL3309851`, `PMID:24961642` | Analog `Fu,h = 0.0002` (99.98% bound); ketone lead `CL,rat = 120 mL/min/kg`; series flagged for oxidative metabolism. |
| **CYP DDI (1A2 / 3A4 Activation)** | **MEDIUM–HIGH** | `CHEMBL3309848`, `CHEMBL3310738`, `PMID:24003250` | Ketones inhibit CYP1A2 (`6.2–7.3 µM`); near-isostere `VU0448187` activates CYP3A4 `>100%` in vitro/in vivo; 4-Py adds Type II risk. |
| **hERG / QT / AMES / DILI** | **UNKNOWN (RISK)** | No data in ChEMBL/PubChem | Zero experimental tox data; basic amine + 3 aromatic rings (`ALogP 3.48`) flags **hERG** risk. Require patch-clamp (`SI ≥30–100×`). |
| **On-Target `HPGD` Safety** | **MEDIUM–HIGH** | `PMID:15574495`, `16880406`, `18500342`, `OMIM:259100`, `P15428` | Colon tumor suppressor (`7.6×` tumors in `ApcMin` KO); human LoF causes PHOAR1; broad SPM substrate degradation (`LXA4`, resolvins). |
| **Composition & Method FTO** | **MEDIUM (OPEN)** | `CID:118706786`, `US-9790233-B2`, `US-10301320-B2`, `US-11345702-B1`, `US2008206320` | No exact patent xref found (`CHEMBL3351812` published 2014). Broad 15-PGDH method-of-use & live Markush checks still required. |
| **Assay Interference / Chirality** | **MEDIUM** | `YIQPFUPYLOVAHI-UHFFFAOYSA-N`, `CHEMBL5738135` | Racemate requires chiral separation; NADH fluorescence (`340/485 nm`) needs orthogonal `LC-MS/MS` confirmation. |

---

## 7. Actionable Stage-Gate Rescue Criteria (No-Go Unless All Pass)

Do **not** advance `CHEMBL3310767` into in vivo studies until this low-cost Tier-1 counter-screen gate passes:
1. **Biochemical & Orthogonal `15-PGDH` Potency (chiral separation):** Separate `(R)`/`(S)` enantiomers; confirm **`IC50 ≤ 10 nM`** by **orthogonal `LC-MS/MS` PGE2 depletion** (with `0.01% Tween-20`) plus `NAD+`/substrate competition kinetics (`Ki`).
2. **Human `mGlu5` Counter-Screen (both enantiomers):** Functional `Ca²⁺` assay for PAM, intrinsic **ago-PAM** (`PMID:22021324`), and NMDAR-bias (`PMID:25937172`). Require **`h-mGlu5 EC50 / h-15-PGDH IC50 ≥ 100×`** and zero ago-PAM activity.
3. **ADME / Free-Fraction Gate:** Equilibrium dialysis **`Fu,human ≥ 0.01`** (≥50× improvement over `CHEMBL3310759`), human/rat hepatocyte `CLint` consistent with `CL < 30% Q_H`, and **CYP panel** (`1A2`, `2C9`, `2D6`, `3A4`) testing **both inhibition (`IC50 > 10 µM`) and heterotropic midazolam activation (`PMID:24003250`)**.
4. **Safety Pharmacology Gate:** Manual patch-clamp **hERG `IC50 / Cmax,u ≥ 30×`** (target `100×`), **AMES/MNT negative**, **hepatocyte/BSEP DILI screen**, and in vivo **peripheral-restriction engineering** (raising `TPSA > 85–90 Å²`, e.g., polar sulfone/acid/amide) to prevent CNS mGlu5 exposure.
5. **Formal Legal FTO:** Full claim-level search (Google Patents/EPO/WIPO/SureChEMBL) covering enantiomers, Vanderbilt/Janssen Markush space, and `15-PGDH` aging/sarcopenia/OA method-of-use patents prior to optimization.