<!-- task_key=deep_red_team:nlrp3_CHEMBL11988:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `nlrp3_CHEMBL11988` (Tier 6, Round 2)

## 1. Executive Verdict & Refutation of Round 1

**Verdict: `DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`).

Round 1 cleared `CHEMBL11988` (`CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)NC(=O)NC3CCCCC3)ccc2O1`) as a "novel NLRP3 sulfonylurea chromene-pyridone" with "no <1 uM ChEMBL off-targets (rat SUR2A Kd = 5.62 uM, PMID 11855989)." Multi-source Tier 6 verification refutes that clearance on four independent translational grounds:

1. **Sub-micromolar & nanomolar close-analog / metabolite `SUR2A/2B` (`ABCC9`, UniProt `O60706`) liability:** `CHEMBL11988` itself is **`NT` (Not Determined)** on `SUR2B` (`CHEMBL808828`), not inactive. Within `>= 0.70` Tanimoto, `CHEMBL268972` (0.7656) binds rat `SUR2B` at **`Kd = 537 nM`** (`pKD = 6.27`), and the direct phenyl-sulfonylurea analog `CHEMBL12139` (0.7164) produces **full functional rat aortic vasodilation (`EC50 = 1,413 nM`, `Emax = 90.8%`)**. Critically, direct hydrolytic/metabolic cleavage of `CHEMBL11988`'s `N-cyclohexylcarbamoyl` group yields the primary aryl sulfonamide **`CHEMBL429004`**, which hits **`SUR2A Kd = 316 nM` (17.8-fold tighter than parent)**, **`SUR2B Kd = 115 nM`**, and **rat aorta `EC50 = 69.2 nM` (`Emax = 77.5%`)** (`CHEMBL1135733`, `PMID:11855989`).
2. **Paradoxical hybrid K_ATP pharmacology:** The scaffold fuses a **bimakalim-class K_ATP opener** (`4-(2-oxopyridin-1(2H)-yl)-2,2-dimethyl-2H-chromene`, `CHEMBL12552`) to the **exact `N-cyclohexylcarbamoyl` sulfamoyl warhead of glyburide (`CHEMBL472`)**, creating concurrent **hypotensive/tachycardic (`SUR2B`)** and **hypoglycemic (`SUR1`, UniProt `Q09428`)** risks with zero human `SUR1`, `SUR2A/2B`, or `NLRP3` (`CHEMBL1741208`, UniProt `Q96P20`) data.
3. **Dual hepatotoxicity / reactive-metabolite liabilities:** It carries both (a) a **2,2-dimethyl-2H-chromene 3,4-alkene** (precocene-like CYP-mediated 3,4-epoxidation toxicophore, `PMID:21741958`) and (b) the **sulfonylurea** class precedent of **MCC950 (`CHEMBL3183703`)**, halted in Phase 2 RA for **DILI/transaminase elevations** (`PMID:39395633`, `PMID:39585325`), compounded by **carbonic anhydrase 2 (`CA2`, UniProt `P00918`)** inhibition risk (`PMID:34003636`) — sharply worsened if primary sulfonamide `CHEMBL429004` forms in vivo.
4. **Prior-art CoM bar & conditional FTO risk (not a strict `PATENT_BLOCK`):** Peer-reviewed 2002 publication (`PMID:11855989`) **destroys composition-of-matter (CoM) novelty** on `CHEMBL11988` while creating prior-art defense against third-party CoM claims; however, active Inflazome/Roche NLRP3 sulfonylurea genus/use filings (`WO2016131098A1`–`WO2020035465A1`) still require legal claim-chart clearance.

---

## 2. Compound Identity, Physicochemical Profile & Structural Alerts

