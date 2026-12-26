<!-- task_key=deep_red_team:nnmt_CHEMBL107280:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `nnmt_CHEMBL107280` (`CHEMBL107280`)

**Verdict:** `DOWNGRADE_RISK` | **Review Round:** 2 (`tier_c_promising_followup`; prior: `PROMISING_NOVEL`)  
**Target:** Human Nicotinamide *N*-Methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`, 264 aa, 33 PDBs e.g. `2IIP`, `3ROD`, `5YJF`, `6CHH`, `6ORR`, `6PVE`, `6PVS`)  
**Candidate:** `(E)-N-ethyl-3-[3-(trifluoromethyl)phenyl]prop-2-enamide` | **SMILES:** `CCNC(=O)/C=C/c1cccc(C(F)(F)F)c1` | **InChIKey:** `FCIHMGBPVMONLW-VOTSOKGWSA-N` | **Formula / MW:** `C12H12F3NO` / `243.23 Da`  
**Identifiers / Verification Note:** `CAS 93040-60-9` and `CID 6435514` carry forward from Round 1; PubChem REST API returned `HTTP 429` during this audit, whereas web indices independently confirm `CAS 93040-60-9` and `FCIHMGBPVMONLW-VOTSOKGWSA-N`. ChEMBL physicochemical profile: `aLogP 2.85`, `PSA 29.10 Å²`, `HBD 1`, `HBA 1`, `RotB 3`, `HA 17`, `1` aromatic ring, `Ro5 = 0`, `Ro3 = Y`, `QED 0.81` (`0.8125`), `NP-likeness -1.03`.

## Executive Summary & Refutation of Round 1 Premise

Round 1 rated `CHEMBL107280` as `PROMISING_NOVEL` based on `"0 ChEMBL off-targets & 0 PubMed NNMT hits"` and `LE ~ 0.51`. **That premise was a database-filter artifact.** The pre-fetch queried only `nM` records (`chembl_total_nM_records: 0`), missing **four direct in vivo pharmacology/lethality records for `CHEMBL107280` itself** (`CHEMBL1123065`, Houlihan et al. *J Med Chem* 1985, `PMID:3965710`), **39 activity records across five `>= 0.70` Tanimoto analogs**, **severe CNS/sedative/lethality amplification in its predicted *N*-deethylated metabolite `CHEMBL107281`**, and a critical **`3-Br ↔ 3-CF3` bioisosteric link (`64.3%` Tanimoto) to Phase II clinical failure cinromide (`CHEMBL93233`, BW-122U)**—a potent (`IC50 280–500 nM`) allosteric inhibitor of the neutral amino acid transporter **`SLC6A19`/`B0AT1` (`CHEMBL5724588`)**. Composition-of-matter **FTO is clear** (expired Burroughs Wellcome patents; 0 direct compound claims), so this is **not** a `PATENT_BLOCK`. However, **CNS/metabolite toxicity, the `B0AT1`/Hartnup NAD⁺-depletion paradox, rapid first-pass PK, electrophilic cinnamamide liability, unvalidated NNMT binding (`md_verdict = null`), and missing AMES/hERG/DILI/QT data** decisively mandate **`DOWNGRADE_RISK`**.

## FTO & Liability Summary Matrix

| Domain | Key Verified Finding / Flag | Severity | Status / Go-No-Go Gate |
| :--- | :--- | :--- | :--- |
| **Composition-of-Matter FTO** | `US4041071` (1977) & `US4309444` (1982, CF3 cinnamamides) expired; 0 direct patent hits in PubChemLite / Google Patents for `93040-60-9` / InChIKey | LOW | **Clear FTO**; NOT `PATENT_BLOCK` |
| **IP Defensibility / Method-of-Use** | 1985 Sandoz prior art (`PMID:3965710`) + crowded NNMT patents (`US11401243B2`, `WO2022211627A1`, `WO2025129168A1`) | MODERATE | Weak commercial moat for repurposing |
| **Direct ChEMBL Off-Target / Tox** | **4 missed records** (`PMID:3965710`): rat i.p. `LD50 = 333.3 mg/kg`, mouse ataxia `ED50 = 90.0 mg/kg`, `ND50/RD50 > 75.0 mg/kg` | HIGH | Contradicts Round 1 `"0 off-targets"` |
| **Analogs `>= 0.70` Tanimoto** | 5 analogs / 39 records: CNS sedation, narrow TI (`ND50/ED50 = 0.90`), rat `LD50 275–400 mg/kg`, BMDM `CC50 < 10 µg/mL` (`CHEMBL3394288`) | HIGH | Class-wide CNS & cytotoxicity signal |
| **Bioisostere `B0AT1`/`SLC6A19`** | Cinromide (`CHEMBL93233`, `64.3%` sim., `3-Br` vs `3-CF3`) inhibits `SLC6A19` at `IC50 280–500 nM` (`PMID:34718128`, `PMID:39174516`) | CRITICAL | Risk of Trp loss → niacin/NAD⁺ depletion |
| **Active/Toxic Metabolites** | *N*-deethyl `CHEMBL107281`: rat `LD50 259.6 mg/kg`, ataxia `42.9 mg/kg`, hexobarbital `RD50 17.2 mg/kg` (`>4.4×` parent); acid `35.8×` AUC (cinromide analog) | CRITICAL | Likely driver of CNS & chronic load |
| **Electrophilicity / GSH Stability** | Conjugated *trans*-cinnamamide (attenuated Michael acceptor); 8 Cys in `P40261`; cinromide 3CL-Pro `11–37%` at `20 µM`; no GSH data | MODERATE–HIGH | Require GSH/Cys trapping & reversibility |
| **Assay Interference** | Cinromide shows HDAC6 substrate-dependent artifact (`54.9%` vs `11.1%`) & firefly luciferase `25.6 µM` vs PMP22 `80.9 nM` | MODERATE | Orthogonal LC-MS NNMT assay required |
| **PK & Free-Concentration Margin** | Cinromide human Phase II (`900 mg PO`, `PMID:7341282`): `t1/2 = 0.73 h`, `CL/F = 135 L/h`; `Cmax,u/IC50(B0AT1) = 1.5–7.7×` (`fu 0.05–0.25`) | HIGH | Off-target window inverted; TID impractical |
| **On-Target NNMT Validation** | `consensus = -8.641 kcal/mol`, `md_verdict = null`, `max_tanimoto = 0.2639`; lacks pyridine N typical of NNMT hits (`HBA = 1`) | HIGH | Zero biochemical `IC50`/`Ki` or selectivity |
| **AMES / hERG / DILI / QT** | No compound-specific GLP data; class cinnamamides mostly Ames-negative with halogenated exceptions; acute CNS & metabolic burden | HIGH | Full IND-enabling panel mandatory |

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

- **Public-Domain Composition of Matter:** No active patent explicitly claims `CHEMBL107280` (`93040-60-9` / `FCIHMGBPVMONLW-VOTSOKGWSA-N`). Exact-string Google Patents queries returned 0 matches, and PubChemLite reports 0 direct patent entries. The foundational scaffold is covered by **expired** Burroughs Wellcome patents invented by Eugene M. Grivsky:
  - **`US4041071`** (filed 1975-07-17; issued 1977-08-09): *"Anti-convulsant cinnamide compounds"* (halo-cinnamamides including cinromide / BW-122U) — **Expired**.
  - **`US4309444`** (filed 1980-03-10; issued 1982-01-05): *"Biologically active amides"* — explicitly expands aromatic substituents to include **trifluoromethyl** paired with *N*-alkyl groups — **Expired**.
  - Related expired family members: **`US4091112`**, **`US4179524`**, **`US4190674`**.
- **Academic Prior Art:** Sandoz, Inc. disclosed `CHEMBL107280` in `J Med Chem 1985, 28(1):28–31` (`PMID:3965710`, `DOI:10.1021/jm00379a007`), and related *m*-CF3 cinnamamide SAR appeared in `J Med Chem 1981` (`CHEMBL1121891`, `PMID:7241510`, `DOI:10.1021/jm00137a010`). These preclude any composition-of-matter novelty claim.
- **Surrounding Active Patent Landscape (NNMT & SLC6A19):** Modern NNMT inhibitor patents focus on distinct heteroaromatic/nicotinamide-mimetic scaffolds rather than cinnamamides, including **`US11401243B2` / `US20200102274A1`** (University of Texas System; quinoline NNMT inhibitors for metabolic/obesity/muscle), **`WO2022211627A1`** (small-molecule NNMT inhibitors for cancer/metabolic/neurodegeneration), and **`WO2025129168A1`** (triazolone-piperidine NNMT inhibitors). Meanwhile, active SLC6A19/B0AT1 filings (e.g., Jnana Therapeutics, Zydus) broadly cover fluorinated/CF3 aromatic inhibitors for metabolic disease and PKU. **FTO conclusion:** Unblocked for experimental research and non-infringing scaffold use, but **weakly defensible** for commercial method-of-use protection.

---

## 2. ChEMBL Direct Hits, Close Analogs (`>= 0.70`), Metabolites & Bioisostere

Querying all ChEMBL units (removing the `nM`-only filter) exposes an extensive CNS-depressant, anticonvulsant, and acute-lethality SAR surrounding `CHEMBL107280`, plus major off-target pharmacology in its immediate `3-Br` bioisostere:

| ChEMBL ID | Sim. (%) | Key Structural Change | Verified Quantitative Activity / Toxicity | Source / Doc / PMID |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL107280`** | **100.0** | Parent (`N-Et`, `3-CF3`) | Rat i.p. `LD50 = 333.3 mg/kg` (1.37 mmol/kg, 2 h); mouse ataxia `ED50 = 90.0 mg/kg`; LORR `ND50 > 75.0 mg/kg`; hexobarbital `RD50 > 75.0 mg/kg` | `CHEMBL1123065` / `PMID:3965710` |
| `CHEMBL4463227` | 80.5 | `N-propyl` | Oral mouse PTZ anticonvulsant `EC50 = 9,600 nM` (`pChEMBL 5.02`) | `CHEMBL4359862` / `PMID:31376564` |
| `CHEMBL321856` | 75.0 | `N-(2-OH-butyl)` | Rat `LD50 = 333.3`; ataxia `90.0`; docility `87.5`; LORR `92.9`; anticonv. `ED50 = 64.4`; rotarod `ND50 = 57.9` (`TI = 0.90`); `RD50 = 68.8 mg/kg`; monkey sleep: NA | `CHEMBL1123065` / `PMID:3965710` |
| `CHEMBL420853` | 73.8 | `N-(2-OH-ethyl)` | Rat `LD50 = 400.0`; ataxia `116.7`; docility `78.6`; LORR `185.7`; anticonv. `100.0`; rotarod `ND50 = 115.8`; `RD50 = 66.7 mg/kg` | `CHEMBL1123065` / `PMID:3965710` |
| `CHEMBL107915` | 72.5 | `N-methyl` | Rat `LD50 = 275.0`; ataxia `120.0`; docility `92.9`; LORR `200.0`; anticonv. `84.1`; `ND50 = 149.0`; `RD50 = 76.3`; **Cebus monkey sleep ratio = 0.5× methaqualone (15 mg/kg PO)**. qHTS (`CHEMBL1201862`): Pol ι `707.9 nM` (`inactive`), Gαs `891.3 nM` (`inactive`), BCR `6.5 µM` (`inconclusive`) | `PMID:3965710`; `CHEMBL1201862` |
| `CHEMBL3394288` | 70.0 | `N-OH` (hydroxamate) | Mouse BMDM cytotoxicity **`CC50 < 10.0 µg/mL` (`< ~43 µM`)**; mycobacterial `MIC50 7.1–12.8 µg/mL`; HCV 1b `43%` at `10 µM` | `PMID:35307568`; `PMID:25490700` |
| **`CHEMBL107281`** | 61.0 | **Metabolite (`N-deethyl`, `NH2`)** | Rat i.p. **`LD50 = 259.6 mg/kg` (1.21 mmol/kg)**; mouse ataxia **`42.9`**; docility `37.5`; LORR `54.5`; anticonv. `49.5` (i.p.) / `23.2` (p.o.); rotarod `ND50 = 46.9`; **`RD50 = 17.2 mg/kg`** (`>4.4×` parent); mouse p.o. `LD50 = 600 mg/kg` | `PMID:3965710`; `PMID:7241510` |
| `CHEMBL2387748` | 62.5 | **Metabolite (acid, `COOH`)** | `pKa = 4.6`; GLIC ion-channel antagonist `IC50 = 25.3 µM` (`CHEMBL2384996`); inactive on *M. tb* InhA (`>1 mM`, `CHEMBL4402593`) | `CHEMBL2384996` |
| **`CHEMBL93233` (Cinromide)** | **64.3** | **Bioisostere (`3-Br` vs `3-CF3`, Ph II)** | **Human `SLC6A19`/`B0AT1` (`CHEMBL5724588`): `IC50 = 280 nM` (FLIPR), `370 nM` (MDCK uptake), `500 nM` (depolarization)**; HDAC6 `54.9%` vs `11.1%` (substrate-dependent); luciferase `25.6 µM` vs PMP22 `80.9 nM`; SARS-CoV-2 3CL-Pro `11–37%` at `20 µM` | `CHEMBL5723379`; `PMID:34718128`; `CHEMBL4808148`; `CHEMBL4495564` |

