# Tier 1 Primary Audit: FLUDOXOPONE (`CHEMBL1188530`) × 15-PGDH (`CHEMBL1293255`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification (provisional):** `INTERMITTENT_PULSE_ONLY` *(not cleared for `CHRONIC_DAILY_CANDIDATE`; escalate immediately to `REJECTED_CLINICAL_SAFETY` if experimental hERG IC50 < 10 µM, D2 Ki < 100 nM, cytotoxicity, or instability-driven loss of intact exposure is confirmed)*

---

## 1. Executive Summary

Fludoxopone (`CHEMBL1188530`, PubChem `CID 51441`, `CAS 71923-29-0`, `UNII 2KN23X015H`, `DB19734`, `INN 4868`) is an unapproved, legacy 1980s hypolipidemic small molecule (`NCI Thesaurus C65710`, parent `C29703: Antilipidemic Agent`) originating from Lusofarmaco's *N*-phenylpiperazine 1,3-dioxol-2-one series (`PMID:4009605`). Although ChEMBL/PubChem list `Max Phase = Phase 2`, **zero** trials appear on ClinicalTrials.gov, **zero** papers in PubMed/EuropePMC mention fludoxopone directly, **zero** PubChem bioassays exist, and **no FDA/EMA label or human PK dataset is publicly available**.

Computationally, fludoxopone represents a **genuinely novel chemotype** (`max_tanimoto = 0.194`) with a strong consensus docking score (`-10.076 kcal/mol`; `conf1 = -10.416`, `conf2 = -9.737`) mapping `10/10` contacts into the canonical `SW209415` pocket of human 15-PGDH (`PDB 9PFM`, 1.88 Å). However, three major translational barriers preclude advancing it to `PROMISING_NOVEL` without wet-lab gating:

1. **Structural/metabolic liability:** The central **1,3-dioxol-2-one** (cyclic vinylene carbonate) is chemically and enzymatically labile toward esterase-mediated ring opening (CO2 extrusion → enediol/α-hydroxyketone), threatening rapid gut/plasma destruction of the docked pharmacophore.
2. **Close-analog CNS/off-target liability:** Its 3*H*-1,3-oxazol-2-one aza-bioisostere, **zoloperone (`LR 511`, `CID 68696`, `CHEMBL72400`)**, is a potent antipsychotic/D2-like antagonist that elevates brain HVA and causes sustained hyperprolactinemia (`PMID:6111328`, `PMID:7379927`), highlighting classic **N-phenylpiperazine** CNS/α1/5-HT/hERG/CYP2D6 risks.
3. **Missing catalytic/hinge contacts & oncology risk:** Docked contacts omit `SER138`, `TYR151`, `PHE185`, and `TYR217` (the active-site anchor and induced-fit lid hinges driving sub-nM potency in `PMID:36774348`), while chronic systemic 15-PGDH inhibition carries an unresolved **tumor-suppressor** liability (`PMID:15358636`, `PMID:39971253`).

---

## 2. Compound Identity, Lineage & Novelty Check

| Identifier / Property | Verified Value | Source |
| :--- | :--- | :--- |
| Preferred Name / INN | `FLUDOXOPONE` (`INN 4868`, INN Proposed List 44) | NCATS GSRS / PubChem |
| ChEMBL / DrugBank / UNII | `CHEMBL1188530` / `DB19734` / `2KN23X015H` | EBI Search / PubChem / Wikidata `Q27254873` |
| CAS / DSSTox / NCI | `71923-29-0` / `DTXSID80222208` / `C65710` (`C29703`) | PubChem / NCATS / NCI EVS |
| IUPAC Name | 4-(4-fluorophenyl)-5-[2-(4-phenylpiperazin-1-yl)ethyl]-1,3-dioxol-2-one | PubChem `CID 51441` |
| InChIKey | `NFYAWNPZCNDDOG-UHFFFAOYSA-N` | PubChem `CID 51441` |
| Formula / MW (exact) | `C21H21FN2O3` / `368.4 g/mol` (`368.1536 Da`) | PubChem `CID 51441` |
| `XLogP3` / `TPSA` / Charge | `3.9` / `42 Å²` / `0` (neutral; basic piperazine tertiary N) | PubChem `CID 51441` |
| `HBD` / `HBA` / `RotB` / `HA` | `0` / `6` / `5` / `27` (`Complexity = 546`; `QED = 0.6908`) | PubChem / Task JSON |
| Canonical SMILES | `O=c1oc(CCN2CCN(c3ccccc3)CC2)c(-c2ccc(F)cc2)o1` | Task JSON / PubChem |
| EVMPD / PubChem SIDs | `SUB07683MIG` / 37 SIDs, 49 patent xrefs (incl. `US4235904`) | NCATS / PubChem |

