<!-- task_key=deep_red_team:15pgdh_CHEMBL4435844:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 `deep_red_team` Dossier: `CHEMBL4435844` vs 15-PGDH (`CHEMBL1293255`)

**Candidate:** `CHEMBL4435844` — 7-[2-(3,4-dihydroisoquinolin-2(1H)-yl)ethoxy]-3,4-dimethyl-2H-chromen-2-one (i.e., 1,2,3,4-tetrahydroisoquinoline [THIQ]–3,4-dimethylcoumarin conjugate; `C22H23NO3`, InChIKey `HQTNGNNCVJXQRC-UHFFFAOYSA-N`)
**SMILES:** `Cc1c(C)c2ccc(OCCN3CCc4ccccc4C3)cc2oc1=O`
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD+] (15-PGDH / *HPGD*, `CHEMBL1293255`, UniProt `P15428`)
**Prior Round:** `PROMISING_NOVEL` (*"clean PAINS-free MD STABLE_BINDER ... only weak 15 uM ABCB1 activity"*)
**Tier 6 Verdict:** **`DOWNGRADE_RISK`** (confidence: **High** — *not* a direct compound `PATENT_BLOCK`, but Round-1 clean-hit claim is decisively refuted across structural alerts, close-analog CNS polypharmacology, transporter DDI cliffs, optical assay interference, and missing ADMET/hERG data).

---

## 1. Executive Audit & Identity Verification

