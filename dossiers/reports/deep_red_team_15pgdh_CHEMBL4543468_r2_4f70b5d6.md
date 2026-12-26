<!-- task_key=deep_red_team:15pgdh_CHEMBL4543468:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL4543468` (Round 2)

## 1. Executive Verdict: **`DOWNGRADE_RISK`** (from `PROMISING_NOVEL`)

`CHEMBL4543468` (*N*-[2-(2-chlorophenyl)ethyl]-2-phenyl-1,3-thiazole-4-carboxamide; `C18H15ClN2OS`; MW `342.85`; InChIKey `KVKMLLGBBUEMJV-UHFFFAOYSA-N`) was promoted in Round 1 as an "alert-free MD `STABLE_BINDER` with no toxic off-targets" solely because the pre-fetch filtered ChEMBL records on `nM` units (`chembl_total_nM_records = 0`). **Direct multi-source audit overturns three core Round 1 assumptions:**

1. **Missed Primary Pharmacology & Prior Art:** `CHEMBL4543468` is *not* biologically uncharacterized. It is a published **HIF-1α signaling inhibitor** (`54.1%` inhibition at `10 µM`, `CHEMBL4356096`, HCCLM3 dual-luciferase HRE assay) disclosed in **`PMID:31556611`** (*J. Med. Chem.* 2019, 62, 9299–9314; `CHEMBL4354811`), destroying bare composition-of-matter (CoM) novelty.
2. **Severe Core-Scaffold Selectivity Inversion Toward Human CYPs:** Zero experimental `15-PGDH` (`CHEMBL1293255`) data exist for `CHEMBL4543468`. The closest ChEMBL analog actually tested on 15-PGDH — **`CHEMBL1349528`** (`59.2%` similarity, identical `2-phenylthiazole-4-carboxamide` core) — is only a **weak `15.8 µM` hit** (`CHEMBL1614038` / PubChem qHTS `AID 2429`) yet inhibits **human `CYP1A2` at `631 nM` (`AC50`)** — a **25.1× selectivity inversion**, alongside `CYP2C19` (`10.0 µM`) and `CYP2C9` (`15.8 µM`).
3. **Incomplete Active-Site Engagement & Unquantified ADMET/FTO Risk:** Against the 1.88 Å crystal structure of human 15-PGDH·NAD⁺·SW209415 (`PDB:9PFM`), `CHEMBL4543468` matches 9/10 pocket contacts but **omits both catalytic anchor residues (`SER138_A`, `TYR151_A`; `UniProt:P15428`)**, consistent with µM-level affinity. Combined with high lipophilicity (`ALogP = 4.44`), low PSA (`41.99 Å²`), missing AMES/hERG/DILI/TDI data, a crowded `WO2020252146A1` aging/muscle method-of-use landscape, and on-mechanism colorectal cancer risk from chronic `15-PGDH` blockade, the compound is **not advanceable as-is** and is downgraded to **`DOWNGRADE_RISK`**.

---

## 2. Compound Identity, Physicochemistry & Structural Binding Audit

| Parameter | `CHEMBL4543468` (Candidate) | `CHEMBL1349528` (15-PGDH/CYP Analog) | `CHEMBL4061483` (SW033291) | `CHEMBL4070789` (SW209415) | `CHEMBL6151495` (Bicyclic Lead) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Canonical SMILES** | `O=C(NCCc1ccccc1Cl)c1csc(-c2ccccc2)n1` | `C=CCNC(=O)c1csc(-c2ccccc2)n1` | `CCCC[S+]([O-])c1sc2nc(-c3cccs3)cc(-c3ccccc3)c2c1N` | `CCCC[S@@+]([O-])c1sc2nc(-c3nccs3)cc(-c3cnc(C)n3C)c2c1N` | `Cn1cc2cc(-c3ccc4cc([C@]5(O)C[C@@H](C(F)(F)F)C5)sc4n3)cnc2n1` |
| **MW (Da) / Formula** | `342.85` / `C18H15ClN2OS` | `244.32` / `C13H12N2OS` | `412.61` | `431.61` | `404.42` |
| **ALogP / PSA (Å²)** | **`4.44` / `41.99`** | `2.73` / `41.99` | `6.18` / `61.97` | `4.62` / `92.68` | `4.40` / `63.83` |
| **HBD / HBA / ArR / RTB** | `1 / 3 / 3 / 5` | `1 / 3 / 2 / 4` | Ro5 viol: `1` | Ro5 viol: `0` | Ro5 viol: `0` |
| **QED / Ro5 Viol.** | `0.7446` / `0` | `0.84` / `0` | `0.38` / `1` | `0.45` / `0` | `0.54` / `0` |
| **15-PGDH Potency** | **Not tested** (MD `-10.035 kcal/mol`) | `15,848.9 nM` (`pChEMBL 4.80`, Active) | `Ki = 0.1 nM` (`pChEMBL 10.00`) | `Ki = 0.06 nM` (`pChEMBL 10.22`) | `IC50 = 0.05 nM` (`pChEMBL 10.30`) |
| **Reference** | `PMID:31556611` (`Catalog`) | `CHEMBL1614038` (`AID 2429`) | `PMID:26068857`, `PMID:36322935` | `PMID:28398755`, `PDB:8CVN`/`9PFM` | `PMID:40104792` (`CHEMBL6115043`) |

* **Database Note:** `PubChem` REST API returned `HTTP 429` in both pre-fetch and follow-up lookups; no exact CAS number for `CHEMBL4543468` was verified (do not conflate with the shorter aniline analog `N-(2-chlorophenyl)-2-phenylthiazole-4-carboxamide`). `CHEMBL4543468` is listed with `max_phase = null`, `pref_name = null`, `oral = false`, `availability_type = -1` (Catalog screening chemotype).
* **Structural Footprint vs. Human 15-PGDH Crystal Structures (`UniProt:P15428`, `HPGD`, 266 aa; `PDB:2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`):**
  * **19 chain-A contacts ≤ 4.0 Å in `PDB:9PFM` (SW209415/`SWL` + `NAD301_A`, 1.88 Å):** `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A, PRO144_A, PRO183_A, SER138_A, SER193_A, SER248_A, THR246_A, TYR151_A, TYR217_A, VAL145_A`.
  * **`CHEMBL4543468` MD contacts (10):** `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, NAD302_A, PHE185_A` (MD RMSD `1.505 Å`, interaction `-37.74 kcal/mol`).
  * **Critical Gap:** 9/10 residues overlap the canonical pocket (plus hydrophobic `ILE210_A`), confirming *plausible pocket occupancy*. However, **`CHEMBL4543468` lacks contacts with catalytic `SER138_A` and `TYR151_A` (proton acceptor in the SDR catalytic triad `Ser138-Tyr151-Lys155`)** as well as the distal polar wall (`SER193_A, THR246_A, SER248_A, TYR217_A`). Also note `CHEMBL4543468` (`max_tanimoto = 0.2361` to known 15-PGDH ligands) lacks a sulfoxide/carbonyl/hydroxyl H-bond acceptor positioned at the `Tyr151`/`NAD⁺` catalytic center; the docking score (`-10.035 kcal/mol`) is likely dominated by hydrophobic desolvation (`ALogP = 4.44`).

---

## 3. ChEMBL Close-Analog Selectivity & SAR (`>= 0.70` and `0.55–0.70` Tanimoto)

ChEMBL similarity search (`O=C(NCCc1ccccc1Cl)c1csc(-c2ccccc2)n1`) returns **4 compounds at ≥ 70%** (all from `CHEMBL4354811`, `PMID:31556611`) and **32 compounds at ≥ 55%**. Key SAR & selectivity rows:

| ChEMBL ID | Tanimoto | Modification vs. `CHEMBL4543468` | ALogP / PSA | Target & Experimental Activity | Document / Assay |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **`CHEMBL4543468`** | **100.0%** | Parent (`2-Ph` thiazole, `2-Cl` phenethyl) | `4.44 / 41.99` | **HIF-1α (`CHEMBL4261`): `54.1%` inh @ 10 µM** | `CHEMBL4354811` / `CHEMBL4356096` |
| `CHEMBL4532937` | 86.7% | `2-(4-pyridyl)` replacing `2-Ph` | `3.83 / 54.88` | HIF-1α: `18.4%` inh @ 10 µM (loss of potency) | `CHEMBL4354811` / `CHEMBL4356096` |
| `CHEMBL4470756` | 79.6% | `2-(3-pyridyl)` replacing `2-Ph` | `3.83 / 54.88` | HIF-1α: `21.6%` inh @ 10 µM (loss of potency) | `CHEMBL4354811` / `CHEMBL4356096` |
| `CHEMBL4530370` | 72.3% | `2-Me` replacing `2-Ph` | `3.08 / 41.99` | HIF-1α: `42.7%` inh @ 10 µM | `CHEMBL4354811` / `CHEMBL4356096` |
| `CHEMBL4558407` | 68.8% | `4-pyridylethyl` replacing `2-Cl-phenethyl` | `3.18 / 54.88` | HIF-1α: `48.7%` inh @ 10 µM | `CHEMBL4354811` |
| `CHEMBL3431039` | 64.7% | `3-pyridylethyl` replacing `2-Cl-phenethyl` | — | ***T. cruzi* CYP51 (`CHEMBL1075110`): `IC50 = 63.1 nM`** (`pChEMBL 7.20`) | `CHEMBL3430912` |
| `CHEMBL4532078` | 61.2% | Pyridine core (isostere of thiazole) | `4.37 / 41.99` | HIF-1α: `68.4%` @ 10 µM, **`IC50 = 9.84 µM`**; HCCLM3 `CC50 > 50 µM` | `CHEMBL4354811` |
| `CHEMBL4527292` | 60.8% | Oxazole core replacing thiazole | `3.97 / 55.13` | HIF-1α: `51.4%` inh @ 10 µM | `CHEMBL4354811` |
| **`CHEMBL1349528`** | **59.2%** | **`N`-allyl replacing `2-Cl-phenethyl`** | `2.73 / 41.99` | **`15-PGDH`: `15.85 µM` (Active)**; **`CYP1A2`: `AC50 = 631 nM` (Active)**; `CYP2C19`: `10.0 µM` (Active); `CYP2C9`: `15.85 µM` (Active); `CYP3A4`: `28.18 µM` (inconc.) | `CHEMBL1201862` (`CHEMBL1614038`, `1741322–1741325`) |
| `CHEMBL4522201` | 57.7% | Pyrimidine core replacing thiazole | `3.77 / 54.88` | HIF-1α: `56.7%` inh @ 10 µM | `CHEMBL4354811` |
| `CHEMBL3770917` | 57.8% | Hydroxamate (`-CONHOH`) | — | HDAC6 (`CHEMBL1865`): `IC50 = 1.91 µM` (expected Zn²⁺ binder) | `CHEMBL3769396` |
| `CHEMBL4463336` | 57.4% | Biphenyl core replacing thiazole | `4.98 / 29.10` | HIF-1α: `77.2%` @ 10 µM, **`IC50 = 2.87 µM`**; `CC50 > 50 µM` | `CHEMBL4354811` |
| `CHEMBL4447149` (`30m`) | <55% | Optimized lead (`2-OMe-Ph` pyridine, `2-F-phenethyl`) | `3.87 / 51.22` | HIF-1α **`IC50 = 0.32 µM`**, HCCLM3 `CC50 > 50 µM`, in vivo anti-metastatic | `CHEMBL4354811` (`PMID:31556611`) |

**Key SAR & Off-Target Findings:**
* All 4 `>= 0.70` compounds share the same `HIF-1α` assay; removing lipophilicity on the 2-aryl ring (`4-pyridyl`/`3-pyridyl`) cuts HIF-1α activity (`54% → 18–22%`), showing hydrophobicity drives binding there too. Note `CHEMBL4354811` used a **dual-luciferase** (firefly HRE + *Renilla* control) readout, reducing pure firefly-luciferase quenching artifact risk — yet a **non-reporter orthogonal assay** (e.g., Western blot for HIF-1α/VEGF, already shown for `30m`) is still needed to rule out dual-luciferase/reporter perturbation.
* Across `55–70%` analogs, the **`2-phenylthiazole-4-carboxamide` pharmacophore repeatedly engages heme-containing CYP enzymes**: human `CYP1A2` (`631 nM`), `CYP2C19` (`10 µM`), `CYP2C9` (`15.8 µM`) in `CHEMBL1349528`, plus *T. cruzi* `CYP51` (`63.1 nM`) in `CHEMBL3431039`. `CHEMBL4543468` is `+1.71` log units *more lipophilic* than `CHEMBL1349528`, increasing risk of equal or stronger CYP/DDI liability. Two elaborated thiazole-4-carboxamides bearing the exact `O=C(NCCc1ccccc1Cl)c1cscn1` motif (`CHEMBL3741058`, `CHEMBL3740773`; orexin receptor antagonists, `CHEMBL3739395`) also exhibit very high liver microsomal clearance (`996–1,250 mL·min⁻¹·g⁻¹`), underscoring metabolic vulnerability of the chlorophenethyl/thiazole amide axis (qualitative flag; higher MW/bulk precludes direct numeric extrapolation).
* **SDR Superfamily Selectivity Gap:** `15-PGDH` (`SDR36C1`) shares a conserved Rossmann `NAD⁺`-binding fold with `CBR1` (`SDR21C1`, Type II 15-PGDH), `11β-HSD1`, `AKR1C3`, and `DHRS4`. Because `CHEMBL4543468` contacts `NAD302_A` without `SER138`/`TYR151` specificity anchors, off-target dehydrogenase inhibition is unaddressed.

---

## 4. Free-Concentration PK/Safety Math (`Cmax,u` vs `IC50`/`Ki`)

**No experimental human/rodent PK, `fu,p`, hERG, AMES, or DILI data exist for `CHEMBL4543468`.** Below is a **scenario-based translational feasibility matrix** for a neutral lipophilic aryl amide (`MW = 342.85`, `ALogP = 4.44`, `PSA = 41.99 Å²`; assumed `fu,p = 0.02` [98% PPB], sensitivity `0.01–0.05`). Off-target anchors are **`CYP1A2 AC50 = 0.631 µM`** (`CHEMBL1349528`, assuming `Ki ≈ AC50` conservatively) and **`HIF-1α IC50 ≈ 10 µM`** (estimated from `54.1%` inh at `10 µM`, `CHEMBL4543468`). Note: `1 µM = 0.34285 mg/L`.

| Scenario (15-PGDH `IC50`) | Required `Cmax,u` (= 1× `IC50`) | Req. `Cmax,total` (`fu,p=0.02`) | `Cmax,total` Sensitivity (`fu,p = 0.05–0.01`) | `Cmax,total` (mg/L, `fu,p=0.02`) | `Cmax,u / CYP1A2 AC50` (`R1 = 1+[I]u/Ki`) | `Cmax,u / HIF-1α` (~10 µM) | Feasibility |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Analog-anchored (`15.85 µM`)** | `15.85 µM` | **`792.4 µM`** | `317.0 – 1,584.9 µM` | `271.7 mg/L` | **`25.1×` (`R1 = 26.1`)** | `1.59×` | **Impossible / toxic** |
| **Hypothetical hit (`1.0 µM`)** | `1.00 µM` | `50.0 µM` | `20.0 – 100.0 µM` | `17.1 mg/L` | **`1.58×` (`R1 = 2.58`)** | `0.10×` | **Severe DDI / unfeasible** |
| **Lead-like (`0.10 µM`)** | `0.10 µM` | `5.0 µM` | `2.0 – 10.0 µM` | `1.71 mg/L` | **`0.158×` (`R1 = 1.16`)** | `0.01×` | **Borderline (FDA DDI flag)** |
| **Redesign target (`0.01 µM`)** | `0.01 µM` | `0.50 µM` | `0.20 – 1.00 µM` | `0.17 mg/L` | `0.016×` (`R1 = 1.016`) | `0.001×` | **Viable only if CYP1A2 ablated** |

* **Clinical Benchmark Context:** Epirium Bio's oral `15-PGDH` inhibitor **MF-300** completed Phase 1 SAD/MAD (`NCT07613684`, `n = 100`, 2024-12-20 to 2025-10-09; no SAEs/DLTs reported publicly; QD dosing `75–200 mg` with target engagement via urinary PGE2/PGE-MUM) and registered Phase 2 in elderly sarcopenia (`NCT07921420`, `NOT_YET_RECRUITING`, est. `n = 225`, 2027-01-01). Thus sub-10 nM–low-nM potency with clean CYP/PPB/hERG margins is the **real translational bar**.
* **Reversibility & `fu,p` Warning:** If `CHEMBL4543468` inhibits `CYP1A2` competitively (`Ki ≈ IC50/2 = 0.315 µM`) or shows time-dependent inhibition (TDI) via thiazole bioactivation, even `10 nM` `Cmax,u` breaches the FDA static DDI cutoff (`[I]max,u / Ki ≥ 0.02`, i.e., `R1 ≥ 1.02`).

---

## 5. Structured FTO, Safety & Liability Matrix

| Liability Domain | Risk Rating | Verified Evidence / Structural Rationale | Required Gate / Mitigation |
| :--- | :---: | :--- | :--- |
| **CoM Patent / Novelty** | **HIGH (Prior Art)** | `CHEMBL4543468` explicitly published in **`PMID:31556611`** (2019); bars bare CoM patenting. No direct patent naming `KVKMLLGBBUEMJV-UHFFFAOYSA-N` was indexed in web searches (note: non-exhaustive, Markush/SureChEMBL verification still needed). | Do not seek CoM protection on parent; redesign to novel, patentable heteroaromatic/sp³-rich chemotype. |
| **Method-of-Use (MoU) FTO** | **HIGH** | Broad 15-PGDH aging/rejuvenation filings: **`WO2020252146A1`** (Stanford — rejuvenating aged tissue/muscle, `PMID:33303683`), plus inhibitor families **`WO2013158649A1`/`US9790233B2`**, **`WO2020106998A1`/`US10869871B2`**, **`WO2020160151A1`**, **`WO2021151014A1`/`US11345702B1`** (CWRU/Rodeo/Amgen; structurally distinct bicyclic/thieno[2,3-b]pyridine cores). | Full patent-counsel claim-by-claim FTO review on granted national-phase claims of `WO2020252146A1` before any aging indication commitment. |
| **CYP / DDI** | **HIGH** | Core analog `CHEMBL1349528`: **`CYP1A2 AC50 = 631 nM`**, `CYP2C19 = 10.0 µM`, `CYP2C9 = 15.85 µM`, `CYP3A4 = 28.18 µM` (inconc.). `ALogP` increases `+1.71` in `CHEMBL4543468`. `CHEMBL3431039` hits *T. cruzi* `CYP51` at `63.1 nM`. | 5-isoform CYP panel (`1A2/2C9/2C19/2D6/3A4`) + reversible & TDI (`k_inact/K_I`) assays. |
| **Reactive Metabolites / DILI / IDILI** | **MODERATE–HIGH** | Generic PAINS/Ro5 = `0`, *however* unsubstituted **C5-thiazole** rings can undergo CYP-mediated C4/C5 epoxidation, *S*-oxidation, and ring-opening to electrophiles (`PMID:21702456`; lower risk than 2-aminothiazoles, but unverified). | Human/rat hepatocyte clearance, GSH/KCN trapping, reactive-metabolite covalent binding, BSEP inhibition, HepG2/ATP DILI screen. |
| **hERG / QT Liability** | **MODERATE (Untested)** | Neutral (no basic amine reduces classical hERG risk), *but* **3 aromatic rings + `ALogP = 4.44` + `PSA = 41.99 Å²`** places it inside lipophilic neutral hERG-active space. No patch-clamp data exist. | Automated patch-clamp hERG (`IC50` target `> 30× Cmax,u`), Nav1.5/Cav1.2 cardiac panel. |
| **AMES / Genotoxicity** | **LOW–MOD (Untested)** | No nitro, aromatic amine, or alkylating alerts; *no experimental AMES/micronucleus data exist*. | OECD 471 Ames (`±S9`, checking CYP-activated thiazole metabolites) + in vitro micronucleus. |
| **CNS Penetration** | **MODERATE** | `PSA = 41.99 Å²`, `HBD = 1`, `MW = 342.85`, `ALogP = 4.44` strongly favors BBB penetration (unwanted central PGE2/off-target exposure for sarcopenia). | Raise PSA `> 65–75 Å²`, measure MDCK-MDR1/efflux & `Kp,uu,brain`. |
| **Off-Target Pharmacology** | **HIGH** | Documented **`HIF-1α` inh (`54.1%` @ 10 µM)**; unscreened SDR/AKR family (`CBR1`, `11β-HSD1`, `AKR1C3`). | Biochemical `15-PGDH` `IC50`/`Ki` + thermal shift (DSF) + `HIF-1α` Western/RT-qPCR + `CBR1`/`11β-HSD1`/`AKR1C3` panel + Eurofins Safety44. |
| **On-Mechanism Aging Safety (Chronic vs Pulse)** | **HIGH (Target-Class)** | `15-PGDH` is an established **colon tumor suppressor** (`PMID:15574495`, `PMID:16880406`); loss drives celecoxib resistance (`PMID:19470469`). Chronic systemic `PGE2` elevation risks colorectal adenoma/carcinoma promotion and metastasis. | **Avoid chronic continuous dosing** in healthy aging; restrict to **pulse/intermittent regimens** (or acute mucosal/muscle recovery) with long-term GI/neoplasia risk assessment. |
| **Assay Interference** | **LOW–MOD** | Dual-luciferase assay (`CHEMBL4356096`) controls for generic cytotoxicity/firefly artifacts, yet hydrophobic aggregation at `≥ 10 µM` (`ALogP = 4.44`) cannot be excluded. | Kinetic solubility (`pH 7.4`), DLS aggregation check, detergent-sensitivity (`±0.01% Triton X-100`) in biochemical 15-PGDH assay. |

---

## 6. Actionable Red-Team Go/No-Go Decision Tree

1. **Immediate Cheap Kill-Gate (Week 1–2):** Run recombinant human `15-PGDH` (`P15428`) biochemical `IC50` (with/without `0.01% Triton X-100`) + `DSF` + kinetic solubility + `CYP1A2`/`2C9`/`2C19`/`3A4`/`2D6` panel on `CHEMBL4543468`. **KILL immediately if `15-PGDH IC50 > 1 µM` OR `CYP1A2 IC50 < 10× 15-PGDH IC50`.**
2. **If Active (`IC50 ≤ 1 µM`) & Selective:** Run `hERG` patch-clamp, `AMES ±S9`, GSH/KCN trapping, human hepatocyte `CL_int` / `fu,p`, `HIF-1α` orthogonal assay, and `CBR1`/`11β-HSD1`/`AKR1C3` SDR counter-screen.
3. **Design-Around (Recommended Path vs. Parent):** Replace the `2-phenylthiazole` core with a **higher-PSA, lower-`ALogP` (`≤ 3.5`, PSA `65–85 Å²`) scaffold** introducing a polar H-bond acceptor targeting `SER138_A`/`TYR151_A` (per `PDB:9PFM`), blocking CYP1A2 recognition and eliminating both `HIF-1α` cross-reactivity and `PMID:31556611` prior-art overlap. Plan **intermittent/pulse dosing** only, pending `WO2020252146A1` MoU FTO clearance.