- **Identifiers:** `CHEMBL11988` | InChIKey: `DCDFECYBRFGHIX-UHFFFAOYSA-N` | Formula: `C23H27N3O5S` | `max_phase`: `null` (Catalog; **0** `NLRP3` records of 2,478 in `CHEMBL1741208`; **0** PubMed hits for NLRP3; **0** ClinicalTrials.gov records).
- **ChEMBL Properties:** `MW = 457.55 Da` | `ALogP = 3.23` | `PSA = 106.50 Å²` | `HBD = 2` | `HBA = 6` | `RTB = 4` | `Aromatic rings = 2` | `Fsp3 = 9/23 = 0.391` | `QED = 0.7332` | `Ro5 violations = 0`.
- **Structural Note & Docking Context:** The 4-position heterocycle is a **2-pyridone** (`pyridin-2(1H)-one`), not a 4-pyridone (Salamon et al. use "4-pyridonechromene" to denote attachment at chromene C4). Prior docking/MD (`-9.845 kcal/mol`, `STABLE_BINDER`, RMSD `1.407 Å`, interaction `-41.41 kcal/mol`, `max_tanimoto = 0.2632`) places `CHEMBL11988` in the canonical NACHT sulfonylurea pocket (`ALA227/228, ARG578, ASP662, ILE411, MET408, MET661, PHE575, PRO352, TYR443`; cf. `PDB:7ALV` [2.84 Å], `PDB:7PZC` [3.9 Å], vs active disk `PDB:8EJ4` [3.4 Å]). However, `MCC950`-like potency requires the acidic sulfonylurea anion engaging `ARG578`/Walker A **plus** tight hydrophobic complementarity at the tricyclic hexahydro-s-indacene / hydroxyfuran ends; planar `2-pyridone` + bulky `2,2-dimethylchromene` lacks validated experimental displacement.
- **Structural Alerts & Assay-Interference Audit:**
  - ChEMBL flags **`MLSMR:Hetero_hetero`** (`alert_id 1064`, `*[N,S,O]-&!@[N,S,O][#6]`), matching the `S-N` sulfonamide bond (shared with `CHEMBL3183703`, `CHEMBL472`, `CHEMBL5095423`, `CHEMBL4650350`; generally benign for assay interference).
  - **Unflagged reactive-metabolite alerts (major red-team finding):**
    1. **2,2-Dimethyl-2H-chromene C3=C4 olefin:** Classic **precocene-like CYP2A6/2C9/2C19/2E1 bioactivation site** forming electrophilic **3,4-epoxides** → GSH conjugates, protein alkylation, and hepatocellular necrosis (`PMID:21741958`). Crucially, `Bergmann & Gericke` (`PMID:2299619`) directly showed the C3=C4 double bond of `4-(2-oxopyridin-1-yl)-2,2-dimethyl-2H-chromenes` undergoes epoxidation and rearranges to reactive 3-keto/enol products.
    2. **Acylsulfonamide/sulfonylurea lability:** In vivo/hydrolytic cleavage generates **primary sulfonamide `CHEMBL429004` (`Ar-SO2NH2`, potent K_ATP opener + classic CA2 zinc-binder)** plus **cyclohexylamine / cyclohexyl isocyanate** (acylating/sensitizing risk).
    3. **2-Pyridone ring:** Check **aldehyde oxidase (AO)** oxidation liability in human cytosol (not predicted in rat microsomes).
  - **PAINS / Aggregation / Optical Risks:** No classic catechol/rhodanine/enone-Michael PAINS; however, `ALogP 3.23` neutral/acidic amphiphile (weak acid sulfonylurea) risks **solubility-limited aggregation >10–30 µM** in biochemical assays and **mild UV absorption (~290–330 nm)** from the conjugated styryl-pyridone chromene core (check fluorescence quenching in HTRF/FRET assays).

---

## 3. ChEMBL Close-Analog Selectivity & SAR Audit (`CHEMBL1135733`, `PMID:11855989`)

Substructure search for `chromene-sulfonylurea` returned only **2** ChEMBL compounds (`CHEMBL11988`, `CHEMBL12139`), while `chromene-pyridone` returned **85** compounds and similarity `>= 50%` returned **41** compounds (**194** activities exclusively across K_ATP papers `PMID:2299619`, `PMID:10090781`, and `PMID:11855989` — **zero** hERG, CYP, CA2, Ames, or NLRP3 data).

