<!-- task_key=red_team_audit:hsd11b1_CHEMBL404431 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: OZ277 (Arterolane, `CHEMBL404431`) vs. 11β-HSD1 (`HSD11B1`, `CHEMBL4235`)

**Verdict:** `DOWNGRADE_RISK` *(prior: `UNCERTAIN_NEEDS_DATA`, queue: `tier_d_uncertain_resolution`)*  
**Core Thesis:** Downgrade OZ277 itself as a direct geroprotective repurposing candidate for 11β-HSD1 (`UniProt:P28845`). Although its adamantane-acetamide motif is pharmacophorically plausible against the classic HSD11B1 pocket, **zero wet-lab HSD11B1/HSD11B2 data**, **short-pulse unbound exposure** (`Cmax,u` ~6–11 nM, `Cmin,24h,u` <0.3 nM, `t1/2` 2–4 h), a **redox-active 1,2,4-trioxolane bridge** (83% Fe(II)-heme alkylation, class embryotoxicity at 90 mg/kg/d in rats), **lack of FDA/EMA approval**, and **absence of the canonical `TYR183` catalytic H-bond** make direct repurposing uncompetitive against clinically de-risked non-peroxide HSD11B1 inhibitors (`AZD4017`, `ABT-384`, `emestedastat`, `clofutriben`). Preserve only an **opportunistic scaffold-hopping counter-screen** comparing `OZ277` against its peroxide-free isostere `carbaOZ277` (`PMID:20028825`).

---

## 1. Identity, Physicochemistry & Regulatory Corrections

**Critical correction to `prior_reason`:** OZ277 is **not merely Phase 3**. As the fixed-dose combination **Synriam** (arterolane maleate + piperaquine phosphate, ATC `P01BX02`, Ranbaxy / Sun Pharma), it received **DCGI marketing approval in India (April 2012)** and registration in several African markets (e.g., Nigeria NAFDAC, Kenya PPB). However, it holds **no FDA or EMA approval** (ChEMBL `CHEMBL404431` max_phase `3.0`; `CHEMBL570680` max_phase `2.0`).

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **ChEMBL IDs** | `CHEMBL404431` (parent OZ277); `CHEMBL570680` (tosylate salt, `C29H44N2O7S`, MW 564.75 Da) | ChEMBL API |
| **Clinical salt / CAS** | Arterolane maleate (`C26H40N2O8`, MW 508.61 Da); CAS `664338-39-0` | Task JSON / Synriam PI |
| **Freebase formula / MW** | `C22H36N2O4` / **392.54 Da**; InChIKey `VXYZBLXGCYNIHP-CAGINOIPSA-N` | ChEMBL API |
| **SMILES** | `CC(C)(N)CNC(=O)C[C@H]1CC[C@]2(CC1)OO[C@]1(O2)C2CC3CC(C2)CC1C3` | Task JSON / ChEMBL |
| **Physchem / QED** | `alogP` 3.25; `logP` 2.07; `logD7.4` 0.69 (`CHEMBL2329851`) to 2.9–3.2; `pKa` 9.05; `PSA` 82.81 Å²; HBD/HBA 2/5; QED 0.72; PBS pH 7.4 sol. **433 µM** (`CHEMBL4040250`) | ChEMBL API |
| **Key trials** | `NCT03452475` (Ph3, COMPLETED), `NCT00362050` (Ph2, COMPLETED), `NCT02461186` (Ph2/3, WITHDRAWN) | ClinicalTrials.gov |
| **Primary IP / FTO** | `US6486199` (*Spiro/dispiro 1,2,4-trioxolane antimalarials*, Vennerstrom/MMV) — **expired June 21, 2021** | Patent record |

*Salt caveat:* NAFDAC Synriam tablets specify "arterolane maleate eq. to 150 mg arterolane" (whereas some sources cite 150 mg maleate salt = **115.8 mg freebase**). Next-generation analogue **artefenomel (OZ439, `CHEMBL1828820`)** was halted/withdrawn after >10 years of clinical work due to formulation/PK/food-effect hurdles (`PMID:40779626`, `PMID:39411530`).

---

## 2. Structural & Medicinal Chemistry Critique (SAR vs. `HSD11B1`)

**Why `max_tanimoto = 0.1786` understates pharmacophoric plausibility:** Classical selective 11β-HSD1 inhibitors **frequently use an adamantyl-amide core** — e.g., **ABT-384** (`CHEMBL4297256`) and published adamantyl carboxamides (`PMID:18775471`, `IC50` ~100 nM, docked into `PDB:1XU9`) and 2-(adamantan-1-ylamino)thiazol-4(5H)-ones (`PMID:34445315`). OZ277's low Tanimoto arises from its unusual dispiro-1,2,4-trioxolane linker and basic `2-amino-2-methylpropyl` tail (`pKa` 9.05, protonated at pH 7.4), **not** an impossible scaffold.

