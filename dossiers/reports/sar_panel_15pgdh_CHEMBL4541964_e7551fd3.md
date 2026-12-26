<!-- task_key=sar_panel:15pgdh_CHEMBL4541964 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-pro) -->

# Tier 8 SAR Panel Dossier: Zatolmilast (`CHEMBL4541964`) × 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Repurposing Context

**Zatolmilast** (**BPN14770**, `CHEMBL4541964`, `CID:90111638`, `CAS:1606974-33-7`, `DB14790`) is a Phase 3 primate-selective **PDE4D negative allosteric modulator (NAM)** (`PDE4D7 S129D IC50 = 7.8 nM`, `Imax = 90.2%`; `PDE4D3 S54D IC50 = 7.4 nM`; `PMID:31013090`, `CHEMBL4396869`) targeting Fragile X syndrome (`NCT03569631`, `PMID:33927413`; `NCT05358886`, `NCT05163808`, `NCT05367960`). **No experimental 15-PGDH (`HPGD`, `UniProt:P15428`, `CHEMBL1293255`) activity is reported** in ChEMBL, EuropePMC, or PubMed; this candidate is a structurally novel computational repurposing hit (`consensus = -10.36 kcal/mol`; MD `STABLE_BINDER`, `RMSD = 1.787 Å`, `E_int = -31.91 kcal/mol`; `max_tanimoto = 0.2027`; `QED = 0.5974`).

Critically, **9 of 10** docked/MD contact residues (`ASN95_A`, `LEU139_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE210_A`, `MET213_A`) directly contact the benchmark tight-binding 15-PGDH inhibitor **SW209415** (ligand `SWL`, `CHEMBL4070789`, `Ki = 0.06 nM`) within `4.5 Å` in the `2.4 Å` human cryo-EM complex (`PDB:8CVN`, `PMID:36774348`), and the 10th (`GLN147_A`) sits immediately adjacent to substrate-binding `GLN148_A` (`Cα–Cα = 3.8 Å`, `PDB:2GDZ`). However, Zatolmilast **omits** the canonical catalytic dyad contacts `SER138.OG` and `TYR151.OH` (`2.81–2.84 Å` to `SWL.O1` sulfoxide in `PDB:8CVN`), indicating a **non-canonical substrate-channel binding hypothesis** that must be falsified experimentally.

> **Verification Transparency Note:** `pubchem.ncbi.nlm.nih.gov` PUG REST returned `HTTP 429 Too Many Requests` (both pre-fetch and live, no `Retry-After` header). All **PubChem CIDs** below were live-verified via **EBI UniChem v1** (`POST /api/v1/compounds` by `InChIKey`) with concordant `ChEMBL`, `BindingDB`, and `SureChEMBL` cross-references. Physicochemical descriptors (`MW`, `ALogP`, `TPSA`, `HBD/HBA`, `QED`) are live-verified from **ChEMBL REST** (`ALogP` reported explicitly, not substituted as PubChem `XLogP`).

---

## 2. Structural Mapping: Zatolmilast Vectors vs 15-PGDH (`PDB:8CVN` / `PDB:2GDZ`)

Because atomic pose coordinates are not supplied in the task payload, vector hypotheses are grounded in the verified `PDB:8CVN` (`SWL` = `SW209415`) atom-level contacts (chain A, `≤4.5 Å`) and `UniProt:P15428` annotations:

| 15-PGDH Subsite | Contacted Residues (`Zatolmilast`) | `PDB:8CVN` (`SWL`) Nearest Contact | Putative Zatolmilast Vector |
| :--- | :--- | :--- | :--- |
| **Polar Anchor / Exit** | `GLN148_A`, `GLN147_A`, `ASN95_A` | `GLN148.NE2–SWL.N5` (`3.26 Å`); `ASN95.CG–SWL.C19` (`3.19 Å`) | `-CH2COOH` headgroup (anionic carboxylate, HBD/HBA) vs neutral/ester caps |
| **Core / Hinge Channel** | `GLY184_A`, `ILE190_A`, `LEU191_A` | `GLY184.C–SWL.S2` (`3.90 Å`); `ILE190.CG2–SWL.C17` (`3.83 Å`); `LEU191.CD2–SWL.C16` (`4.49 Å`) | Central `6-CF3-pyridine` core (`N`-acceptor, `-CF3` volume) & `-CH2-` linker |
| **Distal Hydrophobic** | `LEU139_A`, `MET143_A`, `ILE210_A`, `MET213_A` | `LEU139.CD1–SWL.C3` (`3.80 Å`); `MET143.SD–SWL.C14` (`4.32 Å`); `ILE210.CG1–SWL.N4` (`4.32 Å`); `MET213.CE–SWL.N3` (`3.33 Å`) | Terminal `3-Cl-phenyl` ring & ortho/meta packing (Wave-2 halo-scan) |
| **Catalytic Dyad (Absent)** | *Not contacted* (`SER138`, `TYR151`) | `SER138.OG–SWL.O1` (`2.84 Å`); `TYR151.OH–SWL.O1` (`2.81 Å`) | High-affinity gap vs SW-series sulfoxides (`Ki = 0.06–0.10 nM`) |