| Compound (Role) | Tanimoto vs `CHEMBL11988` | 6-Substituent | Rat `SUR2A` `pKD` (`Kd`) | Rat `SUR2B` `pKD` (`Kd`) | Rat Aorta `EC50` (`Emax`) | Rat Trachea `EC50` (`Emax`) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`CHEMBL11988`** (Lead) | **1.000** | `-SO2NHCONH-cHex` | 5.25 (**5.62 µM**) | **NT** | ND | ND |
| **`CHEMBL268972`** (`>=0.70`) | **0.766** | `-SO2NH-cPent` | 5.85 (**1.41 µM**) | 6.27 (**537 nM**) | ND | ND |
| **`CHEMBL12139`** (`>=0.70`) | **0.716** | `-SO2NHCONH-Ph` | 5.50 (**3.16 µM**) | **NT** | **1,413 nM** (90.8%) | 10,000 nM (99.5%) |
| **`CHEMBL429004`** (**Metabolite**) | *(cleaved)* | **`-SO2NH2`** | 6.50 (**316 nM**) | 6.94 (**115 nM**) | **69.2 nM** (77.5%) | 224 nM (92.1%) |
| `CHEMBL273664` (Series) | 0.656 | `-SO2NHMe` | 7.18 (66.1 nM) | 7.26 (55.0 nM) | 17.8 nM (85.8%) | 138 nM (83.0%) |
| `CHEMBL12778` (Series) | 0.652 | `-SO2NHiPr` | 5.18 (6.61 µM) | 5.08 (8.32 µM) | 676 nM (76.9%) | 1,950 nM (94.8%) |
| `CHEMBL275679` (Series) | 0.636 | `-SO2NH-Ph-d5` | 7.73 (18.6 nM) | 8.13 (7.41 nM) | 2.00 nM (82.5%) | 13.2 nM (88.0%) |
| `CHEMBL12339` (Series) | 0.636 | `-SO2NH-Ph` | 7.83 (14.8 nM) | 8.05 (8.91 nM) | 3.09 nM (63.6%) | 84.5 nM |
| `CHEMBL269681` (Series) | 0.600 | `-SO2F` | 7.83 (14.8 nM) | 8.01 (9.77 nM) | 4.79 nM (84.4%) | 93.3 nM (90.5%) |
| `CHEMBL12552` (*Bimakalim*, Ph2) | *(parent)* | `-CN` | 7.25 (56.2 nM) | 7.98 (10.5 nM) | *(potent KCO)* | *(PMID:7506324)* |

*Key SAR finding:* Nearly every tested analog is **1.2–5.4× more potent on vascular `SUR2B` than cardiac `SUR2A`**, and **all tested 6-sulfonylchromenes act as functional K_ATP agonists** (not silent binders!). Even `CHEMBL12139` (`SUR2A Kd = 3.16 µM`) achieves near-complete aortic relaxation (`Emax = 90.8%`, `EC50 = 1.41 µM` — **2.2-fold left-shifted** relative to binding `Kd`, suggesting spare receptors!). Thus, `CHEMBL11988` carries high risk of **sub-µM vascular `SUR2B` agonism** in intact tissue even before accounting for cleavage to **`CHEMBL429004` (`69 nM` vasodilator)**.

---

## 4. Patent / FTO & Liability Matrix

