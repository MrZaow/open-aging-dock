<!-- task_key=deep_red_team:nlrp3_CHEMBL21841:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `nlrp3_CHEMBL21841` (`CHEMBL21841` vs NLRP3)

**Verdict:** `DOWNGRADE_RISK`  
**Target:** Human NLRP3 (`CHEMBL1741208`, `UniProt:Q96P20`, NACHT domain `220–536`)  
**Compound:** `CHEMBL21841` | PubChem `CID 9977253` | `SCHEMBL9256165` | `BDBM50043679` | InChIKey `ZLIRHRGDDUHGHJ-UHFFFAOYSA-N` | Formula `C22H22FNO4` (`MW 383.42`)  
**IUPAC:** 6-[[3-fluoro-5-(4-hydroxyoxan-4-yl)phenoxy]methyl]-1-methylquinolin-2-one (**compound `31b`**, `PMID:8289184`)  
**SMILES:** `Cn1c(=O)ccc2cc(COc3cc(F)cc(C4(O)CCOCC4)c3)ccc21`  
**Prior Verdict Refuted:** `PROMISING_NOVEL` assumed *"safe 1.1 uM non-redox 5-LOX background"* and a clean profile. Multi-source verification reveals **`CHEMBL21841` is the 4-hydroxy-THP analog (`0.80` Tanimoto) of clinical 5-LOX inhibitor `ZD-2138` (`CHEMBL20403`, `CID 132306`, `CAS 140841-32-3`)**, whose `1,100 nM` value is a **human whole blood (HWB)** IC50 rather than intrinsic enzyme potency, creating severe potency-inversion, pathway-confounding, solubility/PK, and untested-safety risks.

---

## 1. Executive Summary & Core Red-Team Findings

1. **Expired 1990s CoM IP, Not a `PATENT_BLOCK` — But Zero Novelty:** `CHEMBL21841` is disclosed prior art (`PMID:8289184`, *J. Med. Chem.* 1994) covered by expired ICI/Zeneca 5-LOX patents (`US5134148`, `US5236919`, `US5401751`). No active NLRP3-specific blocking patent for `CHEMBL21841` was found, though `ZD-2138` appears in `1,003` PubChem patent records (including recent 2024–2026 filings requiring formal claim review).
2. **Primary Off-Target Misinterpretation (`5-LOX`):** `IC50 = 1,100 nM` (`CHEMBL618007`, `AID 6720`, `pChEMBL 5.96`) is a **HWB assay**, not cell-free 5-LOX. In the exact same series (`CHEMBL1127840`), plasma-free intact-cell potency is **7–1,057× stronger** than HWB, placing `CHEMBL21841`'s likely intrinsic cellular 5-LOX potency at **~10–150 nM**.
3. **Phenotypic Confounding (`5-LOX/LTB4 → NLRP3`):** 5-LOX-derived `LTB4` via `BLT1/BLT2` and ROS directly drives NLRP3 activation and IL-1β maturation (`PMID:34064821`, `PMID:21952942`). Cellular NLRP3 screens cannot distinguish direct NACHT engagement from potent 5-LOX blockade.
4. **Pharmacophore & Target-Validation Gap:** `0` measured NLRP3 activities exist in ChEMBL (`CHEMBL1741208`, `1,069` records) or PubMed for `CHEMBL21841` or `ZD-2138`. Although `8/10` docked residues lie within `4.0 Å` of `CRID3` (`8GI`) in `PDB:7PZC`, `CHEMBL21841` is **neutral** and lacks MCC950's anionic sulfonylurea clamp onto `ARG578_A` (`2.47 Å`).
5. **PK, Solubility & Safety Data Vacuum:** Zero `AMES`, `hERG`, `QT`, `DILI`, `fu_p`, or clinical trial records exist for `CHEMBL21841`. `ZD-2138` shows low pH 7.4 solubility (`3.2 µM`, `CHEMBL3301364`), high human doses (`200–350 mg` PO), variable PK/PD across human cohorts, mild rodent hepatic enzyme elevations (`CRed`/`p-NOD`, `PMID:11509739`), and `CysLT1` off-target binding (`300 nM`, `CHEMBL5348485`).

