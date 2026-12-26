<!-- task_key=deep_red_team:nlrp3_CHEMBL23620:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `CHEMBL23620` vs. NLRP3 (`CHEMBL1741208` / `Q96P20`)

**Round:** 2 (`tier_c_promising_followup`, prior `PROMISING_NOVEL`) | **Verdict:** **`DOWNGRADE_RISK`** *(not `PATENT_BLOCK`)*

## 1. Executive Summary

Prior triage flagged `CHEMBL23620` (`PubChem CID:11090400`, InChIKey `AENGNZMXXWOIGO-UHFFFAOYSA-N`) for MD stability (`1.518 Å`, `-37.99 kcal/mol`, consensus `-9.915 kcal/mol`), Ro5 (`QED 0.69`, `ALogP 2.50`, `MW 389.46`), and no `<1 µM` ChEMBL off-targets. **Deep verification overturns this.** Prior art is expired (no NLRP3 patent block), but **six risks force downgrade to `DOWNGRADE_RISK`**:

1. **M1–M4 NAM SAR cliff & active metabolite:** Close analogs (`50–72.9%` Tanimoto) in `CHEMBL1135887` (`PMID:11881995`) reach **62–550 nM** as acetylcholine NAMs; hydrolysis acid `CHEMBL287863` (`72.9%` sim) is **2–6× more potent** (`2.51–4.90 µM`).
2. **Electrostatic mismatch vs. `PDB:7ALV`/`7PZC`:** Canonical NLRP3 inhibitors are **anionic** sulfonylureas (`pKa ~4.5–5.5`) clamped by `Arg578`/`Arg351` and `Ala227`/`Ala228`. `CHEMBL23620` is a **cationic secondary cyclic amine** (`+1` at pH 7.4, est. `pKa ~8.5–9.5`) near `ASP662_A`/`GLU629_A`—a likely **MD protonation artifact** (`max_tanimoto = 0.2111`).
3. **CAD & metabolic alerts:** Rigid (`RTB=1`) planar carbazole-lactam (`Fsp3=0.391`) + basic amine carries **hERG/QT**, **phospholipidosis (PLD)**, **DNA-intercalation/Ames**, **N-acylindole hydrolysis**, **morpholine/benzylic α-oxidation**, and **fluorescence/aggregation** risks.
4. **No chronic margin at `≥1 µM`:** Sustaining `Cmax,u = 3× IC50` yields **27–83% M1/M2/M4 occupancy** (up to **92%** metabolite ceiling) and demands unreachable hERG `IC50 > 90–900 µM`.
5. **Zero NLRP3 validation vs. sub-nM peers:** `0` NLRP3/ADMET records vs. `2,478` `CHEMBL1741208` records (`136` sub-10 nM, e.g., `MCC950` `5–8 nM`, `NT-0796` `0.32 nM`).
6. **Thin supply:** UniChem links `AENGNZMXXWOIGO-UHFFFAOYSA-N` only to **ChEMBL + PubChem** (no DrugBank/BindingDB/SureChEMBL/ZINC/vendor refs).

## 2. Structure & Pocket Electrostatic Audit

Molfile graph parse (`C23H23N3O3`, `29` HA, `34` bonds, `6` SSSR rings = fused `6-5-6-6-6` pentacyclic carbazolone + pendant morpholine, `0` stereocenters):

| Metric | `CHEMBL23620` | `MCC950`/`CRID3` (`CHEMBL3183703`) | Assessment |
| :--- | :---: | :---: | :--- |
| MW / Formula | `389.46` / `C23H23N3O3` | `404.49` / `C20H24N2O5S` | Ro5 pass (`0` violations) |
| ALogP / TPSA (Å²) | `2.50` / `63.57` | `2.99` / `108.64` | High CNS entry (amplifies M1/M4/GlyR risk) |
| HBD / HBA / RTB | `1` / `5` / `1` | `3` / `5` / `4` | Ultra-rigid (`RTB=1`); flat packing |
| Rings / Fsp3 / Chiral | `6` (`3` arom) / `0.391` / `0` | `4` (`2` arom) / — / — | Flat `6-5-6` carbazole plane (`9/23 sp3 C`) |
| pH 7.4 Charge | **`+1` (aliphatic NH)** | **`-1` (sulfonylurea)** | Opposite charge to `Arg578` clamp |
| QED / ChEMBL Alerts | `0.69` / `0` | `0.73` / — | Auto-alerts miss CAD & N-acylindole |