---

## 3. Experimental 6-Compound SAR Panel (+ Parent Anchor)

A **free-Wilson / 2×2 Matched Molecular Pair (MMP) matrix** around Zatolmilast enables clean deconvolution of (i) headgroup charge/H-bonding (`-COOH` vs `-CONH2` vs `-CH2OH` vs `-COOMe`), (ii) core ring dipole (`pyridine` vs `pyrimidine`), and (iii) `-CF3` fluorophilic/lipophilic bulk (`-CF3` vs `-Et`), while tracking orthogonal **PDE4D7 selectivity**:

| Role | Name | PubChem_CID | CAS | MW | Structural Delta | Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (Anchor)** | Zatolmilast (`BPN14770`; `CHEMBL4541964`) | `90111638` | `1606974-33-7` *(Selleck S6844, MCE HY-117571, Cayman 34075, Axon 3148, MolPort-046-925-929)* | `405.80` | Reference: `-CH2COOH`, `Pyr-6-CF3`, `-CH2-`, `3-Cl-Ph` (`ALogP 5.64`, `TPSA 50.19`) | Benchmark hit (`consensus -10.36 kcal/mol`); establishes 15-PGDH `IC50`/`Ki` and PDE4D7 ratio (`7.8 nM`). |
| **Analog 1 (Headgroup Charge→Neutral)** | Zatolmilast acetamide (`CHEMBL5845675`) | `90113020` | *Unassigned / WO2014066659* (`SureChEMBL:15662292`; `BindingDB:562572`; 1-step from parent) | `404.82` | `-CH2COOH → -CH2CONH2` (exact MMP; charge `−1→0`, `HBD/HBA 1/2`, `ALogP 5.04`, `TPSA 55.98`) | Tests ionic/electrostatic vs neutral H-bond anchoring at `GLN148_A`/`GLN147_A`; predicted to retain activity (`≤5×` shift) if neutral amide H-bonds mimic `SWL.N5`. |
| **Analog 2 (Headgroup C=O Removal)** | Zatolmilast ethanol (`CHEMBL5912453`) | `90338480` | *Unassigned* (`SureChEMBL:15947857`; `BindingDB:562571`; 1-step reduction of parent) | `391.82` | `-CH2COOH → -CH2CH2OH` (removes C=O & charge; `ALogP 5.55`, `TPSA 33.12`) | Isolates necessity of the carbonyl acceptor at `GLN148_A`; expects `>10×` loss if bidentate carbonyl H-bond is required, yet **gains PDE4D7** (cf. `CHEMBL4570605` alcohol `0.5 nM`). |
| **Analog 3 (Core + `-CF3`→`-Et` Acid)** | 6-Ethyl-pyrimidine acid (`CHEMBL4538753`) | `74221425` | *Unassigned / WO2014066659* (`SureChEMBL:15660358`; `BindingDB:562496`) | `366.85` | `Pyr-6-CF3 → Pym-6-Et` (retains `-CH2COOH`; `ALogP 4.58`, `TPSA 63.08`, `QED 0.69`) | Probes `-CF3` fluorophilic packing & ring `N` polarity near `GLY184_A`/`ILE190_A`/`LEU191_A`; lowers `ALogP` by `1.06` (solubility/PPB improvement) and tests PDE4D decoupling. |
| **Analog 4 (Core Bioisostere, Fixed `-CF3`)** | 6-CF3-pyrimidine acetamide (`CHEMBL5780522`) | `90112907` | *Unassigned / WO2014066659* (`SureChEMBL:15662123`; `BindingDB:562632`) | `405.81` | `Pyr → Pym` matched pair vs Analog 1 (keeps `-CF3` & `-CH2CONH2`; `ALogP 4.43`, `TPSA 68.87`) | Isolates the single `CH → N` ring-atom swap adjacent to `GLY184_A`/`GLN147_A` independently of `-CF3` removal (`ΔALogP = -0.61` vs Analog 1). |
| **Analog 5 (Reference Co-crystal Core)** | BPN5004 (`CHEMBL4573171`; `PDB:6BOJ` `E31`) | `74221424` | *Unassigned / WO2014066659* (`SureChEMBL:15660343`; `BindingDB:50524996`) | `365.86` | `Pyr-6-CF3/-COOH → Pym-6-Et/-CONH2` (matched pair vs Analogs 3 & 4; `ALogP 3.98`, `QED 0.72`) | Completes 2×2 MMP matrix (`CF3→Et` vs Analog 4; `COOH→CONH2` vs Analog 3); **super-potent PDE4D7 positive control** (`IC50 = 1.7 nM`, `PDE4B1 = 225 nM`) to confirm 15-PGDH vs PDE4D orthogonality. |
| **Negative Control (Polar Blocker)** | Zatolmilast methyl ester (`CHEMBL5776627`) | `90111620` | `1606974-32-6` *(WO2014066659 synthetic intermediate; GuideChem / 1-step from parent)* | `419.83` | `-CH2COOH → -CH2COOCH3` (`HBD 1→0`, `HBA 2→3`, `ALogP 5.73`, `TPSA 39.19`) | **Blocks carboxylate/H-bond donor** & inserts steric methyl clash facing `GLN148_A`/`GLN147_A`; predicted **`≥30–100×` potency cliff** in cell-free 15-PGDH assay. |

