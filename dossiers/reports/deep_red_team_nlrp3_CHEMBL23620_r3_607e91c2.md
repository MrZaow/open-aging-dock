<!-- task_key=deep_red_team:nlrp3_CHEMBL23620:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team: `CHEMBL23620` × NLRP3 (`CHEMBL1741208`) — R3
**Verdict: `DOWNGRADE_RISK`** | **Prior:** `PROMISING_NOVEL` | **Queue:** `tier_c_promising_followup`

## 1. Executive Summary
`CHEMBL23620` (CID `11090400`; `AENGNZMXXWOIGO-UHFFFAOYSA-N`; Nikkaji `J1.719.920J`: `2-(morpholinocarbonyl)-6,7,9,10,11,12-hexahydro-5H-4b,10-diazabenzo[a]aceanthrylene-5-one`) warrants downgrade to **`DOWNGRADE_RISK`** on four quantitative findings:
1. **Pre-fetch Blind Spot & Muscarinic Cliff:** `chembl_total_nM_records: 0` occurred solely because all 12 ChEMBL entries (`CHEMBL1135887`, `PMID:11881995`, `doi:10.1021/jm010946z`) use unitless `Log 1/M`. Close acid analog/metabolite `CHEMBL287863` (Tanimoto `0.729`) sharpens M1/M2/M4 affinity 2.5–6.0× (`M2 NMS 2.51 µM`, `M4 NMS 4.79 µM`, `α>3.0`). Minimal edits in the 36-compound series reach **62–363 nM M2 potency** with **negative cooperativity vs ACh** (cardiac vagolysis / CNS risk).
2. **Zero ADME/PK/Safety/NLRP3 Data:** All 33+ analogs (`≥50%` Tanimoto + top 15 `CHEMBL1135887`) have **0 external ChEMBL records** (no NLRP3, hERG, CYP, Ames, DILI, `fu`, or PK).
3. **Not Verified Catalog:** Despite `"phase": "Catalog"`, CID `11090400` lists **0 commercial vendors**; all 6 SIDs are archival (`Thomson Pharma 01248364` [2002-05-15], `DiscoveryGate`, `NextBio`, `ChEMBL`, `Nikkaji`, `27441`). Custom Diels–Alder synthesis (`PMID:11881995`) is required.
4. **Safety & Pocket Mismatch:** Protonated basic amine (`N20`, `+1` at pH 7.4) + 3 fused planar aromatic rings (`PFI 5.50`, `TPSA 63.57 Å²`) + morpholine amide trigger hERG/QT, CAD phospholipidosis, DNA-intercalation/Ames, bioactivation, and fluorescence risks without the acidic warhead typical of MCC950-site ligands.

**No active `PATENT_BLOCK` was found** (legacy 1994–2000 MRC/Sankyo filings expired); formal Markush clearance remains pending.

## 2. Physicochemical Profile, Pocket Audit & Structural Alerts
ChEMBL V2000 molfile check: 29 heavy atoms, 34 bonds, 6 rings (`E−V+1 = 6`: pentacyclic carbazolone + morpholine), 0 stereocenters, `C23H23N3O3`.