**Prior-Art & Patent Landscape (Google Patents / WIPO / PubMed):**
- **Exact compound (`DCDFECYBRFGHIX-UHFFFAOYSA-N`):** **0** exact patent hits retrieved in Google Patents / web search; explicitly disclosed in **Feb 2002** academic literature (`Salamon et al., J Med Chem 2002;45:1086–97; PMID:11855989`), barring CoM patenting (lack of novelty) and placing any 2000–2002 KCO filings past their 20-year term.
- **Legacy Pfizer CRID3 (`WO9832733` / `US6166064`):** 1998 priority; **expired**.
- **Active NLRP3 sulfonylurea landscape:** Inflazome/UQ/TCD/Roche (**`WO2016131098A1`**, **`WO2017140778A1`**, **`WO2018215818A1`**, **`WO2019008025A1`** [selnoflast], **`WO2019008029A1`**, **`WO2020035465A1`**) and **`WO2020148619A1`** broadly recite `R1-SO2-NH-C(=O)-NH-R2` Markush definitions including cycloalkyl (`cyclohexyl`) and bicyclic/fused heterocycles for NLRP3 inhibition. While exemplars center on hexahydro-s-indacene / furan / thiazole cores, **formal legal claim-charting is required** to confirm whether `2,2-dimethyl-4-(2-oxopyridin-1-yl)-2H-chromen-6-yl` is carved out or swept into granted US/EP method-of-use claims.

| Risk Domain | Rating | Primary Evidence / Mechanism | Translation / FTO Impact |
| :--- | :---: | :--- | :--- |
| **CoM Patentability** | **RED (Blocked)** | Disclosed 2002 (`PMID:11855989`) | Zero CoM moat; uninvestable without new analog |
| **Method-of-Use FTO** | **AMBER** | `WO2016131098A1`–`WO2020035465A1` Markush | Counsel claim-chart required; 2002 prior-art defense |
| **SUR2B Vasodilation** | **RED** | `CHEMBL268972` 537 nM; `CHEMBL12139` 1.41 µM; `CHEMBL429004` 69 nM | Hypotension, headache, reflex tachycardia (`PMID:15115902`) |
| **SUR1 Hypoglycemia** | **AMBER–RED** | Identical `-SO2NHCONH-cHex` to `CHEMBL472` (`SUR1 IC50 4.3 nM`) | Unmeasured on human `ABCC8`; acute hypoglycemia risk |
| **Chromene Epoxidation / DILI** | **RED** | Precocene C3=C4 CYP epoxidation (`PMID:21741958`, `PMID:2299619`) | Covalent adducts & hepatocellular necrosis on chronic use |
| **Sulfonylurea DILI / CA2** | **RED** | `MCC950` Ph2 RA halt (`PMID:39395633`, `39585325`); `CA2` (`PMID:34003636`) | Class transaminase risk; `CHEMBL429004` adds `Zn²⁺` warhead |
| **CYP2C9 / DDI / Transporters** | **AMBER** | `CHEMBL472 CYP2C9 IC50 1.6 µM` (`CHEMBL1909046`), OATP (`PMID:23806476`) | High PPB + CYP2C9 DDI + hepatobiliary uptake risk |
| **hERG / QT / Arrhythmia** | **AMBER** | No `KCNH2` data (`MCC950 >30 µM`, `CHEMBL472 74 µM`); `SUR2A` AP shortening | Low direct hERG precedent, but KCO arrhythmia risk |
| **AMES / Genotoxicity** | **AMBER** | Untested; epoxide/isocyanate metabolites possible | Mandatory Ames + MNT + GSH-trapping before in vivo |
| **Assay Interference** | **LOW–MOD** | `MLSMR:Hetero_hetero` (S-N); no PAINS; chromene UV 290–330 nm | Solubility/aggregation & quenching check >10 µM |

---

## 5. Free-Concentration Math (`Cmax,u` vs `IC50`/`Kd`) & Clinical Benchmarks

Because `CHEMBL11988` has **no measured NLRP3 `IC50` or human PK**, we bound target engagement using `MW = 457.55 g/mol`, acidic sulfonylurea PPB (`99.0%–99.7%`; cf. glyburide `>99%`), and **`IC90 ≈ 9 × IC50`** sustained at `Cmin,u` (standard requirement for NLRP3 IL-1β suppression, cf. `DFV890` `IC50 = 61 ng/mL`, `IC90 = 1,340 ng/mL`, `PMID:38761014`):

