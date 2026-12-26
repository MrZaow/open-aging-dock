<!-- task_key=deep_red_team:cd38_CHEMBL59397:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `cd38_CHEMBL59397` (Tier 6, Round 2)

**Verdict:** `DOWNGRADE_RISK` (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** Human CD38 (`CHEMBL4660`, UniProt `P28907`) | **Candidate:** `CHEMBL59397` (`Catalog`, computational-only)  
**SMILES:** `NC(=O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1`  
**InChIKey:** `DKQSFOJXTNEPGS-UHFFFAOYSA-N` | **Formula/MW:** `C22H23N3O3` / `377.44 Da`

---

## 1. Executive Summary & Round-1 Delta

Round 1 flagged `CHEMBL59397` as `PROMISING_NOVEL` based on docking (`-10.579 kcal/mol`), MD stability (`RMSD 2.114 Å`, `E_int -24.71 kcal/mol`), QED (`0.89`), `ALogP 2.37`, `PAINS 0`, and "minimal V1a off-target (`11 µM`)." Tier 6 multi-database auditing overturns that optimism on **five independent fronts**:

1. **Prior-art origin misframed:** `CHEMBL59397` is not an uncharacterized catalog orphan—it is a 1993 **Otsuka Pharmaceutical** OPC-21268 vasopressin-antagonist analog (*J Med Chem* 1993, `PMID:8393113`, `CHEMBL1126733`) and appears in **SureChEMBL (`27302473`)**, indicating patent-corpus indexing whose exact claims remain unresolved.
2. **Wrong-target, species-confounded off-target claim:** The quoted `11,000 nM` value (`CHEMBL821118`) is **rat liver V1a** (`CHEMBL2868`), not human V1a (`CHEMBL1889`). In this exact `1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one` core, close clinical prototype **OPC-21268 (`CHEMBL296908`, `61.3%` sim)** is ~440–1,625× weaker at human V1a (`Ki = 14,000–52,000 nM`) than rat V1a (`Ki = 23.5–32.0 nM`) yet hits **human oxytocin receptor (`OTR`, `CHEMBL2049`) at `Ki = 170 nM`**—and other exact-core analogs hit human OTR at `5.7–78 nM`, `α1A` at `80 nM`, and `μ/κ`-opioid receptors at `7.62–70.04 nM`.
3. **Mechanistic binding red flag on CD38:** Top nM CD38 inhibitors (`78c`/`CHEMBL3426034`, `MK-0159` family/`CHEMBL5178786`, `CHEMBL5410644`, 2026 CNS series `PMID:42866454`) use an **sp2 nucleophilic heterocycle (thiazole or imidazole)** to form an ADPR base-exchange adduct (`PDB:8D0M`, ligand `Q2C`). `CHEMBL59397` is completely neutral at pH 7.4, lacks any such warhead, and its docked footprint **omits catalytic `Glu226`**.
4. **Steep close-analog V1a SAR cliff & zero ADMET coverage:** Across all 20 ChEMBL analogs `>= 0.70` Tanimoto, modest para-substituent shifts increase rat V1a potency 4–52× (`210–620 nM`). **Zero** of the 79 exact-core ChEMBL compounds have CD38, hERG (`CHEMBL240`), AMES, CYP, or DILI data.
5. **Unproven free exposure & chronic liability:** Without an experimental CD38 `IC50`, docking `-10.579 kcal/mol` (literal `Kd = 17.6 nM` at 298 K) cannot be trusted. Proxy OPC-21268 human PK requires **TID dosing** (`t1/2,β = 4.3–6.3 h`), and if real CD38 `IC50 >= 1 µM`, selectivity vs rat V1a collapses to `<= 11×`.

---

## 2. Identity, Cross-References & Physicochemical Profile

- **Database IDs (UniChem verified, UCI `539153`):** `CHEMBL59397`, PubChem CID `14969530`, SureChEMBL `27302473` (`SCHEMBL27302473`), BindingDB `50045159`. Zero ClinicalTrials.gov entries for `CHEMBL59397`, `OPC-21268`, or `MK-0159`.
- **Properties (ChEMBL/computed):** `MW 377.44 Da`, `HA 28`, `ALogP 2.37`, `PSA 83.71 Å²`, `HBA 3`, `HBD 1`, `RotB 3`, `Aromatic rings 2`, `Fsp3 = 7/22 = 0.318`, `Ro5 violations 0`, `QED 0.89`, `NP-likeness -1.01`.
- **Ionization note:** All three nitrogens are non-basic (primary benzamide, tertiary piperidine amide, tertiary 3,4-dihydroquinolin-2(1H)-one lactam). Thus `CHEMBL59397` is **neutral at pH 7.4**, reducing classical basic-amine hERG/phospholipidosis risk while maintaining moderate BBB-borderline `TPSA` (`83.7 Å²`; note neutral amide/lactam may still be a P-gp substrate).

---

## 3. Patent, Prior-Art & Freedom-to-Operate (FTO) Analysis

- **Composition-of-Matter (COM) prior art & expiry:** `CHEMBL59397` is explicitly disclosed in Ogawa et al. (*J Med Chem* 1993, 36(14):2011–2017; `PMID:8393113`, DOI `10.1021/jm00066a010`). Its parent Otsuka carbostyril/OPC-21268 patent family includes **`EP0382185`** (filed `1990-02-07`; JP priorities `1989-02-10` to `1989-09-07`), whose standard 20-year term expired ~`2010` (plus any expired PTE). **Consequence:** No new COM patent is obtainable on `CHEMBL59397` itself; **repurposing requires narrow method-of-use (MoU) or new-chemical-entity analog IP**.
- **Unresolved patent hit (audit gap):** UniChem links `DKQSFOJXTNEPGS-UHFFFAOYSA-N` to **SureChEMBL `27302473`**, confirming presence in mined patent text. Exact patent numbers/claims could not be programmatically extracted (SureChEMBL REST 404/SPA; PubChem HTTP 429). **Manual legal FTO on `SCHEMBL27302473` and `CID 14969530` is mandatory before investing in synthesis.**
- **CD38 / aging MoU patent landscape:** Dense, active IP surrounds CD38 inhibition for NAD+ elevation and age-related/metabolic disease:
  - **`WO2013002879A1`** (Sinclair, Price, Chini, Clardy): broad small-molecule CD38 inhibitors & NAD+ restoration methods referencing quinoline-containing scaffolds.
  - **`US9840496B2`** (GlaxoSmithKline Intellectual Property No. 2 Ltd; filed `2015-11-19`, priority `2014-12-03`, granted `2017-12-12`, nominal expiry ~`2035-11-19`): thiazoloquin(az)olinone CD38 inhibitors (`78c` series) and methods of treatment.
  - **`WO2021087087`** (Mitobridge/Astellas; `MK-0159` pyrrolo[2,3-b]pyridine family).
  - Structural distance (`max_tanimoto = 0.1875`) differentiates `CHEMBL59397` chemically from GSK (`78c`) and Mitobridge (`MK-0159`) cores, making **COM patent block unlikely**, whereas **MoU claim overlap** with `WO2013002879A1`-family/follow-on aging claims requires counsel review. (Status verdict: `DOWNGRADE_RISK`, not `PATENT_BLOCK`, because no active blocking claim was verified.)

---

## 4. CD38 Structural & Mechanistic Red-Team Audit

- **Benchmarks (`CHEMBL4660`, 1,284 activities; 250 `IC50` records with `pChEMBL >= 7`):**
  - **`78c` (`CHEMBL3426034`, `CHEMBL3425493`, `PMID:25828863`):** `hCD38 IC50 = 7.3 nM`, `Ki = 0.3 nM`; uncompetitive mechanism forming a **78c-ADPR adduct (`Q2C`)** via the 1,3-thiazol-5-yl nitrogen (`PDB:8D0M`, 2.04 Å).
  - **`MK-0159` doc (`CHEMBL5143723`, `PMID:35762533`):** `mCD38 IC50 = 3 nM` (`hCD38 ~22 nM` via literature); lead analog `CHEMBL5178786` (`IC50 = 4.0 nM`) carries a `1H-imidazol-1-yl` warhead.
  - **Li et al. 2023 (`CHEMBL5365474`, `PMID:37696000`):** `CHEMBL5410644` (`IC50 = 0.3 nM`) again relies on `1H-imidazol-1-yl`.
  - **2026 CNS-penetrant tricyclic series (`PMID:42866454`, DOI `10.1021/acsmedchemlett.6c00301`):** ADPR-adduct-forming imidazole warhead.
- **Why `CHEMBL59397`'s pose is suspect:** Docked contacts (`ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, THR221_A, TRP125_A, TRP189_A, VAL185_A`) map to the **CD38 outer/substrate-recognition cleft** (all verified in `P28907`), **but omit the catalytic nucleophile `Glu226`**. `NA7402_A` likely represents a co-crystallized ion/cofactor fragment—if `CHEMBL59397` requires a cofactor adduct to bind, it lacks the nucleophilic heterocycle needed for base exchange. Additionally, pure non-covalent binding to the outer cleft risks **weak enzymatic inhibition** despite favorable docking enthalpy, and requires orthogonal assay validation to exclude **NAD+/ε-NAD fluorescence quenching** (aromatic benzamide/DHQ chromophore) or **colloidal aggregation** (test ± `0.01%` Triton X-100; confirm SPR/ITC/TSA `ΔTm` and **CD157/BST1 & CD73** selectivity).

---

## 5. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & Core Audit

All **20 analogs at `>= 0.70` Tanimoto** (`70.4–83.0%`, 46 total activities) originate solely from `CHEMBL1126733` (`PMID:8393113`) and were tested only at **rat V1a (`CHEMBL2868`)** and **rat V2 (`CHEMBL3766`)**—zero human receptor, CD38, or safety panels.

| Compound | Sim | Para-R (vs `4-CONH2`) | rV1a `IC50` (nM) | rV2 `IC50` (nM) | Flag / Med-Chem Risk |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **`CHEMBL59397`** | `1.000` | `-CONH2` | `11,000` | `>100,000` | Parent; primary amide hydrolysis soft spot |
| `CHEMBL64520` | `0.830` | `-NH2` | `3,700` | `>100,000` | **Aniline structural alert** (Ames/metHb) |
| `CHEMBL59947` | `0.822` | `-H` | `1,900` | `>50,000` | 5.8× tighter rV1a |
| `CHEMBL59567` | `0.809` | `-COOH` | `>100,000` | `>100,000` | Likely **amidase metabolite**; CD38 unknown |
| `CHEMBL60054` | `0.809` | `-OH` | `1,300` | `>100,000` | 8.5× tighter rV1a; phenol glucuronidation |
| `CHEMBL59896` | `0.792` | `-Me` | `500` | `>100,000` | **22× tighter rV1a** |
| `CHEMBL431159` | `0.792` | `-Br` | `500` | `73,000` | **22× tighter rV1a** |
| `CHEMBL64811` | `0.792` | `-Cl` | `1,200` | `78,000` | 9× tighter rV1a |
| `CHEMBL60502` | `0.792` | `-F` | `1,400` | `>100,000` | 7.9× tighter rV1a |
| `CHEMBL416505` | `0.771` | 4-pyridyl | `37,000` | `>100,000` | Weak V1a, polar control |
| `CHEMBL61906` | `0.745` | `-NMe2` | `470` | `>100,000` | **23× tighter rV1a**; aniline/demethylation |
| `CHEMBL293184` | `0.745` | `-Et` | `500` | `80,000` | **22× tighter rV1a** |
| `CHEMBL60323` | `0.745` | `-OMe` | `620` | `>100,000` | **18× tighter rV1a** |
| `CHEMBL293922` | `0.745` | `-CN` | `3,100` | `>100,000` | Polar electron-withdrawing |
| `CHEMBL62344` | `0.745` | `-COOMe` | `3,500` | `>100,000` | Ester hydrolysis → `CHEMBL59567` |
| `CHEMBL61688` | `0.731` | `-NO2` | `2,000` | `>100,000` | **Nitroaromatic Ames/DILI alert** |
| `CHEMBL293863` | `0.717` | `-nPr` | `330` | `>100,000` | **33× tighter rV1a** (`86%` inh.) |
| `CHEMBL64046` | `0.717` | `-OAc` | `490` | `>100,000` | **22× tighter rV1a**; ester prodrug |
| `CHEMBL302233` | `0.717` | `-NHAc` | `2,800` | `>100,000` | Aniline-masked alert |
| `CHEMBL60736` | `0.704` | `-OEt` | **`210`** | `>100,000` | **52× tighter rV1a** (`75%` inh.) |
| `CHEMBL61947` | `0.709` | `-OCH2CH2NH2` | `2,000` | `>100,000` | Basic amine (hERG risk in analog) |

**Expanded core search (`O=C1CCc2ccccc2N1C1CCNCC1`, 79 ChEMBL compounds across 19 docs):**
- **Human OTR dominance:** `CHEMBL296908` (OPC-21268, `61.3%` sim): `rV1a Ki = 23.5–32.0 nM`, `hV1a Ki = 14,000–52,000 nM` (one outlier `350 nM`, `CHEMBL1148067`), **`hOTR Ki = 170 nM`** (`CHEMBL1128191`, `CHEMBL1250454`). Dedicated core OTR ligands (`CHEMBL2017867`–`2017980`, `CHEMBL2016538`, `PMID:22425346`) reach **`hOTR Ki = 5.7–78 nM`**, with rat amygdala PET uptake (`0.05–0.13 %ID/g` at 15–120 min, confirming modest CNS entry).
- **Other potent off-targets on exact core:** `CHEMBL60905` (`67.2%` sim, `rV1a = 68 nM`), `CHEMBL293905` (`67.2%`, `rV1a = 100 nM`), `CHEMBL2424668` (`α1A Ki = 80 nM`, `5-HT Ki = 1,270 nM`, `D3 Ki = 6,790 nM`, `PMID:23978650`), `CHEMBL2387198` (`MOR Ki = 7.62 nM`, `KOR Ki = 70.04 nM`, `PMID:23623415`).
- **HDAC6 negative control:** OPC-21268 inactive (`7.25%` / `-3.53%`, `CHEMBL4808148`). **Zero CD38, hERG, CYP, or clinical-phase compounds** exist among the 79 core matches.

---

## 6. Toxicity, Reactive Metabolites & Class-Level Safety

- **Structural alerts & metabolism:** No PAINS flags, no Michael acceptors, no nitro/aniline in parent `CHEMBL59397`. Key metabolic soft spots: (i) **primary arylamide hydrolysis** by hepatic/plasma amidases to carboxylic acid `CHEMBL59567`; (ii) **oxidative α-hydroxylation / N-dealkylation** at the piperidine C2/C6 or lactam benzylic C3/C4 (`CHEMBL1126531` documents *N-acetylhemiaminal* oxidative metabolites for OPC-21268); (iii) **SAR drift alerts** (`4-NH2`, `4-NO2`, `4-NMe2` analogs are classical Ames/DILI liabilities and must be excluded).
- **AMES / hERG / DILI / QT:** **Completely unmeasured** for `CHEMBL59397` and all 79 core matches. Neutral ionization reduces classical basic-amine hERG/QT liability versus cationic piperidines, but planar bis-amide aromatics still require **manual hERG patch-clamp** (`IC50 / Cmax,u >= 30×`), **AMES ± S9**, **CYP1A2/2C9/2C19/2D6/3A4 + TDI**, and **primary human hepatocyte / BSEP / reactive-trapping (GSH/dansyl-GSH) DILI screens** (chronic aging use demands high safety margins vs low-dose oncology).
- **Chronic CD38 target-class risks:** Extrapolated cautiously from anti-CD38 biologics (daratumumab: hypogammaglobulinemia, pneumonia, grade ≥3 infections; note small-molecule enzymatic blockade avoids ADCC/CDC plasma-cell depletion) and `CD38-/-` mice (blunted innate neutrophil/DC trafficking and **impaired hypothalamic oxytocin release → social-memory/behavioral deficits**). If `CHEMBL59397` is CNS-penetrant **and** retains OTR antagonism, **on-target + off-target oxytocin disruption could synergize**.

---

## 7. Translational PK Proxy & Explicit Free-Concentration Math

**No PK, `f_u`, or `Cmax` data exist for `CHEMBL59397`.** Closest human-dosed analog is **OPC-21268 (`CHEMBL296908`, `61.3%` sim; `PMID:8385161`, Ohnishi et al. *J Clin Pharmacol* 1993)**: 33 healthy volunteers, 10–600 mg SD and **300 mg PO TID × 7 d**; dose-proportional `Cmax`/`AUC` (`P < 0.001`), `t1/2,α = 1.31–1.78 h`, `t1/2,β = 4.31–6.28 h` (**unsuitable for QD chronic dosing** unless half-life extends). Secondary literature reports `C_ss,total ≈ 0.4–6.6 µM` at 300 mg TID (note: PubMed abstract of `PMID:8385161` is truncated at 250 words; verify primary table before relying on exact `Cmax`). **Scenario matrix** assuming proxy `C_total = 0.4–6.6 µM` and plausible neutral-molecule `f_u = 0.02–0.20`:

| Proxy `C_tot` (µM) | Assumed `f_u` | `Cmax,u` (nM) | `Occ_CD38` (`IC50=100 nM`) | `Occ_CD38` (`IC50=1 µM`) | `Occ_rV1a` (`11 µM`) | Chronic Feasibility |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `0.4` | `0.05` | `20` | `16.7%` | `2.0%` | `0.2%` | Insufficient target engagement |
| `2.0` | `0.05` | `100` | `50.0%` | `9.1%` | `0.9%` | Borderline only if `IC50 <= 100 nM` |
| `2.0` | `0.10` | `200` | `66.7%` | `16.7%` | `1.8%` | Viable only if `IC50 <= 100 nM` |
| `6.6` | `0.05` | `330` | `76.7%` | `24.8%` | `2.9%` | Viable only if `IC50 <= 100 nM` |
| `6.6` | `0.10` | `660` | `86.8%` | `39.8%` | `5.7%` | Fails `hERG >= 30×` unless `hERG > 20 µM` |
| `6.6` | `0.20` | `1,320` | `93.0%` | `56.9%` | `10.7%` | Unacceptable `V1a/OTR` risk at high `Cmax,u` |

**Efficiency & selectivity targets (`HA = 28`, `ALogP = 2.37`):**  
- If real `IC50 = 10 nM`: `LE = 0.391`, `LLE = 5.63`, `SI(rV1a) = 1,100×` (advances).  
- If real `IC50 = 100 nM`: `LE = 0.342`, `LLE = 4.63`, `SI(rV1a) = 110×` (borderline; must check `hOTR`).  
- If real `IC50 = 1,000 nM`: `LE = 0.294`, `LLE = 3.63`, `SI(rV1a) = 11×` (**fail**).

*Clinical landscape note:* ClinicalTrials.gov v2 shows **no oral small-molecule CD38 inhibitor** in aging trials (`NCT07579741` tests IM `JL18008` in HIV INRs, modality unconfirmed as small-molecule CD38).

---

## 8. Consolidated FTO & Liability Matrix

| Risk Domain | Severity | Evidence / Identifiers | Gate / Mitigation |
| :--- | :---: | :--- | :--- |
| **COM FTO / Prior Art** | Medium | `PMID:8393113` (1993), `EP0382185` (exp. ~2010), **`SCHEMBL27302473`** unresolved | Counsel audit of `SCHEMBL27302473` & `CID 14969530` |
| **MoU Aging IP Crowding** | Medium–High | `WO2013002879A1`, `US9840496B2` (~2035), `WO2021087087` | Require novel analog series for defensible IP |
| **Target Validation / Pose** | **High** | Zero CD38 `IC50`; no thiazole/imidazole warhead; no `Glu226` contact vs `PDB:8D0M` | Recombinant `hCD38`/`mCD38` `IC50` ± NAD+ / ADPR, SPR/TSA |
| **Human OTR / V1a SAR** | **High** | `CHEMBL296908` `hOTR Ki=170 nM`; analogs `5.7–78 nM`; 20-analog rV1a `210–620 nM` | Screen `hOTR`, `hV1a`, `hV1b`, `hV2`, `α1A`, `MOR/KOR` |
| **AMES / hERG / DILI / QT** | High (data gap) | Zero experimental tox data in 79 core analogs; `4-NH2`/`4-NO2` alerts in SAR | AMES ± S9, manual hERG, CYP/TDI, GSH trapping |
| **PK / Chronic Dosing** | Medium–High | OPC-21268 `t1/2,β 4.3–6.3 h` (TID); amidase `→ CHEMBL59567` | HLM/RLM, plasma stability, `f_u`, MDCK-MDR1 efflux |
| **On-Target Chronic CD38** | Medium | Infection/innate immunity & CNS oxytocin-release caveats | Peripheral-restricted (`Kp,uu << 0.1`), intermittent/pulse option |

---

## 9. Go / No-Go Experimental Gatekeeping

**Do NOT commit medicinal-chemistry expansion or in vivo aging studies until Stage-1 kills/passes (`<$5k`–`$15k` catalog purchase):**
1. **Primary CD38 validation:** Measure `hCD38` & `mCD38` NADase + cyclase `IC50`/`Ki` (± `0.01%` Triton X-100, ± `NAD+` pre-incubation to test uncompetitive behavior), orthogonal HPLC/LC-MS readout (anti-fluorescence-quenching), SPR/TSA `ΔTm`, and `CD157`/`CD73` counter-screens. **Kill criterion:** `hCD38 IC50 > 500 nM` or no orthogonal binding.
2. **GPCR off-target triage:** `hOTR`, `hV1a`, `hV1b`, `hV2`, `α1A`, `MOR`, `KOR` radioligand binding. **Kill criterion:** `SI < 100×` vs `hCD38 IC50` (especially `hOTR`).
3. **ADMET & FTO gate:** HLM/RLM + human plasma stability (quantify `CHEMBL59567` acid metabolite), `f_u`, MDCK-MDR1 (`Kp,uu` liability), manual hERG, CYP panel, AMES ± S9, plus **external patent audit of `SCHEMBL27302473`**.