**Verified Canonical SMILES & InChIKeys (ChEMBL / UniChem):**
- **Parent (`90111638`):** `O=C(O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` | `LTSUMTMGJHPGFX-UHFFFAOYSA-N`
- **Analog 1 (`90113020`):** `NC(=O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` | `AQEDEWDJOBJVJE-UHFFFAOYSA-N`
- **Analog 2 (`90338480`):** `OCCc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` | `KLIJXYQTQIMWFK-UHFFFAOYSA-N`
- **Analog 3 (`74221425`):** `CCc1cc(Cc2ccc(CC(=O)O)cc2)nc(-c2cccc(Cl)c2)n1` | `FJDMZQLQQKHVRK-UHFFFAOYSA-N`
- **Analog 4 (`90112907`):** `NC(=O)Cc1ccc(Cc2cc(C(F)(F)F)nc(-c3cccc(Cl)c3)n2)cc1` | `IFAHWRCMLJCYBB-UHFFFAOYSA-N`
- **Analog 5 (`74221424`):** `CCc1cc(Cc2ccc(CC(N)=O)cc2)nc(-c2cccc(Cl)c2)n1` | `FUJWOWGJBPZCTE-UHFFFAOYSA-N`
- **NegCtrl (`90111620`):** `COC(=O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` | `QAKWWOVHHUYDPX-UHFFFAOYSA-N`

*Procurement & Assay Caveat:* Only Parent (`1606974-33-7`) and NegCtrl (`1606974-32-6`) carry widely indexed catalog CAS numbers; Analogs 1–5 are verified `WO2014066659`/ChEMBL/BindingDB compounds requiring custom synthesis (Analogs 1 & 2 are **1-step derivatizations** directly from stocked Zatolmilast). **Critical esterase warning:** `CID:90111620` must **only** be run in cell-free recombinant 15-PGDH assays (human/rodent carboxylesterases hydrolyze it to active parent); for cellular follow-up, add a non-hydrolyzable tertiary amide or `-NH-` linker probe (`CHEMBL5786953`, `CID:90112434`, `MW 405.81`). **Wave-2 distal aryl scan** (no pre-existing ChEMBL/PubChem hits found): `3-Cl → H`, `3-F`, `4-Cl` to interrogate `LEU139_A`/`MET143_A`/`ILE210_A`/`MET213_A`.

---

## 4. Testable SAR & Potency-Cliff Hypotheses