---

## 2. FTO & Liability Matrix

| Axis | Evidence Status | Verified Key Finding & Quantitative Data | Risk Level |
| :--- | :--- | :--- | :--- |
| **CoM Patent / FTO** | Expired 1990s IP verified; modern claims need legal audit | `CID 9977253` links to 10 patents: `US5134148` (first pub `1991-09-05`, granted `1992`), `US5236919` (`1992-05-11`/`1993`), `US5401751` (`1993-05-24`/`1995`), `FI-96512-B/C`, `HU-210165-B`, `NO-175591-B`. Formula I explicitly covers `R1=H` (`OH`, `CHEMBL21841`) & `R1=alkyl` (`OMe`, `ZD-2138`). Expired >10 yrs ago (subject to legal confirmation of PTE/PTA). | **Low–Mod** (no CoM block; zero CoM exclusivity) |
| **NLRP3 / Aging Method Patents** | Partial (`SRC:PAT` + PubChem xrefs; Google Patents 503) | `0` EuropePMC `SRC:PAT` hits linking `CHEMBL21841`/`ZD-2138` to NLRP3/aging. However, `CID 132306` (`ZD-2138`) appears in `1,003` PubChem patent xrefs (incl. `US-20260209769-A1`, `WO-2025090465-A1`, `US-20250034154-A1`, `US-20240336574-A1`, `EP-4626863-A1`, `EP-4346818-B1`, `US-12060351-B2`, `US-11802120-B2`) — claims unparsed here. Active quinoline NLRP3 space (`PMID:40073532`, 2025). | **Moderate** (Espacenet/Patentscope check mandatory) |
| **ChEMBL ≥0.70 Analogs** | Verified (39 analogs ≥0.50; 1 neighbor ≥0.70) | Only `CHEMBL20403` (`ZD-2138`, **Tanimoto `0.80`**): `5-LOX` HWB `20–27 nM` (`pChEMBL 7.57–7.70`), HPMN `10 nM`, mouse mac `3.0 nM`, rec. h5-LOX `330 nM`, **`CysLT1` `300 nM` (`pChEMBL 6.52`)**, COX-1/2 `>100 µM`, TXB2 `>500 µM`. | **HIGH** (potent 5-LOX & CysLT1 chemotype) |
| **NLRP3 Direct Binding** | In silico only | `0` experimental hits in `CHEMBL1741208`. Consensus score `-9.599 kcal/mol` (naïve `Kd ~ 92 nM`, real error `±2–3 kcal/mol`); MD `RMSD 1.213 Å`, `-42.15 kcal/mol` interaction energy (non-free-energy). Neutral ligand lacks CRID3 anionic clamp at `ARG578_A`. | **HIGH** (unvalidated; high false-positive risk) |
| **Pathway Confounding** | Verified literature mechanism | 5-LOX/LTB4–BLT1/2–ROS axis directly stimulates NLRP3/IL-1β (`PMID:34064821`, `PMID:21952942`). Cellular IL-1β inhibition cannot prove direct NLRP3 binding. | **HIGH** (assay-confounding hazard) |
| **Structural Alerts / Reactivity** | ChEMBL verified + medchem audit | `0` ChEMBL alerts & `0` PAINS for `CHEMBL21841` and `ZD-2138`. Soft spots: benzylic aryl ether (`C6-CH2-O-Ar` → aldehyde + phenol), tertiary benzylic alcohol (`4-OH-THP` → UGT glucuronidation; acid dehydration buffered by *meta*-F `σ_m=+0.34`), planar 3-ring neutral core. | **Low–Mod** (manageable; check acid/CYP stability) |
| **PK / Solubility / `Cmax,u`** | Analog-inferred (`ZD-2138` only) | `CHEMBL21841`: no PK/ADME/`fu_p` data. `ZD-2138`: `LogD7.4 3.52` (`CHEMBL3301363`), pH 7.4 sol `3.2 µM` (`1.27 µg/mL`, `CHEMBL3301364`), Phase 1 `200 mg` PO `t1/2 = 12 h` (`CHEMBL637049`). Scaling `40.7×` HWB potency gap pushes required `C_total` above `ZD-2138`'s aqueous solubility. | **HIGH** (exposure ceiling & unknown `fu_p`) |
| **AMES / hERG / QT** | Data gap (0 public records) | Zero experimental `AMES`, micronucleus, `hERG`, or `QT` records for either `CHEMBL21841` or `ZD-2138`. Neutral charge mitigates amine-type hERG risk, but 3-ring lipophilic core (`ALogP 3.25`) mandates patch-clamp & genotox testing. | **HIGH** (untested regulatory gate) |
| **DILI / Hepatic & Ocular** | Class + analog preclinical data | `ZD-2138` `200 mg/kg/d × 14 d` rat (`PMID:11509739`): no liver-wt/CYP/EROD/PROD rise, **but ↑ `CRed` and `p-NOD`**. `ZD-2138` rat 1-mo cataract negative (`PMID:31231834`), though ex vivo lens accumulation overpredicted risk. Class refs: `zileuton` FDA label hepatotoxicity + CYP DDIs; `MCC950` systemic/DILI limits (`PMID:41983452`). | **Mod–High** (chronic aging monitoring required) |
| **Clinical Precedent** | Verified (`0` CT.gov hits) | `0` ClinicalTrials.gov records & `0` FDA labels (`140841-32-3` openFDA hits were unrelated Silicea/Betadine substrings). `ZD-2138` stalled in early asthma studies (`PMID:8091317` failed allergen challenge despite 82% LTB4 block; `PMID:8821778` failed chronic monkey AHR). | **Moderate** (prior translational attrition) |