| Parameter | `CHEMBL23620` | `CHEMBL287863` | `MCC950` (`CHEMBL3183703`) | `NT-0796` (`CHEMBL5409389`) | `Selnoflast` (`CHEMBL5095423`) | `Dapansutrile` (`CHEMBL3989943`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| MW (Da) | 389.46 | 320.35 | 404.49 | 409.49 | 391.54 | 133.17 |
| ALogP / XLogP | 2.50 / 1.70 | 2.72 / — | 2.99 / — | 3.57 / — | 2.60 / — | −0.06 / — |
| TPSA (Å²) | 63.57 | 71.33 | 108.64 | 90.41 | 78.51 | 57.93 |
| HBD / HBA | 1 / 5 (PC: 4) | 2 / 4 | 3 / 5 | 1 / 6 | 2 / — | 0 / 3 |
| ArRings / RotB | 3 / 1 | 3 / — | 2 / 4 | 2 / 6 | — / — | 0 / 2 |
| QED / Ro5 Viol. | 0.69 / 0 | 0.72 / 0 | 0.73 / 0 | 0.73 / 0 | 0.83 / 0 | 0.53 / 0 |
| PFI (`ALogP+ArR`) | **5.50** | **5.72** | 4.99 | 5.57 | — | −0.06 |
| NLRP3 `IC50` | None | None | 5.0–8.1 nM (MDM) | 0.32 nM (7.0 nM WB) | ≤1,000 nM (THP-1) | 1,000 nM (MDM) |
| Stage | Unvalidated | Lit. only | Discont. (DILI) | Ph1b (`PMID:40792655`) | Ph2 (`NCT07448038`) | Ph2/3 (`NCT05658575`) |

- **NLRP3 Pocket:** All 10 docked residues (`ALA227, ALA228, ILE411, ILE574, ARG578, GLN624, LEU628, GLU629, MET661, ASP662`) match UniProt **`Q96P20`** and map to the MCC950 NACHT site (`PDB: 7ALV` 2.84 Å, `7PZC` 3.9 Å, `8RI2` 2.8 Å, `8WSM` 2.7 Å; `PMID:36669831`, `PMID:42515785`). Unlike acidic sulfonylureas clamping Walker A/`Arg578`, `CHEMBL23620` has two neutral nitrogens (`N1` lactam, `N12` amide) and one **protonated amine (`N20`)**, risking `Arg578` clash unless salt-bridged to `Glu629/Asp662`.
- **Alerts (beyond empty ChEMBL PAINS):** (1) **hERG/QT** — basic amine + planar tri-aromatic core (`PFI 5.50`); (2) **CAD PLD** (`PMID:23856051`, `PMID:42005388`); (3) **MetID** — morpholine α-C oxidation (reactive iminium/aldehyde), **amide hydrolysis → `CHEMBL287863`**, benzylic/lactam cleavage, carbazolone epoxidation (MCC950 DILI precedent, `PMID:41983452`); (4) **Intercalation/artifacts** — Ames/micronucleus + autofluorescence/aggregation checks (`Complexity 678`, `RotB 1`).

## 3. Patent / FTO & Prior-Art Matrix
EuropePMC `SRC:PAT`, PubChem Patent xrefs (HTTP 404 for CID `11090400` and CID `11726954`), SureChEMBL (HTTP 404), and ChEMBL returned **0 NLRP3-carbazolone patents** and **0 hits** for `AENGNZMXXWOIGO`, `8,16-diazapentacyclo`, or `diazabenzo[a]aceanthrylene`.

| Reference | Priority / Pub | Applicants / Authors | Scope | Status (Dec 2026) | FTO Impact |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `PMID:11881995` (`CHEMBL1135887`) | Mar 2002 | Gharagozloo et al. (MRC Tech.) | Exact `CHEMBL23620` + 35 analogs (M1–M4) | Public prior art (24+ yr) | **Blocks CoM patenting**; no NLRP3 claim |
| `GB2292685` | 1994-07-27 / 1996 | Hiraoka, Birdsall, Gharagozloo, Lazareno | Muscarinic allosteric pentacyclic tetrahydrocarbazoles | **Expired** (>30 yr) | No active barrier |
| `WO9603377` / `EP0804416` | 1995-07-27 / 1996–97 | MRC & Sankyo Co. Ltd. | Heterocyclic muscarinic modulators (`Y1–Y4` acid/sulfonamide/tetrazolyl) | **Expired** (>30 yr) | No active barrier |
| `WO0129036` / `EP1222463` / `AU779391B` | 2000-10-20 / 2001–05 | Birdsall, Lazareno | Allosteric sites on muscarinic receptors; indolocarbazoles | **Expired** (>25 yr) | No active barrier |
| NLRP3 / aging patents | — | EuropePMC `SRC:PAT` | 0 hits (`MX2007008771`/`US2009028815` are unrelated PARP ligands) | No Markush check | Residual unverified risk |

*Limitation:* Full-text Google Patents/WIPO/EPO OPS/CAS Markush searches were unavailable (`search_web` HTTP 429; SureChEMBL HTTP 404). Only NLRP3/inflammaging method-of-use or novel analog IP is potentially claimable, pending formal Markush clearance.

## 4. ChEMBL Close-Analog Selectivity & SAR Cliff (`CHEMBL1135887`)
ChEMBL returned **2 analogs at `≥70%`** and **23 at `≥50%` Tanimoto** (all in `CHEMBL1135887`, 36 total molecules, **0 external assays**). Exact `Kd = 10^(6 − log 1/M)`:

| ChEMBL ID | Tanimoto | Edit vs Parent | M1 Free / NMS (µM) | **M2 Free / NMS (µM)** | M3 Free / NMS (µM) | M4 Free / NMS (µM) | NMS Coop (M1/M2/M3/M4) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`CHEMBL23620`** | 1.000 | Morpholine amide | 7.94 / 19.95 | **19.50 / 6.17** | 35.48 / 269.15 | 7.24 / 28.84 | `<0.2` / `>3.0` / `<0.2` / `0.8` |
| **`CHEMBL287863`** | **0.729** | `−COOH` metab. | 3.72 / 26.92 | **4.90 / 2.51** | 30.90 / 114.82 | 4.07 / 4.79 | `0.8` / `>3.0` / `0.8` / `>3.0` |
| `CHEMBL23945` | 0.683 | `−COOMe` ester | 0.479 / 2.40 | **0.363 / 0.372** | 2.29 / 8.13 | 2.82 / 1.00 | `<0.2` / `1.19` / `0.8` / `0.8` |
| `CHEMBL26503` | 0.677 | `−CH2−`morpholine | 3.39 / 4.47 | **2.95 / 1.62** | 27.54 / 117.49 | **0.759** / 4.47 | `0.8` / `3.0` / `0.8` / `1.19` |
| `CHEMBL23215` | 0.547 | Mono-Cl | — | — / **0.155** | — | — | See `CHEMBL1135887` |
| `CHEMBL24769` | 0.500 | Mono-Cl (C1) | 0.575 / 0.263 | **0.251 / 0.076** | 1.20 / 0.891 | 0.550 / 0.219 | `3000*` / `>3.0` / `1.19` / `3.0` |
| `CHEMBL23800` | `<0.50` | 2×OMe + OAc | 0.813 / 0.692 | **0.234 / 0.062** | 2.04 / 1.41 | 1.23 / 0.282 | `1.19` / `>3.0` / `1.19` / `>3.0` |
| `CHEMBL280340` | `<0.50` | 2×OMe + diMe | — | **0.083** / — | — | — | See `CHEMBL1135887` |

*\*`CHEMBL24769` M1 cooperativity `3000.0` is likely a 1,000× ChEMBL digitization error for `3.0`; prior review also missed `M3 NMS = 269 µM` and M2 antagonist-stabilization (`>3.0`).*

`PMID:11881995` confirms **every analog is negatively cooperative with ACh** (paralleling strychnine-derived M2 modulators, `PMID:9986715`, `PMID:10101037`, `PMID:19305798`, `PMID:29453275`). Thus, SAR moves away from the morpholine amide (`−COOMe`, `−COOH`, `−CH2−`morpholine) or ring Cl/OMe substitution cause a **54–316× affinity surge toward nanomolar M2 vagolysis** (tachycardia/arrhythmia) and **M1/M4 CNS cognitive toxicity** — unacceptable in aging cohorts.

## 5. Free-Concentration (`Cmax,u`) Math, PK Benchmarks & Liability Matrix
ChEMBL lists `1,334` NLRP3 `IC50` records (best: `CHEMBL5419955`, `0.07 nM`). Clinical benchmarks: **`DFV890`** (`PMID:38761014`, `NCT04868968`, `NCT06097663`: ex vivo IL-1β `IC50 = 61 ng/mL`, **`IC90 = 1,340 ng/mL`, 22× ratio**; 100 mg QD / 25 mg BID sustains ~90% inh.); **`VENT-02`** (`PMID:42062792`: `CSF/plasma_u = 0.43`, `t1/2 = 10–14 h`, complete inh. ≥200 mg BID, moderate TEAEs 5/12 at 400 mg BID); **`NT-0796`** (`CHEMBL5409389`, `PMID:40792655`: `IC50 = 0.32 nM` cell / `7.0 nM` WB, CNS PD at 150 mg BID × 28 d); **`Dapansutrile`** (`CHEMBL3989943`, `PMID:33235030`, `NCT05658575`, `NCT07157735`: `1,000 nM` MDM); **`MCC950`** (`CHEMBL3183703`, `PMID:25686105`, `PMID:30026524`: `5–8.1 nM`, DILI-limited).

Illustrative free-concentration model (`fu = 0.10`; `Cmax,u` = `3×` [75% inh.] or `10×` [91% inh.] `IC50`):

| Hypothetical `IC50` | LLE (`ALogP`/`XLogP`) | LE (kcal/mol/HA) | `Cmax,u` (3× / 10×) | `Cmax,tot` (`fu=0.1`) | M2-NMS Margin (`6.17 µM`) | `CHEMBL287863` Margin (10% conv.) | Min hERG `IC50` (`≥30×`, `PMID:12667944`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.05 µM | 4.80 / 5.60 | 0.34 | 0.15 / 0.50 µM | 1.5 / 5.0 µM | **41.1× / 12.3×** | 167× / 50.2× | ≥4.5–15 µM |
| 0.10 µM | 4.50 / 5.30 | 0.33 | 0.30 / 1.00 µM | 3.0 / 10.0 µM | **20.6× / 6.2×** | 83.7× / 25.1× | ≥9.0–30 µM |
| 0.50 µM | 3.80 / 4.60 | 0.30 | 1.50 / 5.00 µM | 15 / 50 µM | **4.1× / 1.2×** | 16.7× / 5.0× | ≥45–150 µM |
| 1.00 µM | 3.50 / 4.30 | 0.28 | 3.00 / 10.0 µM | 30 / 100 µM | **2.1× / 0.6×** | 8.4× / 2.5× | ≥90–300 µM |

**Chronic vs Pulse:** Chronic aging dosing is **unviable** unless `CHEMBL23620` hits **`IC50 ≤ 20–50 nM`** in human whole blood (otherwise M2/M4/M1 margins collapse `<30×`). Pulse dosing still requires ECG/cardiac, CNS, and DILI clearance.

### FTO & Liability Summary Matrix

| Domain | Risk | Key Evidence | Required Gate / Counter-Screen |
| :--- | :---: | :--- | :--- |
| Patent / FTO | LOW–MED | `GB2292685`, `WO9603377`/`EP0804416`, `WO0129036`/`EP1222463` expired (>25 yr); 0 NLRP3 hits | Formal Markush legal opinion; use/analog IP |
| NLRP3 Target | HIGH | 0 wet-lab data; basic `N20` vs acidic `Q96P20` (`Ala227/228, Arg578`) pocket | SPR/DSF + detergent-sens. ATPase + hWB IL-1β/IL-18 (`≤50 nM`) |
| M1–M4 / Cardiac | HIGH | M2-NMS `6.17 µM`; `CHEMBL287863` `2.51 µM`; series `62 nM`; neg. ACh coop. | Functional ACh GTPγS/Ca²⁺ (M1–M5), ECG telemetry |
| hERG / QT / PLD | HIGH | 0 data; basic amine + 3 fused planar ArRings (`PMID:12667944`, `PMID:23856051`) | Patch-clamp hERG (`≥30×`), Nav1.5/Cav1.2, PLD assay |
| AMES / Genotox | MED–HIGH | Planar pentacyclic carbazolone intercalation risk; 0 data | Ames ±S9 + in vitro micronucleus |
| DILI / MetID | MED–HIGH | Morpholine oxidation, hydrolysis → `CHEMBL287863`, MCC950 DILI (`PMID:41983452`) | Hepatocyte MetID, GSH trapping, BSEP, 3D liver tox |
| Assay Artifacts | MED | Conjugated rigid core; fluorescence/aggregation risk | Orthogonal SPR/BLI + `0.01%` Triton X-100 + AIM2/NLRC4 |
| Sourcing | MED | 0 commercial vendors on PubChem CID `11090400` | Custom Diels–Alder synthesis (`PMID:11881995`) |

## 6. Go / No-Go Gating Recommendation
Hold at **`DOWNGRADE_RISK`**. Advance to in vivo testing **only** if custom-synthesized `CHEMBL23620` clears: (1) orthogonal `Q96P20` NACHT binding (`Kd ≤ 100 nM`, detergent-insensitive) & solubility `>50 µM` (pH 7.4); (2) hMDM/hWB IL-1β `IC50 ≤ 50 nM` (`>100×` vs AIM2/NLRC4); (3) **M1–M4 functional ACh antagonism (`>100×` margin for parent and `CHEMBL287863`)**, **hERG `IC50 ≥ 15–30 µM`**, **Ames ±S9**, and **hepatocyte MetID/GSH-trapping**.