**Primary Falsifiable Hypothesis (Polar-Anchor Cliff at `GLN148_A`):**  
Zatolmilast's `−31.91 kcal/mol` MD stabilization depends critically on a directional H-bond/electrostatic anchor between its `-CH2COOH` headgroup and **`GLN148_A` / `GLN147_A`** (mirroring `SWL.N5–GLN148.NE2`, `3.26 Å` in `PDB:8CVN`).  
- **Pass (Anchor confirmed):** NegCtrl methyl ester (`CID:90111620`) causes a **`≥30-fold` `IC50` cliff** vs Parent (`90111638`) in recombinant 15-PGDH (cell-free `NAD+`-coupled fluorescence assay, `SW033291` positive control `Ki ≈ 0.1 nM` / `IC50 ≈ 1.5–2.2 nM`), while **Analog 1** (`-CONH2`) shifts `≤5-fold` (neutral H-bond suffices) or `>20-fold` (formal anionic carboxylate required).  
- **Sub-hypothesis (Core `-CF3` vs `Pym`):** If **Analog 4** (`Pym-CF3`) preserves activity (`≤3-fold` vs Analog 1) while **Analog 5** (`Pym-Et`) drops **`≥10-fold`**, then the `-CF3` group—not the pyridine `CH`—drives desolvation/packing in the **`ILE190_A`/`LEU191_A`/`GLY184_A`** cleft. Conversely, flat SAR (`<3-fold` spread across all 6 compounds including NegCtrl) **falsifies specific pocket binding** and flags a **non-specific hydrophobic aggregation artifact** (high `ALogP 5.04–5.73` requires `0.01% Triton X-100` detergent control!).  
- **Selectivity-Switch Opportunity:** In Gurney et al. (`PMID:31013090`, `CHEMBL4396869`), carboxylic acids are dramatically weaker PDE4D7 inhibitors than matched amides/alcohols (e.g., `-NH-` 6-Et-Pym pair: acid `CHEMBL3315269` `IC50 = 681 nM` vs amide `CHEMBL4544243` `IC50 = 5.0 nM`, **136× gap**). Thus, **if 15-PGDH strictly requires `-COOH`**, Analog 3 (`Pym-Et-COOH`) provides the cleanest launch vector for **15-PGDH-selective / PDE4D-sparing** optimization at lower `ALogP` (`4.58`).

---

## 5. Translational PK, Free-Concentration Math & Safety Profile

Data compiled from `CHEMBL4396869` (`PMID:31013090`), `PMID:37525115`, and the official Phase 2 protocol **`NCT03569631` (`BPN14770-CNS-203`)**:

| Parameter | Zatolmilast (`CHEMBL4541964`) | BPN5004 (`CHEMBL4573171`) | Source |
| :--- | :--- | :--- | :--- |
| **On-target PDE4D7 S129D / WT `IC50`** | `7.8 nM` (`Imax 90.2%`) / `1,018 nM` | `1.7 nM` / `313 nM` | `CHEMBL4396869` |
| **PDE4B1 S133D / `ΔUCR2` `IC50`** | `2,013 nM` / `6,561 nM` | `225 nM` / NR | `CHEMBL4396869` |
| **Plasma Protein Binding (`f_u,p`)** | `99.5%` (h/m/r/d); `f_u = 0.5%` (h,m), `0.4%` (r), `0.2%` (d) | `>99.5%` (h/m/r/d) | `NCT03569631`, `CHEMBL4396869` |
| **Kinetic Sol (pH 7.4) / MDCK-MDR1 ER** | `95 µM` / `1.3` (`<1.92` in `PMID:37525115`) | `<1.6 µM` (pH 7); `100 µM` FaSSIF | `CHEMBL4396869` |
| **Oral `F%` / `t1/2` / Brain `B/P` & `Kp,uu`** | `80–100%` / `10–11 h` (m,d), `4.8 h` (r), **`11–13 h` (h)** / `B/P 0.32–0.48`, **`Kp,uu 0.18`** (m) | `F = 53%`, `t1/2 = 0.46 h` (m plasma), `0.44 h` (m brain) | `NCT03569631`, `PMID:37525115` |
| **Human Dose / Exposure** | **25 mg BID** (Ph2/3 FXS): projected `C_avg > 200 ng/mL` (`>492.9 nM`); 10 mg: `~60 ng/mL` (`~147.9 nM`); MAD young P/T `171–179%` | Preclinical tool only | `NCT03569631` (p. 21, 24) |
| **CYP / hERG / Preclinical Tox** | `CYP3A4 15 µM`, `2C19 43 µM`, `2C9 >51 µM`, `2D6 >100 µM`; hERG `IC50 >10 µM` (**+12%/+33% current** at `10/30 µM`); rat NOAEL `60 mg/kg`, dog NOAEL `30 mg/kg` (100 mg/kg: QTc +30 ms, ALT, reversible liver vacuolation); no emesis/vasculopathy | `CYP3A4 5.9 µM`, `2C19 29 µM`, `2D6/2C9 >100 µM` | `CHEMBL4396869`, `NCT03569631` |
| **Clinical Safety & DDI** | SAD MTD `100 mg` (4/6 nausea, 2/6 emesis); elderly 40 mg BID: `90%` AE (40% headache, 20% diarrhea/ALT-AST); Ph2 25 mg BID well tolerated (`5/30` vs `6/30` placebo non-serious AEs); DDI probe `NCT07011992` (rosuvastatin → check OATP/BCRP!) | NA | `NCT03569631`, `PMID:33927413` |