**Verified Structures (RCSB API):** **`PDB:7ALV`** (`2.835 Å`, X-ray, *J. Mol. Biol.* 2021; `ADP` + diarylsulfonylurea `RM5`) and **`PDB:7PZC`** (`3.9 Å`, cryo-EM, *Nature* 2022; `ADP` + `8GI`/CRID3). *(Note: `7PZT` is bacterial TecA; `8ERT` is PYD filament.)* Task contacts (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A`) define the canonical **anionic** NACHT pocket; re-run MD/FEP explicitly with protonated `+1` `CHEMBL23620` before wet-lab spend.

## 3. Patent / FTO & Prior-Art Analysis

| ID / Source | Year / Assignee | Scope | Status / FTO Impact |
| :--- | :--- | :--- | :--- |
| **`WO1996003377A1`** (prio. `GB9415124`) | 1996 / Sankyo | Heterocyclic muscarinic allosteric effectors (Birdsall et al.) | **Expired** (~2016, 20-yr term) |
| **`GB2292685`** (`SRC:PAT`) | 1996 / Gharagozloo & Birdsall | *"Allosteric effectors at muscarinic receptors"* | **Expired** (~2016, 20-yr term) |
| **`PMID:11881995`** (`10.1021/jm010946z`) | 2002 / MRC Technology | Discloses `CHEMBL23620` + 35 analogs (`CHEMBL1135887`, `patent_id: None`) | **Public prior art** — bars CoM IP |
| **`WO2020234715A1`** | 2020 / Industry NLRP3 | Morpholine-bearing NLRP3 inhibitor families | **Active** — Markush check needed |
| **`US11319319B1`**, **`US20220340567A1`**, **`WO2023183943A1`** | 2022–2023 / Ventus-class | Fused pyrido[3,4-d]pyridazine amine NLRP3 inhibitors | **Active** — verify broad Markush |

**FTO Conclusion:** **Not `PATENT_BLOCK`.** No live patent found naming `CHEMBL23620` or pentacyclic carbazolones for NLRP3/aging. However, `PMID:11881995` **destroys CoM novelty** on `CHEMBL23620`, leaving only weak method-of-use/analog IP. **Gap:** SureChEMBL REST API returned `HTTP 404`; formal CAS/Orbit/Derwent Markush clearance is required prior to synthesis.

## 4. ChEMBL Substructure & Close-Analog Selectivity

Substructure sweeps show **extreme assay tunnel vision**: Series A (`CNCC`: `9` cpds), Series B (`CCNC`: `27` cpds), and de-carbonylated core (`27` cpds) are **100% from `CHEMBL1135887`** (`M1–M4` only, `0` external assays). Wider `indolo-lactam` core (`39` cpds) adds only `3` molecules: `CHEMBL567686` (`DUSP3/VHR Ki 13.8 µM`, `PMID:19888758`), `CHEMBL1974675` (`MDA-N GI50 34.4 µM`), and **`CHEMBL4515892` (`HepG2-CD81 CC50 8.01 µM`, `PMID:30523084`)**.

**Converted `CHEMBL1135887` Affinities (`K = 10^(-Log 1/M)`, Free / NMS-liganded):**

| ID (Edit / Series) | Sim | `M1` (`CHEMBL216`) | `M2` (`CHEMBL211`) | `M3` (`CHEMBL245`) | `M4` (`CHEMBL1821`) | Flag |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL23620` (parent, A)** | `100%` | `7.94 / 20.0 µM` | `19.5 / 6.17 µM` | `35.5 / 269 µM` | `7.24 / 28.8 µM` | M2 coop `>3.0`; **ACh-NAM** |
| **`CHEMBL287863` (`-COOH`, A)** | `72.9%` | **`3.72 / 26.9 µM`** | **`4.90 / 2.51 µM`** | `30.9 / 115 µM` | **`4.07 / 4.79 µM`** | **Metabolite: 2–6× stronger** |
| **`CHEMBL23945` (`-COOMe`, A)** | `68.3%` | **`479 nM`** `/ 2.40 µM` | **`363 / 372 nM`** | `2.29 / 8.13 µM` | `2.82 / 1.00 µM` | Ester → sub-µM M1/M2 |
| **`CHEMBL26503` (`CH2-morph`, B)** | `67.7%` | `3.39 / 4.47 µM` | `2.95 / 1.62 µM` | `27.5 / 117 µM` | **`759 nM`** `/ 4.47 µM` | Reduced amide → sub-µM M4 |
| **`CHEMBL23421` (`Cl`, B)** | `62.3%` | `2.19 / 2.63 µM` | `1.17 µM /` **`288 nM`** | `6.92 / 5.89 µM` | `2.45 µM /` **`724 nM`** | `Cl` → 21× M2 jump |
| **`CHEMBL23116` (`Me`, A)** | `62.3%` | `1.26 / 2.04 µM` | **`813 / 339 nM`** | `1.95 / 8.32 µM` | **`550 nM`** `/ 1.07 µM` | `Me` → sub-µM M2/M4 |
| **`CHEMBL23215` (`Cl`, B)** | `54.7%` | **`871 / 309 nM`** | **`347 / 155 nM`** | `4.07 / 3.31 µM` | `2.45 µM /` **`339 nM`** | Pan sub-µM NAM |
| **`CHEMBL24769` (`1-Cl`, B)** | `50.0%` | **`575 / 263 nM`** | **`251 / 76 nM`** | `1.20 µM /` **`891 nM`** | **`550 / 219 nM`** | M1 coop `=3000` (verify raw) |
| **`CHEMBL23800` (trisub., A)** | `<50%` | **`813 / 692 nM`** | **`234 / 62 nM`** | `2.04 / 1.41 µM` | `1.23 µM /` **`282 nM`** | Near-30–100 nM series max |

All 36 analogs show **negative cooperativity with ACh** (`M2` cardiac chronotropy, `M1`/`M4` cognitive decline—harmful in aging!). Citations (`PMID:12815174`, `15214783`, `16157694`, `14722259`, `19305798`) link this scaffold to **strychnine/brucine/caracurine V** allosteric sites, warranting **GlyR / α7-nAChR** convulsant screening. `PubChem CID:11090400` BioAssays could not be fetched (`HTTP 429` gap).

## 5. Free-Concentration PK Math (`Cmax,u` vs `IC50`/`Ki`) & Benchmarks

Using `Occ = Cmax,u / (Cmax,u + K_off)` at `Cmax,u = 3× NLRP3 IC50` (~75% peak suppression, `MW 389.46`, `fu = 0.02–0.10`):

| Hyp. `NLRP3 IC50` | `Cmax,u` Req. | `Cmax,tot` (`fu=0.10–0.02`) | `LE` / `LipE` | `M1`/`M2(NMS)`/`M4` Occ. | Metab `M2` Occ.* | Min `hERG` (`>30×`) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`10.0 µM`** | `30.0 µM` | `300–1,500 µM` (`117–584 µg/mL`) | `0.236` / `2.50` | `79.1%` / `82.9%` / `80.6%` | `92.3%` | `>900 µM` | **Infeasible** |
| **`1.0 µM`** | `3.0 µM` | `30–150 µM` (`11.7–58.4 µg/mL`) | `0.283` / `3.50` | `27.4%` / `32.7%` / `29.3%` | `54.4%` | `>90 µM` | **Fails (`≤3×`)** |
| **`0.10 µM`** | `0.30 µM` | `3.0–15.0 µM` (`1.2–5.8 µg/mL`) | `0.331` / `4.50` | `3.6%` / `4.6%` / `4.0%` | `10.7%` | `>9.0 µM` | **Marginal (~20×)** |

*\*Sensitivity assuming 1:1 unbound `CHEMBL287863`:parent (`K_M2,NMS = 2.51 µM`).*

**Clinical Benchmark Gap:** `MCC950`/`CRID3` (`CHEMBL3183703`, `IC50 ~7.5 nM` BMDM, `PMID:25686105`; aged mice `PMID:31603987`; `LE=0.398`) **halted in Phase 2 RA for DILI/transaminitis** at total `Cmax >100 µM` (furan activation/high dose). Active clinical peers (`ClinicalTrials.gov`): **`NT-0796`** (`CHEMBL5409389`, `0.32 nM` PBMC, `NCT06129409`/`NCT07055516`/`NCT07220629`), **`DFV890`** (`CHEMBL6147441`, `NCT04382053`/`NCT04868968`/`NCT05552469`), **`VTX2735`** (`NCT05812781`/`NCT06836232`), **`VTX3232`** (`NCT06556173`/`NCT06771115`), **`dapansutrile`/`OLT1177`** (`CHEMBL3989943`, `PMID:29378952`, `PMID:39192596`, `NCT05658575`/`NCT07157735`), and **`ZYIL1`** (`NCT04731324`/`NCT05186051`). **Chronic aging dosing of `CHEMBL23620` is untenable** without `≤100 nM` NLRP3 potency and complete decoupling from M1–M4/hERG; pulse dosing still lacks potency/PK support.

## 6. FTO & Liability Gate Matrix

| Domain | Risk | Evidence / Mechanism | Required Kill-Switch Assay |
| :--- | :---: | :--- | :--- |
| **Patent / FTO** | **LOW–MOD** | `WO1996003377A1`/`GB2292685` expired; `PMID:11881995` bars CoM | CAS/Orbit/Derwent Markush check vs NLRP3 estates |
| **NLRP3 / MD Pose** | **HIGH** | `0` wet data; `+1` amine vs `Arg578` clamp (`PDB:7ALV`/`7PZC`) | Protonated `+1` MD/FEP → SPR/DSF/ATPase + PBMC IL-1β (`≤100 nM`) |
| **M1–M4 Off-Target** | **HIGH** | Parent `6.2–35.5 µM`, metab `2.5–4.9 µM`, analogs `62–550 nM` | M1–M5 binding + ACh cooperativity (`>100×` margin) |
| **GlyR / α7-nAChR** | **MOD** | Strychnine/brucine kinship (`PMID:12815174`, `15214783`) | Human GlyR α1 & α7-nAChR counter-screen |
| **hERG / QT / PLD** | **HIGH** | CAD motif (basic NH + `3` arom rings, `TPSA 63.6 Å²`) | Patch-clamp hERG (`>30× Cmax,u`), Cav1.2/Nav1.5, PLD |
| **Ames / Genotox** | **MOD** | Planar `6-5-6` carbazole (`RTB=1`, no nitro alert) | Mini-Ames (`TA98/TA100 ±S9`), micronucleus |
| **DILI / Metab** | **MOD–HIGH** | **N-acylindole**, morpholine α-C, `CNCC` benzylic C; acid metab | Plasma/HLM `t1/2` (quantify `CHEMBL287863`), GSH/KCN trap, PHH, BSEP |
| **Interference / Supply** | **MOD** | Conjugated fluor; `CHEMBL4515892` `HepG2 8.0 µM`; `2` UniChem DBs | Confirm stock/purity; SPR + detergent-shift control |

**Recommendation:** Hold synthesis/in vivo spend. Re-run protonated `+1` MD/FEP vs `7ALV`/`7PZC`, verify real catalog stock, and gate progression strictly on experimental `PBMC IL-1β IC50 ≤ 100–300 nM`, `>30×` M1–M4/hERG selectivity, and negligible `CHEMBL287863` hydrolysis.