<!-- task_key=red_team_audit:nnmt_OTCC_5375048 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: Indole-3-acrylic acid (`nnmt_OTCC_5375048`)

- **Target:** Human Nicotinamide *N*-methyltransferase (`NNMT`, `CHEMBL2346486`, UniProt `P40261`, 264 aa)
- **Candidate:** *trans*-Indole-3-acrylic acid (`IA` / `IDA` / `IAcrA`), SMILES `O=C(O)/C=C/c1c[nH]c2ccccc12`
- **Verified IDs:** PubChem `CID 5375048` | ChEMBL `CHEMBL445966` (`max_phase: null`) | InChIKey `PLVPPLCLBIEYEA-AATRIKPKSA-N` | CAS `1204-06-4` (parent) / `29953-71-7` (*trans*) | FDA UNII `83X500J040` | HMDB `HMDB0000734`
- **Prior Verdict:** `UNCERTAIN_NEEDS_DATA` → **Red-Team Verdict: `DOWNGRADE_RISK`**

---

## 1. Executive Challenge to `prior_verdict`

The prior assessment (`UNCERTAIN_NEEDS_DATA`) treated Indole-3-acrylic acid as a clean, unpublished computational NNMT hit merely awaiting PK and biochemical IC50 testing. Deep multi-source red-teaming invalidates that neutral framing and exposes **four converging translational disqualifiers** beyond missing data:

1. **Chronic oncology / senescence liability (hidden in prior notes):** *trans*-3-Indoleacrylic acid (`IDA`) **promotes colorectal cancer (CRC) progression** in both xenograft and *Apc*^(Min/+) mice via the **AHR–ALDH1A3–FSP1–CoQ10** ferroptosis-suppression axis (`PMID:38168770`, *Nat Cell Biol* 2024). It also induces **SVIL-dependent cellular senescence (`GLB1`)** at `50 µM` (`PMID:42807340`, *Int J Biol Sci* 2026)—a direct mechanistic concern for chronic anti-aging dosing.
2. **Translational AhR species gap & renal DDI:** Glycine conjugates of indole-3-carboxylates retain **human AhR agonism at µM serum levels**, and endogenous Trp metabolites activate **human AhR more potently than mouse AhR** (`PMID:43224003`, *Commun Biol* 2026). Separately, gut Trp metabolites including IA potently inhibit renal **OAT1 (`IC50 5.41–121 µM`) and OAT3 (`IC50 0.31–9.50 µM`)**, elevating rat furosemide exposure **1.3–2.9×** (`PMID:42134511`, 2026).
3. **Unreported `CHEMBL445966` off-target opposing NAD⁺ biology:** ChEMBL records IA as a **mouse TDO2 inhibitor (`IC50 = 18.0 µM`, `CHEMBL1075307`, `PMID:21726069`)**. Because *de novo* NAD⁺ synthesis proceeds through TDO2 → kynurenine → quinolinate, chronic systemic IA risks blunting *de novo* NAD⁺ supply while trying to spare salvage NAD⁺ via NNMT.
4. **High docking-artifact probability & inferior therapeutic positioning:** At predicted `pKa ≈ 4.59`, IA is **99.85% anionic at pH 7.4**, yielding an implausible ligand efficiency (`LE = 0.619 kcal/mol/HA`) in a hydrophobic/polar nicotinamide site. Meanwhile, validated human NNMT inhibitors span `0.15 nM` bisubstrates to `1.8 µM` orally active NAM-site probes.

---

## 2. Structural Critique, SAR & Novelty Cross-Verification

### 2.1 Literature & Database Novelty
- **PubMed direct NNMT search:** **0 hits** out of **233 total PubMed records** for IA (`esearch` verified).
- **EuropePMC IA + NNMT:** 2 hits (`PMID:43189649`, *Front Cardiovasc Med* 2026; `PMID:42871482`, *Front Microbiol* 2026)—**both are narrative reviews** discussing microbial indole remodeling alongside NAD⁺/CVD pathways; neither reports IA–NNMT binding or enzyme inhibition.
- **ChEMBL `CHEMBL2346486` (NNMT, 593 total activities; 299 with `pChEMBL`):** **0 hits** for `CHEMBL445966` or structural analogues: indole-3-acetic acid (`CHEMBL82411`), indole-3-propionic acid (`CHEMBL207225`), L-tryptophan (`CHEMBL54976`), and indole (`CHEMBL15844`).