### PubMed/EuropePMC Novelty & SAR Lineage
- **Direct target novelty (15-PGDH / `HPGD`, UniProt `P15428`):** **0** hits in PubMed, EuropePMC, or ClinicalTrials.gov linking fludoxopone, clodoxopone, or zoloperone to 15-PGDH, PGE2, or geroscience. (*Novel computational hypothesis.*)
- **Note on ChEMBL API:** `ebi.ac.uk/chembl/api/data` timed out during both pre-fetch and audit; molecule existence (`CHEMBL1188530`) was verified via EBI Search and NCATS, while **0 bioassays** exist in PubChem. Consequently, no experimentally measured ChEMBL potency (`IC50`/`Ki`/`Kd`/`EC50`) was retrievable for fludoxopone.
- **Exact medicinal-chemistry origin:** `Cascio G, Manghisi E, Porta R, Fregnan G. J Med Chem. 1985;28(6):815–818` (`PMID:4009605`, `DOI:10.1021/jm00383a021`) synthesized 4-aryl-5-[ω-(4-aryl-1-piperazinyl)alkyl]-1,3-dioxol-2-ones alongside open-chain 2-(acyloxy)-1-butanones. **Compound 6 (fludoxopone, 4-F)** and **compound 8 (clodoxopone, `LR-19,731`, 4-Cl)** outperformed clofibrate in lowering rat plasma cholesterol; **clodoxopone (`LR-19,731`)**, *not* fludoxopone, was selected for clinical trials (`PMID:4009605`).

### Close-Analog SAR Comparison

| Analog | IDs | Core / Key Change | `MW` / `XLogP` / `TPSA` | Documented Pharmacology |
| :--- | :--- | :--- | :--- | :--- |
| **Fludoxopone** | `CHEMBL1188530`, `CID 51441`, `CAS 71923-29-0`, `INN 4868` | **1,3-dioxol-2-one**, 4-F, Ph-piperazine | `368.4` / `3.9` / `42 Å²` | Hypocholesterolemic in normal rats (>clofibrate; `PMID:4009605`). No human PK/safety published. |
| **Clodoxopone (`LR-19,731`)** | `CHEMBL1188181`, `CID 51445`, `CAS 71923-34-7`, `INN 4867` | **1,3-dioxol-2-one**, **4-Cl**, Ph-piperazine | `384.9` / `4.5` / `42 Å²` | Oral rat plasma cholesterol MED `3 mg/kg`, `ED50 = 11.3 mg/kg` (5 doses/4 d), max `100 mg/kg`; >10× more potent than clofibrate; no hepatomegaly, desmosterol rise, CNS, or CV effects ≤100 mg/kg (`PMID:7255538`). |
| **Zoloperone (`LR 511`)** | `CHEMBL72400`, `CID 68696`, `CAS 52867-74-0`, `INN 4403`, `DB19862` | **3*H*-1,3-oxazol-2-one**, 4-F, **2-OMe**-Ph-piperazine | `397.4` / `3.3` / `54 Å²` | Neuroleptic (D2 antagonist-like): inhibits conditioned avoidance, raises brain HVA (≈CPZ, 5–10× >clozapine, ≥20× <haloperidol; `PMID:6111328`), sustained oral plasma prolactin elevation (`PMID:7379927`), CAR supersensitivity after 7–16 d (`PMID:6109537`). Same series expanded in `PMID:2571727`. |