*(Accuracy note: `CHEMBL107915` qHTS curve-fits of `707.9 nM` on DNA pol ι [`CHEMBL5391`] and `891.3 nM` on Gαs [`CHEMBL4377`] are explicitly labeled `inactive` in ChEMBL/PubChem metadata and are NOT cited as confirmed off-target hits.)*

### Critical Mechanistic Red-Team Discovery: The `B0AT1`/Hartnup NAD⁺ Paradox

Because `3-CF3` and `3-Br` are classic lipophilic/electronic bioisosteres (cf. `CHEMBL1121891` explicitly testing `m-CF3` to mimic halogen electronics in cinnamamides), `CHEMBL107280` carries high probability of retaining sub-micromolar **`SLC6A19`/`B0AT1`** inhibition (`PMID:39174516` defines the extracellular allosteric vestibule pocket). Loss-of-function mutations in `SLC6A19` cause **Hartnup disease**, impairing intestinal/renal uptake of **tryptophan**—the precursor for *de novo* niacin/**NAD⁺** biosynthesis—precipitating **pellagra-like niacin/NAD⁺ deficiency** (photosensitive dermatitis, ataxia, neuropsychiatric symptoms). Thus, off-target `B0AT1` blockade would **directly oppose NNMT inhibition's anti-aging NAD⁺-sparing thesis**, while independently inducing amino-acid restriction, FGF21/GLP-1 elevation (`PMID:34718128`), and weight loss that confound metabolic phenotyping.

### NNMT Binding-Site & Selectivity Reality Check

Docking placed `CHEMBL107280` at `TYR20/LEU164/ASP167/ALA168/ASP197/ALA198/SER201/TYR204/SER213/ALA247` (the canonical nicotinamide pocket; `P40261` mutagenesis confirms `Tyr20` and `Asp197` loss-of-function). However: (1) `CHEMBL107280` has **no MD validation (`md_verdict = null`)**, `max_tanimoto = 0.2639` vs known NNMT ligands, and only **`HBA = 1`** (carbonyl O), lacking the pyridine ring nitrogen that anchors benchmark nicotinamide-pocket inhibitors such as `JBSNF-000088` (`CHEMBL4206972`, `IC50 1.39–2.37 µM`, `PMID:29433927`, `PMID:36288465`, `PMID:34458733`) and uncompetitive probe `CHEMBL5220889` (`IC50 12 nM`, `CHEMBL5214992`, `PMID:36288465`). (2) Modern NNMT leads already achieve sub-nM to low-nM potency without Michael acceptors or CNS-sedative alerts (`CHEMBL4553052` `Ki 0.19 nM`, `PMID:31589440`; `CHEMBL5408922` `Ki 1.2 nM`, `PMID:37523719`; peptide `CHEMBL4867273` `IC50 0.15 nM`, `PMID:34267879`; peptide-to-small-molecule `CHEMBL5194905` `IC50 1.1 nM`, `PMID:35904556`). (3) Human **INMT** shares **~53% sequence identity (~67% similarity)** with NNMT (and PNMT is in the same cytosolic *N*-methyltransferase fold), mandating direct **INMT/PNMT** counter-screens.

---

## 3. Structural Alerts, GSH Reactivity & Assay-Interference Risks

*(Environment note: RDKit was unavailable locally; SMARTS-level alert assessment is structural/literature-based.)*
- **Conjugated Michael Acceptor (*trans*-cinnamamide):** The α,β-unsaturated amide (`Ar-CH=CH-C(=O)NHEt`) is substantially less electrophilic than cinnamaldehyde, yet remains a soft electrophile capable of slow/reversible thiol addition (Nrf2/ARE induction or off-target Cys modification). Notably, `P40261` contains **8 cysteines (`Cys50, 75, 115, 141, 159, 165, 170, 177`)**—and electrophilic α-chloroacetamides covalently modify a SAM-pocket cysteine (`CHEMBL4229400`, `PMID:29731364`), yet showed *poor cellular NNMT engagement relative to off-targets*, highlighting high proteomic selectivity risk for chronic electrophilic dosing. Cinromide's weak inhibition (`11.1–37.1%` at `20 µM`) of the catalytic-Cys protease SARS-CoV-2 3CL-Pro (`CHEMBL4495564`) warrants direct **GSH/L-cysteine adduct trapping (pH 7.4, ±S9)** rather than assuming inertness.
- **Metabolic Soft Spots:** The *N*-ethyl amide is primed for **CYP *N*-deethylation** (generating the far more toxic `CHEMBL107281`) and **amidase/esterase hydrolysis** (to `CHEMBL2387748`, `3-CF3-cinnamic acid`). The `m-CF3` aryl ring resists *para*-hydroxylation but can undergo epoxidation/ring oxidation; *E/Z* photoisomerization of the cinnamoyl olefin should also be tracked.
- **Assay Interference:** No classic PAINS core (quinone/rhodanine/catechol), but hydrophobic neutral fragment (`aLogP 2.85`, low `PSA 29.1 Å²`) plus cinromide's **substrate-dependent HDAC6 artifact** (`54.85%` commercial vs `11.14%` custom peptide, `CHEMBL4808148`) and **firefly luciferase inhibition** (`25.57 µM` vs `80.9 nM` PMP22 reporter readout, `CHEMBL1201862`) mandate **detergent-controlled, orthogonal LC-MS/MS NNMT activity** (quantifying MNA formation) and DLS solubility/aggregation checks.

---

## 4. Clinical PK, Free-Concentration Math (`Cmax,u` vs `IC50`/`Kd`) & Dosing Feasibility

ClinicalTrials.gov lists **0 interventional trials** testing any small-molecule NNMT inhibitor (`NCT04052464` diagnostic; `NCT01144169` hydroxychloroquine RCC, terminated). To quantify human PK plausibility for `CHEMBL107280`, we anchor to **Phase II human PK of its `3-Br` bioisostere cinromide** (`PMID:7341282`, `DOI:10.1007/bf00637516`, Wilensky et al. 1981: `n = 8` epileptic patients on phenytoin, single **`900 mg PO` [`3.57 mmol`]** dose):
- **Rapid First-Pass Clearance & Short `t1/2`:** Median **`CL/F = 135 L/h`** (`>1.5×` hepatic blood flow, implying extensive first-pass extraction and low `F`), `Tmax = 0.5–2.5 h`, and median parent **`t1/2 = 0.73 h`** (`k_e = 0.950 h⁻¹`)—vs amide metabolite `1.65 h` and acid metabolite `4.85 h`. Observed `AUC` ranges (reported in abstract units `microM/l` over 36 h): parent `5–89`, amide `77–185`, acid `632–1,777`. **Predicted steady-state metabolite:parent ratios: `3.8×` (amide) and `35.8×` (acid).** *(By comparison, `JBSNF-000088` mouse PK at `10 mg/kg PO`: `Cmax = 3,568 ng/mL`, `Tmax = 0.5 h`, `t1/2 = 0.4 h` PO / `0.5 h` IV, `F ≈ 40%`.)*
- **Theoretical NNMT `Kd` from Docking (`ΔG = -8.641 kcal/mol`):** At `298.15 K`, `Kd = 464 nM` (`pKd 6.33`, `LE = 0.508 kcal/mol/HA`, `LLE = 3.48`); at `310.15 K`, **`Kd = 815 nM` (`pKd 6.09`)**. Because docking routinely overestimates fragment binding by `5–20×`, realistic NNMT potency if active is `2–10 µM`.
- **1-Compartment Oral Simulation (`900 mg PO`, `CL/F = 135 L/h`, `k_a = 1.5 h⁻¹`, `k_e = 0.950 h⁻¹`):** `AUC_calc = 26.4 µM·h`, `Tmax = 0.83 h`, **`Cmax,total = 11.41 µM`** (bolus ceiling `25.11 µM`), **`C_avg,ss,total (q8h, 2.7 g/day) = 3.31 µM`**. Because plasma `fu` is **unreported**, we evaluate `fu = 0.05, 0.10, 0.25`:

| Assumed `fu` | `Cmax,u` (nM) | `C_avg,ss,u` q8h (nM) | `Cmax,u / IC50` (`B0AT1` 370 nM) | `Cmax,u / Kd` (NNMT dock 815 nM) | `C_avg,ss,u / IC50` (frag. 2 µM) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0.05** | 570 | 165 | **1.54×** | 0.70× | **0.08×** |
| **0.10** | 1,141 | 331 | **3.08×** | 1.40× | **0.17×** |
| **0.25** | 2,852 | 826 | **7.71×** | 3.50× | **0.41×** |

**Translational Takeaway:** Even at an extreme **`2.7 g/day` (`900 mg TID`)** dose, `C_avg,ss,u` fails to cover a realistic `2 µM` fragment `IC50` (`0.08–0.41×`), while **`Cmax,u` exceeds cinromide's `B0AT1` `IC50` by `1.5–7.7×`**, saturating the *wrong* target—and driving **`~3.8×` exposure to the more neurotoxic *N*-deethyl metabolite `CHEMBL107281`** plus **`~35.8×` acid metabolite burden**. **Chronic geroprotective dosing is infeasible; pulse dosing is incompatible with `t1/2 ~ 0.7 h` reversible inhibition.**

---

## 5. AMES / hERG / DILI / QT Safety & Required Counter-Screen Plan

- **No Compound-Specific GLP Safety Data:** Neither `CHEMBL107280` nor cinromide has public standardized `hERG IC50`, `QT/QRS`, `AMES` (TA98/TA100 ±S9), `micronucleus`, or `DILI` incidence data (cinromide stalled in Phase II due to limited efficacy/sedation prior to modern ICH S7B/M3 profiling).
- **Class-Level Risk:** Simple cinnamamides are generally Ames-negative and non-cytotoxic in HepG2 up to `50–100 µM`, **but halogenated exceptions occur**, and `CHEMBL3394288` (`70%` sim.) shows BMDM `CC50 < 10 µg/mL`. Low `PSA` (`29.1 Å²`) + `aLogP 2.85` predicts **high BBB penetration** (`Kp,uu` liability explaining methaqualone-like sedation/ataxia and `RD50 = 17.2 mg/kg` in `CHEMBL107281`). High daily dose potential (`>500 mg/day`) amplifies **idiosyncratic DILI / reactive-metabolite risk** (Uetrecht rule of thumb: `<10–50 mg/day` target for chronic aging drugs).
- **Mandatory Go/No-Go Experimental Gate (Before Any In Vivo Study):**
  1. **Orthogonal NNMT biochemical assay** (LC-MS/MS MNA readout ±0.01% Triton X-100; confirm `IC50 <= 5 µM` & reversible kinetics; counter-screen **INMT, PNMT, NAMPT, COMT**; target `>= 10×` selectivity).
  2. **Human `SLC6A19`/`B0AT1` counter-screen** (MDCK uptake / FLIPR; **abort if `B0AT1 IC50 < 10× NNMT IC50`**).
  3. **GSH / L-cysteine stability** (pH 7.4, 37 °C, 24 h ±human liver microsomes/S9; identify `CHEMBL107281` & `CHEMBL2387748` formation rates; require `>80%` parent remaining and no irreversible adducts).
  4. **ADME & Safety Panel:** Human/mouse `CLint`, `fu,p`, `MDCK-MDR1` efflux/`Kp,uu`, **mini-Ames (±S9)**, **hERG patch clamp** (`IC50 > 30× Cmax,u`), **CYP inhibition/TDI (1A2/2C9/2C19/2D6/3A4)**, **HepG2/PHH cytotoxicity**, and **GABA_A / Na_V / Ca_V CNS safety panel** given the anticonvulsant/sedative chemotype.

**Bottom Line:** Downgrade from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`**. Unless orthogonal NNMT assays unexpectedly confirm sub-micromolar, reversible, `B0AT1`-clean potency with minimal *N*-deethylation, prioritize non-electrophilic pyridine-carboxamide or small-molecule uncompetitive NNMT leads (e.g. `CHEMBL5220889` series).

## Verified References
- **Direct/Analog CNS & Metabolite SAR:** `CHEMBL1123065` (`PMID:3965710`, `DOI:10.1021/jm00379a007`); `CHEMBL1121891` (`PMID:7241510`, `DOI:10.1021/jm00137a010`); `CHEMBL4359862` (`PMID:31376564`); `CHEMBL5143637` (`PMID:35307568`); `CHEMBL3392986` (`PMID:25490700`); `CHEMBL1201862`; `CHEMBL2384996`.
- **Cinromide Human PK & `B0AT1`/`SLC6A19`:** `PMID:7341282` (`DOI:10.1007/bf00637516`); `CHEMBL5723379` (`DOI:10.6019/CHEMBL5723379`); `CHEMBL5036351` (`PMID:34718128`, `DOI:10.1016/j.bmcl.2021.128421`); `PMID:39174516` (`DOI:10.1038/s41467-024-51748-1`); `CHEMBL4808148`; `CHEMBL4495564`.
- **NNMT Benchmarks & Structural Biology:** UniProt `P40261`; `CHEMBL2346486`; `CHEMBL4184280` (`PMID:29433927`); `CHEMBL5214992` (`PMID:36288465`); `CHEMBL5223061` (`PMID:34458733`); `CHEMBL4229400` (`PMID:29731364`); `CHEMBL4414609` (`PMID:31589440`); `CHEMBL5360633` (`PMID:37523719`); `CHEMBL4808207` (`PMID:34267879`); `CHEMBL5137077` (`PMID:35904556`).
- **Patents & Trials:** Expired `US4041071`, `US4309444`, `US4091112`, `US4179524`, `US4190674` (Burroughs Wellcome); surrounding NNMT `US11401243B2`, `US20200102274A1`, `WO2022211627A1`, `WO2025129168A1`; ClinicalTrials.gov `NCT04052464`, `NCT01144169`.