---

## 3. Patent / FTO & Prior-Art Deep Dive

- **Core Composition-of-Matter (Expired):** PubChem `CID 9977253` maps to `10` patent identifiers, led by three US patents by Crawley, Edwards, & Girodeau (ICI/Zeneca):
  - **`US5134148`** (first pub `1991-09-05`, granted `1992`): *"Heterocycles for use as inhibitors of leukotrienes."*
  - **`US5236919`** (first pub `1992-05-11`, granted `1993`): *"Quinoxalinyl derivatives suitable for use in leukotriene mediated disease."*
  - **`US5401751`** (first pub `1993-05-24`, granted `1995`): *"Isoquinoline derivatives suitable for use in leukotriene mediated disease."*
  - All three share Formula I covering `Q = 10-membered bicyclic N-heterocycle`, `X = O`, `Ar = substituted phenylene`, `R2/R3 = THP ring`, and **`R1 = H` (`CHEMBL21841`) or `(1–6C)alkyl` (`ZD-2138`)**. Under pre-URAA (`17 yr` from grant) / `20 yr` from filing terms, these expired roughly `2009–2015`. Parallel filings (`FI-96512-B/C`, `HU-210165-B`, `NO-175591-B`) are similarly aged.
- **Secondary/Modern IP Caveats:** `ZD-2138` (`CID 132306`) is cross-referenced in `1,003` PubChem patents, including `US-20260209769-A1`, `WO-2025090465-A1`, `US-20250034154-A1`, `US-20240336574-A1`, `EP-4626863-A1`, `EP-4346818-B1`, `US-12060351-B2`, and `US-11802120-B2`. Google Patents returned HTTP `503` and EuropePMC did not index these modern numbers, so full claim text could not be audited here; most PubChem co-mentions in recent patents are Markush/background or combination citations, **not** proven NLRP3 blocks, but formal legal FTO search in Espacenet/WIPO Patentscope is required before advancing. Meanwhile, `PMID:40073532` (*Eur. J. Med. Chem.* 2025, `10.1016/j.ejmech.2025.117466`) demonstrates active discovery around quinoline NLRP3 inhibitors (`W16`).
- **Exclusivity Assessment:** Because `CHEMBL21841` was explicitly published in `1994` (`PMID:8289184`, `31b`), **no new composition-of-matter patent is possible**. Value capture would require a method-of-use patent (NLRP3/inflammaging, weak enforceability against generic synthesis) or scaffold-hopping to novel analogs.

