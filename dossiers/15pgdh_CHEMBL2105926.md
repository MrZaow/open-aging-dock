# Tier 1 Primary Audit — BELAPERIDONE (`CHEMBL2105926`) vs 15-PGDH (`CHEMBL1293255`)

## Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY` (direct clinical repurposing); **unvalidated computational scaffold novelty only**
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable as `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` for healthy aging / sarcopenia)
- **Rationale:** Belaperidone (`LU-111995`, Knoll AG) is an **unapproved, discontinued Phase 2 atypical antipsychotic** with potent CNS **D4 (`Ki = 3.1 nM`) and 5-HT2 (`Ki = 3.3 nM`) antagonism** (`PMID:16107943`), **zero experimental 15-PGDH activity**, **zero published human PK/hERG IC50/clinical trial reports**, and **canine QT prolongation (+5–8% p.o.), reverse use-dependent Purkinje APD lengthening (+26% at `1 µM`), and EADs in 50% of M-cells** (`PMID:10381770`). While its `1H-quinazoline-2,4-dione`–`3-azabicyclo[3.2.0]heptane` core is unpublished against 15-PGDH (`max_tanimoto = 0.1446`), its pose misses key catalytic/lid-hinge residues (`SER138`, `TYR151`, `TYR217`) and retains a basic-amine/*p*-fluorophenyl CNS/cardiac liability pharmacophore.

---

## 1. Compound Identity, Regulatory Status & CAS Hygiene
| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Names / Codes** | Belaperidone; `LU-111995` (`LU111995`); INN `7566`; *Belaperidona* (ES); typo *Balaperidone* (`CID 22025970`) | ChEMBL, PubChem, GSRS |
| **IDs** | `CHEMBL2105926`; `DB19933`; `CID 184841` (base) / `9957431` (fumarate); UNII `4DN0TK4892` (base) / `S0QAR4Z7QJ` (fumarate); EVMPD `SUB05685MIG`; NCI `C78794`/`C29710` | ChEMBL, OpenTargets, NCATS |
| **Authoritative CAS** | **`208661-17-0`** (free base); **`345226-68-8`** (1:1 fumarate, `C26H26FN3O6`, MW `495.5`, salt factor `1.306×`) | NCATS GSRS, PubChem |
| **CAS Hygiene Alert** | PubChem RN also lists `156862-51-0` (mapped by NCATS GSRS to chromated Cr-51 serum albumin, `CHEMBL1201450`, UNII `P0YP7XQ8XB`) and `23754-33-8` (unrelated `CID 276500`, MW `324.5`). **Procure strictly as `208661-17-0` or `345226-68-8`.** | PubChem, NCATS GSRS |
| **Formula / MW** | `C22H22FN3O2` / `379.44 Da` (ChEMBL; exact `379.1696 Da`); `InChIKey: XLJWJFKYRFPJSD-LZQZEXGQSA-N` | ChEMBL, PubChem |
| **SMILES** | `O=c1[nH]c2ccccc2c(=O)n1CCN1C[C@H]2C[C@H](c3ccc(F)cc3)[C@H]2C1` | ChEMBL |
| **Properties** | `ALogP 2.56` / `XLogP 2.9`; `TPSA 58.1` (ChEMBL) / `52.7 Å²` (PubChem); `HBD 1`, `HBA 4`, `RTB 4`, `HA 28`, `Ro5 0`, `QED 0.758` | ChEMBL, PubChem |
| **Regulatory Status** | **Unapproved** (FDA Drugs@FDA/NDC/label/FAERS: absent; ATC: none; CT.gov: `0` trials). Entered **Phase II for schizophrenia (Germany, Knoll AG, ~2000)** then discontinued (`PMID:16107943`). *(GSRS `status: approved` denotes curated registry entry, not FDA approval.)* | openFDA, ChEMBL, CT.gov |

---

## 2. Novelty, Structural Docking Critique & 15-PGDH Benchmark SAR
### 2.1 Literature & Database Novelty
- **15-PGDH (`HPGD`, UniProt `P15428`, `CHEMBL1293255`) novelty: Unpublished.** EuropePMC returned **`0` hits** for `(belaperidone OR LU-111995 OR LU111995) AND (15-PGDH OR HPGD OR hydroxyprostaglandin)` and **`0` hits** for `"quinazoline-2,4-dione" "azabicyclo[3.2.0]heptane"`. ChEMBL `CHEMBL2105926` lists **`0` bioactivities, mechanisms, indications, or warnings**.
- Of **`22` EuropePMC hits** for belaperidone/`LU-111995`/CAS, most cite its cyclobutane/azabicyclo[3.2.0]heptane motif in synthetic-methodology papers (e.g., `PMID:26886789`, `PMID:34211118`, `PMID:38676653`). Only **`3` primary pharmacology papers** exist (`PMID:10381770`, `PMID:10411583`, `PMID:16107943`), alongside `PMID:17117612` (review) and `PMID:11419561` (QT review).
- Scaffold (`max_tanimoto = 0.1446`) is distinct from `CHEMBL1293255` (`26,086` activities) thieno[2,3-*b*]pyridines (`SW033291`/`SW209415`), quinoxaline amides (`PMID:36322935`), and isoquinolinone/isoindolinone/triazolopyridinone leads (`PDB 8CWL`, `12YV`, `9PFL`).

### 2.2 Docking Pose vs Experimental 15-PGDH Structures
Consensus docking: **`-10.113 kcal/mol`** (`conf1 = -10.685`, `conf2 = -9.54`; **uncalibrated** score, formal `exp(ΔG/RT) = 38.7 nM` at 298 K [range `14.7–101.7 nM`], `LE = 0.361 kcal/mol/HA`, `LLE_formal = 4.85`; **NOT** measured `Kd`), `15` contacts, only **`2` polar**, **no MD validation (`md_verdict: null`)**.

| PDB (Res., Ligand) | Overlap w/ Docked Protein Set (of 9)* | Key Co-Crystal/Cryo-EM Contacts Missing in Pose |
| :--- | :--- | :--- |
| `2GDZ` (1.65 Å, `NAD`) | Closest to `NAD`: `GLY184` (3.37 Å), `ILE190` (3.53 Å), `PHE185` (3.57 Å), `LEU191` (3.82 Å), `LEU139` (5.04 Å), `ALA140` (6.37 Å), `GLN148` (7.87 Å), `ILE194` (8.36 Å), `MET143` (10.55 Å) | Catalytic `TYR151`, substrate-binding `SER138` (`P15428`) |
| `8CVN` (2.4 Å, `SW209415`) | **8/9** (misses `ILE194_A`) | `ASN95`, **`SER138`**, **`TYR151`**, `ILE210`, `MET213`, **`TYR217`**, `THR246` |
| `8CWL` (2.9 Å, `RLD`) | **9/9** | `ASN95`, **`SER138`**, **`TYR151`**, `ILE210`, `MET213`, **`TYR217`**, `THR246–SER248` |
| `12YV` (1.9 Å, `A1DEI`) | **9/9** | `ASN95`, **`SER138`**, **`TYR151`**, `PRO183`, `ILE210`, `MET213`, **`TYR217`**, `THR246` |

*\*Docked set: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, PHE185_A` + `NAD302_A`.*

**SAR critique:** Sub-nanomolar 15-PGDH inhibitors exploit hinge residues **`PHE185` and `TYR217`** to lock a dynamic lid domain closed (`PMID:36774348`, *Nat Commun* 2023), plus polar anchors near `SER138`/`TYR151`/`GLN148`. Omitting `TYR217`, `SER138`, `TYR151`, `ILE210`, `MET213`, and `THR246` with only `2` polar contacts indicates substantial docking false-positive risk.

### 2.3 Benchmark 15-PGDH Inhibitors
- **`SW033291` (`CHEMBL4061483`)**: `Ki = 0.1 nM`, `IC50 = 2.2 nM`; aq. sol. `0.3 µg/mL`, liver `t1/2 = 1.383 h`, `PPB = 99.98%` (`fu = 0.0002`), mouse `Cmax = 1500 nM` (`Cmax,u = 0.30 nM`, `3.0× Ki`, `0.14× IC50`; `CHEMBL4049436`, `PMID:26068857`, `PMID:28398755`).
- **`(+)-SW209415` (`CHEMBL5794676`)**: `IC50 = 1.3–2.6 nM` (`CHEMBL5726493`/`CHEMBL5728183`), `10,000×` improved solubility (`PMID:29472361`).
- **Top ChEMBL leads**: `CHEMBL4070789` (`Ki = 0.06 nM`); `CHEMBL6170291` (`IC50 = 0.05 nM` A549, `0.22 nM` enzyme; `PMID:40104792`).
- **Clinical aging benchmark**: **`MF-300`** (`NCT07613684`, Phase 1 completed Oct 2025; `NCT07921420`, Phase 2 sarcopenia, not yet recruiting; `PMID:43176735`, `PMID:43017731`, `PMID:42706321`).

---

## 3. Pharmacology, Human PK, Free-Concentration Math & Safety
### 3.1 Primary CNS Pharmacology (`PMID:16107943`, `PMID:10411583`)
- **D4 `Ki = 3.1 nM`** (~34-fold selective over D2); **5-HT2 `Ki = 3.3 nM`**; **D2 `Ki = 105 nM`**; **muscarinic `Ki > 200 nM`**.
- Rat quinpirole-inhibition reversal `ED50 = 1.66 mg/kg` (2× clozapine, 40× weaker than haloperidol, no catalepsy; `PMID:16107943`); reversed apomorphine and isolation-rearing PPI deficits (`PMID:10411583`).

### 3.2 PK & Clinical Safety Profile
| Parameter | Verified Evidence / Data Gap | Source |
| :--- | :--- | :--- |
| **Human `%F` & dosing** | **Unpublished** (Phase II Germany, dose undisclosed). ChEMBL `oral: false` reflects unannotated approval metadata, not poor absorption. | ChEMBL, `PMID:16107943` |
| **Animal oral PK proxy** | **Orally absorbed in dog:** `1–15 mg/kg p.o.` produced QT/ERP prolongation peaking at **`4 h`** (`10 mg/kg p.o.`). | `PMID:10381770` |
| **First-pass / CYP / UGT / SULT** | **Unpublished.** Tertiary amine + benzoylenurea lacks phenolic OH for direct UGT/SULT conjugation; oxidative CYP/N-dealkylation expected. | Structure / gap |
| **Human `Cmax` / `PPB` / `fu` / `t1/2`** | **Unpublished** (PubMed, EuropePMC, ChEMBL, openFDA, CT.gov negative). | Multi-DB check |
| **CNS / BBB penetration** | **High predicted & in vivo active:** `MW 379.4`, `TPSA 52.7–58.1 Å²`, `HBD 1`, `XLogP 2.9`, basic amine; active at `1.66 mg/kg` in rats. | `PMID:16107943`, `PMID:10411583` |
| **hERG `IC50` / canine QT** | **hERG `IC50` unpublished.** AV-block dogs (`1–15 mg/kg p.o.`): **QT +5–8%**, **ERP +5–12%**, peak 4 h; no QRS slowing. *(Authors judged prolongation limited/non-arrhythmogenic over physiological CLs; cited by `PMID:11419561`.)* | `PMID:10381770`, `PMID:11419561` |
| **Canine APD / EAD (in vitro)** | Purkinje fibers (`0.1–10 µM`): reverse use-dependent APD lengthening, **max +26% at `1 µM`** (`CL = 2000 ms`; biphasic decline >`1 µM`). M cells: max APD at **`3 µM`**, **EADs in 50% of preparations** (`CL = 2000 ms`), rate-independent `Vmax` drop, no triggered activity. | `PMID:10381770` |
| **DILI / cytotox / repro / DDI** | **Unpublished**; `0` ChEMBL/OpenTargets drug warnings; `0` FAERS reports (never marketed). | openFDA, OpenTargets |

### 3.3 Free-Concentration Selectivity Math (Hypothetical Human Exposure)
No human PK exists; scenarios test hypothetical CNS-range total `Cmax` (`10–100 ng/mL` = `26.4–263.5 nM`) and plausible lipophilic-amine `fu` (`0.02–0.10`):

| Hyp. Total `Cmax` (`nM`) | `fu` | `Cmax,u` (`nM`) | Occ. D4 / 5-HT2 / D2* | `Cmax,u / 10 nM` | `Cmax,u / 100 nM` | `1 µM Purkinje / Cmax,u` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `10 ng/mL` (`26.4`) | `0.02` | `0.53` | `15%` / `14%` / `<1%` | `0.05×` | `0.005×` | `1897×` |
| `30 ng/mL` (`79.1`) | `0.02` | `1.58` | `34%` / `32%` / `1%` | `0.16×` | `0.016×` | `632×` |
| `30 ng/mL` (`79.1`) | `0.10` | `7.91` | `72%` / `71%` / `7%` | `0.79×` | `0.079×` | `126×` |
| `100 ng/mL` (`263.5`) | `0.10` | `26.35` | `89%` / `89%` / `20%` | `2.64×` | `0.264×` | **`38×`** |

*\*`Occ. = Cmax,u / (Cmax,u + Ki)` (`D4 3.1 nM`, `5-HT2 3.3 nM`, `D2 105 nM`).* **Selectivity trap:** Even at the optimistic formal docking affinity (`38.7 nM`), `Cmax,u = 38.7 nM` produces **`92.6%` D4, `92.1%` 5-HT2, and `26.9%` D2 occupancy**, shrinking the nominal Purkinje APD margin (`1 µM`) to **`25.8×`** (before accounting for cardiac tissue accumulation, elderly bradycardia, or M-cell EADs at `3 µM`). Realistic `0.1–1 µM` potency eliminates the safety window entirely.

---

## 4. Target-Class Risk, Patents & Commercial Access
- **15-PGDH chronic-safety caveat:** `HPGD` is a tumor suppressor in colorectal, lung, and breast cancers (`PMID:15574495`, `PMID:15542609`, `PMID:15358636`, `PMID:16880406`, `PMID:16885386`); germline loss causes primary hypertrophic osteoarthropathy (`PMID:18500342`). Geroprotective programs (`PMID:42398271`, `PMID:43176735`) require QT-clean, non-CNS-active compounds.
- **Patents & vendors:** Knoll/BASF filings (`WO9604272`, `US6028073`, fumarate `WO0144232`, process `WO0023423`/`EP1123278`) are >20 yr old (likely expired, subject to jurisdictional/PTE verification; `1,228` patent xrefs on `CID 184841`). **Not OTC; no cheap generic.** Research-only stock via PubChem-indexed suppliers (57 total sources: MedChemExpress, TargetMol, BLD Pharm, InvivoChem, Adooq BioScience, Biosynth, BOC Sciences, CymitQuimica, AbaChemScene); verify `(1S,5R,6S)` stereochemistry and CAS `208661-17-0` / `345226-68-8`.

## 5. Final Recommendation
**`REJECTED_CLINICAL_SAFETY`** for direct aging/15-PGDH repurposing. Do not advance into animal aging efficacy without first redesigning away the basic-amine/*p*-fluorophenyl D4/5-HT2/QT pharmacophore while adding `TYR217`/`SER138`/`TYR151` lid-closing anchors; at most, test the commercial parent once as a low-cost biochemical scaffold probe to validate whether the `1H-quinazoline-2,4-dione` core inhibits recombinant 15-PGDH at all.