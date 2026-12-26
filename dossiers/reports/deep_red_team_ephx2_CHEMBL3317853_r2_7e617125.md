<!-- task_key=deep_red_team:ephx2_CHEMBL3317853:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `ephx2_CHEMBL3317853` (Round 2)

**Verdict: `DOWNGRADE_RISK`** | **Target:** Soluble epoxide hydrolase (sEH / EPHX2, `CHEMBL2409`, UniProt `P34913`, 555 aa) | **Candidate:** `CHEMBL3317853` (`InChIKey: MZGFSZQYZLQRNF-UHFFFAOYSA-N`) | **SMILES:** `Cc1cccc(C(=O)Nc2cccc(NC(=O)c3ccc(C(F)(F)F)cc3)c2)c1`

> **Executive Assessment:** Contrary to Round 1 (`PROMISING_NOVEL`), `CHEMBL3317853` carries **critical unaddressed off-target, ADME/solubility, and latent genotoxicity liabilities**, while lacking any experimental EPHX2 potency (`0/319` *m*-phenylenediamine bis-benzamides tested against `CHEMBL2409`) or MD validation (`md_verdict: null`). Critically, it originates from the **ML365 (`CHEMBL1081188`) bis-amide TASK-1 (`KCNK3`) inhibitor campaign** (`PMID:25017033`), shows measurable parent TASK-1 inhibition (**20.2% at 3 µM**), and sits **one regioisomeric shift (*p*-CF₃ → *m*-CF₃, `CHEMBL3183773`, 84.6% Tanimoto)** from **9–10 nM TASK-1 blockade** — a direct chronic-dosing **pulmonary arterial hypertension (PAH)** liability (`PMID:23883380`). No direct blocking composition-of-matter patent was verified (`PATENT_BLOCK` not warranted), but adjacent `N-(3-benzamidophenyl)` filings (`WO2024009308A1` / `EP4551568A1`) and sEH method-of-use claims require FTO monitoring.

---

## 1. Identity, Physicochemistry & Scaffold Precedent