### 2.2 Benchmark Potency & Docking Artifact Analysis

| Compound / Class | ID / Source | NNMT Potency | Heavy Atoms | Implied ΔG° / LE (kcal/mol/HA) | Key Pharmacophore / Status |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Indole-3-acrylic acid** | `CHEMBL445966` / `CID 5375048` | **Unknown (0 assays)** | 14 | `-8.659` *(docking)* / **0.619** | Anionic at pH 7.4 (`99.85%`); docking `Kd_eq ≈ 0.45 µM` likely **overestimated** |
| **JBSNF-000088** | `CHEMBL4206972` / `PMID:29483571` | **IC50 1.8 µM** (h); 1.39–2.37 µM (ChEMBL); 2.8 µM (mk); 5.0 µM (m) | 11 | `-7.84` / 0.712 | Neutral NAM analog; **slow-turnover *N*-methylated substrate** (PDB `5YJI` mouse) |
| **Macrocyclic peptide** | `CHEMBL4867273` / `PMID:34267879` | **IC50 0.15 nM** | — | — | Potent human NNMT benchmark (`CHEMBL4808207`) |
| **Alkynyl bisubstrate** | `CHEMBL4553052` / `PMID:31589440` | **Ki 0.19 nM** | — | — | SAM + NAM dual-pocket binder (cf. LL319, PDB `6PVE`, 2.3 Å) |
| **Nicotinamide (NAM)** | `CHEMBL1140` / `PMID:34458733` | **Km 199 µM** (lit. 347–430 µM) | 9 | — | Endogenous neutral pyridine substrate (PDB `3ROD`, 2.72 Å) |

**Active-Site Critique (`3ROD` residues):** The docked contact list (`TYR20_A, LEU164_A, ASP167_A, ALA168_A, ALA198_A, SER201_A, TYR204_A, SER213_A, TYR242_A, ALA247_A`) defines NNMT's **apolar/neutral nicotinamide pocket** (`TYR204`/`TYR20` π-stacking; `SER201`/`SER213` H-bonding to neutral amide/pyridine groups; `ASP167` polar rim). Because classic docking pipelines often neutralize carboxylates during scoring or omit full desolvation penalties, docking IA as `-COOH` rather than `-COO⁻` **inflates consensus affinity (`-8.659 kcal/mol`)** and masks electrostatic repulsion/desolvation cost of burying a carboxylate inside `TYR20/TYR204/ALA198/ALA247`. Low MD RMSD (`1.217 Å`) over short runs does not correct an erroneous protonation state or missing thermodynamic desolvation penalty. Furthermore, `max_tanimoto = 0.1556` indicates novelty *and* lack of any validated indole-carboxylate NNMT SAR series.

---

## 3. Physicochemistry, ADME & Quantitative Free-Concentration Math

### 3.1 Physicochemical & Ionization Profile
- **Formula / MW:** `C11H9NO2`, `187.20 g/mol` | **ChEMBL ALogP:** `2.27` (lit. range `1.7–2.3`) | **TPSA:** `53.09 Å²` | **QED:** `0.71`
- **Henderson–Hasselbalch (predicted `pKa = 4.59`):**
  - Gastric pH `1.2`: **99.96% neutral** (favorable passive gastric absorption possible, though low aqueous solubility limits high doses).
  - Duodenal pH `6.5`: **1.22% neutral**, `logD6.5 ≈ −0.22 to +0.38`.
  - Plasma pH `7.4`: **0.155% neutral / 99.845% monoanion**, `logD7.4 ≈ −1.11 to −0.51`.
- **Metabolism & Clearance:** Primarily undergoes **glycine conjugation** (liver/gut) to **indolylacryloylglycine (`IAcrGly` / IAG)**, eliminated renally (similar to `IAA` → `IAA-Gly` in `PMID:43224003`). As an anionic indole carboxylate, IA is structurally predisposed to **high serum albumin binding** (analogs IS and IAA exhibit `fu < 0.05–0.10`) and **active OAT1/OAT3 tubular secretion**, implying a **short elimination half-life** (comparable to JBSNF-000088 mouse `t1/2 ≈ 0.4 h`, `F ≈ 40%` at 10 mg/kg PO). **No human oral `%F`, `fu`, `Cmax`, or `t1/2` exists in PubMed or ClinicalTrials.gov.**