`CHEMBL4435844` is an unoptimized screening/medicinal-chemistry compound (`max_phase = null`, `0` ClinicalTrials.gov records, `0` records among ChEMBL's `26,086` `CHEMBL1293255` 15-PGDH entries) originally published in the Rullo et al. P-gp inhibitor series (`CHEMBL4325869`, *Eur. J. Med. Chem.* 2019, 161:433–444, `PMID:30384046`, DOI `10.1016/j.ejmech.2018.10.043`). PubChem API returned `HTTP 429` (both pre-fetched and live); consequently no PubChem CID or CAS registry number could be verified, and only ChEMBL has one exact connectivity match (`HQTNGNNCVJXQRC-UHFFFAOYSA-N`, freebase only; no salt duplicate indexed).

**Computed/ChEMBL Physicochemical Profile (vs CNS/Basic-Amine Liability Space):**
- **MW:** `349.43 Da` | **ALogP:** `3.85` | **PSA:** `42.68 Å²` | **HBD / HBA:** `0 / 4` | **RTB:** `4` | **Aromatic rings:** `3` | **Heavy atoms:** `26` | **Fsp3:** `0.318` (7/22 C: 2 Me + 2 ethoxy + 3 THIQ CH2) | **QED:** `0.67` | **NP-likeness:** `-0.73` | **Ro5 violations:** `0` | **Ro3:** Fail.
- **Red-Team Refutation of "PAINS-free":** ChEMBL `compound_structural_alert` explicitly flags **Dundee alert ID `81` (`cumarine`, SMARTS `c1ccc2c(c1)ccc(=O)o2`, priority 4)**. While unsubstituted PAINS filters (`PMID:20131845`) miss coumarins, the 3,4-dimethyl-7-alkoxycoumarin + basic tertiary THIQ amine (`ALogP 3.85`, `PSA 42.68 Å²`, `HBD 0`) sits squarely inside a classic **CNS-penetrant cationic amphiphilic drug (CAD) / hERG / CYP2D6 / optical-interference** zone.

---

## 2. ChEMBL Close-Analog Selectivity & Off-Target Cliff (`>= 0.70` Tanimoto)

The Round-1 review inspected only `CHEMBL4435844` itself (`ABCB1 IC50 = 15,000 nM`, `MRP1 > 100,000 nM`, `SI > 7`). Querying ChEMBL at `>= 0.70` Tanimoto reveals **6 close analogs (76.8%–90.2% similarity)** exposing **two severe, overlooked cliffs**: (a) **sub-micromolar CNS monoamine/cholinesterase polypharmacology** in the `n=3` and `n=4` HCl salts (`CHEMBL4425129`, *J. Med. Chem.* 2016, `PMID:27347731`, DOI `10.1021/acs.jmedchem.6b00562`) and (b) a **39.5-fold ABCB1 (P-gp) inhibition jump** upon minimal linker or dimethoxy modification (`PMID:30384046`). Importantly, `CHEMBL4574355` (freebase) and `CHEMBL4522235` (HCl salt) are the **same `n=3` parent molecule**; `CHEMBL4474386` and `CHEMBL4562275` are the **same `n=4` parent**.

| ChEMBL ID | Tanimoto | Modification vs `CHEMBL4435844` | ALogP | Target / Measured IC50 (`pChEMBL`) | Source |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **`CHEMBL4435844`** | **1.000** | `n=2` (ethoxy), THIQ, freebase | 3.85 | `ABCB1` **15,000 nM** (`4.82`); `MRP1` >100,000 nM (`SI > 7`) | `CHEMBL4325869` (`PMID:30384046`) |
| `CHEMBL4574355` | **0.902** | `n=3` (propoxy), THIQ, freebase | 4.24 | `ABCB1` **2,700 nM** (`5.57`, **5.6×↑**); `MRP1` 73,000 nM (`SI 27`) | `CHEMBL4325869` (`PMID:30384046`) |
| **`CHEMBL4522235`** | **0.902** | `n=3` (propoxy), THIQ, **HCl salt** | 4.24 | `hMAO-B` **298 nM** (`6.53`); `BChE` **950 nM** (`6.02`); `AChE` **1,220 nM** (`5.91`); `hMAO-A` **2,680 nM** (`5.57`) | `CHEMBL4425129` (`PMID:27347731`) |
| `CHEMBL4474386` | **0.885** | `n=4` (butoxy), THIQ, freebase | 4.63 | `ABCB1` **910 nM** (`6.04`, **16.5×↑**); `MRP1` 40,000 nM (`SI 44`) | `CHEMBL4325869` (`PMID:30384046`) |
| `CHEMBL4562275` | **0.885** | `n=4` (butoxy), THIQ, **HCl salt** | 4.63 | `hMAO-B` **612 nM** (`6.21`); `AChE` **1,150 nM** (`5.94`); `hMAO-A` **2,240 nM** (`5.65`); `BChE` **2,610 nM** (`5.58`) | `CHEMBL4425129` (`PMID:27347731`) |
| `CHEMBL4514827` | **0.868** | `n=5` (pentoxy), THIQ, freebase | 5.02 | `ABCB1` **550 nM** (`6.26`, **27.3×↑**); `MRP1` 31,000 nM (`SI 56`) | `CHEMBL4325869` (`PMID:30384046`) |
| **`CHEMBL4436042`** | **0.768** | `n=2`, **6,7-diOMe-THIQ**, freebase | 3.86 | `ABCB1` **380 nM** (`6.42`, **39.5×↑**); `MRP1` 20,000 nM (`SI 53`) | `CHEMBL4325869` (`PMID:30384046`) |

*Expanded class context (`0.55–0.70` Tanimoto):* 6,7-diOMe-THIQ homologs hit `ABCB1 IC50 = 70–190 nM` (`CHEMBL4569990` [0.695]: 190 nM; `CHEMBL4476238` [0.683]: 150 nM; `CHEMBL4592250` / compound `3h` [0.672]: **70 nM**, `MRP1 = 12,900 nM`, `SI = 184`). Neutral 7-alkoxy-3,4-dimethylcoumarins (possible CYP *N*-dealkylation/deamination metabolites!) are **single- to double-digit nM MAO-B inhibitors**: `CHEMBL109084` (`0.564`, 7-phenethoxy-3,4-DMC) `MAO-B IC50 = 5.623 nM`, `MAO-A = 1,000 nM` (`CHEMBL1133545`, `PMID:11123983`); `CHEMBL213286` (`0.596`, 7-phenoxyethoxy-3,4-DMC) `MAO-B IC50 = 26.92 nM` (`CHEMBL1145327`, `PMID:16884303`). Broader chromenone/basic-amine analog `CHEMBL120661` (`0.600`) hits `5-HT1A Ki = 5.31 nM`, `D2 Ki = 5.92 nM`, `D3 Ki = 44.7 nM` (`CHEMBL1130712`, `PMID:9934472`), justifying GPCR safety-panel counter-screening despite lower structural similarity.

**Bottom line:** `CHEMBL4435844` has **not** been tested on MAO-A, MAO-B, AChE, or BChE. Given `0.902` Tanimoto identity to `CHEMBL4522235`, assuming selectivity over CNS monoamine/cholinesterase targets is indefensible — and *in vivo* oxidative cleavage of the basic ethoxy-THIQ tail could generate neutral 7-alkoxy/7-hydroxy-3,4-dimethylcoumarin metabolites that potentiate MAO-B inhibition.

---

## 3. Structural Biology, Potency Gap & Assay-Interference Audit

- **Target Benchmarking (`CHEMBL1293255`, UniProt `P15428`):** Validated 15-PGDH inhibitors operate at **sub-nanomolar to picomolar** biochemical potency: `SW033291` (`CHEMBL4061483`) displays `Ki = 0.1 nM` / `IC50 = 1.5 nM` (non-competitive vs PGE2; `0.76 nM` in `CHEMBL5726509`; `PMID:26068857`, `PMID:28398755`; cellular `EC50 ~ 75 nM`). Recent bicyclic leads (`CHEMBL6151495`, `CHEMBL6115043`, `PMID:40104792`) reach `IC50 = 0.05 nM`. **Seven human PDB entries** exist (`2GDZ` [1.65 Å, `NAD`], `8CVN` [2.4 Å, `NAI`/`SWL`], `8CWL` [2.9 Å, `NAI`/`RLD`], `8FD8` [3.3 Å, `NAI`], `9PFL` [1.65 Å, `NAD`/`A1CH2`], `9PFM` [1.88 Å, `NAD`/`SWL`]). `CHEMBL4435844` shows **max Tanimoto = 0.2667** vs known actives and **zero experimental binding data**.
- **Binding-Mode / `NAD+` Competition Risk:** Docking/MD contacts (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`) overlap both the hydrophobic tunnel / `GLN148` anchor and **`NAD302_A`**. If binding competes with `NAD+` (rather than non-competitively with PGE2 like `SW033291`), intracellular `[NAD+]` shifts cellular `IC50` rightward via Cheng-Prusoff: `IC50,app = Ki × (1 + [NAD+]/Km,NAD+)`. (Exact `Km,NAD+` was not retrieved from a primary paper here; biochemical assays commonly use `~150 uM NAD+`.)
- **Severe Optical / NADH Assay-Interference Trap:** Routine 15-PGDH biochemical assays monitor `NAD+ → NADH` turnover via **340 nm UV absorbance** or **`340 / 460–485 nm` fluorescence**. Both **7-alkoxy-3,4-dimethylcoumarins** and their CYP *O*-dealkylated metabolite **7-hydroxy-3,4-dimethylcoumarin** absorb strongly at `325–360 nm` and emit at `440–480 nm`, causing **inner-filter quenching and false-positive/false-negative signal overlap** with NADH (and emission-tail bleed into green calcein-AM `490/515 nm` assays used in `PMID:30384046`!). Any screening hit **must** be confirmed orthogonally via **LC-MS/MS quantification of `15-keto-PGE2`** (not NADH fluorescence/absorbance).

---

## 4. Quantitative Free-Concentration (`Cmax,u`), Safety & DDI Math

No experimental PK, `fu,p`, hERG, CYP, Ames, or DILI data exist for `CHEMBL4435844`. Clinical anchor for human 15-PGDH dosing: **Epirium Bio's `MF-300`** (`NCT07613684`, Phase 1 `COMPLETED`, n=100; `NCT07921420`, Phase 2 sarcopenia, `NOT_YET_RECRUITING`, est. n=225) evaluated oral SAD `75–800 mg` and MAD `75–200 mg QD × 5d` (`Tmax 1.17–2.58 h`, `t1/2 12.2–15.9 h`; urinary `PGE2`↑ / `PGE-MUM`↓).

Assuming illustrative unbound plasma fraction **`fu,p = 0.05`** (typical for a basic amine, `ALogP 3.85`, MW `349.43 Da`), target engagement `TE = Cmax,u / (Cmax,u + IC50)` (Hill `nH = 1`; `80% TE → 4× IC50`, `90% TE → 9× IC50`), **`hERG IC50 / Cmax,u >= 30×`** (`PMID:12667944`, Redfern 2003), and **measured/homolog off-target IC50s**:

| Assumed 15-PGDH `IC50` | TE | Required `Cmax,u` | Total `Cmax` (`fu,p=0.05`) | FDA Systemic P-gp `[I]1/15 uM` (limit `<0.1`) | Min `hERG IC50` (`30× Cmax,u`) | Proxy `hMAO-B` Occ. (`298 nM`)* | Proxy `BChE` Occ. (`950 nM`)* | Proxy `AChE` Occ. (`1,220 nM`)* | Proxy `hMAO-A` Occ. (`2,680 nM`)* |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `10 nM` (lead) | 80% | `40 nM` | `0.80 uM` (280 ng/mL) | `0.05` (pass) | `>= 1.2 uM` | `11.8%` | `4.0%` | `3.2%` | `1.5%` |
| `10 nM` (lead) | 90% | `90 nM` | `1.80 uM` (629 ng/mL) | **`0.12` (FAIL)** | `>= 2.7 uM` | **`23.2%`** | `8.7%` | `6.9%` | `3.2%` |
| `100 nM` | 80% | `400 nM` | `8.00 uM` (2,795 ng/mL) | **`0.53` (FAIL)** | **`>= 12.0 uM`** | **`57.3%`** | **`29.6%`** | **`24.7%`** | `13.0%` |
| `100 nM` | 90% | `900 nM` | `18.00 uM` (6,290 ng/mL) | **`1.20` (FAIL)** | **`>= 27.0 uM`** | **`75.1%`** | **`48.6%`** | **`42.5%`** | **`25.1%`** |
| `1,000 nM` (hit) | 80% | `4,000 nM` | `80.00 uM` (27,954 ng/mL) | **`5.33` (FAIL)** | **`>= 120 uM`** | **`93.1%`** | **`80.8%`** | **`76.6%`** | **`59.9%`** |
| `1,000 nM` (hit) | 90% | `9,000 nM` | `180.00 uM` (62,897 ng/mL) | **`12.00` (FAIL)** | **`>= 270 uM`** | **`96.8%`** | **`90.5%`** | **`88.1%`** | **`77.1%`** |

*\*Off-target occupancy `Cmax,u / (Cmax,u + IC50_analog)` uses `CHEMBL4522235` (`0.902` Tanimoto, `PMID:27347731`) purely as a hazard proxy pending direct measurement on `CHEMBL4435844`.*

**FDA/ICH M12 Intestinal P-gp DDI Breach (`[I]gut / IC50 >= 10`, `[I]gut = Dose / 250 mL`):**
- Threshold oral dose for `CHEMBL4435844` (`ABCB1 IC50 = 15.0 uM`): **`13.1 mg`** (`[I]gut = 150.0 uM`, ratio `= 10.0`).
- At `MF-300`-like oral doses: **`75 mg`** → `[I]gut = 858.5 uM`, ratio **`= 57.2`** (`5.7×` over limit; `318.0` if shifted to `n=3` homolog `2.7 uM`); **`125 mg`** → `1,430.9 uM`, ratio **`= 95.4`**; **`200 mg`** → `2,289.4 uM`, ratio **`= 152.6`** (**`847.9`** for `n=3`!).
- **Translation:** Co-administration with P-gp substrates common in older sarcopenia patients (e.g., digoxin, dabigatran, apixaban, statins) carries **high clinical DDI risk** at oral doses `> 13 mg`.

**Toxicity & Dosing Mode Assessment:**
- **DILI / Reactive Metabolites:** Unlike unsubstituted coumarin (which forms hepatotoxic **coumarin 3,4-epoxide → *o*-hydroxyphenylacetaldehyde**; `PMID:15141102`), **3,4-dimethyl substitution sterically/electronically blocks 3,4-epoxidation** and avoids acute hepatic necrosis in rat 13-week feeding studies (`PMID:8070739`, Lake et al. 1994). However, `3,4-DMC` induces hepatic mixed-function oxidases, and **aromatic hydroxylation / THIQ iminium ion / *O*-dealkylation** reactive-metabolite liabilities remain untested (requiring GSH-trapping + human hepatocyte/CYP TDI assays).
- **hERG / QT / DIPL / CYP2D6 / Phototoxicity / Ames:** High structural propensity for **hERG blockade**, **CYP2D6 competitive/TDI inhibition**, and **lysosomal phospholipidosis (CAD)** (`ALogP 3.85`, tertiary amine, 3 aromatic rings, `HBD 0`). UVA absorption (`320–400 nm`) flags **phototoxicity** (OECD TG 432). Non-nitro/non-amino simple coumarins are typically Ames-negative, but **regulatory Ames + micronucleus** are untested.
- **Chronic vs Pulse Dosing Feasibility:** **Poor for chronic systemic aging therapy** (sarcopenia/elderly polypharmacy) due to P-gp DDI, potential CNS MAO/AChE effects, chronic CAD/phospholipidosis accumulation, and target-class PGE2 concerns (long-term inflammation, tumorigenesis surveillance). Only **local/depot or short-pulse regenerative** use would merit exploration *if* potent, selective, non-DDI analogs emerge.

---

## 5. Patent / Freedom-to-Operate (FTO) & Integrated Liability Table

| Domain / Filing or Risk | Assignee / Source | Priority / Status / Expiry | Chemical vs Method Scope | FTO / Severity & Action |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2013158649A1` / `US9790233B2`** | Case Western Reserve Univ. | Priority `2012-04-16`; issued; est. expiry `2033-04-16` | SW033291-class 15-PGDH modulators & tissue-regeneration methods | **Low CoM / Mod. MoU** (different scaffold; legal claim check) |
| **`WO2020160151A1`** | Kyorin Pharmaceutical | PCT/US2020/015683 (2020) | Heterocyclic Formulas 1–4 15-PGDH inhibitors (bicyclic/THIQ motifs mentioned) | **Low–Mod. CoM** (verify Markush excludes 7-alkoxy-3,4-DMC) |
| **`WO2020252146A1`** | Stanford University | Priority `2019-06-11`; PCT `2020-06-11` (est. ~`2039`) | Methods: aged skeletal muscle/sarcopenia rejuvenation via **any** 15-PGDH inhibitor | **HIGH MoU Risk** (generic target/indication block; verify national-phase status) |
| **`WO2021252936A1`** | Stanford University | Priority `2020-06-11`; PCT `2021-06-11` (est. ~`2041`) | Methods: non-muscle aged tissue/organ rejuvenation via 15-PGDH inhibition | **HIGH MoU Risk** (systemic aging indication; requires IP counsel) |
| **`US20240100027A1`** | Stanford University | Priority `2020-12-09`; pending app (est. ~`2041`) | Methods: joint/osteoarthritis structure & function via 15-PGDH inhibition | **Mod.–High MoU Risk** (musculoskeletal aging) |
| **`US11345702B1`** (`CHEMBL5729136`) | Myoforte Therapeutics | Filed `2021-09-24`; issued `2022-05-31` (~`2041`) | Bicyclic/heterocyclic amide 15-PGDH inhibitors & use | **Low CoM** (distinct scaffold) |
| **`WO2024254599A1`** | HPGD inhibitors | Published 2024 | Triazole/Formula I HPGD inhibitors; coumarins cited only as **assay dyes** | **Negligible CoM** (confirms assay-dye crosstalk!) |
| **Structural Alert (Dundee ID `81`)** | ChEMBL API | N/A | `cumarine` SMARTS (`c1ccc2c(c1)ccc(=O)o2`) missed in Round 1 | **Moderate** (3,4-diMe mitigates epoxide; phototox/lactone persist) |
| **CNS Polypharmacology (`0.902` Tan.)** | `CHEMBL4522235` (`PMID:27347731`) | Verified ChEMBL | `hMAO-B 298 nM`, `BChE 950 nM`, `AChE 1,220 nM`, `hMAO-A 2,680 nM` | **HIGH** (mandatory 4-target counter-screen before advancing) |
| **ABCB1 (P-gp) Efflux & DDI Cliff** | `CHEMBL4325869` (`PMID:30384046`) | Verified ChEMBL | `15 uM` (`n=2`) → `380 nM` (`6,7-diOMe`); `[I]gut/IC50 = 57–153` @ `75–200 mg` | **HIGH** (fails FDA gut cutoff `>= 13.1 mg`) |
| **NADH `340/460 nm` Interference** | Spectral / `15-PGDH` assay | Mechanistic | Coumarin `ex 325–360 / em 440–480 nm` overlaps NADH readout | **HIGH** (orthogonal LC-MS/MS `15-keto-PGE2` mandatory) |
| **hERG / QT / CAD / CYP2D6 / Ames** | Unmeasured | Data gap | Basic THIQ + `ALogP 3.85` + 3 Ar rings (`HBD 0`) | **HIGH** (no-go if `hERG IC50 < 30× Cmax,u` or TDI+) |

---

## 6. Recommended Gating Package (Before Any Hit-to-Lead Spend)

1. **Orthogonal 15-PGDH Validation:** Biochemical **LC-MS/MS `15-keto-PGE2`** (NOT NADH 340/460 nm) ± `[NAD+]` titration (`50, 150, 500 uM`) to define `Ki` and confirm non-competitive vs `NAD+`-competitive binding (`go/no-go: IC50 <= 500 nM`, no `>3×` NAD+ shift).
2. **Immediate Off-Target Counter-Screen:** `hMAO-A`, `hMAO-B`, `hAChE`, `hBChE`, plus `5-HT1A / D2 / D3` (`go/no-go: >= 30×` selectivity vs 15-PGDH `IC50`).
3. **Safety & ADME Gates:** Automated patch-clamp **hERG** (`>= 30× Cmax,u`, target `> 10 uM`), **CYP2D6/3A4/2A6 IC50 & TDI**, **human liver microsomes + GSH trap** (check THIQ iminium & *O*-dealkylation), **CAD/phospholipidosis**, **3T3 NRU phototoxicity**, **Ames** (±S9), and **MDCK-MDR1** `ABCB1` re-test.
4. **IP / FTO Clearance:** Formal patent counsel opinion on national-phase prosecution and claim breadth of Stanford's **`WO2020252146A1` / `WO2021252936A1` / `US20240100027A1`** and Kyorin's **`WO2020160151A1`** before any aging-indication investment.