**Docked contact audit against `UniProt:P28845` (42 PDB structures, e.g., `1XU7`, `1XU9`, `2BEL`, `2ILT`, `2IRW`):**
- Task contact list: `ALA172_A, ALA223_A, ALA226_A, ILE121_A, LEU126_A, LEU171_A, LEU215_A, LEU217_A, NDP501_A, SER170_A` (consensus `-10.712 kcal/mol`, MD `STABLE_BINDER`, interaction `-35.01 kcal/mol`, mean RMSD **2.595 Å**).
- **Red flag #1 — Missing `TYR183` contact:** Per `UniProt:P28845`, **`TYR183`** is the active-site proton acceptor and pairs with **`SER170`** to form the canonical SDR catalytic H-bond clamp for substrate/inhibitor carbonyls. While `ALA223/ALA226/ILE121/LEU171/LEU215/LEU217` appropriately describe the hydrophobic adamantane subpocket, absence of `TYR183` plus a `2.595 Å` mean RMSD indicates **unanchored hydrophobic packing drift** rather than verified catalytic clamping.
- **Red flag #2 — ER-lumen chemical instability risk:** 11β-HSD1 operates inside the **endoplasmic reticulum lumen** of hepatocytes, adipocytes, and CNS cells — co-localized with heme-containing CYPs and NADPH-P450 reductase. Even though OZ277 resists degradation by *intact* oxyhemoglobin (`k = 0.01 /hr`, `CHEMBL1667605`, `PMID:19487440`), free Fe(II)/heme rapidly cleaves its trioxolane bridge (**83.0% loss in 30 s at 10 µM**, `CHEMBL1063353`/`CHEMBL1263964`, `deltaA = 0.89`), generating carbon-centered radicals and phospholipid peroxidation (`PMID:20028825`, `PMID:21888440`).
- **Red flag #3 — Metabolic liability:** Human liver microsomes hydroxylate OZ277 at both distal adamantane bridgehead carbons to two **inactive carbinols** (`PMID:18262417`), directly modifying the pocket-filling adamantane cage.
- **Red flag #4 — Zero isoform selectivity data:** No wet-lab potency exists for `HSD11B1` (`CHEMBL4235`, 0 of 4,929 IC50 entries) **or** counter-target **11β-HSD2** (`UniProt:P80365`, active site `TYR232`). Non-selective HSD11B2 inhibition causes pseudohyperaldosteronism (hypertension, hypokalemia).

---

## 3. Quantitative PK, Free-Concentration & Target-Engagement Math

**Human PK parameters:** Phase 1 SAD (25–600 mg), MAD (25–200 mg QD × 7 d), and elderly cohorts (`PMID:24242999`) show biphasic absorption (`Tmax` 2–3 h, secondary peak ~5 h), geometric mean **`t1/2` 2–4 h**, time-invariant PK with **no accumulation** over 7 days, modest food effect (~33% AUC increase), and **93% human plasma protein binding (`fu = 0.07`)** (Synriam NAFDAC PI). In rats, oral `%F` is **13–26%** (`CHEMBL4425208`, `CHEMBL570680`), `Vd` = **16 L/kg**, `CL_plasma` = **141 mL/min/kg**, `t1/2` = 1.0–1.27 h; mouse whole-blood `t1/2` = **0.93 h** (`CHEMBL2329849`); mouse microsome `t1/2` = 2.13 h. **Human absolute `%F`, CSF/brain `Kp,uu`, and exact 600 mg `Cmax` were not retrievable from public abstracts.**

Using freebase MW = **392.54 Da** and **`fu = 0.07`**:

| Regimen / Cohort | `Cmax` (ng/mL) | `Cmax,total` (nM) | **`Cmax,u` (nM)** | `AUC` (ng·h/mL) | **`Cavg,u` (nM)** | **`Cmin,24h,u` (`t1/2`=3.2 h)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 100 mg PO fasting (`PMID:24242999` lit.) | 32.6 | 83.0 | **5.81** | 219 (`AUC0-∞`) | **1.63** (24 h) | 0.06 nM |
| 100 mg PO fed (lit.) | 37.3 | 95.0 | **6.65** | ~291 (+33%) | **2.16** (24 h) | 0.07 nM |
| 150 mg PO *P. vivax* (Synriam PI) | 60.26 | 153.5 | **10.75** | 377.46 (`AUC48-72`) | **2.80** (24 h) | **0.11 nM** *(range 0.007–0.28)* |
| 150 mg PO *P. falciparum* (Synriam PI) | 61.02 ± 39.86 | 155.4 ± 101.5 | **10.88 ± 7.11** | 1754.7 (`AUC_last`, multi-dose) | ~4.3 *(if /72 h)* | <0.3 nM |

