<!-- task_key=deep_red_team:15pgdh_CHEMBL119639:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL119639` (Round 2)

**Verdict: `DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`, UniProt `P15428`, PDB `9PFM`, 1.88 Å)  
**Candidate:** `CHEMBL119639` | BindingDB: `BDBM50283430` | InChIKey: `JWACZJYBPSHELR-SFTDATJTSA-N`  
**SMILES:** `c1ccc(C(CCNC2=N[C@H]3CCCC[C@@H]3N2)c2ccccc2)cc1`  
**Formula / Properties (ChEMBL):** `C22H27N3`, MW `333.48 Da`, ALogP `4.07`, TPSA `36.42 Å²`, HBD `2`, HBA `3`, RotB `5`, aromatic rings `2`, heavy atoms `25`, QED `0.87` (`0.8652` in task), Ro5 violations `0`, Max Phase `None` (Catalog / pre-clinical legacy compound).  
**In Silico Baseline:** Consensus `-11.29 kcal/mol` (`-11.926 kcal/mol` on `9PFM`), MD `STABLE_BINDER` (`RMSD 1.573 Å` mean; `1.750 Å` prior run), MM interaction `-37.62 kcal/mol`, `max_tanimoto = 0.1644` vs known 15-PGDH ligands.  
**Data Coverage Caveats:** PubChem PUG-REST and NCBI E-utilities returned HTTP 429; EuropePMC, ChEMBL v35+ API, RCSB PDB, and ClinicalTrials.gov v2 were queried directly. **0 clinical trials** and **0 experimental 15-PGDH records** exist for `CHEMBL119639` (among 26,086 ChEMBL records on `CHEMBL1293255`).

---

## 1. Executive Red-Team Findings

Round 1 endorsed `CHEMBL119639` as a novel *"benzimidazole-imine"* outside the NMDA series. Primary-source audit **refutes that chemical classification and uncovers four major liabilities**:

1. **Structural Misclassification:** `CHEMBL119639` is **not** an aromatic benzimidazole-imine. It is `(3,3-diphenylpropyl)-(3aS,7aS)-3a,4,5,6,7,7a-hexahydro-1H-benzoimidazol-2-yl-amine` — a **saturated trans-cyclohexane-fused cyclic guanidine** (2-amino-2-imidazoline analog; class `pKa ≈ 11–13`, fully protonated **monocation at pH 7.4**) linked to a **3,3-diphenylpropyl** tail.
2. **Hidden Primary Target (`CHEMBL612545` Resolved):** The pre-fetched *"Unchecked"* record (`Kd = 131.83 nM`, `pChEMBL = 6.88`) is assay `CHEMBL700066` from **Kane et al., *Bioorg Med Chem Lett* 1994; 4(2):351–354** (`CHEMBL1159134`, DOI `10.1016/S0960-894X(01)80143-8`, *"Heterocyclic guanidines as calcium antagonists"*): **functional L-type Ca²⁺ channel blockade** in K⁺-depolarized guinea pig ileum strips — only **3.2× weaker than diltiazem** (`CHEMBL23`, `Kd = 41.69 nM`) in the same assay.
3. **Withdrawn-Drug hERG / TdP Pharmacophore:** The protonated lipophilic **3,3-diphenylpropylamine** chemotype maps directly to **prenylamine** (`CHEMBL24072`, `hERG IC50 = 65.0 nM`, **withdrawn worldwide 1989** for polymorphic VT/death) and **terodiline** (`CHEMBL363295`, `hERG IC50 = 500.0 nM`, **withdrawn worldwide 1991** for VT/heart block/bradycardia). No hERG, QT, AMES, DILI, or PK data exist for `CHEMBL119639`.
4. **Docking / Ionization Blind-Spot on `9PFM` & Active Indication FTO:** While docked contacts overlap 9/10 residues of co-crystal ligand `SWL` (`C19H23N5OS3`, MW `433.614`, `PMID:40864846`), `CHEMBL119639` **misses catalytic `SER138_A` and `TYR151_A`** and places a cationic guanidine near the positively charged **`NAD⁺` nicotinamide pyridinium** (`N1N`). Composition-of-matter is **expired/public domain** (1990 priority), but **active 15-PGDH method-of-use patents** (`WO2020252146A1`, `US20240100027A1`) require legal FTO clearance.

---

## 2. FTO, Patent & Prior-Art Landscape

| Patent / Publication | Assignee / Authors | Priority / Year | Scope & Legal Status (2026) | FTO Impact on `CHEMBL119639` |
| :--- | :--- | :--- | :--- | :--- |
| **`US5106845`** / **`EP0389765`** / **`CA2009542C`** / **`CN1044813A`** | Merrell Dow Pharmaceuticals (Carr, Cheng, Kane) | US prio `1990-01-10`; pub `1990–1992` | Cyclic guanidines (2-amino-1,3-diazaheterocycles + diphenylalkylamino linkers) as calcium antagonists. **EXPIRED** (>35 yrs post-priority). | **No CoM block** (public domain), **but destroys NCE patentability** of `CHEMBL119639` itself. |
| **`CHEMBL1159134`** (DOI `10.1016/S0960-894X(01)80143-8`) | Kane, Carr, Cheng, Dudley, Rampe, Staeger | *BMCL* `1994` | Explicit prior art disclosing `CHEMBL119639` (`Kd = 131.83 nM`) and 19 analogs as smooth-muscle Ca²⁺ antagonists. | Prior art precludes composition-of-matter claims; mandates use-patent or novel-analog strategy. |
| **`US9790233B2`** / **`WO2013158649A1`** | Case Western / Markowitz lineage | ~`2013` (grant `2017`) | Modulating 15-PGDH activity (SW033291 / thieno[2,3-b]pyridine & heterocyclic scaffolds) for tissue repair (`PMID:26068857`). **ACTIVE** (~`2033`). | **Low CoM overlap** (`max_tanimoto = 0.1644`), **moderate** broad method-claim monitoring. |
| **`WO2020252146A1`** / **`KR20220019760A`** | Stanford / Blau lineage | ~`2020` | Methods of rejuvenating aged tissue / treating sarcopenia & muscle atrophy by inhibiting 15-PGDH (`PMID:33303683`). **ACTIVE** (~`2040`). | **HIGH method-of-use FTO friction** for systemic sarcopenia/aging claims (counsel claim review required). |
| **`US20240100027A1`** | Osteoarthritis / joint filings | Pub `2024` | 15-PGDH inhibition to improve joint structure/function (`PMID:41308124`). **PENDING/ACTIVE**. | **HIGH method-of-use risk** if pivoting to osteoarthritis/cartilage. |
| **Clinical frontrunner `MF-300`** | Epirium Bio | `NCT07613684` (`2024–2025`); `NCT07921420` (`2027`) | Oral 15-PGDH inhibitor completed Phase 1 (`n=100`, `2025-10-09`); Phase 2b planned in sarcopenia (`75/200 mg QD × 24 wk`, `n=225`). | Competitive bar: `MF-300` is clinical-stage and non-cardioactive. |

**FTO Conclusion:** Not a confirmed `PATENT_BLOCK` (expired Merrell Dow CoM; structurally orthogonal to `SW033291` chemotype), **but commercial viability is constrained by zero NCE exclusivity and active method-of-use patents covering 15-PGDH aging/joint indications.**

---

## 3. ChEMBL Close-Analog SAR, Selectivity & Assay-Interference Audit

### 3.1 `≥ 0.70` Tanimoto Analogs & `CHEMBL1159134` Calcium-Antagonist Series

ChEMBL similarity search returns **only 1 analog at ≥ 0.70 Tanimoto** (`CHEMBL117345`, `0.7805`), and **no other hits above 0.52**. All 20 non-reference analogs in `CHEMBL1159134` share potent functional Ca²⁺ antagonism (`Kd = 34.67–2,511.89 nM`) while remaining inactive in `[³H]nitrendipine` cardiac-membrane binding (`IC50 > 1,000 nM`, `CHEMBL654396`) — proving a **non-dihydropyridine (non-DHP) Ca²⁺ channel binding mode**:

| Compound | ChEMBL Sim. | Structural Motif | `CHEMBL700066` (Ileum Ca²⁺ `Kd`, nM) | `pChEMBL` | `CHEMBL654396` (`[³H]nitrendipine` `IC50`) |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **`CHEMBL119639`** | **1.000** | *trans*-Hexahydrobenzimidazol-2-amine + `-(CH2)2-CHPh2` | **131.83** | **6.88** | `> 1,000 nM` |
| **`CHEMBL117345`** | **0.7805** | *trans*-Hexahydrobenzimidazol-2-amine + `-CH2-CHPh2` | **141.25** | **6.85** | `> 1,000 nM` |
| `CHEMBL118642` | 0.5106 | Tetrahydropyrimidin-2-amine + `-(CH2)2-CHPh2` | 34.67 | 7.46 | `> 1,000 nM` |
| `CHEMBL117984` | `<0.50` | 8-Membered cyclic guanidine + `-(CH2)2-CHPh2` | 37.15 | 7.43 | `> 1,000 nM` |
| `CHEMBL120011` | `<0.50` | Benzazepino-guanidine + `-(CH2)2-CHPh2` | 50.12 | 7.30 | `> 1,000 nM` |
| `CHEMBL431669` | 0.5000 | 2-Aminoimidazoline + `-(CH2)2-CHPh2` | 57.54 | 7.24 | `> 1,000 nM` |
| `CHEMBL119434` | 0.5000 | 7-Membered cyclic guanidine + `-(CH2)2-CHPh2` | 239.88 | 6.62 | `> 1,000 nM` |
| **`CHEMBL23` (Diltiazem)** | ref | Benzothiazepine positive control (same paper) | **41.69** | **7.38** | `> 1,000 nM` |

**SAR Takeaway:** Shortening (`CHEMBL117345`, `141.25 nM`) or modifying the ring (`34.67–57.54 nM`) retains nanomolar smooth-muscle Ca²⁺ blockade — meaning medicinal-chemistry pruning of `Ca²⁺` antagonism while preserving putative 15-PGDH binding is **non-trivial**. Note also the presence of co-author **D. Rampe** on `CHEMBL1159134` (no hERG values were disclosed in this 1994 paper).

### 3.2 Structural Alerts, Substructure Promiscuity & Assay Interference

- **Classic PAINS:** Absent (no quinones, rhodanines, Michael acceptors, catechols, or hydrazones).
- **Substructure Promiscuity (2-amino-hexahydrobenzimidazole, 21 ChEMBL hits):** The acyl analog **`CHEMBL1556966`** (`0.5208` Tanimoto, `O=C(NC1=NC2CCCCC2N1)c1ccccc1`) is a **PubChem qHTS frequent hitter** active across 10+ unrelated targets: `ROR-gamma` (`31.6 nM`), `miRNA-21` (`184.9 nM`), `Rab-9A` (`316.2 nM`), `NPC1` (`398.1 nM`), `Plasmodium` (`1,041.8 nM`), `luciferase` (`1,510.1 nM` / `11,220.2 nM`), `ATAD5` (`1,636.0 nM`), `Nrf2` (`1,835.6 nM`), and `p53` (`2,511.9 nM`). Although `CHEMBL119639` lacks the benzoyl group, **orthogonal non-fluorescence validation (SPR/ITC or LC-MS PGE₂ turnover)** and **0.01% Triton X-100 aggregation control** are mandatory (15-PGDH assays often couple NAD⁺/NADH fluorescence).
- **α₂-Adrenergic / Imidazoline Liability:** The cyclic guanidine / 2-aminoimidazoline substructure overlaps `CHEMBL74342` (α₁/α₂-adrenergic panel tested in 1995; α₁A `Ki = 14.1 µM`), requiring CNS/cardiovascular GPCR counter-screening (α₂A/B/C, imidazoline I₁/I₂, sigma₁/₂, M₁–M₅, NMDA).
- **Cationic Amphiphilic Drug (CAD) Flag:** Permanently protonated guanidine (`pKa ≈ 11–13`) + `ALogP = 4.07` + diphenyl tail predicts **phospholipidosis, lysosomal trapping, high Vss, CYP2D6 inhibition, and P-gp efflux liability**.

---

## 4. Safety, hERG/TdP Benchmarks & Free-Concentration (`Cmax,u`) Math

### 4.1 Diphenylpropylamine Class hERG / Withdrawal Precedent (`CHEMBL240`)

| Drug (`ChEMBL`) | MW / ALogP / TPSA | ChEMBL `hERG` (`CHEMBL240`) | `Cav1.2` (`CHEMBL3762` / `1940`) | Clinical / Withdrawal Status |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL119639`** | `333.48` / `4.07` / `36.42` | **NOT TESTED** | Ileum `Kd = 131.83 nM` | Catalog; **no PK/tox** |
| **Lidoflazine** (`CHEMBL92870`) | `491.63` / `5.75` / `35.58` | `IC50 = 15.85 nM` (`AC50 = 43.0 nM`) | — | Phase 2 (antianginal) |
| **Prenylamine** (`CHEMBL24072`) | `329.49` / `5.43` / `12.03` | **`IC50 = 65.0 nM`** (`PMID:21300721`) | `AC50 = 4,282 nM` / `47,000 nM` | **WITHDRAWN 1989** (TdP / death) |
| **Bepridil** (`CHEMBL1008`) | — | **`IC50 = 430–550 nM`** | `IC50 = 1,400 nM` (`CHEMBL1940`) | Phase 4 (proarrhythmic risk) |
| **Terodiline** (`CHEMBL363295`) | `281.44` / `4.99` / `12.03` | **`IC50 = 500.0 nM`** (`AC50 = 620 nM`, `PMID:15324906`; alt `5,754 nM`, `PMID:21185626`) | `AC50 > 30,000 nM` | **WITHDRAWN 1991** (VT / bradycardia / AV block) |
| **Fendiline** (`CHEMBL254832`) | `315.46` / `5.56` / `12.03` | `AC50 = 1,300 nM` | — | Phase 2 |
| **Diltiazem** (`CHEMBL23`, ref) | `414.53` / `3.37` / `59.08` | `IC50 = 17,300–17,378 nM` (`PMID:12190308`, `PMID:12873512`) | `IC50 = 54–100 nM` (`Ki = 280 nM`) | Approved (no TdP withdrawal) |

