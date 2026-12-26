<!-- task_key=deep_red_team:cd38_CD38_W3_02:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Tier 6): `CD38_W3_02` (`cd38_CD38_W3_02`, Round 3)

**Verdict:** `DOWNGRADE_RISK` (from `PROMISING_NOVEL`)  
**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, `CHEMBL4660`, `UniProt: P28907`; murine ortholog `CHEMBL3425388`)  
**Candidate:** `CD38_W3_02` — 4-{[(1*r*,4*r*)-4-(2-methoxyethoxy)cyclohexyl]amino}-8-methyl-6-(1,3-thiazol-5-yl)phthalazin-1(2*H*)-one  
**SMILES:** `COCCO[C@H]1CC[C@H](Nc2n[nH]c(=O)c3c(C)cc(-c4cncs4)cc23)CC1`  
**Verified Composition & PhysChem:** Formula `C21H26N4O3S`, MW `414.52 Da`, HBD `2`, Lipinski N+O `7`, RotBonds `7`, Rings `4` (3 aromatic), `QED 0.5727`, prior `cLogP 3.74`, Ertl `TPSA 89.13 Å²` (+12.89 Å² vs `CHEMBL3426033`'s ChEMBL-verified `76.24 Å²` from `=N3-` ring nitrogen; cross-checked against `CHEMBL3426059`, `65.38 + 12.89 = 78.27 Å²`).

---

## 1. Executive Summary

`CD38_W3_02` is a genuinely **novel phthalazin-1(2*H*)-one scaffold-hop** of the quinolin-2(1*H*)-one CD38 series (`0` exact ChEMBL hits, `0` ChEMBL hits at Tanimoto ≥ 0.70; max Tanimoto `0.662` to `CHEMBL3426033`), with **no confirmed exact-compound patent block** in Google Patents, WIPO, USPTO, EPO, or ChEMBL patent corpora. However, a **mechanistic, SAR, off-target, and translational audit requires downgrading from `PROMISING_NOVEL` to `DOWNGRADE_RISK`** due to six verified liabilities:

1. **Prior-round comparator error (`CHEMBL3426033` ≠ `78c`) & pose discrepancy**: `prior_reason` cited `cLogP 4.35` for "78c", which actually matches `CHEMBL3426033` (N1-H, C8-Me, `IC50 3.9 nM`), **not** `78c` (`CHEMBL3426034`, `CAS 1700637-55-3`, N1-Me, C8-H, `ALogP 4.05`, `IC50 7.3 nM`, `Ki 0.3 nM`). Consensus docking also omitted catalytic `GLU226` while Boltz-2 centered on `GLU226` (2.16 Å).
2. **Empirical `C3-H → =N3-` SAR & permeability cliff**: Exact matched molecular pair `CHEMBL3426034 → CHEMBL3426059` in Haffner et al. (`PMID:25828863`) suffers an **8.8× loss in hCD38 potency** (`7.3 → 64.0 nM`), **4.2× loss in mCD38** (`1.9 → 8.0 nM`), and **5.4× drop in MDCK permeability** (`162 → 30 nm/s`).
3. **Lactam inversion (`C2=O → C1=O`) & `C8-Me` peri-clash**: Moving the carbonyl adjacent to `C8-Me` introduces rigid 1,5-`O···CH3` steric/electrostatic repulsion absent in `78c` and `CHEMBL3426033`.
4. **Unmodeled covalent base-exchange mechanism (`PDB:8D0M`)**: Static docking, Boltz-2, and 5 ns explicit-water MD cannot capture CD38's uncompetitive `78c–ADPR` adduct formation via the 1,3-thiazol-5-yl nitrogen.
5. **Privileged-scaffold off-target liability (`PRMT5` + `PARP1/2`)**: ChEMBL reveals 34 bioactivity records for `8-methyl-phthalazin-1(2H)-one` analogs against **human `PRMT5` (down to `IC50 5.0 nM`, `PMID:35926325`)**, alongside the canonical **PARP1/2** phthalazinone pharmacophore (olaparib class; MDS/AML and DILI warnings).
6. **Zero experimental ADME/PK/tox data & chronic CD38 class risks**: No AMES, hERG, DILI, CYP, PPB, or MDCK measurements exist; chronic systemic CD38 blockade carries infection, plasma-cell/humoral, Treg/autoimmunity, insulin-secretion, and neuroendocrine (oxytocin) monitoring liabilities.

*(Database caveat: PubChem API returned HTTP 429 during live re-check; local RDKit is unavailable, so PAINS/Brenk checks were performed manually and atom/TPSA counts computed algebraically. Pre-fetched PubMed novelty/PK arrays were empty; live EuropePMC, ChEMBL, RCSB PDB, ClinicalTrials.gov, and Google Patents searches supplied all verified citations below.)*

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

Exact searches across Google Patents, EuropePMC (`"phthalazin-1(2H)-one" AND CD38`: `0` exact hits; broad phthalazinone+CD38: `1` PubMed hit `PMID:37365284`, unrelated olaparib+durvalumab combo), and ChEMBL patent docs identify **no direct phthalazin-1(2*H*)-one CD38 inhibitor claims**. However, major active portfolios occupy adjacent chemical space and **method-of-use** territory (requiring formal patent-counsel Markush claim construction):

| Patent Family / Publication | Assignee (Priority / Year) | Core Claimed Scaffold | Overlap vs `CD38_W3_02` | FTO Risk |
| :--- | :--- | :--- | :--- | :--- |
| `WO2016087975A1` / `US9840496B2` / `EP3227275B1` / `CA2969178A1` | GlaxoSmithKline (priority Dec 3, 2014) | Claim 1 (Formula I): **5-(1*H*-imidazol-1-yl)-1*H*-indole-7-carboxamides** (also linked in literature to GSK CD38 series incl. 78c, `CAS 1700637-55-3`) | Distinct core from phthalazin-1(2*H*)-one; **risk lies in method-of-use claims** (NAD⁺ elevation, metabolic/aging diseases) & any continuation/divisionals | **Moderate** (counsel review required) |
| `US11535621B2` (`CHEMBL5729506`, n=867 cpds) | Ribon Therapeutics (2022) | **Heterobicyclic amides** (pyrrolo[3,2-*d*]pyrimidines, pyrazolopyrimidines); no `phthalazin`/`diazin` core in main claims | Closest analogs in ChEMBL: `CHEMBL5832957` (`51.3%`) & `CHEMBL5905377` (`50.6%`), both `IC50 550 nM` | **Low–Moderate** |
| `WO2021087087A1` | Mitobridge / Astellas (2021) | **MK-0159** pyrrolopyridine/indole-7-carboxamide series (`PMID:35762533`, `CHEMBL5143723`) | Shares *trans*-4-(2-methoxyethoxy)cyclohexyl tail + 5-thiazolyl analog `CHEMBL5172217` (`IC50 13 nM`) | **Low** (core distinct; watch tail/use claims) |
| `WO2022228496A1` | Nanjing Immunophage (2022) | **IPG8294** (`CHEMBL5403262`, `IC50 11 nM`, `PMID:37696000`) heteroaryl-amide pyrimidine series | Shares `COCCO-` motif (`COCCOc1ncc(...)`), distinct monocyclic/bicyclic core | **Low** |
| `WO2004080976` / `WO2002036576` | KuDOS / AstraZeneca | **Phthalazin-1(2*H*)-one** PARP inhibitors (olaparib) | Same bicyclic core, different target/indication (PARP1/2 vs CD38); expired/expiring composition patents | **Low** (prior art for scaffold/off-target) |
| Recent 2025–2026 art (`PMID:42866454`, `42033923`, `40100796`) | Undisclosed / Roche (SARM1) | Tricyclic CNS-penetrant ADPR-adduct CD38 inhibitors (2026) & SARM1 base-exchange inhibitors (2025) | Competitive novelty threat: rigidified imidazole-warhead tricyclics may outperform neutral phthalazinones on CNS Kp,uu | **Moderate** (competitive / unpublished WO filings) |

**FTO Conclusion:** Not `PATENT_BLOCK` on publicly verified claims, because no direct `4-aminophthalazin-1(2H)-one` CD38 composition claim was retrieved. Nevertheless, formal IP clearance **must** check: (i) national-phase continuations of `WO2016087975` and unpublished 2024–2026 filings around `PMID:42866454`; and (ii) freedom-to-operate under CD38 enzymatic-inhibition **method-of-use** claims for aging/metabolic/myopathy indications.

---

## 3. ChEMBL Close-Analog SAR, Selectivity & Mechanism Audit

Live ChEMBL similarity search on `CD38_W3_02` yielded **`0` hits at ≥ 0.70 Tanimoto** and **`12` hits at ≥ 0.50 Tanimoto**:

| ID (`CHEMBL`) | Tanimoto | Core / Substituent Change vs `CD38_W3_02` | MW / ALogP / TPSA (Å²) | hCD38 `IC50` (`Ki`) | mCD38 `IC50` | MDCK (nm/s) / Sol (µM) | Key Red-Team Takeaway |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CD38_W3_02`** | **1.000** | **Phthalazin-1(2*H*)-one, N2-H, C8-Me** | **414.52 / 3.74* / 89.13*** | *~31 nM (Boltz-2)* | *ND* | *ND / ND* | Peri `C1=O···C8-Me` clash; +12.9 Å² TPSA |
| `CHEMBL3426033` | **0.662** | Quinolin-2(1*H*)-one, N1-H, C8-Me | 413.54 / 4.35 / 76.24 | **3.9 nM** (ND) | **0.62 nM** | ND / ND | **True nearest analog** (mis-labeled "78c" in round 2) |
| `CHEMBL3426035` | 0.630 | Quinolin-2(1*H*)-one, N1-Me, C8-Me | 427.57 / 4.36 / 65.38 | 10.0 nM (0.7 nM) | 1.6 nM | 195 / ≥323 | Mouse `CL 8.9 mL/min/kg`, `Vdss 0.32 L/kg`, `F 46%` |
| `CHEMBL3426032` | 0.597 | Quinolin-2(1*H*)-one, N1-H, C8-H | 399.52 / 4.04 / 76.24 | 6.0 nM (ND) | 1.3 nM | 52 / 39 | Des-Me drops MDCK 3–4× & solubility vs N1-Me |
| `CHEMBL3426059` | **0.595** | **Quinazolin-2(1*H*)-one, N1-Me, C8-H (`=N3-`)** | 414.53 / 3.44 / 78.27 | **64.0 nM** (ND) | **8.0 nM** | **30** / ≥429 | **Exact `C3-H→N3` swap: 8.8× potency loss, 5.4× MDCK loss** |
| `CHEMBL3426034` (**78c**) | 0.560 | Quinolin-2(1*H*)-one, N1-Me, C8-H | 413.54 / 4.05 / 65.38 | **7.3 nM (0.3 nM)** | **1.9 nM** | **162** / ≥364 | True `78c` (`CAS 1700637-55-3`); `F 87%`, `t1/2 3.5 h PO` |
| `CHEMBL5207157` | 0.519 | Indole-7-carboxamide (*trans*-Cy) | 399.52 / 4.00 / 76.24 | 54.0 nM | ND | ND / ND | MK-0159 series; *cis* `CHEMBL5202189` `>100,000 nM` (**>1,850×**) |
| `CHEMBL5832957` | 0.513 | 2-Me-indole-7-carboxamide | 413.54 / 4.30 / ND | 550 nM | ND | ND / ND | `US-11535621-B2` (`CHEMBL5729506`) |

*\*`cLogP` from prior round; Ertl `TPSA` calculated analytically and verified against ChEMBL values.*

**Critical Mechanistic Caveat (`PDB:8D0M`):** Crystal structure `8D0M` (2.04 Å, 2022) proves that `78c` does not act solely by passive competitive occlusion — CD38 traps it as a **covalent `78c–ADPR` adduct** via nucleophilic base-exchange on the **1,3-thiazol-5-yl nitrogen**. Confirming this extreme electronic/geometric sensitivity, `CHEMBL5172217` (5-thiazolyl, `IC50 13 nM`) loses **`>7,690×` activity** upon thiazole regioisomerization (`CHEMBL5180642`, `IC50 >100,000 nM`). Consequently, **Boltz-2 (~31 nM) and 5 ns explicit-water MD cannot validate `CD38_W3_02`'s catalytic adduct efficiency**. Also note **stereochemical criticality**: synthesizing the *cis* diastereomer instead of *trans* (`1r,4r`) risks a `>1,800×` potency collapse (`CHEMBL5207157` vs `CHEMBL5202189`).

**Off-Target & Structural-Alert Audit:**
- **`PRMT5 / PRMT5–MEP50` (HIGH counter-screen priority):** Substructure search of the `8-methyl-phthalazin-1(2H)-one` core (`n = 37` ChEMBL molecules) returned **34/86 records on human PRMT5** (`CHEMBL1795116`, `CHEMBL3137261`), reaching single-digit nanomolar potency (`CHEMBL5176033`: `IC50 5.0 nM`; `CHEMBL5202238`: `17.0 nM`; `CHEMBL5171134`: `25.0 nM`; `PMID:35926325`; `CHEMBL6008316`: `107.0 nM`). Although those inhibitors carry C4-`CH2NH2` rather than C4-NH-cyclohexyl, `PRMT5` inhibition drives dose-limiting myelosuppression and **must be counter-screened** before chronic aging progression.
- **`PARP1/2` & `TNKS1/2`:** Unsubstituted phthalazin-1(2*H*)-one is the canonical nicotinamide-mimetic PARP1/2 anchor (**olaparib / Lynparza**). Encouragingly, `8-Me-phthalazin-1(2H)-one` shows **`0` hits against `PARP1` (`CHEMBL3105`)** in ChEMBL (likely due to `C8-Me` clash near the catalytic glycine). Still, **FDA label warnings for olaparib** include **MDS/AML (~1.2%, mostly fatal; Sec. 5.1)** and **DILI/hepatotoxicity (Sec. 5.4)** — making PARP1/2/TNKS1/2 selectivity (`≥1,000×`) mandatory.
- **Other NADases / Epigenetic Targets:** `KAT2B` (`CHEMBL5500`) hits are weak (`CHEMBL5768092`, `IC50 >5,000 nM`). Screen **`CD157/BST1`**, **`SARM1`** (base-exchange NADase, `PMID:40100796`), and **`SIRT1–7`**.
- **PAINS / Reactive Metabolites / Assay Interference:** No classic PAINS core (quinone, catechol, rhodanine, Michael acceptor). The ring `C(=O)-NH-N=C` is an aromaticized **cyclic diazinone**, distinct from mutagenic free hydrazines (e.g., hydralazine), yet ring-cleavage metabolites require empirical testing. The **unsubstituted C2/C4 1,3-thiazol-5-yl ring** carries documented minor CYP-mediated epoxidation/S-oxidation/TDI risk — requiring **human/mouse hepatocyte GSH trapping** and **CYP3A4 TDI** assays. Use **orthogonal LC-MS/MS NAD⁺ hydrolysis** (not solely fluorogenic `ε-NAD⁺`) to exclude optical quenching/aggregation interference.

---

## 4. PK, Unbound `Cmax` Margin, Toxicity & Clinical Landscape

**Clinical Translation Gap:** Live ClinicalTrials.gov queries returned **`0` trials** for `78c`, `MK-0159`, `IPG8294`, or small-molecule CD38 inhibitors in aging (`NCT04070378` is Phase 2 **daratumumab** biologic in AD, completed; `NCT04220658` is suspended biomarker). Sponsor reports cite a completed Phase 1 SAD/MAD trial for **IPG8294 (`CTR20252251`, non-CT.gov)** with no adverse events > Grade 2; **no small-molecule CD38 inhibitor has FDA/EMA approval**. Benchmarks **MK-0159** (`PMID:35762533`: `F ≈ 100%`, Ames negative across 5 strains, no major CYP inhibition, `hERG IC50 >10 µM`) and **IPG8294** (`PMID:37696000`: `hERG IC50 >10 µM`, clean CYP/SafetyScreen) set a high preclinical safety bar.

**Quantitative Unbound Exposure Math (`Cmax,u` vs Potency):**
Benchmark **`78c` (`CHEMBL3426034`)** in mouse (`PMID:25828863`, `PMID:29719225`, `PMID:30635470`):
- **IV (2 mg/kg):** `CL = 21.0 mL/min/kg`, `Vdss = 1.3 L/kg`, `t1/2 = 5.3 h`, `Cmax = 7,206 nM`.
- **PO (30 mg/kg; 2% DMSO:5% Solutol:93% 20% SBE-CD pH 3.0):** `F = 87.0%`, `t1/2 = 3.5 h`, `Cmax,total = 26,116 nM` (`10.8 µg/mL`), elevating DIO liver NAD⁺ **2.46–5.36×** and gastrocnemius **1.21–1.41×**.
- **PPB / Free Fraction:** At `ChromLogD 3.22`, `78c` is **`≥95%` bound** (`f_u ≤ 0.05`, `PMID:30635470`), yielding:

```text
78c (30 mg/kg PO):   Cmax,u <= 26,116 nM × 0.05 = 1,306 nM (1.31 µM)
  • Cmax,u / hCD38 IC50 (7.3 nM)  <= 179×     • Cmax,u / hCD38 Ki (0.3 nM) <= 4,353×
  • Cmax,u / mCD38 IC50 (1.9 nM)  <= 687×     • Note: hERG > 30 µM needed for >=23× margin at peak

CD38_W3_02 (stress-test scenario if matching N3 MMP drop [IC50 ~34–64 nM] & reduced F [20–40%]):
  • Scenario A (same PK, potency 64 nM): Cmax,u 1,306 / 64 nM = 20× IC50  (margin compressed ~9×)
  • Scenario B (F halved, MDCK 30 nm/s -> Cmax,u ~300–600 nM):  5–18× IC50 (poor for chronic BID/QD)
```

**Liability & De-Risking Summary Table:**

| Risk Domain | Observed Signal / Evidence | Risk Level | Mandatory Gate Assay (Go/No-Go) |
| :--- | :--- | :---: | :--- |
| **FTO / Patents** | `0` exact phthalazinone CD38 hits; `WO2016087975`, `US11535621B2`, `WO2021087087A1`, `WO2022228496A1` distinct cores | **Low–Mod** | Legal Markush & method-of-use FTO opinion |
| **SAR / Mechanism** | `C3-H→N3` `-8.8×` potency; `C1=O/C8-Me` clash; `PDB:8D0M` covalent ADPR adduct unmodeled | **High** | Human/mouse CD38 `IC50`, `Ki`, & LC-MS ADPR-adduct check (**Go: hCD38 `IC50 ≤ 15 nM`**) |
| **Permeability / PK** | `TPSA +12.9 Å²`; MMP `MDCK 162→30 nm/s`; zero ADME data; vehicle-dependent solubility in 78c | **High** | `MDCK-MDR1` ER, KinSol pH 7.4, PPB `f_u`, mouse PK (IV/PO) (**Go: `F ≥ 40%`, `ER ≤ 3`**) |
| **Off-Target Selectivity** | `8-Me-phthalazinone` hits `PRMT5` at `5–25 nM`; olaparib class = PARP1/2 (`MDS/AML`, `DILI`) | **High** | `PRMT5`, `PARP1/2`, `TNKS1/2`, `CD157`, `SARM1`, `SIRT1` (**Go: `≥ 500–1,000×` selectivity**) |
| **AMES / Genotox** | Cyclic diazinone + 5-thiazolyl; no experimental Ames/MNT data | **Moderate** | 5-strain Ames (±S9) + in vitro micronucleus (**Go: negative**) |
| **hERG / QT** | Neutral weak base (low amine hERG risk vs basic drugs), but lipophilic flat aryl (`cLogP 3.74`) | **Moderate** | Automated/manual patch-clamp hERG (**Go: `IC50 ≥ 30 µM`**, `≥100×` therapeutic `Cmax,u`) |
| **DILI / Reactive Metab.** | Unsubstituted 1,3-thiazol-5-yl + olaparib scaffold DILI class warning | **Moderate** | CYP1A2/2C9/2C19/2D6/3A4 + TDI + GSH trapping + HepG2/PHH (**Go: no TDI/GSH adducts**) |
| **On-Target Chronic Safety** | CD38 KO/Ab risks: infections/plasma-cell drop, Treg/autoimmunity, β-cell GSIS, oxytocin/social effects | **Mod–High** | **Pulse/intermittent dosing** vs chronic low-dose PK/PD; glucose/IgG/immune phenotyping |

---

## 5. Verdict Rationale & Experimental Priority

**Why `DOWNGRADE_RISK` (neither `CONFIRMED` nor `PATENT_BLOCK`):** Public FTO appears clear on the exact bicyclic core, making `CD38_W3_02` a valid medicinal-chemistry **hypothesis**, but advancing it as `PROMISING_NOVEL` overstates computational readiness. Its scaffold swap directly violates an empirical Haffner 2015 SAR cliff (`C3-H→N3`), introduces a `C1=O`/`C8-Me` peri-clash, risks uncoupling the `8D0M` base-exchange adduct mechanism, sits inside a **5–25 nM `PRMT5` privileged motif**, and lacks all ADME/PK/tox evidence. **Recommended path:** (1) Synthesize `trans-CD38_W3_02` *and* the `des-C8-Me` matched pair (relieving peri-clash) alongside `78c` control; (2) run h/mCD38 NADase + LC-MS ADPR-adduct assay; (3) immediately gate on `PRMT5`/`PARP1/2`/`TNKS1`/`SARM1` selectivity, `MDCK-MDR1`, `CYP3A4 TDI`/GSH, `Ames`, and `hERG`; and (4) prioritize **intermittent/pulse dosing** rather than continuous high-trough systemic exposure for aging indications.