| Hypothetical `CHEMBL11988` NLRP3 `IC50` | Required `Cmin,u` for `IC90` | Total Plasma at `99%` PPB (`fu=0.01`) | Selectivity vs Rat `SUR2A` (`5.62 µM`) at `IC90` | Selectivity vs Metabolite `SUR2B` (`115 nM`)* |
| :--- | :---: | :---: | :---: | :---: |
| `MCC950`-like (`8 nM`) | `72 nM` | `7.2 µM` (`3.29 µg/mL`) | **78×** | *(1.6× if 1:1 cleavage)* |
| `Inzomelid`-like (`40 nM`) | `360 nM` | `36.0 µM` (`16.5 µg/mL`) | **15.6×** | *(0.32×)* |
| `VTX2735`-like (`75 nM`) | `675 nM` | `67.5 µM` (`30.9 µg/mL`) | **8.3×** | *(0.17×)* |
| Weak analog (`1,000 nM`) | `9,000 nM` | `900 µM` (`412 µg/mL`) | **0.62× (FAIL)** | *(0.013×)* |
| `Glyburide`-like (`10,000 nM`) | `90,000 nM` | `9,000 µM` (`4.12 mg/mL`) | **0.06× (FAIL)** | *(0.001×)* |

*\*Illustrative worst-case exposure ratio vs `CHEMBL429004` `SUR2B Kd = 114.8 nM` (if 10% cleavage occurs, effective margin is 10× higher).*

**Verified Clinical Benchmark Anchor:**
- **`Glyburide` (`CHEMBL472`, Ph4):** `SUR1/Kir6.2 IC50 = 4.3 nM`, `SUR2/Kir6.2 IC50 = 220 nM` (`Ki = 130 nM`), `NLRP3 IC50 = 10,000–12,000 nM` (`CHEMBL5532640`, `CHEMBL3779837`; `PMID:19805629`) — **2,326×** more potent on `SUR1` than `NLRP3`. Oral `1.75 mg` `Cmax = 91.1 ng/mL` (`184 nM` total; `Cmax,u ≈ 0.18–0.55 nM` at `fu = 0.001–0.003`, `PMID:23806476`), **>18,000×** below NLRP3 `IC50`.
- **`MCC950` (`CHEMBL3183703`):** `NLRP3 IC50 = 5–29 nM` (canonical `8 nM`, `CHEMBL4184214`; `PMID:25686105`, `27521339`); `hERG > 30 µM`; Ph2 RA halted for **DILI**.
- **`Selnoflast` (`CHEMBL5095423`, `NCT07448038`):** `450 mg QD` required to maintain `Day 5 Ctrough = 2.66 µg/mL` (`6.79 µM` total, `PMID:37962000`). **High total sulfonylurea exposure is routine for NLRP3 `IC90`**, amplifying hepatobiliary burden (`DILI`) and reactive-metabolite daily body load!
- **Next-Gen Non-SU / Improved Clinical Benchmarks:** **`DFV890`** (sulfonimidamide, `PMID:40036600`, `38761014`; `NCT04382053`, `04868968`, `04886258`, `05552469`, `06031844`, `06097663`), **`VTX2735`** (`NCT05812781`, `06836232`), **`VTX3232`** (`NCT06556173`, `06771115`), **`NT-0796`** (`150 mg BID`, `PMID:40792655`), and **`AZD4144`** (`PMID:40631926`) deliberately **exit** first-generation sulfonylurea liabilities.

---

## 6. Chronic Aging / Inflammaging Feasibility & Safety Audit

**Bimakalim clinical precedent** directly warns against vascular K_ATP opening: in 86 CAD patients, high oral doses lowered **SBP by 15 mmHg**, elevated **HR by +25 bpm**, increased **myocardial O₂ consumption +14%**, and raised **plasma noradrenaline +63%** with **no anti-ischemic benefit** (`PMID:15115902`), plus vasodilatory headaches in healthy volunteers (`PMID:7506324`). In older adults targeted for chronic inflammaging (`PMID:36669831`), combining:
- orthostatic hypotension / tachycardia (`SUR2B`),
- hypoglycemia / falls (`SUR1`),
- cumulative reactive epoxide + sulfonylurea **DILI** (high predicted daily dose analogous to `selnoflast 450 mg QD`),
- **CA2** acid-base/renal perturbation, and
- tonic innate-immune suppression (infection risk; pulse dosing unlikely to rescue covalent epoxide toxicity)