### Explicit Free-Concentration Math (`MW = 405.80`, `f_u,p = 0.005`, `Kp,uu = 0.18`)
- **Human 25 mg BID (FXS Phase 2/3, projected steady-state `C_avg`):**  
  `C_avg,total = 200 ng/mL ÷ 405.80 × 1000 = 492.9 nM` → **`C_avg,u = 492.9 × 0.005 = 2.46 nM`**  
  Using young MAD peak-to-trough fluctuation (`~175%`, so `C_max/C_avg ≈ 1.86×` assuming symmetric profile): **`C_max,total ≈ 917 nM`**, **`C_max,u ≈ 4.58 nM`** (`0.59×` PDE4D7 S129D `IC50 = 7.8 nM`, confirming partial allosteric occupancy).  
  **CNS free exposure:** `C_brain,u,avg = 2.46 × 0.18 =` **`0.44 nM`**; `C_brain,u,max ≈` **`0.83 nM`**.
- **Mouse high-dose PO (`3–10 mg/kg`, `CHEMBL4397255`):** `C_max,total = 28,265.16 nM` (`11.47 µg/mL`) → **`C_max,u = 141.3 nM`** (plasma), **`C_brain,u,max = 25.4 nM`** (brain). *(At `0.3 mg/kg` PO, `C_max = 377.03 nM` → `C_max,u = 1.89 nM`.)*
- **Translational Decision Gate:** For direct human **repurposing** at 25 mg BID, **15-PGDH `IC50` must be `≤ 2.5–4.6 nM`** (systemic; on par with `SW033291` `IC50 = 2.2 nM`, `Ki = 0.1 nM`) or **`≤ 0.8 nM`** (CNS). Hits between `50 nM–5 µM` are **not clinically actionable via repurposing** without potency gain **and** `f_u,p` relief (lowering `ALogP` from `5.64` toward `3.98–4.58`), plus PDE4D7 counter-screening to avoid nausea/QTc liabilities.

---

## 6. Key References
1. Gurney ME et al. *J Med Chem* 2019 — `PMID:31013090`, `DOI:10.1021/acs.jmedchem.9b00193` (`CHEMBL4396869`, `PDB:6BOJ`).
2. Huang W et al. *Nat Commun* 2023;14:784 — `PMID:36774348`, `DOI:10.1038/s41467-023-36463-7` (`PDB:8CVN`, `SW209415`).
3. Berry-Kravis EM et al. *Nat Med* 2021 — `PMID:33927413`, `DOI:10.1038/s41591-021-01321-w` (`NCT03569631` protocol `BPN14770-CNS-203`).
4. *BMC Neurosci* 2023 — `PMID:37525115`, `DOI:10.1186/s12868-023-00810-7` (zatolmilast `Kp,uu = 0.18`, MDCK-MDR1).
5. Norris JE et al. *Mol Autism* 2024 — `PMID:39488698`, `DOI:10.1186/s13229-024-00626-0` (human FXS PK–ERP correlation).
6. Human 15-PGDH (`HPGD`): `UniProt:P15428`, `PDB:2GDZ` (`1.65 Å`), `CHEMBL1293255`; Patent family: `WO2014066659`.