*Note:* Per Mirams et al. (`PMID:21300721`), concurrent L-type Ca²⁺ block can *partially* offset `I_Kr`/hERG-mediated TdP (explaining diltiazem's tolerability), **but prenylamine, terodiline, and bepridil prove diphenylpropylamine Ca²⁺ blockers still carry lethal QT/TdP risk.**

### 4.2 Explicit Free-Concentration (`Cmax,u`) Margin Analysis

**Verified Reference Benchmark — `SW033291` (`CHEMBL4061483`, `PMID:28398755`):**
- `15-PGDH IC50 = 2.2 nM`, `Ki = 0.1 nM` (enantiomer `CHEMBL4091103`: `IC50 = 1.5 nM`, mouse `T1/2 = 0.22 hr`).
- `Solubility = 0.3 µg/mL`, `Liver T1/2 = 1.38 hr`, `PPB = 99.98%` (`fu = 0.0002`), mouse `Cmax = 1,500 nM`.
- **`Cmax,u = 1,500 × 0.0002 = 0.30 nM`** → **`Cmax,u / Ki = 3.0×`** (`Cmax,u / IC50 = 0.14×`), illustrating that sustained in vivo 15-PGDH suppression requires **low-nM/sub-nM `Ki`**, not µM hits.

**Scenario Modeling for `CHEMBL119639` (no experimental PK or 15-PGDH `IC50` exists):**
- **Ca²⁺-channel occupancy formula:** `f_occ = Cmax,u / (Cmax,u + Kd)` with `Kd = 131.83 nM`:
  - At hypothetical `15-PGDH IC50 = 100 nM`, `Cmax,u = 100 nM` (`IC50`) → **`43.1%` smooth-muscle Ca²⁺ blockade**; `Cmax,u = 900 nM` (`IC90`) → **`87.2%` blockade** (`SI = 1.32×`, **zero window**).
  - At realistic unoptimized-hit `IC50 = 1,000 nM`, `Cmax,u = 1,000 nM` → **`88.4%` Ca²⁺ blockade** (`SI = 0.13×`).
  - To keep Ca²⁺ occupancy `< 10%` (`Cmax,u < 14.6 nM`), `CHEMBL119639` must achieve **`15-PGDH IC50 ≤ 1.6 nM`** (if `IC90` needed) or `≤ 14.6 nM` (if `IC50` suffices).
- **Redfern 30× hERG Margin (`PMID:12667944`):** Assuming a class-typical `hERG IC50` of `65–500 nM` (prenylamine–terodiline), safe **`Cmax,u` is capped at `2.2–16.7 nM`**. At presumed human `fu = 0.01–0.10` (`ALogP 4.07`), achieving `Cmax,u = 132 nM` requires total `Cmax = 1.32–13.2 µM` (`440–4,400 ng/mL`).

### 4.3 Structural Pose Sanity Check (`9PFM`) & On-Target Aging Safety

- **`9PFM` Contact Comparison (`< 4.5 Å` to `SWL`, `1.88 Å` X-ray, `PMID:40864846`):** `SWL` engages 20 residues including catalytic **`SER138_A (2.7 Å)`**, **`TYR151_A (2.9 Å)`**, and `GLN148_A (3.1 Å)`. `CHEMBL119639`'s docked residues overlap **9/10** with `SWL` (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A`, plus rim `ILE210_A`) and **3/10** with `NAD⁺` (`GLY184_A, ILE190_A, LEU191_A`), **but miss both `SER138_A` and `TYR151_A`**. Placing a **protonated guanidine** near the **cationic `NAD⁺` nicotinamide `N1N`** (`ILE190_A = 5.42 Å`, `GLY184_A = 5.88 Å`, `TYR151_A = 3.60 Å`) risks severe electrostatic repulsion if docking used a neutral protomer.
- **Chronic vs Pulse Dosing / On-Target Tumorigenesis:** `15-PGDH` (`HPGD`) is a validated **colon tumor suppressor** antagonizing COX-2/PGE₂ (`Myung et al., PNAS 2006`, `PMID:16880406`; `Backlund et al., JBC 2005`, `PMID:15542609`; `Pharmacol Ther 2025`, `PMID:39971253`). While `MF-300` targets chronic `24-wk` daily dosing in sarcopenia (`NCT07921420`), systemic **pro-proliferative PGE₂ elevation** + **unverified AMES/DILI/hERG + 132 nM Ca²⁺ blockade** makes `CHEMBL119639` **unsuitable for chronic elderly dosing**; pulse or local/topical regimens would still require clean ion-channel profiling.

---

## 5. Gatekeeping Counter-Screen & Experimental Go/No-Go Plan

Do **not** advance `CHEMBL119639` into in vivo studies until ALL Tier-1 wet-lab gates pass:
1. **Orthogonal 15-PGDH Enzymatic Assay** (human `P15428`, LC-MS PGE₂/15-keto-PGE₂ + 0.01% Triton X-100 + SPR/ITC, `SW033291` control): **Go `IC50 < 50 nM`** (otherwise terminate immediately).
2. **Ion-Channel Panel (manual patch-clamp):** **`hERG IC50 ≥ 10 µM`** (and `Cav1.2` / `Nav1.5` / `hERG` multi-channel balance; expect failure given `Kd = 131.83 nM` & class precedent).
3. **In Vitro Tox & Selectivity:** **AMES** (TA98/TA100 ±S9), **DILI** (hepatocyte cytotoxicity + BSEP + phospholipidosis), **GPCR safety panel** (α₁/α₂, I₁/I₂, M₁–M₅, σ₁/σ₂, NMDA), **CYP2D6/3A4 inhibition**, and **PPB/microsomal T1/2/Caco-2 (P-gp efflux)**.
4. **Legal Gate:** Prior to any commercialization, engage patent counsel on **`WO2020252146A1` / `US20240100027A1`** method-of-use claim scope.