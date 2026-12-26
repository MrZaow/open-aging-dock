<!-- task_key=deep_red_team:cd38_CHEMBL125343:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL125343` vs. Human CD38 (`CHEMBL4660`)

**Verdict: `DOWNGRADE_RISK`** *(Downgraded from Round 2 `PROMISING_NOVEL`; **no active third-party patent block**, but substantial unmitigated ADME/PK, reactive-metabolite, off-target metabolite, assay-artifact, stereochemical, and docking-validity liabilities prohibit advancing as a validated CD38 lead without orthogonal wet-lab gating.)*

---

## 1. Executive Summary & Decision Drivers

`CHEMBL125343` (`C29H33NO3S`, MW `475.65`, InChIKey `ZMZIELBWSYWKMY-OLVCOQPYSA-N`) is **compound 39** from Evans et al. (*J. Med. Chem.* 1992, 35:3919–3927; `PMID:1331449`, `DOI:10.1021/jm00099a020`, `CHEMBL1125325`), Merck's foundational non-peptide oxytocin (OT) antagonist campaign. While **all 1990s Merck patents covering the spiroindene/camphorsulfonyl core are expired** and no active CD38 patent claims this chemotype (no `PATENT_BLOCK`), five high-severity risks force a **`DOWNGRADE_RISK`** call:

1. **Zero experimental CD38 activity & docking caveats:** `0` bioactivity records on `CHEMBL4660` (`UniProt:P28907`; `1,284` total target records). Docked contacts omit the catalytic nucleophile **Glu226** and include `NA7402_A` (likely a non-protein `Na+` ion HETATM artifact).
2. **Lipophilicity / free-concentration burden:** `ALogP = 5.19` (**1 Lipinski Ro5 violation**), `TPSA = 54.45 Å²`, `HBD = 0`. High PPB (`fu` ~`0.005–0.02`) drives unrealistic total `Cmax` requirements unless true potency is ≤`22 nM` (far exceeding realistic hit rates).
3. **Metabolite-driven GPCR re-activation & reactive-alkene alerts:** ChEMBL MLSMR flags the camphor C2 **ketone**; reductive metabolism to a C2-OH alcohol mirrors **`CHEMBL126999`**, which turns **on** OT antagonism (`IC50 = 340 nM`). Unflagged **3-phenyl-1*H*-indene C2=C3 alkene** poses CYP-mediated **2,3-epoxidation** (Ames/DILI) liability.
4. **High $\varepsilon$-NAD assay-artifact risk:** Extended phenyl-indene conjugation (UV absorption ~`250–300 nm`) overlaps standard CD38 $\varepsilon$-NAD fluorescence readout ($\lambda_{ex}$ `292–300 nm`, $\lambda_{em}$ `410–413 nm`), compounded by colloidal aggregation risk at `ALogP = 5.19`.
5. **Catalog stereochemistry ambiguity:** Standard InChI encodes `/t22?,29-/m1/s1` (undefined C4 bridgehead epimer), risking purchase of a mismatched stereoisomer.

---

## 2. Compound Identity, Stereochemistry & Target-Pocket Audit

| Descriptor | `CHEMBL125343` | Benchmark `78c` (`CHEMBL3426034`) | Benchmark `MK-0159` |
| :--- | :--- | :--- | :--- |
| Formula / MW | `C29H33NO3S` / `475.65` | `C21H23N3O3S` / `413.54` | *n.r. in ChEMBL query* |
| `ALogP` / Ro5 Viol. | **`5.19`** / **1** | `4.05` / `0` | *n.r.* |
| `TPSA` / `HBD` / `HBA` / `RTB` | `54.45 Å²` / `0` / `3` / `4` | `65.38 Å²` / `1` / `7` / `7` | *n.r.* |
| QED / Heavy Atoms | `0.6115` (`0.61`) / `34` | `0.59` / `29` | *n.r.* |
| `hCD38 IC50` / `Ki` | **Not tested** (`0` records) | **`7.3 nM`** / **`0.3 nM`** (`mCD38 1.9 nM`) | **`22 nM`** (`mCD38 3 nM`, `rCD38 70 nM`) |
| Key Reference | `PMID:1331449` (`CHEMBL1125325`) | `PMID:25828863` (`CHEMBL3425493`, `PDB:8D0M`) | `PMID:35762533` (*J Med Chem* 2022) |

* **Stereochemical defect:** ChEMBL's `compound_record` names `CHEMBL125343` as `(1S,4R)-bicyclo[2.2.1]heptan-2-one`, yet its canonical SMILES/InChI leaves C4 (`22?`) unspecified. Single-diastereomer verification (`1H`/`13C` NMR, chiral HPLC, optical rotation) is mandatory prior to assaying.
* **CD38 pocket & computational sanity:** Human CD38 (`UniProt:P28907`, 300 aa) contains `W125`, `K129`, `E146`, `D155`, `D156`, `V185`, `S186`, `W189`, `T221`, essential disulfide `C119–C201` (`PMID:7961800`), and catalytic nucleophile **`E226`**. Reported docking contacts (`ASP155_A`, `ASP156_A`, `GLU146_A`, `LYS129_A`, `NA7402_A`, `SER186_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL185_A`) **omit `GLU226_A`** and include **`NA7402_A`** (non-protein ion/HETATM contact). Consensus score `-11.672 kcal/mol` nominally implies $K_d \approx 2.78\text{ nM}$ at 298 K (`LE = 0.343`), an **extreme over-prediction** relative to the modest `md_interaction_kcal = -19.05 kcal/mol` (non-free-energy enthalpic interaction lacking desolvation/entropy penalties for burying an `ALogP 5.19` ligand). Notably, both **78c** (`PDB:8D0M`, 2.04 Å) and recent CNS-penetrant analogs (`PMID:42866454`) act via **uncompetitive ADPR-adduct** stabilization; a bulky neutral camphorsulfonamide lacks the flat heteroaromatic pyridine/quinoline/thiazole pharmacophore for $\pi$-stacking with ADPR and `Trp189`.

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

| Patent / Publication | Assignee | Filing / Priority | Status / Expiry | Relevance to `CHEMBL125343` + CD38 |
| :--- | :--- | :--- | :--- | :--- |
| **`US5091387A`** (*Spirocyclic oxytocin antagonists*) | Merck & Co., Inc. | Priority 1990 / filed 1991; granted Feb 25, 1992 | **EXPIRED** (Feb 28, 1996, non-payment of fees per USPTO) | Covers Merck spiroindenepiperidine OT scaffold; public domain. |
| **`US5204349A`** (*Amide-subst. spiroindanylcamphorsulfonyl*) | Merck & Co., Inc. | Filed Sep 16, 1991; granted Apr 20, 1993 | **EXPIRED** (20-yr term elapsed ~2011) | Related spiroindanyl-camphorsulfonyl series; expired. |
| **`US5693643A`** (*Hydantoin/succinimide spiroindanyl-CS*) | Merck & Co., Inc. | Filed Sep 16, 1991; granted Dec 2, 1997 | **EXPIRED** (term elapsed) | Derivative family; expired. |
| **`EP0450761A1` / `CA2037287A1`** | Merck & Co., Inc. | Early 1990s | **EXPIRED** (20-yr term elapsed) | Regional counterparts; expired. |
| **`PMID:1331449`** (`DOI:10.1021/jm00099a020`) | Merck Res. Labs | Published 1992 | **Prior art (public)** | **Blocks novel composition-of-matter (CoM)** claims on `CHEMBL125343` itself; new-use/analog IP only. |
| **`WO2016087975A1` / `US9840496B2`** (CD38, 78c class) | GSK IP (No. 2) Ltd. | Priority Dec 3, 2014; US filed Nov 19, 2015 | **ACTIVE** (~Dec 2034 / Nov 2035) | Chemically orthogonal thiazoloquin(az)olin(on)es (`max_tanimoto = 0.129`); no claim overlap. |
| **`WO2021087087A1`** (CD38, MK-0159 class) | Mitobridge, Inc. | Filed Oct 29, 2020 | **ACTIVE** (~Oct 2040) | Orthogonal indole-7-carboxamide/pyrrolopyridine core; no claim overlap. |

**FTO takeaway:** **Low third-party infringement risk** (`FTO clear` for research & evaluation; `no PATENT_BLOCK`), *but* **weak commercial protectability** for `CHEMBL125343` unmodified (no CoM IP; would require patenting a novel method-of-use for CD38/aging or developing new polar analogs). Broad combination/general-definition mentions of camphorsulfonyl/spiroindene motifs in unrelated CD38-antibody patents do not claim this small molecule as a CD38 inhibitor. **ClinicalTrials.gov:** `0` trials found for `CHEMBL125343`, `L-366,509`, `L-368,899`, or `MK-0159`.

---

## 4. ChEMBL Close-Analog Selectivity & Privileged-Scaffold SAR

Querying ChEMBL returned **`2` compounds at `≥0.70` Tanimoto** (`CHEMBL125343` + `CHEMBL341119`), **`49` at `≥0.50`**, **`1` exact `3-phenyl-spiro[1H-indene-1,4'-piperidine]`**, **`39` `10-camphorsulfonyl-piperidines`**, and **`352` `spiro[1H-indene-1,4'-piperidines]`**.

| Analog / Core | Tanimoto | Target(s) | Potency (`nM`) | Doc / Source | Implication |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL125343`** (key `39`) | `1.000` | OT / V1 / V2 | `>10,000` / `>100,000` / `>100,000` | `CHEMBL1125325` (`PMID:1331449`) | Clean on OT/AVP; **untested on CD38/hERG/CYPs** |
| **`CHEMBL341119`** (spirofluorene) | **`0.700`** | OT / V1 / V2 | `>10,000` / `>10,000` / `>10,000` | `CHEMBL1125325` (`PMID:1331449`) | Only `≥0.70` neighbor; no safety data |
| `CHEMBL126962` / `CHEMBL420144` | `0.656` | OT / V1 / V2 | **`1,800`** / `>10,000–100,000` | `CHEMBL1125325` / `PMID:8258821` | Unsubst. spiroindene regains µM OT binding |
| `CHEMBL126717` (homospiro) | `0.597` | OT / V1 / V2 | **`1,100`** / **`7,900`** / `>10,000` | `CHEMBL1125325` | Slight ring tweak activates OT & V1 |
| `CHEMBL339698` (2,3-diBr) | `0.621` | OT / V1 / V2 | **`4,500`** / `>100,000` | `CHEMBL1125325` | **Evidences reactive indene C2=C3 alkene** |
| `CHEMBL341482` (2,3-diOH, key `40`) | `0.597` | OT / V1 / V2 | `>100,000` (all) | `CHEMBL1125325` | Analog of putative epoxide-hydrolysis diol |
| **`CHEMBL126999`** (C2-OH indane) | `<0.55` | OT / V1 / V2 | **`340`** / `30,000–45,000` | `CHEMBL1125325` | **Reduced C2-OH boosts OT affinity >30×!** |
| `CHEMBL339681` (**L-366,509**, key `1`) | `<0.55` | OT / V1 / V2 | **`780`** / `83,000–89,000` | `PMID:1331449`, `PMID:8423533` | Soluble polar pivot (`ALogP 3.41`, `TPSA 94.9`) |
| `CHEMBL488773` (benzhydrylpip) | `0.585` | MCF7/HeLa/HepG2 | `60.4–79.2%` survival | `CHEMBL1137717` (`PMID:18973966`) | Mild broad antiproliferative signal (HepG2 72.6%) |
| `CHEMBL1382885` (*o*-tolylpip) | `0.569` | APEX1 / *Pf* / HepG2 | `211.9` / `165.1` / `8,912.5` | `CHEMBL1201862` (PubChem) | Multi-assay promiscuity (`12` hits incl. Geminin) |
| `CHEMBL1318934` (diMe-pip) | `<0.55` | EHMT2 / *Pf* | `891.3` / `1,852.6` | `CHEMBL1201862` (PubChem) | Sub-µM epigenetic hit on camphorsulfonyl-pip |
| `spiro[1H-indene-1,4'-pip]` core | Substruct. (`n=352`) | VAChT, SSTR1/2, NK1/2, C5aR1 | **`0.25–300`** (`Ki`/`IC50`) | `PMID:8057300`, `9632348`, `9873524` | Privileged CNS/GPCR core (basic/urea series) |