### 3.2 Free-Concentration (`Cmax,u`) Scenario Modeling vs Target & Off-Target Thresholds
In vivo mouse efficacy in acute/inflammatory models used **40 mg/kg/d PO** (RA, `PMID:43108174`) and **50 mg/kg/d PO** (NEC, `PMID:41923629`), corresponding to **HED ≈ 227–284 mg/day** for a 70 kg human (`mouse Km 3 / human Km 37`). Endogenous human serum IA is present at trace/low-nM metabolomics levels (insufficient to engage a µM enzyme).

| Oral Dose Scenario (70 kg) | Assumptions (`F`, `Vd`, `fu`) | `Cmax,total` (µM) | `Cmax,u` (µM) | vs Hypothetical NNMT `IC50 10 µM` (`9×` = 90 µM)* | vs OAT3 Panel (`0.31–9.50 µM`) | vs TDO2 `IC50 18 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **100 mg PO** | `F=0.5, Vd=30 L, fu=0.05` | `8.90` | **`0.45`** | **0.04×** *(sub-therapeutic)* | **0.05–1.4×** *(risk at low end)* | 0.025× |
| **227 mg PO** *(HED of 40 mg/kg mouse)* | `F=0.5, Vd=30 L, fu=0.05` | `20.2` | **`1.01`** | **0.10×** *(sub-therapeutic)* | **0.11–3.3×** *(DDI alert)* | 0.06× |
| **250 mg PO** *(optimistic PK)* | `F=0.8, Vd=20 L, fu=0.10` | `53.4` | **`5.34`** | **0.53×** *(transient only)* | **0.56–17×** *(strong DDI)* | 0.30× |
| **500 mg PO** *(typical baseline)* | `F=0.5, Vd=30 L, fu=0.05` | `44.5` | **`2.23`** | **0.22×** *(sub-therapeutic)* | **0.23–7.2×** *(strong DDI)* | 0.12× |
| **500 mg PO** *(upper-bound PK)* | `F=0.8, Vd=20 L, fu=0.10` | `106.8` | **`10.7`** | **1.07×** *(~50% peak only)* | **1.1–34×** *(severe DDI)* | **0.59×** *(partial TDO2 hit)* |

*\*Cheng–Prusoff shift for competitive NAM-site inhibitors: at intracellular NAM = 50–200 µM vs `Km = 199 µM` (`CHEMBL5223061`), `IC50,app = Ki × (1 + [NAM]/Km)` = **1.25× to 2.01× `Ki`**. Achieving sustained 90% NNMT occupancy (`9× Ki`) with a `10 µM` ligand requires `Cmin,u ≈ 90 µM`—**unachievable orally** without supragram dosing and severe AhR/OAT3/TDO2 toxicity.*

**Formulation / Delivery Workarounds:** Poor pH 6.5–7.4 permeability (`logD7.4 < −0.5`), likely rapid glycine conjugation, and OAT-mediated clearance could theoretically be mitigated via **alkyl/aminoethyl ester prodrugs**, **enteric/extended-release colonic delivery** (to mimic microbial release), or **prebiotic/*Peptostreptococcus*/*Bifidobacterium* postbiotic consortia** (`PMID:28704649`, `PMID:41923629`). However, **none** overcome systemic AhR/CRC or OAT1/3 liabilities if high systemic `Cmax,u` is needed for hepatic/adipose NNMT inhibition.

---

## 4. Selectivity, Off-Targets & Chronic vs Pulse Safety

- **Known Experimental Bioactivities (`CHEMBL445966` & Literature):**
  - **AhR (human & murine):** Low-potency, **medium-efficacy human AhR agonist** inducing `CYP1A1` mRNA in LS180, HT-29 (AhR-KO abrogated), and primary human hepatocytes; very low murine AhR binding affinity (`PMID:32283770`, `PMC7177849`). Notably **context-dependent**: drives anti-necroptosis protection via AhR–SOCS5 in NEC (`PMID:41923629`) and RA (`PMID:43108174`), functionally **antagonizes AFB1-induced hepatic AhR hyperactivation** in ducks (SPR confirmed, `PMID:43126872`), yet **accelerates CRC** via AhR–ALDH1A3–FSP1–CoQ10 (`PMID:38168770`).
  - **OAT1 / OAT3 (Renal DDI):** Panel containing IA inhibited OAT1 (`IC50 5.41–121 µM`) and OAT3 (`IC50 0.31–9.50 µM`) up to 83.7%, raising rat furosemide AUC `1.3–2.9×`; minimal effect on OATP1B1/1B3, OCT2, MATE1, MDR1, BCRP (`PMID:42134511`). *(Caveat: abstract reports pooled range across 5 active metabolites; IA-specific individual IC50 requires full-text confirmation.)*
  - **TDO2 (`CHEMBL1075307`):** Mouse TDO2 **`IC50 = 18.0 µM`** (`pChEMBL = 4.75`; `PMID:21726069`). Perturbs Trp→kynurenine→*de novo* NAD⁺ flux.
  - **MIF isomerase:** `Ki = 2.8 mM` (`PMID:9443822`)—negligible physiologically.
  - **Cholinesterases:** Inactive at `2 mg/mL` (AChE `-10.03%`, BChE `4.54%`, `PMID:23062825`).
  - **Antimicrobial / Microbiome:** *M. tuberculosis* H37Ra **`MIC = 3.12 µg/mL` (`16.7 µM`), `MBC = 12.5 µg/mL` (`66.8 µM`)** (`PMID:40494261`); disrupts anaerobic fermenter quorum sensing/methanogenesis (`PMID:41205042`)—potential dysbiosis risk at high luminal oral doses.
  - **Acute Cytotoxicity:** Mouse P815B 8 h MTT `LD50 > 400 µM` (`CHEMBL1811872`).
- **Chemical Reactivity & Photobiology:** Contains an **α,β-unsaturated carboxylic acid** (conjugated indole-3-acrylate). Deprotonation (`99.85%` `-COO⁻` at pH 7.4) plus electron-donation from indole-C3 substantially **attenuates soft-thiol Michael acceptor reactivity** relative to acrylate esters/ketones, yet protonated gastric/intracellular microenvironments or acyl-CoA/acyl-glucuronide conjugates retain low-level electrophilic/Nrf2-engagement potential. Additionally, the conjugated indole-acrylate chromophore (and `IAcrGly`) undergoes **UV photoisomerization**, warranting phototoxicity caution.
- **GLP Safety Gaps:** `hERG/QT`, Ames/genotoxicity, 28-day repeat-dose toxicity, and DILI studies are **absent** (PubMed query returned only 2 *hepatoprotective* animal studies: `PMID:43126872`, `PMID:40446688`). GHS classification: **`Warning` / `GHS07`** (`H315` skin, `H319` eye, `H335` respiratory irritation). **BBB:** Detected in CSF metabolomics as a CNS inflammation biomarker, but quantitative `Kp,uu` / active BBB transport is uncharacterized.
- **Chronic vs Pulse Risk:** Short-course/luminal microbial modulation (e.g., IBD, NEC) appears biologically plausible, whereas **chronic systemic longevity dosing** creates an unacceptable benefit–risk profile due to CRC ferroptosis evasion, senescence induction, CYP1A1 induction/DDIs, and renal OAT1/3 competition in aging populations.

---

## 5. Regulatory, Clinical & FTO Landscape

- **Clinical Status:** `0` interventional trials testing Indole-3-acrylic acid. The sole ClinicalTrials.gov hit (`NCT05576038`, recruiting, Phase NA) administers **L-Tryptophan** (not IA) for celiac AhR signaling.
- **OTC / Supplement Status:** **Research reagent only**—no FDA GRAS notice, NDI authorization, or EU Novel Food approval (`Regulation (EU) 2015/2283`) for pure synthetic IA. Direct human use as a supplement would require a full toxicology dossier.
- **FTO / Patent Context:** Compound itself is an off-patent natural metabolite (pre-1997 literature, e.g., `PMID:9443822`), so **no composition-of-matter exclusivity** exists; downstream IP focuses on microbiome consortia/postbiotics, and NNMT inhibitor IP is densely populated by nicotinamide analogs and bisubstrates (`PMID:29483571`, `PMID:31589440`, `PMID:34267879`, `PMID:36288465`).

---

## 6. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | **0 experimental NNMT assays**; 0 active analogues (`IAA`, `IPA`, `Trp`, `indole`); high docking protonation artifact risk (`99.85%` anion, `LE=0.619`) | **CRITICAL** | `CHEMBL2346486`, `CHEMBL445966`, `PDB:3ROD`, PubMed (0 hits) |
| **Chronic Oncology Safety** | Promotes **CRC in xenograft & *Apc*^(Min/+) mice** via AhR–ALDH1A3–FSP1 ferroptosis suppression | **CRITICAL** | `PMID:38168770` (*Nat Cell Biol* 2024) |
| **Geroscience / Senescence** | Induces **SVIL-dependent senescence (`GLB1`)** at `50 µM` (double-edged in oncology; pro-aging risk chronically) | **HIGH** | `PMID:42807340` (*Int J Biol Sci* 2026) |
| **Human vs Mouse AhR Gap** | Human AhR agonist (`CYP1A1` induction); Trp-indole conjugates show **human > mouse AhR potency** | **HIGH** | `PMID:32283770`, `PMID:43224003` |
| **Renal Transporter DDI** | Panel incl. IA inhibits **OAT1 (`5.41–121 µM`) / OAT3 (`0.31–9.50 µM`)**; furosemide AUC ↑ `1.3–2.9×` (rats) | **HIGH** | `PMID:42134511` (*TAAP* 2026) |
| **PK / Free Exposure** | No human `%F`, `fu`, `Cmax`, or `t1/2`; modeled `Cmax,u` (`0.45–5.3 µM` at 100–250 mg) far below `9×` hyp. `10 µM` NNMT target | **HIGH** | Henderson–Hasselbalch (`pKa 4.59`), `logD7.4 < −0.5`, PK math |
| **Metabolic Off-Target** | **Mouse TDO2 `IC50 = 18.0 µM`** — potential conflict with *de novo* NAD⁺ synthesis | **MODERATE** | `CHEMBL1075307`, `PMID:21726069` |
| **Microbiome / Reactivity** | *M. tuberculosis* `MIC = 16.7 µM`; QS perturbation; weak Michael acid / UV photoisomerization | **MODERATE** | `PMID:40494261`, `PMID:41205042` |
| **Safety & Regulatory** | **GHS07 irritant** (`H315/H319/H335`); no hERG/Ames/DILI/28d tox; **not an OTC supplement** (Novel Food/NDI) | **HIGH** | `CID 5375048`, `UNII 83X500J040`, `NCT05576038` (Trp only) |
| **Acute Inflammatory Efficacy** | Real protective activity in NEC, RA, IBD & AFB1 liver models (context-dependent AhR/necroptosis) | *Positive (Off-target)* | `PMID:28704649`, `41923629`, `43108174`, `43126872` |

---

## 7. Recommendation & Optional Falsification Gate

**Verdict: `DOWNGRADE_RISK`.** Do **not** advance `nnmt_OTCC_5375048` as an NNMT geroscience repurposing candidate. Prioritize validated neutral/orally available NNMT probes (`JBSNF-000088`, `CHEMBL4206972`) or sub-nM bisubstrate/uncompetitive series (`PMID:36288465`).

*Minimum kill/falsification experiment (only if residual curiosity remains):* Single-point + 8-point biochemical human NNMT (`P40261`) assay at **pH 7.4** (`± SAM`, `200 µM NAM`) up to `200 µM` IA (with `JBSNF-000088` positive control). Predicted outcome: `IC50 > 100 µM` (immediate kill). Even if unexpectedly active (`<10 µM`), IA would still require **human OAT1/OAT3 individual IC50s**, **human TDO2 IC50**, **equilibrium-dialysis `fu`**, **human AhR/CYP1A1 EC50**, **Ames/phototoxicity**, and **carcinogenicity/colon-polyp risk de-risking** before any translational consideration.