---

## 4. ChEMBL Close-Analog SAR, Physicochemical Profile & Assay Interference

Among `39` ChEMBL analogs at `≥0.50` Tanimoto, **`CHEMBL20403` (`ZD-2138`) is the sole `≥0.70` analog (`80.0%` / `0.80`)**. Comparison across `CHEMBL1127840` (`PMID:8289184`) and related AZ datasets exposes the exact SAR:

| Compound (`ChEMBL`) | Tanimoto | THP C4 / Key Mod | MW / ALogP | 5-LOX HWB IC50 (nM) | Mouse Mac IC50 (nM) | HWB / Mac Shift | Off-Target / Other Data |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL21841` (`31b`)** | `1.000` | `3-F`, **`4-OH`** | `383.4` / `3.25` | **`1,100`** (`pChEMBL 5.96`) | *Not reported* | *Est. 7–150×* | `0` alerts; `XLogP 2.4`; `PSA 60.7`; `LLE_ALogP 2.71` |
| **`CHEMBL20403` (`ZD-2138`)** | **`0.800`** | `3-F`, **`4-OMe`** | `397.5` / `3.91` | **`20–27`** (`80–83` alt.) | **`3.0`** (`HPMN 10`) | `6.7–9.0×` | `LogD7.4 3.52`; sol `3.2 µM`; **rec h5-LOX `330 nM`**; **`CysLT1 300 nM`**; COX-1/2 `>100 µM` |
| `CHEMBL21908` | `0.651` | `des-F`, `4-Me` | `363.5` / `4.19` | `440` | *—* | *—* | `CHEMBL618007` |
| `CHEMBL20448` | `0.646` | `des-F`, `4-CH2OH` | `379.5` / `3.16` | `2,300` | *—* | *—* | Polar HBD weakens HWB potency |
| `CHEMBL459236` | `0.642` | `N-Et`, `3-F`, `4-OMe` | `411.5` / `4.39` | `60–90` | *—* | *—* | `ZM-230487` analog (`PMID:7522174`) |
| `CHEMBL21383` | `0.631` | `des-F`, `4-Et` | `377.5` / `4.58` | `150` | *—* | *—* | `CHEMBL618007` |
| `CHEMBL316091` | `0.631` | `des-F`, `4-OMe` | `379.5` / `3.77` | `30` | *—* | *—* | Rat blood `ED50 1.5 mg/kg` PO |
| `CHEMBL21401` | `0.636` | `des-F`, `4-COMe` | `391.5` / `3.75` | `100` | *—* | *—* | `CHEMBL618007` |
| `CHEMBL20749` | `0.600` | `des-F`, `4-COOEt` | `421.5` / `3.73` | `70` | *—* | *—* | `CHEMBL618007` |
| `CHEMBL277212` | `0.621` | `des-F`, `4-CHO` | `377.4` / `3.36` | `9,900` | *—* | *—* | Aldehyde loses potency |
| `CHEMBL22106` | `<0.50` | Acyclic thiazole | — / `6.31` | `740` | **`0.7`** | **`1,057×`** | Same doc `CHEMBL1127840` |
| `CHEMBL21880` | `<0.50` | Acyclic ester | — / `4.98` | `220` | **`1.3`** | **`169×`** | Same doc `CHEMBL1127840` |
| `CHEMBL442334` | `<0.50` | Quinolone thiazole | — / `5.01` | `410` | **`1.6`** | **`256×`** | Same doc `CHEMBL1127840` |

- **Critical Insight on the `1.1 µM` "Safe Background" Claim:** First, `CHEMBL21841` (`4-OH`) is `40.7×` weaker than `ZD-2138` (`4-OMe`) in HWB (`1,100` vs `27 nM`, `CHEMBL618007`), reflecting reduced cellular permeability / H-bond penalty and lower lipophilicity (`ΔALogP = -0.66`). Second, **non-redox 5-LOX inhibitors require low hydroperoxide tone / glutathione peroxidase (GPx)** for full potency (`PMID:9687587`, *Mol. Pharmacol.* 1998): `ZD-2138` shifts from `330 nM` in recombinant enzyme (`CHEMBL618012`) to `10 nM` in HPMNs (`CHEMBL767676`) and `3 nM` in mouse macrophages (`CHEMBL739439`). By analogy, `CHEMBL21841`'s **intracellular 5-LOX IC50 is likely ~`10–150 nM`**, NOT `1.1 µM`! Furthermore, `CHEMBL21841` is a plausible Phase I **O-demethylation metabolite of `ZD-2138`** (not confirmed experimentally here).
- **Structural Alerts & Assay Interference:** Both `CHEMBL21841` and `ZD-2138` return **`0` ChEMBL structural alerts** (`PAINS 0`, no redox iron-chelator, catechol, quinone, Michael acceptor, nitro, or sulfonylurea). However, three non-alert liabilities warrant control: (1) **Colloidal aggregation / solubility**: neutral 3-ring scaffold with `ALogP 3.25` (cf. `ZD-2138` solubility `3.2 µM`) mandates `0.01% Triton X-100` counter-screens and DLS; (2) **Fluorescence / optical quenching**: 1-methyl-2-quinolone absorbs UV (~`320–340 nm`) and emits blue fluorescence — risk in TR-FRET/HTRF/NADH-coupled NLRP3 ATPase assays; (3) **Metabolic soft spots**: benzylic `C6-CH2-O-Ar` CYP cleavage (aldehyde/phenol metabolites), tertiary benzylic `-OH` **O-glucuronidation** (shortening `t1/2`), and gastric acid dehydration (partially mitigated by *meta*-F `σ_m = +0.34`, requires pH `1.2` stability testing).

---

## 5. NLRP3 Structural Verification (`PDB:7PZC` / `UniProt:Q96P20`)

Direct contact measurement against `CRID3` (`8GI`, MCC950) in **`PDB:7PZC`** (chain A, `3.9 Å` cryo-EM decamer; alongside `PDB:7ALV` `2.835 Å`, `PDB:8EJ4` `3.4 Å`, `PDB:8WSM` `2.7 Å`) confirms the docking pose targets the canonical **MCC950 NACHT allosteric pocket**:
- **Within `4.0 Å` (`8/10` residues):** `ARG578_A` (`2.47 Å`), `ALA228_A` (`2.62 Å`), `GLU629_A` (`2.72 Å`), `ALA227_A` (`3.35 Å`), `LEU628_A` (`3.37 Å`), `PHE575_A` (`3.46 Å`), `MET661_A` (`3.84 Å`), `ILE411_A` (`3.85 Å`).
- **Outer rim (`2/10`):** `SER626_A` (`4.77 Å`), `GLN624_A` (`5.56 Å`).
- **Mutagenesis:** `UniProt:Q96P20` annotates `ALA227–228` in the Walker A motif (`226–234`) and confirms **`ALA228` and `ARG578` mutations abolish MCC950 binding**.
- **Critical Pharmacophore Mismatch:** `CRID3`/MCC950 uses an **anionic sulfonylurea** to form a bidentate salt bridge to cationic `ARG578_A` (`2.47 Å`). **`CHEMBL21841` is completely neutral.** Its `-9.599 kcal/mol` consensus docking score (naïve `Kd = 91.9 nM`, `LE = 0.343 kcal/mol/HA`) carries `±2–3 kcal/mol` error, and MD `RMSD 1.213 Å` only reflects kinetic pose retention — not true affinity.

| Hypothetical NLRP3 `IC50` | `pIC50` | `LE` (kcal/mol/HA, `N=28`) | `LipE` (`ALogP 3.25`) | Apparent HWB `5-LOX / NLRP3` Selectivity |
| :---: | :---: | :---: | :---: | :---: |
| `10,000 nM` (`10 µM`) | `5.0` | `0.245` | `1.75` | **`0.11×` (inverted; 9× more potent on 5-LOX)** |
| `1,000 nM` (`1 µM`) | `6.0` | `0.294` | `2.75` | **`1.1×` (no selectivity window)** |
| `100 nM` (`0.1 µM`) | `7.0` | `0.342` | `3.75` | `11×` (margin narrows vs intracellular 5-LOX!) |
| `10 nM` (`0.01 µM`) | `8.0` | `0.391` | `4.75` | `110×` (unlikely for neutral scaffold w/o salt bridge) |

---

## 6. Clinical PK, Unbound `Cmax` Math & Safety / Dosing Feasibility

- **PD-Implied Human PK (`ZD-2138` Benchmark, No Direct `Cmax`/`fu_p` Published):**
  - From `CHEMBL637049` (`CHEMBL1129361`, `PMID:8709092`): **`200 mg` PO** gave **`t1/2 = 12.0 h`** and **`>95%` ex vivo LTB4 inhibition up to `18 h`**. Assuming Hill `n=1` (`95% → 19× IC50_HWB`):
    - Using `IC50_HWB = 20–27 nM`: `C_total(18h) ≥ 380–513 nM` (`0.15–0.20 µg/mL`). Back-extrapolating over `14–16 h` (`Tmax = 2–4 h`, `t1/2 = 12 h`): **`Cmax,total ≥ 853–1,293 nM`** (`0.34–0.51 µg/mL`); if `IC50_HWB = 80 nM`, `Cmax,total ≥ 3,412–3,830 nM` (`1.36–1.52 µg/mL`).
  - From `PMID:8091318` (aspirin-induced asthma, `n=7`): **`350 mg` PO** yielded `72%` LTB4 inhibition at `12 h` (`2.57× IC50_HWB`), implying `C_total(12h) ≈ 51–69 nM` (if `20–27 nM`) — a **~6–8× discrepancy** vs the `200 mg` Phase 1 dataset, pointing to **inter-cohort PK variability or solubility-limited absorption** (`3.2 µM` pH 7.4 solubility = `1.27 µg/mL`).
  - **Implication for `CHEMBL21841` (`Cmax,u` vs `IC50`):** `fu_p` is **unmeasured** for both compounds (empirical `HWB / mouse mac` ratio `6.7–9.0×` for `ZD-2138` suggests upper-bound `fu_p ~ 0.11–0.15` if species affinity matches, or lower `0.02–0.10` given `LogD7.4 3.52`). Scaling `40.7×` weaker HWB potency for `CHEMBL21841`: achieving `80–90%` coverage at a hypothetical `1.1 µM` NLRP3 `IC50_HWB` requires **`C_total = 4.4–9.9 µM` (`1.7–3.8 µg/mL`)** — **exceeding `ZD-2138`'s aqueous solubility**, driving **near-total systemic 5-LOX blockade** (including loss of pro-resolving `15-epi-LXA4`/ATL, `PMID:12890715`), and leaving **zero safety margin** without measured `fu_p`.
- **Chronic Aging vs Pulse Feasibility & Class Safety Benchmarks:**
  - `ZD-2138` showed **no cataracts** in 1-month rat studies (`PMID:31231834`) and no liver-weight/EROD/PROD induction at `200 mg/kg/d × 14 d` in rats, **but elevated hepatic `CRed` and `p-NOD`** (`PMID:11509739`).
  - **Class hepatotoxicity benchmarks:** FDA-labeled **`zileuton` (`ZYFLO`, openFDA `aee65202-fddb-497f-9f11-17cc727cb157`, generic `94313e24-9534-4b6c-b374-c436c4916303`)** warns of hepatotoxicity (hepatic enzyme/bilirubin elevations) and doubles theophylline/propranolol AUC and increases warfarin PT. Systemic `MCC950` carries known hepatotoxicity/DILI limitations in clinical translation (`PMID:41983452`, `PMID:42422090`).
  - **Chronic aging verdict:** **Not feasible at current evidence level.** Continuous dosing in healthy older adults is unacceptable until target engagement, `5-LOX` selectivity (or intentional dual pharmacology justifying ATL suppression), `fu_p`, and `AMES`/`hERG`/`DILI` safety margins are established.

---

## 7. Required Experimental De-Risking Gates (Go/No-Go)

1. **Direct Biophysical NLRP3 Engagement (Gate 1 — Orthogonal, Cell-Free):** SPR/ITC/DSF + purified NLRP3 ATPase assay (`±0.01% Triton X-100`, non-fluorescent readout) vs MCC950 control and `ARG578`/`ALA228` mutant panel. *Go:* direct `Kd ≤ 100–300 nM` with stoichiometry `~1:1`.
2. **Selectivity & Pathway De-Confounding (Gate 2):** Head-to-head human recombinant 5-LOX (`±GPx`), human PMN LTB4, `CysLT1` (human), COX-1/2, plus **`ALOX5`-KO THP-1/BMDM** IL-1β/pyroptosis assay. *Go:* NLRP3 IC50 preserved in `ALOX5`-KO cells and quantified 5-LOX ratio.
3. **ADME / Stability / `Cmax,u` Feasibility (Gate 3):** Kinetic/thermodynamic solubility (pH 7.4 & 1.2), gastric acid dehydration check, human/mouse hepatocyte & microsome `CLint` (tracking benzylic ether cleavage & THP-OH glucuronidation), human `fu_p`, MDCK/P-gp efflux, and CYP inhibition/induction (`1A2`/`2C9`/`3A4`, given zileuton precedent).
4. **Safety Pharmacology & Legal FTO (Gate 4):** `AMES` ±S9, micronucleus, `hERG` patch-clamp (`IC50 ≥ 30× Cmax,u`), primary hepatocyte/BSEP/mitochondrial DILI panel, 2-day rat ex vivo lens cholesterol biosynthesis (`LCB`) screen (`PMID:31231834`), and formal claim audit of recent `ZD-2138`-citing patents (`WO-2025090465-A1`, `US-20260209769-A1`, `US-12060351-B2`, `EP-4346818-B1`).

---

## 8. Key Verified Citations
`CHEMBL21841` (`CID 9977253`, `CHEMBL618007`, `AID 6720`, `CHEMBL1127840`); `CHEMBL20403`/`ZD-2138` (`CID 132306`, `CHEMBL3301361`, `CHEMBL3301363`, `CHEMBL3301364`, `CHEMBL637049`, `CHEMBL5348485`); `CHEMBL1741208`; `UniProt:Q96P20`; `PDB:7PZC`, `7ALV`, `8EJ4`, `8WSM`; Patents: `US5134148`, `US5236919`, `US5401751`; PubMed: `PMID:8289184`, `1321908`, `1334748`, `8395247`, `8091317`, `8091318`, `8821778`, `8709092`, `9687587`, `11509739`, `11527015`, `12890715`, `21952942`, `31231834`, `34064821`, `36731273`, `40073532`, `41983452`, `42422090`, `42515785`; `ClinicalTrials.gov` (0 hits); `openFDA` (`ZYFLO` `aee65202-fddb-497f-9f11-17cc727cb157`, generic `94313e24-9534-4b6c-b374-c436c4916303`).