renders **chronic use of `CHEMBL11988` unacceptable** as-is.

---

## 7. Mandatory Go/No-Go Experimental Counter-Screen & Redesign Path

**Do NOT advance `CHEMBL11988` to in vivo aging studies.** Gate any hit-validation budget on a low-cost orthogonal panel:
1. **Primary validation:** Human THP-1 & whole-blood LPS/nigericin IL-1β `IC50` (with/without serum to quantify PPB shift) + **SPR/nanoDSF** direct NLRP3 NACHT binding (`Kd`) competing with `MCC950` (abort if whole-blood `IC50 > 100 nM`).
2. **Critical K_ATP counter-screen:** Human `SUR1/Kir6.2` (`ABCC8`, `Q09428`), `SUR2A/Kir6.2`, and `SUR2B/Kir6.1` (`ABCC9`, `O60706`) **both binding (`Kd`) and functional patch-clamp/rubidium-efflux** (verify agonist vs antagonist!), requiring **>100× selectivity** over human whole-blood NLRP3 `IC90`.
3. **Metabolic & DILI gate:** Human/rat hepatocytes + **GSH/cyanide trapping LC-MS/MS** to quantify C3=C4 **3,4-epoxide adducts** and **hydrolytic cleavage to `CHEMBL429004`**, plus **AO** cytosol stability, **CYP2C9/2C19/3A4** inhibition, **CA2 (`P00918`)** `Ki`, **hERG (`KCNH2`)**, **BSEP**, and **Ames ± S9**.
4. **Medicinal-chemistry exit (if NLRP3 `Kd < 50 nM` confirmed):** (i) **Saturate/replace the C3=C4 chromene olefin** (e.g., chroman / indane / dihydrobenzofuran) to abolish epoxidation, (ii) replace **sulfonylurea** with **sulfonimidamide** (cf. `DFV890`, `PMID:40036600`) or **macrocyclic/non-SU core** (`PMID:39585325`, `40631926`) to eliminate `SUR1/2`, `CA2`, DILI, and CoM prior-art constraints simultaneously.

---

## 8. Verified Primary Evidence Cited

- **ChEMBL / UniProt / PDB:** `CHEMBL11988`, `CHEMBL268972`, `CHEMBL12139`, `CHEMBL429004`, `CHEMBL273664`, `CHEMBL12778`, `CHEMBL275679`, `CHEMBL12339`, `CHEMBL269681`, `CHEMBL12552`, `CHEMBL3183703`, `CHEMBL472`, `CHEMBL5095423`, `CHEMBL4650350`, `CHEMBL1135733`, `CHEMBL1741208`, `CHEMBL3244`, `CHEMBL2096972`, `CHEMBL2095198`, `CHEMBL240` | UniProt `Q96P20`, `O60706`, `Q09428`, `P00918` | PDB `7ALV`, `7PZC`, `8EJ4`.
- **PubMed:** `PMID:11855989`, `2299619`, `10090781`, `7506324`, `15115902`, `21741958`, `19805629`, `25686105`, `27521339`, `23806476`, `34003636`, `36669831`, `37962000`, `38761014`, `39395633`, `39585325`, `40036600`, `40631926`, `40792655`.
- **Patents / Trials:** `WO2016131098A1`, `WO2017140778A1`, `WO2018215818A1`, `WO2019008025A1`, `WO2019008029A1`, `WO2020035465A1`, `WO2020148619A1`, `WO9832733`/`US6166064` | `NCT04382053`, `04868968`, `04886258`, `05552469`, `06031844`, `06097663`, `05812781`, `06836232`, `06556173`, `06771115`, `07448038`.