**Selectivity gap:** Among **`200` `spiro[1H-indene-1,4'-piperidine]` compounds** checked in ChEMBL, **`0` hERG (`CHEMBL240`) and `0` CYP3A4/2D6/2C9 (`CHEMBL340`/`289`/`3356`) records** exist. Absence of data is **not** absence of liability.

---

## 5. Structural Alerts, Reactive Metabolites & Assay Interference

* **ChEMBL MLSMR structural alerts (`2` hits):**
  * `Ketone` (`alert_id 1029`, `[#6]-C(=O)-[#6]`): Camphor C2 bicyclic ketone. Not a Michael acceptor, *but* a substrate class for hepatic **carbonyl / aldo-keto reductases (CBR/AKR)**. Reduction yields a C2-*endo*/*exo* secondary alcohol motif structurally analogous to **`CHEMBL126999` (`OT IC50 = 340 nM`)** — creating a **metabolite-driven GPCR off-target hazard** (uterine/social/neuroendocrine OT antagonism).
  * `Hetero_hetero` (`alert_id 1064`, `*[N,S,O]-&!@[N,S,O][#6]`): Matches the acyclic `S–N` sulfonamide bond. **Explicit classification: benign MLSMR false positive** (tertiary alkyl sulfonamide is chemically stable, not a peroxide/hydrazine/disulfide).
* **Unflagged reactive metabolite (indene 2,3-alkene):** The conjugated **3-phenyl-1*H*-indene C2=C3 double bond** is a classic CYP450 epoxidation soft spot → electrophilic **2,3-indene oxide**, carrying covalent protein-adduct, GSH-depletion, **idiosyncratic DILI**, and **DNA-alkylation / Ames +S9 mutagenicity** risks. Mandatory **GSH-trapping LC-MS/MS** and **5-strain Ames (±S9)**.
* **Assay interference:** (a) **Colloidal aggregation** (`ALogP 5.19`, neutral, planar aromatic tail) can cause steep-Hill false positives in biochemical CD38 screens; (b) **$\varepsilon$-NAD optical interference** — 3-phenyl-1*H*-indene UV absorption tails into the `292–300 nm` excitation band of $\varepsilon$-NAD (`em 410–413 nm`), risking inner-filter/quenching artifacts. *(Note: PubChem returned HTTP 429 during live re-check; prior-round `0/7` PubChem assay count could not be independently re-verified here.)*

---

## 6. PK, Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`) & Aging Feasibility

* **Precedent PK:** `CHEMBL125343` has **no measured PK/ADME/PPB**. By analogy, Merck's polar successor **L-368,899** (`ALogP 1.52`, `TPSA 129.88`, `CHEMBL154668`; `PMID:8126695`) had `t1/2 = 1.7–2.7 h`, non-linear `F = 14–41%`, high hepatic clearance (>70% fecal metabolites, <10% unchanged renal), CNS accumulation, and Phase I discontinuation. **78c** (`CHEMBL3426034`, `ALogP 4.05`, `Sol ≥ 364 µM`) achieves mouse `CL = 21 mL/min/kg`, `Vdss = 1.3 L/kg`, `t1/2 = 3.5–5.3 h`, `F = 87%`, driving **+10% median lifespan** in naturally aged mice (`PMID:35263032`; *Cell Metab* `PMID:29719225`). **MK-0159** (`PMID:35762533`) achieves `F ~ 100%`, `PPB = 79%` (human/mouse; `95%` rat), and zero hERG block at `10 µM`.
* **Required total `Cmax` to reach `Cmax,u = 1× IC50` (IC50 cover) or `9× IC50` (`~IC90`)** (`MW = 475.65`, assumed PPB `98–99.5%` / `fu = 0.005–0.02` typical of neutral `ALogP 5.19` sulfonamides):

| Assumed `hCD38 IC50` | `LE` / `LLE` | `Cmax,tot` @ `fu=0.005` (1× / 9×) | `Cmax,tot` @ `fu=0.01` (1× / 9×) | `Cmax,tot` @ `fu=0.02` (1× / 9×) | Viability |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`22 nM`** *(MK-0159 parity)* | `0.31` / `2.47` | `4.4 µM` (`2,093 ng/mL`) / `39.6 µM` | `2.2 µM` (`1,046 ng/mL`) / `19.8 µM` | `1.1 µM` (`523 ng/mL`) / `9.9 µM` | Marginal (high `LLE` gap) |
| **`100 nM`** *(optimistic hit)* | `0.28` / `1.81` | `20.0 µM` (`9,513 ng/mL`) / `180 µM` | `10.0 µM` (`4,757 ng/mL`) / `90.0 µM` | `5.0 µM` (`2,378 ng/mL`) / `45.0 µM` | **Unfavorable** (`IC90` toxic/insoluble) |
| **`500 nM`** | `0.25` / `1.11` | `100 µM` (`47.6 µg/mL`) / `900 µM` | `50.0 µM` (`23.8 µg/mL`) / `450 µM` | `25.0 µM` (`11.9 µg/mL`) / `225 µM` | **Infeasible** |
| **`1,000 nM`** *(typical hit)* | `0.24` / **`0.81`** | `200 µM` (`95.1 µg/mL`) / `1,800 µM` | `100 µM` (`47.6 µg/mL`) / `900 µM` | `50.0 µM` (`23.8 µg/mL`) / `450 µM` | **Infeasible** (needs `LLE ≥ 5`) |

* **hERG / QT & chronic vs. pulse dosing:** Being a **neutral** tertiary sulfonamide mitigates the classic basic-amine hERG cation-$\pi$ pharmacophore, *but* `ALogP = 5.19` + dual aryls retains neutral-blocker hERG risk (requiring `hERG IC50 ≥ 30× Cmax,u`). For **chronic aging** indications, on-target CD38 liabilities demand caution: (1) **hypothalamic oxytocin suppression & social deficits** (`CD38-/-` mice, `PMID:17287729`) — critical because `TPSA = 54.45 Å²`, `HBD = 0` predicts **BBB passive permeability**; (2) **impaired glucose-stimulated insulin secretion**; (3) **infection/pneumonia risk** (clinical precedent from depleting anti-CD38 mAb daratumumab, `PMID:43175153`, though non-depleting catalytic inhibition is milder); and (4) **tissue heterogeneity** (bone aging depends on osteoblast-intrinsic NAD⁺ rather than systemic CD38 blockade, `PMID:43078656`). **Intermittent/pulse, peripherally restricted** dosing (`TPSA > 90 Å²`, `ALogP < 3.5`) is strongly preferred over chronic systemic exposure of `CHEMBL125343`.

---

## 7. Structured FTO & Liability Summary + Mandatory Gating Plan

| Liability Domain | Severity | Evidence / Basis | Mandatory Next-Step Gate |
| :--- | :--- | :--- | :--- |
| **Patent FTO (3rd-party)** | **LOW** | `US5091387A`/`US5204349A`/`US5693643A`/`EP0450761A1` expired; GSK (`WO2016087975A1`) & Mitobridge (`WO2021087087A1`) orthogonal | Full legal claim-chart if advancing a **new analog** series |
| **CoM IP Protectability** | **HIGH** | `PMID:1331449` public 1992 prior art blocks CoM on `CHEMBL125343` | Redesign core to capture novel CoM IP & polarity |
| **Target Validation / Pose** | **CRITICAL** | `0` CD38 records; `Glu226` missing; `NA7402_A` artifact; `ALogP 5.19` | **Orthogonal `hCD38`/`mCD38` LC-MS/HPLC NAD⁺ assay** (±ADPR, +`0.01%` Tween-20) + **78c** control |
| **Assay Interference** | **HIGH** | `3-Ph-indene` UV tail vs $\varepsilon$-NAD (`292–300 nm`); aggregation | DLS/solubility + non-fluorescent LC-MS/NMR readout |
| **Reactive Metabolite / AMES / DILI** | **HIGH** | Indene C2=C3 CYP 2,3-epoxidation risk; `CHEMBL339698`/`341482` | Hepatocyte/HLM **GSH-trapping LC-MS/MS** + **5-strain Ames (±S9)** |
| **Active Metabolite (OT/AVP)** | **MOD–HIGH** | C2-ketone → alcohol mimics `CHEMBL126999` (`OT IC50 340 nM`) | MetID in HLM/MLM + OT/V1a/V2 screen of C2-OH metabolite |
| **ADME / PPB / `LLE`** | **CRITICAL** | `ALogP 5.19` (Ro5=1); `LLE = 0.81` at 1 µM; `Cmax,tot` 10–100 µM | Kinetic solubility, human/mouse PPB (`fu`), MDCK-MDR1, `t1/2` |
| **hERG / QT / Off-Target** | **MEDIUM** | Neutral (plus) but `ALogP 5.19` (minus); `0` hERG/CYP data; privileged core | Manual patch-clamp **hERG**, CYP 5-isoform IC50/TDI, **SafetyScreen44** (incl. VAChT, SSTR1/2, NK1/2, OT, V1/V2) |
| **Stereochemistry** | **MEDIUM** | InChI `/t22?,29-/m1/s1` ambiguous C4 bridgehead | Chiral QC / resynthesize defined `(1S,4R)` from (+)-CSA |

**Bottom Line:** Deprioritize `CHEMBL125343` relative to verified, low-nM, high-`LLE` CD38 scaffolds (`78c`, `MK-0159`, `PMID:37696000`). Only run a low-cost orthogonal **non-fluorescent `hCD38`/`mCD38` ±ADPR** single-point/dose-response check (confirming stereopure `(1S,4R)` identity and `IC50 ≤ 100 nM` with detergent control); if confirmed, immediately **saturate/replace the indene alkene**, **cap or remove the C2-ketone**, and drop `ALogP` by `≥ 1.5` log units before any *in vivo* work.