*Cmin calculation:* 21 h post-`Tmax` (3 h) at `t1/2 = 2.0, 3.2, 4.0 h` yields **0.07%, 1.06%, and 2.63%** of `Cmax,u` respectively. Note: OZ277 shows selective accumulation in *parasitized* RBCs (via Fe(II)), not healthy tissues relevant to HSD11B1.

**Fractional occupancy at 150 mg (`Cmax,u` = 10.7 nM, `Cavg,24h,u` = 2.8 nM, `Cmin,24h,u` = 0.11 nM)** via $f_{\text{occ}} = C_u / (C_u + \text{IC}_{50})$:

| Hypothetical `hHSD11B1 IC50` | Peak (`10.7 nM`) | 24h Avg (`2.8 nM`) | Trough (`0.11 nM`) | Translation vs. clinical bar (≥80–88%) |
| :---: | :---: | :---: | :---: | :--- |
| **1 nM** | 91.5% | 73.7% | 10.2% | Peak only; misses sustained trough |
| **5 nM** | 68.2% | 35.9% | 2.2% | Sub-maximal even at peak |
| **10 nM** | 51.7% | 21.9% | 1.1% | Fails target engagement |
| **100 nM** (`PMID:18775471` ref.) | 9.7% | 2.7% | 0.1% | Inactive in vivo |
| **7,700 nM** (`PfATP6` measured) | 0.1% | 0.0% | 0.0% | `PfATP6` is **720×** above `Cmax,u` |

**Bottom line:** Achieving 80% occupancy over 24 h average (`Cavg,u` = 2.8 nM) demands an **`IC50 ≤ 0.70 nM`** — an extraordinarily low probability for an unoptimized docking hit. Even 80% *peak* occupancy requires **`IC50 ≤ 2.7 nM`**. Moreover, `Fe(II)`-heme alkylation (`10 µM`) lies **935×** above `Cmax,u` (**65×** above `Cmax,total`), showing acute bulk-blood alkylation is slow at clinical exposure, yet chronic micro-dose redox stress inside Fe/heme-rich ER cannot be excluded.

---

## 4. Safety, Off-Targets & Clinical Translational Benchmarks

**Preclinical & clinical safety nuances (challenging naive assumptions):**
- **Favorable signals (unexpected strengths):** Phase 1 SAD ≤600 mg & MAD ≤200 mg QD × 7 d showed placebo-like AEs (`PMID:24242999`); **Ames, human lymphocyte chromosomal aberration, and mouse micronucleus tests are negative** (Synriam regulatory PI); **no CYP3A4/2C9/2D6 inhibition up to 50 µM** (`CHEMBL570680`, qualitative); **5-day rat tox at 300 mg/kg PO QD** showed no liver/renal/lymphatic/neurotoxicity flags (`CHEMBL570680`). QTc prolongation alerts on Synriam labels are driven predominantly by **piperaquine**, not arterolane alone.
- **Serious liabilities for chronic/aging use:** (1) **Developmental/embryotoxicity:** rat NOEL **25 mg/kg/d**; at **90 mg/kg/d**, post-implantation loss, reduced fetal weight, and **ventricular septal defects** occurred (rabbit fetal NOEL 30 mg/kg/d; Synriam PI), consistent with class peroxide injury to primitive erythroblasts. (2) **Hepatic/hematologic monitoring:** transient AST/ALT shifts and mild neutropenia/anemia occur in malaria FDC trials (confounded by infection/piperaquine). (3) **No chronic repeat-dose clearance** (≥28–180 d human or 6–9 mo GLP tox) exists for lifelong aging indications. (4) **CNS/BBB uncharacterized:** high `pKa` (9.05) cation + `PSA` 82.8 Å² raises P-gp efflux risk; no `Kp,uu,brain` published. (5) **Off-target ChEMBL check:** `PfATP6` `IC50` = **7,700 nM** / `Ki` = **7,900 nM** (`CHEMBL993657`/`CHEMBL1924637`, `PMID:17562801`); `P. falciparum` `IC50` = 1.6–2.5 nM (`CHEMBL364`). No human hERG `IC50` or chronic hepatocyte DILI panel is publicly indexed.