| Parameter | `CHEMBL3317853` | `EC5026` (`CHEMBL4752759`) | `GSK2256294` (`CHEMBL3818875`) | `TPPU` (`CHEMBL6146536`) | `AR9281` (`CHEMBL436774`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Role / Max Phase** | Catalog (unvalidated) | Ph1/2 (Recruiting) | Ph2 (Completed) | Tool standard | Ph2 (Completed) |
| **MW (g/mol)** | `398.38` | `405.39` | `447.47` | `359.35` | `319.45` |
| **Formula / Heavy Atoms** | `C22H17F3N2O2` / 29 | — | — | — | — |
| **ALogP (Δ vs `CHEMBL3317853`)** | **`5.52`** (Ro5 viol. = 1) | `3.88` (−1.64) | `3.40` (−2.12) | `3.11` (−2.41) | `2.27` (−3.25) |
| **PSA (Å²) / HBD / HBA / RotB** | `58.20` / 2 / 2 / 4 | `70.67` | `115.62` | `70.67` | `61.44` |
| **Aromatic Rings / Fsp³** | 3 / `0.091` (2/22 C) | — | — | — | — |
| **QED** | `0.608` | `0.73` | `0.62` | `0.87` | `0.82` |
| **Human EPHX2 Potency** | **Not tested** | `Ki <0.05 nM`; `IC50 0.4 nM` | `IC50 0.027–1.585 nM` | Sub-nM lit. | `IC50 7–57 nM` |
| **Docking / MD / Tanimoto** | `-11.13 kcal/mol` / `null` / `0.2881` | Clinical ref. | Clinical ref. | Ref. | Clinical ref. |

*Identifier verification note:* `prior_reason` cites PubChem `CID 49852187` and `KUC108593N`; PubChem returned `HTTP 429` in both pre-fetch and follow-up lookups, and EuropePMC/web returned 0 hits for `KUC108593N`, `CHEMBL3317853`, and `MZGFSZQYZLQRNF-UHFFFAOYSA-N`. ChEMBL independently confirms the structure and `InChIKey` (`MZGFSZQYZLQRNF-UHFFFAOYSA-N`).

**Zero EPHX2 scaffold precedent:** Across **5,243** `CHEMBL2409` activity records, **0 of 319** *m*-phenylenediamine bis-benzamides (`O=C(Nc1cccc(NC(=O)c2ccccc2)c1)c1ccccc1`) and **0 of 100** sampled `≥50%` Tanimoto analogs (of 314 total) carry any EPHX2 assay data. While non-urea amide sEH inhibitors exist (e.g., `GSK2256294` cyclohexanecarboxamide), this planar tri-aryl bis-anilide (`Fsp³ = 0.091`, `ALogP 5.52`) is untested and far more lipophilic (+1.64 to +3.25 log units) than validated sEH drugs.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

Searches across Google Patents/WIPO/USPTO/EPO identified **no exact patent claim naming `CHEMBL3317853` (`MZGFSZQYZLQRNF-UHFFFAOYSA-N`) or `N-(3-(3-methylbenzamido)phenyl)-4-(trifluoromethyl)benzamide`**. Core sEH composition-of-matter patents protect orthogonal chemotypes, whereas **method-of-use** and **adjacent bis-benzamide** filings pose secondary FTO watch-items:

| Patent / Publication | Assignee(s) | Subject Matter / Chemotype | FTO Relevance to `CHEMBL3317853` | Risk Level |
| :--- | :--- | :--- | :--- | :--- |
| `WO2015148954` / `US10377744` / `US11123311` / `US11723929` | EicOsis LLC / UC Regents | Acyl-piperidine ureas incl. `EC5026` (`BPN-19186`, Cmpd 26) | Orthogonal urea core; non-overlapping composition claims | Low (CoM) |
| `WO2009049154A1` | GlaxoSmithKline / SmithKline Beecham | Cyclohexanecarboxamide triazines incl. `GSK2256294` | Orthogonal mono-amide core; non-overlapping CoM | Low (CoM) |
| `US10813894` / `WO2016133788` | UC Regents / EicOsis LLC | Methods of inhibiting pain / inflammatory disorders via sEH inhibitors | Broad **method-of-use** claims if repositioned toward pain/neuroinflammation | Medium (MoU) |
| `WO2017160861A1` / `US10858338B2` | Academic/EicOsis-related | Dual sEH/FAAH inhibitors containing phenylene linkers | Markush scope audit required for any phenylene linker analogs | Low–Med |
| `WO2024009308A1` / `EP4551568A1` | Ramot (Tel Aviv Univ.) / Ichilov Tech | **TRPV2 channel blockers**: `N-(3-benzamidophenyl)` & CF₃/Me-benzamide series | Adjacent bis-benzamide genus (inflammation, CV, cancer); exact match unconfirmed | **Medium (Watch)** |
| `WO2017205684A1` / `CN113143900B` | Akarna Therapeutics / CN applicant | FXR combinations / inflammasome filings citing `ML365` | Prior art on `ML365` scaffold in metabolic/inflammatory disease | Low–Med |
| `US9884860B2` / `WO2018084221A1` | Sanofi / screening filing | Fused pyrroledicarboxamides for TASK-1; TASK assay methods citing `ML365` | Establishes prior art linking scaffold family to TASK-1 (`KCNK3`) | Low (CoM) |

**FTO Conclusion:** No confirmed composition-of-matter block for aging/EPHX2, hence **`DOWNGRADE_RISK`** (not `PATENT_BLOCK`). However, counsel should claim-chart `WO2024009308A1`/`EP4551568A1` and `US10813894` before chemistry investment, and novelty of *m*-phenylenediamine bis-benzamides is narrowed by `PMID:25017033`.

---

## 3. ChEMBL Close-Analog Selectivity (`≥70%` Tanimoto) & Substructure Liabilities

Querying ChEMBL returned **11 compounds at `≥70%` Tanimoto** (parent + 10 analogs) and 40 additional analogs at `60–70%`. The Round 1 claim of "0 sub-µM off-targets" holds **only for the under-tested parent**, which has **just 3 ChEMBL records** (all from the TASK-1/TASK-3 paper `CHEMBL3351482`, `PMID:25017033`, `DOI:10.1016/j.bmcl.2014.06.032`). **5 of 7 tested `≥70%` analogs are potent (10–190 nM) TASK-1 inhibitors:**

| ChEMBL ID | Tanimoto | R-group Change vs Parent | ALogP | TASK-1 (`CHEMBL2321613`) IC₅₀ (Flux / QPatch) | TASK-3 (`CHEMBL2321614`) IC₅₀ | hERG (`CHEMBL240`) / Key ADME |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL3317853`** | `100.0%` | *m*-Me / *p*-CF₃ (parent) | `5.52` | **`>3,000 nM`** (**20.2% @ 3 µM**) / NT | `>30,000 nM` | **NT** (No sol., CYP, or EPHX2 data) |
| **`CHEMBL3183773`** | **`84.6%`** | *m*-Me / ***m*-CF₃** (isomer) | `5.52` | **`9–10 nM`** (`pChEMBL 8.00`) / **`370 nM`** | `3,060–5,500` / `3,940 nM` | hERG/KCNQ2/Kir2.1 `>30,000 nM` |
| `CHEMBL3181946` | `77.5%` | *m*-Me / *p*-*t*Bu | `5.80` | **`184–190 nM`** (`96.6% @ 3 µM`) / NT | `>30,000 nM` | hERG `32,790 nM` |
| `CHEMBL1403534` | `77.5%` | Mono-amide (`m`-Me / `m`-CF₃) | `4.27` | NT | NT | qHTS: Huntingtin `355 nM`, Rab9 `2.5 µM`, Luc `30.1 µM` |
| `CHEMBL3317849` | `76.3%` | H / *p*-CF₃ | `5.21` | `>3,000 nM` (`33.7% @ 3 µM`) / NT | `>30,000 nM` | NT |
| `CHEMBL3185736` | `75.0%` | *m*-Me / *m*-Me | `4.81` | **`30 nM`** (`95.6% @ 3 µM`) / NT | **`150 nM`** (`990 nM` PC) | **hERG `12,400 nM` (`pChEMBL 4.91`)** |
| `CHEMBL1310568` | `73.7%` | *m*-Me / H | `4.50` | **`15–27 nM`** / **`75 nM`** | `360–500` / `690 nM` | PBS Sol **`0.27 µg/mL` (`0.82 µM`)**; pION `<0.01` |
| `CHEMBL3187891` | `70.7%` | *m*-Me / 4-pyridyl | **`3.89`** | **`95–162 nM`** / **`2,140 nM`** | `>30,000` / `12,500 nM` | hERG `>30 µM`; PBS Sol `8.2 µg/mL` (`24.7 µM`) |
| `CHEMBL3186471` | `70.7%` | *m*-Me / *p*-Cl | `5.15` | **`149–150 nM`** (`77.9% @ 3 µM`) / NT | `>30,000 nM` | NT |
| `CHEMBL1081188` (**ML365**) | `<70%` (series lead) | *m*-Me / *o*-OMe | `4.51` | **`4.0 nM`** / **`16.0 nM`** | `390` / `990 nM` | hERG `>30 µM`; PBS Sol **`0.01 µg/mL`**; 100% stable |

*Additional `60–70%` TASK-1 cliff:* `CHEMBL1086899` (`64.3%`, *m*-Cl, **`3.0 nM`**), `CHEMBL3182091` (`62.2%`, 2-thienyl, **`5–7 nM`**), `CHEMBL3188857` (`68.9%`, *o*-CF₃, **`14 nM`**), `CHEMBL3182551` (`68.3%`, *m*-F, **`25 nM`**), `CHEMBL3182725` (`61.2%`, *o*-OCF₃, **`28–29 nM`** flux / **`60 nM`** QPatch), `CHEMBL3187806` (`61.4%`, **`31 nM`**).

**Critical Red-Team Insight (Refuting Round 1's Med-Chem Plan):** Round 1 advises *"optimize ALogP 5.52."* Yet lowering `ALogP` to `3.89` via 4-pyridyl (`CHEMBL3187891`) or `4.50` via H (`CHEMBL1310568`) **switches TASK-1 potency ON (`15–95 nM` flux, `75–2,140 nM` QPatch)**. Loss-of-function `KCNK3` mutations drive **heritable and idiopathic pulmonary arterial hypertension (PAH)** (`PMID:23883380`; `PMID:42075790`; `PMID:42781697`); chronic TASK-1 blockade risks PASMC depolarization, vascular remodeling, right-ventricular strain, and atrial conduction perturbations — a **major safety mismatch for chronic geroprotection**.

**Broader Substructure Off-Targets (319 *m*-phenylenediamine bis-benzamides, first 60 profiled, `pChEMBL ≥6.5`):** **MAPK14 / p38α** (`CHEMBL260`, 32 records; e.g., `CHEMBL445920` `IC50 90 nM`, `CHEMBL186526` `180 nM`, `PMID:15454231`), **liver glycogen phosphorylase** (`CHEMBL2568`, 3 hits; `CHEMBL331057` `IC50 74 nM`, `PMID:15214781`), **RAF1** (`CHEMBL1906`, `CHEMBL186526`, 2 hits at `70 nM`), and **DNA topoisomerase II** (`CHEMBL2094255`, `220 nM`). Plus `CHEMBL1403534`/`CHEMBL1310568` show weak qHTS nuisance hits (luciferase `16.9–30.1 µM`, Menin-MLL, DNA pol β, *P. falciparum*), mandating detergent-tolerance/aggregation checks.

---

## 4. Structural Alerts, AMES/hERG/DILI/QT & PK / Unbound `Cmax` Margin Analysis

**Structural Alerts & Assay Interference:**
- **Masked *m*-phenylenediamine (ICH M7 / AMES / DILI):** Although `ML365` shows `100%` aqueous stability in PBS pH 7.4 over 48 h (± 5× DTT), hepatic amidase/CYP cleavage of either/both benzanilide bonds *in vivo* can liberate **1,3-phenylenediamine (*m*-phenylenediamine)** or an amino-benzamide primary arylamine. *m*-Phenylenediamine is a classic **Ames-positive mutagenic aromatic amine** (`PMID:35666914`) bioactivated via CYP1A2 *N*-hydroxylation → *O*-esterification to DNA-reactive arylnitrenium ions and protein haptens (**DILI / genotoxicity risk**).
- **Insolubility / Colloidal Aggregation:** Analog PBS pH 7.4 (48 h) solubilities are **`0.01 µg/mL` (`ML365`, `ALogP 4.51`)** and **`0.27 µg/mL` (`0.82 µM`, `CHEMBL1310568`, `ALogP 4.50`)** (`<0.01 µg/mL` in pION). At **`ALogP 5.52`** and `Fsp³ = 0.091`, `CHEMBL3317853` will likely precipitate at `<0.1–0.3 µg/mL` (`<0.8 µM`), risking false-positive biochemical inhibition, fluorescence artifacts, and poor oral bioavailability (`F%`).
- **hERG / QT:** Untested in parent. While 6/7 tested scaffold analogs are `>30 µM` (`CHEMBL3181946`: `32.79 µM`), **`CHEMBL3185736` (`75.0%`, `ALogP 4.81`) hits hERG at `12.4 µM` (`pChEMBL 4.91`)**, confirming lipophilic neutral bis-benzamides are not inherently hERG-clean.

**Clinical Benchmark PK vs Illustrative `CHEMBL3317853` `Cmax,u` Safety-Margin Math:**
- **`EC5026`** (`NCT04228302`, `NCT04908995`, `NCT06089837`, Ph1/2 PD `NCT07142044`, SCI `NCT06438471`, CKD `NCT07694544`; `PMID:39300734`): `24 mg` single oral dose → `Cmax = 301 ng/mL` (`742.5 nM` total; `t1/2 = 41.8–59.1 h`; fed `Cmax +66%`). Using rat PPB (`96.24–96.38%`, `fu = 0.0362–0.0376`) only as a proxy (human `fu` unverified in open-access SAD text), **`Cmax,u ≈ 26.9–27.9 nM`** → **`≥538×` `Ki` (`<0.05 nM`)**, **`67–70×` `IC50` (`0.4 nM`)**, **`16×` `IC50` (`1.7 nM`)**, zero ECG/AE trends.
- **`GSK2256294`** (`NCT01762774`, `NCT02006537`, `NCT02262689`, `NCT03318783`, `NCT03486223`; `PMID:26620151`, `PMID:34455816`): `20 mg` single dose → `Cmax = 1,223 ng/mL` (`2,733 nM` total; `AUC0–24 = 11,464 ng·h/mL`; `AUC0–∞ = 17,359 ng·h/mL`; `t1/2 = 41.4 h`; `~99.8%` sEH inhibition; mild headache/dermatitis). Across illustrative human `fu = 0.01–0.10` (undisclosed in `PMID:26620151`), **`Cmax,u = 27.3–273 nM`** → **`1,012–10,123×` `IC50` (`0.027 nM`)** and **`17–172×` `IC50` (`1.585 nM`)**.
- **`CHEMBL3317853`** (**no PK, no `fu`, no EPHX2 `IC50`**; modeling `fu = 0.01` for an `ALogP 5.52` neutral bis-anilide; target `Cmax,u = 3 × IC50_EPHX2`):

| Hypothetical EPHX2 `IC50` | Required `Cmax,u` (3×) | Req. `Cmax,total` (`fu=0.01`) | Margin vs `CHEMBL3185736` hERG (`12.4 µM`) | Margin vs `CHEMBL3183773` TASK-1 QPatch (`370 nM`) | Margin vs Parent TASK-1 (`>3,000 nM` floor) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `10 nM` | `30 nM` | `3.0 µM` (`1.20 µg/mL`) | `413×` (pass) | **`12.3×`** (tight) | `≥100×` |
| `100 nM` | `300 nM` | `30.0 µM` (`11.95 µg/mL`†) | `41×` (borderline) | **`1.2×` (collapsed)** | **`≥10×` (fail)** |
| `1,000 nM` | `3,000 nM` | `300 µM` (`119.5 µg/mL`†) | **`4.1×` (fail <30×)** | **`0.12×` (fail)** | **`~1×` (fail)** |

*(†Exceeds projected `<1 µM` aqueous solubility by >30–300×. Red-line 30× hERG margin caps `Cmax,u ≤413 nM` against analog `12.4 µM` hERG.)*

**Chronic vs Pulse Feasibility:** Geroprotection/neuroinflammation requires sustained, chronic sEH inhibition (`>90%` daily trough engagement, e.g., `TPPU` `PMID:42903448`, `PMID:42867612`). Chronic exposure to `CHEMBL3317853` is infeasible without scaffold redesign due to TASK-1 PAH risk, masked *m*-phenylenediamine genotoxicity, and solubility-limited exposure.

---

## 5. Required Gatekeeping Counter-Screens Before Any Advance

1. **Human sEH (`EPHX2`, `P34913`) enzymatic `IC50` / `Ki` + 0.01% Triton X-100 detergent test + DLS aggregation** (confirm true `IC50 ≤10 nM` and non-colloidal binding; run ≥100 ns MD simulation first).
2. **Direct `TASK-1` (`KCNK3`) & `TASK-3` (`KCNK9`) manual/QPatch electrophysiology** (must achieve `IC50 >10 µM` and `≥100×` margin over EPHX2 `IC50`).
3. **Thermodynamic PBS/FaSSIF solubility, human/mouse PPB (`fu`), and hepatocyte metabolite ID** specifically scanning for **1,3-phenylenediamine** cleavage products + **mini-Ames (±S9)** under ICH M7.
4. **Safety panel:** `hERG` manual patch-clamp (`IC50 >30 µM`), `MAPK14` (p38α), `RAF1`, `PYGL`, `CYP1A2/2C9/2D6/3A4` inhibition/TDI, and **TRPV2** (given `WO2024009308A1` overlap).
5. **Strategic recommendation:** **Deprioritize `CHEMBL3317853`** relative to lower-ALogP, non-*m*-phenylenediamine, sub-nM sEH chemotypes (`EC5026`/`GSK2256294` bioisosteres). Do **not** pursue simple `ALogP` trimming of the `m`-phenylenediamine bis-benzamide core, as it reactivates potent TASK-1 (`KCNK3`) inhibition.