---

## 3. Structural & Binding-Site Audit (vs `PDB 9PFM`, 1.88 Å)

Comparing the docked residue list against experimental human 15-PGDH (`UniProt P15428`) cocrystal structure **`PDB 9PFM`** (1.88 Å, `NAD+` + `SW209415` [`SWL`], `PMID:40864846`; cryo-EM `8CVN` 2.4 Å, `PMID:36774348`; also `2GDZ`, `8CWL`, `8FD8`, `9PFL`, `12YV`):

- **Pocket overlap (`10/10` canonical):** `ALA140` (4.47 Å in `9PFM`), `GLN148` (3.06 Å, UniProt substrate-binding), `GLY184` (3.44 Å), `ILE190` (3.23 Å), `ILE194` (3.22 Å), `LEU139` (3.05 Å), `LEU191` (4.14 Å), `MET143` (2.92 Å), `MET213` (3.63 Å), and `NAD302` (`NAD301` at 3.29 Å in `9PFM`).
- **Critical missing anchors (red flag for docking over-scoring):** Fludoxopone shows **only `2` polar contacts** (`HBD = 0`) and **omits** four residues that drive sub-nanomolar inhibition in `9PFM`/`8CVN`:
  - `SER138` (2.72 Å from `SWL`, UniProt substrate-binding triad)
  - `TYR151` (2.90 Å from `SWL`, UniProt active-site proton acceptor)
  - `PHE185` (3.40 Å from `SWL`, dynamic lid-closing **hinge #1**, `PMID:36774348`)
  - `TYR217` (3.48 Å from `SWL`, dynamic lid-closing **hinge #2**, `PMID:36774348`)
- **Docking metrics:** `ΔG_consensus = -10.076 kcal/mol` corresponds thermodynamically at 298.15 K (`RT = 0.5925 kcal/mol`) to naive `Kd = 41.1 nM` (`conf1 = 23.2 nM`, `conf2 = 72.9 nM`), `LE = 0.373 kcal/mol/HA`, `LLE ≈ 3.49`. Given `HBD = 0`, high lipophilicity (`XLogP 3.9`), missing lid-hinge/catalytic contacts, and **no MD run** (`md_verdict = null`), empirical scoring likely **overestimates true affinity by 1–3+ orders of magnitude** (realistic untested range: `100 nM` to `>10 µM`/inactive).

---

## 4. Quantitative PK, Delivery & Free-Concentration Analysis

> **Data Gap Warning:** No human (or rodent) plasma PK parameters (`%F`, `Cmax`, `AUC`, `fu`, `t1/2`, `CL`, `Vss`) are published for fludoxopone or clodoxopone (`LR-19,731`). Values below distinguish **verified facts** from **explicit scenario sensitivity math**.

### Allometric Dose Bridge (from `LR-19,731`, `PMID:7255538`)
- Rat oral cholesterol-lowering MED `3 mg/kg` → HED (`÷ 6.2`) ≈ **`0.48 mg/kg` (`~34 mg/day` for 70 kg adult)**
- Rat oral `ED50 = 11.3 mg/kg` → HED ≈ **`1.82 mg/kg` (`~128 mg/day`)**
- Rat max suppression `100 mg/kg` → HED ≈ **`16.1 mg/kg` (`~1,129 mg/day`)**  
*(Note: rat hypocholesterolemia may be driven by an open-chain metabolite or an unrelated sterol/lipoprotein pathway.)*

### Oral Bioavailability & First-Pass Cyclic-Carbonate Liability
- **Absorption (predicted):** Physicochemistry (`MW 368.4`, `TPSA 42 Å²`, `XLogP 3.9`, `HBD = 0`, `RotB = 5`) favors high passive intestinal permeability and **high BBB/CNS penetration** (*negative* for peripheral-only 15-PGDH indications like sarcopenia/OA, unless CNS targeting like PD/AD is desired; `PMID:40397680`, `PMID:42398271`).
- **Metabolic Achilles' heel:** Unlike the stable oxazol-2-one of zoloperone (`LR 511`), fludoxopone's **1,3-dioxol-2-one** is a cyclic vinylene carbonate—structurally analogous to esterase-cleaved medoxomil prodrug rings (`PMID:39848624`). Aqueous/esterase hydrolysis (gut/plasma/liver) releases `CO2` and opens the ring to an enediol → **α-hydroxyketone / β-aminoketone** (`1-(4-fluorophenyl)-2-hydroxy-4-(4-phenylpiperazin-1-yl)butan-1-one` isomer class), destroying the docked pharmacophore and introducing potential **retro-Mannich cleavage** or dehydration to an electrophilic **enone**. Standard phytosome/liposomal delivery cannot prevent plasma esterase cleavage; **chemical bioisosteric replacement** (e.g., oxazol-2-one/imidazolinone, *without* D2 affinity) or **non-carbonate scaffolding** would be required if instability is confirmed.
- **Additional clearance:** *N*-phenylpiperazine aryl hydroxylation/dealkylation (typical CYP2D6/CYP3A4 liability) followed by Phase II glucuronidation/sulfation.

### Explicit Free-Concentration (`Cmax,u`) Scenario Table (`MW = 368.4`; `1 nM = 0.368 ng/mL`)

| Scenario (50–100 mg oral eq.) | Assumed `Cmax,tot` | Assumed `fu` | `Cmax,u` (nM) | Max `IC50` for `Cmax,u/IC50 ≥ 1` | Comparison vs Naive `Kd` (`41 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Intact parent (optimistic, high `%F`) | `50–500 ng/mL` (`136–1,357 nM`) | `0.01` | `1.4–13.6 nM` | `≤1.4–13.6 nM` | **0.03–0.33×** *(fails to cover naive `Kd`)* |
| Intact parent (lower PPB) | `50–500 ng/mL` (`136–1,357 nM`) | `0.05` | `6.8–67.9 nM` | `≤6.8–67.9 nM` | `0.17–1.65×` *(borderline only at upper tail)* |
| Labile carbonate (`%F_intact ≤ 5%`) | `7–68 nM` intact | `0.02` | `0.14–1.36 nM` | `≤0.14–1.36 nM` | **0.003–0.03×** *(non-viable)* |

### Benchmark Comparison: Current 15-PGDH Field

| Compound | Potency (`15-PGDH`) | Route / PK | Clinical Stage |
| :--- | :--- | :--- | :--- |
| `SW033291` | `Ki,app = 0.1 nM` (`PMID:43176735`; `PMID:26068857`) | i.p./i.v. tool compound | Preclinical |
| `(+)-SW209415` | `IC50 = 0.43 nM` (WT, 2 nM enzyme; `PMID:36774348`) | i.v. (`10,000×` more soluble) | Preclinical (`PDB 8CVN`, `9PFM`) |
| `SW222746` | `IC50 = 1.2–3 nM` (`PMID:36774348`, `PMID:43176735`) | Oral quinoxaline amide (`PMID:36322935`) | Preclinical |
| **`MF-300`** (Epirium Bio) | `IC50 = 1.6 nM` (`PMID:43176735`) | Oral QD; `Tmax 1.17–2.58 h`, `t1/2 12.2–15.9 h` | **Phase 1 completed** (`NCT07613684`, 75–800 mg SAD / 75–200 mg MAD); **Phase 2b** sarcopenia planned (`NCT07921420`, 75/200 mg QD × 24 wk) |
| **Fludoxopone** | **Unknown** (untested; naive dock `Kd ≈ 41 nM`) | Unknown; labile cyclic carbonate | Legacy Phase 2 tag (0 trials/data) |

---

## 5. Clinical Safety, PK & Access Matrix

| Parameter | Assessment / Verified Status | Evidence / Risk Level |
| :--- | :--- | :--- |
| Human oral `%F` & PK | **No data** (PubMed/CT.gov/FDA/EMA = 0) | Critical gap (`UNCERTAIN_NEEDS_DATA`) |
| First-pass / hydrolysis | Likely rapid **1,3-dioxol-2-one** cleavage → `CO2` + α-hydroxyketone/β-aminoketone | **High mechanistic risk** |
| BBB / CNS penetration | Likely **high** (`TPSA 42 Å²`, `XLogP 3.9`, `HBD 0`, basic amine) | **High off-target CNS exposure** |
| hERG / QT prolongation | **Untested**; lipophilic basic *N*-phenylpiperazine class alert | **Moderate–High class risk** |
| GPCR off-targets (D2/5-HT/α1) | **Untested**; oxazol-2-one analog `LR 511` = potent antipsychotic/prolactin-raiser (`PMID:6111328`, `PMID:7379927`); arylpiperazines hit α1 (`PMID:36613736`), D2/D3 (`PMID:34073405`), 5-HT1A (`PMID:21232965`) | **High class risk** |
| DILI / cytotoxicity / genotox | **No data** (clodoxopone had no hepatomegaly in rats at `11.3 mg/kg`, `PMID:7255538`); post-hydrolysis enone alert | Unmeasured / theoretical alert |
| CYP2D6 inhibition / DDI | **Untested**; arylpiperazine motif is a canonical CYP2D6 substrate/inhibitor | Moderate class risk |
| Black-box / approved label | None (never FDA/EMA approved) | N/A |
| On-target carcinogenicity | `15-PGDH` is a validated **tumor suppressor** (e.g., NSCLC `PMID:15358636`: 100% ≥2-fold, 61% ≥10-fold loss; CRC `PMID:39971253`, `PMID:43176735`); sustained PGE2 rise requires oncology surveillance | **High target-level barrier for chronic daily use** |
| Regimen Fit | **`INTERMITTENT_PULSE_ONLY`** (provisional; *not* `CHRONIC_DAILY_CANDIDATE` unoptimized) | Contingent on safety/PK gates |
| CAS / Vendor / OTC Access | `CAS 71923-29-0`; **NOT OTC / NOT generic**. PubChem lists niche custom brokers only (`BOC Sciences`, `Alfa Chemistry`, `CymitQuimica`, `A2B Chem`, `Smolecule`, `MolCore`, `BenchChem`, etc.); absent from major Tier-1 catalogs in PubChem SourceNames. | Low-friction synthesis only via custom resupply; verify LC-MS/NMR integrity due to carbonate lability |

*Patent / FTO note:* PubChem lists 49 patent xrefs (including legacy `US4235904` plus later filings likely representing broad Markush/formulation disclosures); full-text patent verification was blocked (`503`/`403` on patent hosts) and must be executed if pursued experimentally.

---

## 6. Recommended Gating Decision Tree

Do **not** advance directly to in vivo aging studies. Before investing beyond microgram/milligram triage:
1. **Analytical & plasma stability:** LC-MS purity check + buffer (pH 1.2/6.8/7.4) and human/mouse plasma half-life (`t1/2 < 30 min` → **terminate parent**, evaluate stable bioisosteres only).
2. **Biochemical validation:** Recombinant human 15-PGDH (`P15428`) enzymatic IC50/Ki (plus MD simulation testing `PHE185`/`TYR217` lid closure). Abort if `IC50 > 1 µM` (>600× weaker than `MF-300`).
3. **Mandatory safety counter-screen:** `hERG` patch clamp, `CYP2D6`, `D2`/`5-HT1A`/`α1A` binding panel, and HepG2 cytotoxicity. Any `hERG IC50 < 10 µM` or `D2 Ki < 100 nM` → immediate **`REJECTED_CLINICAL_SAFETY`**.
4. **Portfolio perspective:** With selective, oral Phase 1-completed `MF-300` (`IC50 = 1.6 nM`, `t1/2 = 12–16 h`, `NCT07613684`/`NCT07921420`) and oral quinoxaline `SW222746` (`IC50 = 1.2–3 nM`) already in hand, fludoxopone only merits pursuit as a low-cost **computational scaffold-hopping probe**, not a clinical repurposing lead.