**HSD11B1 Clinical Benchmark Context (why repurposing OZ277 fails opportunity-cost screening):**
- **AZD4017 (`CHEMBL2153191`)**: non-peroxide, `IC50 = 2–7 nM`, 400 mg BID (35–90 d); improved lipids/lean mass in IIH (`PMID:33098644`) and pilot T2D wound healing (`PMID:35113805`), but null on osteocalcin (`PMID:35275196`) and tested in NASH (`PMID:35014156`).
- **ABT-384 (`CHEMBL4297256`)**: adamantyl-amide benchmark; ≥2 mg QD achieved **≥88% peripheral inhibition** (`PMID:23982627`), yet **10–50 mg QD × 12 wk failed AD Phase 2 for futility** (`PMID:24418055`).
- **Emestedastat / Xanamem (`CHEMBL6068050`)**: brain-penetrant PET-guided 5–20 mg QD (`PMID:39748632`); mixed/negative AD cognitive reviews (`PMID:39941125`).
- **Class biology risk:** Three distinct HSD11B1 inhibitors displayed **adipose tachyphylaxis**; pseudo-irreversible **clofutriben** overcame it (`PMID:41240060`) — underscoring that **short `t1/2` reversible pulse inhibition** (`OZ277`) is poorly aligned with chronic metabolic/geroprotective HSD11B1 pharmacology (with narrow possible niche in short-term topical/dermal wound healing, which is unvalidated).

---

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Potency / Novelty** | Zero wet-lab `HSD11B1` IC50/Ki; `TYR183` H-bond absent in pose (MD RMSD 2.595 Å) | **HIGH** | `CHEMBL4235` (0/4,929); `UniProt:P28845` |
| **Isoform Selectivity** | Zero `HSD11B2` counter-screen data (hypertension/hypokalemia liability) | **HIGH** | `UniProt:P80365` |
| **PK / Free Exposure** | `t1/2` 2–4 h, `fu`=0.07, `Cmax,u` 5.8–10.9 nM, `Cmin,24h,u` <0.3 nM; needs `IC50 ≤0.7 nM` for 80% `Cavg` occ. | **CRITICAL** | `PMID:24242999`; Synriam PI |
| **Chemical / Redox Liability** | 1,2,4-trioxolane cleaves with Fe(II)/heme (83% in 30 s, 10 µM) → C-radicals; ER-lumen heme proximity | **CRITICAL** | `CHEMBL1263964`, `PMID:20028825`, `PMID:21888440` |
| **Chronic Safety / Repro** | Rat embryotoxicity/VSD at 90 mg/kg/d (NOEL 25); no chronic (>7 d human) tox; no FDA/EMA label | **HIGH** | Synriam PI (NAFDAC/PPB) |
| **Acute Safety / Genotox** | Tolerated ≤600 mg SD / 200 mg QD×7d; Ames/MN neg; CYP 3A4/2C9/2D6 >50 µM; oxyHb stable | **LOW–MOD** | `PMID:24242999`, `PMID:19487440`, `CHEMBL570680` |
| **Cardiovascular (hERG/QT)** | Low intrinsic liability vs. piperaquine driver, but no public quantitative hERG `IC50` | **MODERATE** | Synriam PI (piperaquine confounder) |
| **Clinical Target Risk / CNS** | ABT-384 futile in AD; adipose tachyphylaxis across 3 classes; unknown `Kp,uu,brain` | **HIGH** | `PMID:24418055`, `PMID:41240060` |
| **IP / Formulation / FTO** | `US6486199` expired (2021); oral sol. 433 µM; no formulation fix rescues intrinsic `t1/2` & peroxide | **LOW** | `CHEMBL4040250`; patent status |

---

## 6. Formulation Workarounds & Actionable Red-Team Exit Path

Extended-release oral matrices cannot solve the core peroxide liability and would require high daily mass loading given rapid metabolic clearance (`CL_plasma` 141 mL/min/kg in rat, CYP3A4 adamantane hydroxylation). **Topical dermal formulation** (for diabetic/aging wound healing, cf. `AZD4017` `PMID:35113805`) partially mitigates systemic exposure/embryotoxicity, but still cannot beat non-peroxide competitors.

**Recommended Decision:** Maintain `DOWNGRADE_RISK` on `OZ277` for direct repurposing. **Only** if portfolio budget permits an ultra-low-cost scaffold-hopping experiment (<$5k):
1. Run 8-point biochemical **`hHSD11B1` & `hHSD11B2` IC50** on **both `OZ277` and peroxide-free `carbaOZ277`** (`PMID:20028825`).
2. **Go criterion:** `carbaOZ277` `hHSD11B1 IC50 ≤ 100 nM` AND `>100×` selectivity over `hHSD11B2` → spin out as a **clean non-peroxide adamantane lead-optimization series** (leveraging expired `US6486199` SAR space).
3. **Kill criterion:** `carbaOZ277` inactive (`>1 µM`) OR `OZ277` `IC50 > 10 nM` (or HLM-unstable ± NADPH) → permanently archive `hsd11b1_CHEMBL404431`.