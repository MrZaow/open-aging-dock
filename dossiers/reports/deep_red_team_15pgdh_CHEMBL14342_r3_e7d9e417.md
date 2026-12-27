<!-- task_key=deep_red_team:15pgdh_CHEMBL14342:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `15pgdh_CHEMBL14342` (Round 3)

**Verdict: `DOWNGRADE_RISK`** *(no verified composition-of-matter patent block; downgraded for tautomer/docking integrity error, zero measured 15-PGDH potency, HIV-1 protease on-series bias, tipranavir-class DILI/ICH/PPB liabilities, metabolic soft spots, and `HPGD` translational risk).*

---

## 1. Executive Summary & Chemical Identity Audit

`CHEMBL14342` (`CID 54720011`, `BDBM50287008`, NIAID ChemDB `032654` / `SID 614796`) is a **3-(2,3-dihydro-1,4-benzodioxin-6-ylmethylsulfanyl)-4-hydroxy-6-phenyl-2H-pyran-2-one** first reported by **Vara Prasad et al. (*Bioorg. Med. Chem. Lett.* 1996, 6, 1133–1138; DOI: `10.1016/0960-894X(96)00185-0`; `CHEMBL1149949`)** as a weak nonpeptidic HIV-1 protease inhibitor (`IC50 = 3,420 nM`). No public clinical trials, CAS numbers, or human 15-PGDH (`CHEMBL1293255`) assay records exist.

### Critical Structural / Tautomer Integrity Finding (Invalidates Docking/MD Confidence)
A direct cross-database audit revealed a **tautomer-standardization discrepancy** that materially affects the OpenAgingLab docking (`-10.306 kcal/mol`) and MD (`1.896 Å` RMSD, `-32.12 kcal/mol`) outputs:

| Attribute | ChEMBL / Task JSON Input | PubChem Canonical (`CID 54720011`) |
| :--- | :--- | :--- |
| **Tautomer** | **2-hydroxy-4-pyrone** *(minor/non-canonical)* | **4-hydroxy-2-pyrone** *(literature / BindingDB / NIAID)* |
| **SMILES** | `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccc2c(c1)OCCO2` | `C1COC2=C(O1)C=CC(=C2)CSC3=C(C=C(OC3=O)C4=CC=CC=C4)O` |
| **InChIKey** | `GGCDFMJEDCGRMB-UHFFFAOYSA-N` | `SINWSMZELBFKDU-UHFFFAOYSA-N` |
| **MW / Formula** | `368.41` / `C20H16O5S` (`HA = 26`, `RotB = 4`) | `368.4` (`368.0718 Da`) / `C20H16O5S` |
| **LogP / TPSA** | `ALogP 4.08` / `TPSA 68.90 Å²` *(S excluded)* | `XLogP 3.7` / `TPSA 90.3 Å²` *(S included)* |
| **Cross-tautomer Tanimoto** | **`0.7451` (74.51%)** vs `CID 54720011` in ChEMBL | PubChem moved `2-hydroxy-6-phenylpyran-4-one` to *Removed Synonyms* |

- **Mechanistic impact:** 4-Hydroxy-6-phenyl-2-pyrones are **vinylogous carboxylic acids** that substantially deprotonate to a delocalized enolate at pH 7.4, inverting H-bond donor/acceptor geometry relative to the neutral **2-hydroxy-4-pyrone** tautomer docked in Rounds 1–2.
- **Active-site engagement gap (UniProt `P15428`, 266 aa):** Canonical human 15-PGDH catalysis requires **`Ser138`** (substrate binding) and **`Tyr151`** (proton acceptor; `151–155` NAD⁺ motif), with clinical structures `2GDZ` (1.65 Å), `8CVN` (2.4 Å, SW209415; PMID:`36774348`), `8CWL` (2.9 Å), `9PFL` (1.65 Å, 2025), `9PFM` (1.88 Å, 2025), and `12YV` (1.9 Å, 2026). The reported `CHEMBL14342` contact set (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`) engages the hydrophobic rim (`GLN148_A`, `ALA140_A` [congenital PHO loss-of-function site `rs121434480`]) and `NAD302_A` but **omits `Ser138` and `Tyr151`**. Re-docking/MD of the **canonical 4-hydroxy-2-pyrone tautomer in both neutral and enolate microstates** is required before interpreting the `-10.306 kcal/mol` score.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Asset / Patent Family | Scope / Holder | Key Dates / Status | Relevance to `CHEMBL14342` |
| :--- | :--- | :--- | :--- |
| **`CHEMBL14342` (`CID 54720011`)** | Exact compound | `xrefs/PatentID`: **0 records** (HTTP 404); published **1996** (`10.1016/0960-894X(96)00185-0`) | Public-domain **prior art** for composition-of-matter (CoM); blocks *de novo* CoM patenting of the parent molecule. |
| **`EP0729465` (A1/B1), `EP0729466` (A1), `WO1995014013` (A1), `WO1995014014` (A2), `US5808062` (A), `US6005103` (A), `RU2136674` (C1)** | *Pyrone derivatives as protease inhibitors and antiviral agents* — **Parke, Davis & Co.** (Domagala, Lunney, Para, Vara Prasad, Tait) | App `EP19940932042` filed **`1994-10-26`** (priorities `US19930155028`, `US19940319769`); pub `1996-09-04`; **20-yr term expired ~2014** | Covers close analogs `CHEMBL14578` (`CID 54711484`, 11 xrefs) and `CHEMBL277060` (`CID 54681179`, 12 xrefs; also `EP0443568-B1`). **Historical / expired** — no verified active block. |
| **EuropePMC `SRC:PAT`: 15-PGDH + pyrone/benzodioxin** | Cross-query `("15-PGDH" OR "HPGD") AND ("pyrone" OR "pyran-2-one" OR "benzodioxin" OR "benzodioxan")` | **0 hits** (searched 2026-12-26) | No indexed 15-PGDH pyrone/benzodioxan patent overlap identified in EuropePMC. |
| **15-PGDH Active Estates (`US-9789116-B2`, `US-9790233-B2`, `US-10301320-B2`, `US-10869871-B2`, `US-11345702-B1`)** | ChEMBL-indexed 15-PGDH modulation patents (2017–2022); `SW033291` (`CID 3337839`) carries **183 PubChem patent xrefs** | **Active** (method-of-use + aminothiophene / quinazoline / quinoxaline / carboxamide scaffolds) | Low structural overlap (`max_tanimoto = 0.2568`), **but broad target/method-of-use claims for sarcopenia/aging require counsel review** prior to IP filing. |

- **FTO Verdict:** **No `PATENT_BLOCK` verified.** CoM is unpatentable public-domain prior art (1994–1996 disclosures); any IP value must derive from novel analogs or narrow method-of-use/formulation claims.
- **Data-access caveat:** Direct Google Patents page retrieval returned HTTP `503` (not bypassed), so full Markush claim text of `US-9789116-B2`–`US-11345702-B1` and live USPTO/EPO legal-status/PTA records remain unverified; **formal counsel FTO clearance is required before IND-enabling investment.**

---

## 3. ChEMBL Close-Analog Potency, Selectivity & SAR Audit

| Compound (`CID`) | Tanimoto vs Task / Canonical | Relation to `CHEMBL14342` | HIV-1 PR `IC50` (`CHEMBL243`) | `pChEMBL` | `15-PGDH` Records | ChEMBL Alerts | Patent Xrefs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL14342`** (`54720011`) | `1.000` / `0.745` | Parent (`6-Ph, 3-SBn-dioxan`) | **`3,420 nM`** | `5.47` | **0** | 0 | 0 |
| **`CHEMBL14578`** (`54711484`) | **`0.796`** *(>= 0.70)* | **Regioisomer** (`6-dioxan, 3-SBn`) | **`790 nM`** *(4.33×↑)* | `6.10` | **0** | 0 | 11 |
| **`CHEMBL14930`** | `0.696` | Unsubstituted `6-Ph, 3-SBn` | `1,700 nM` *(2.0×↑)* | `5.77` | 0 | ND | ND |
| **`CHEMBL277060`** (`54681179`) | `0.692` | `6-(1,3-benzodioxol-5-yl), 3-SBn` | **`490 nM`** *(6.98×↑)* | `6.31` | 0 | 0 | 12 |
| **`CHEMBL14262`** | `0.667` *(4-OH-2-one)* | `p-Me-SBn` | `4,580 nM` | `5.34` | 0 | ND | ND |
| **`CHEMBL280520`** | `0.654` *(4-OH-2-one)* | `p-COOH-SBn` | `10,210 nM` | `4.99` | 0 | ND | ND |
| **`CHEMBL15001`** | `0.642` *(4-OH-2-one)* | `m-Me-SBn` | `8,540 nM` | `5.07` | 0 | ND | ND |
| **`CHEMBL14855`** | `0.630` *(4-OH-2-one)* | `m-COOH-SBn` | `6,150 nM` | `5.21` | 0 | ND | ND |
| **`CHEMBL14692`** | `0.620` | `6-(4-OH-Ph), 3-SBn` | **`690 nM`** *(4.96×↑)* | `6.16` | 0 | ND | ND |
| **`CHEMBL14931`** | `0.604` *(4-OH-2-one)* | `6-(p-Tol), 3-SBn` | `12,260 nM` | `4.91` | 0 | ND | ND |
| **`CHEMBL276097`** (`54720008`) | Series lead (`CHEMBL1149949`) | `o-COOiPr-SBn` | **`34 nM`** *(100.6×↑)* | `7.47` | 0 | `MLSMR:Ester` | 0 |
| **`CHEMBL14592`** | Series analog (`CHEMBL1149949`) | `o-COOcPen-SBn` | **`50 nM`** *(68.4×↑)* | `7.30` | 0 | `MLSMR:Ester` | ND |

- **Benchmark gap vs modern 15-PGDH inhibitors (`CHEMBL1293255`, 26,086 records, 911 with `pChEMBL >= 6`):**
  - `SW033291` (`CHEMBL4061483`): **`Ki = 0.1 nM`**, `IC50 = 0.76–1.23 nM`, `ALogP 6.18`, `LLE(pKi) = 3.82` (PMID:`26068857`, `28398755`, `33303683`).
  - `CHEMBL4070789`: **`Ki = 0.06 nM`**, `IC50 = 1.3 nM` (Antczak et al. 2017; PMID:`28398755`).
  - `CHEMBL6151495`: **`IC50 = 0.05 nM`** (A549 cell) / **`0.30 nM`** (biochemical) (Rong & Liang 2025; PMID:`40104792`).
  - Quinoxaline amides (Hu et al. 2022; PMID:`36322935`).
- **Scaffold scan:** Among 500 sampled `CHEMBL1293255` records, **0** 2-pyrone/lactone actives appeared; unrelated 1,4-benzodioxan screening hits (`CHEMBL1255648`, `223.9 nM`; `CHEMBL1360805`, `6,309.6 nM`) lack the pyrone warhead.
- **Efficiency note:** Even on its verified target (HIV-1 PR, `pIC50 = 5.47`, `HA = 26`), `CHEMBL14342` shows modest `LE = 0.288 kcal/mol/HA` and weak **`LLE = 1.39` (`ALogP 4.08`) / `1.77` (`XLogP 3.70`)**. Crucially, **selectivity vs HIV-1 PR (`3.42 µM`) is poor** if 15-PGDH validates in the typical VS-hit range (`0.5–5 µM`).

---

## 4. Clinical PK Benchmark, Unbound `Cmax,u` Math & Safety Liabilities

### Reference Clinical Class Benchmark: Tipranavir (`CHEMBL222559`, Aptivus, `NDA021814`)
The only FDA-approved 4-hydroxy-2-pyrone (HIV-1 PR, `MW 602.68`, `ALogP 7.33`, `MLSMR:Ester` + `Hetero_hetero`) provides concrete translational boundary conditions (openFDA label `NDA021814`):
- **Boxed Warnings:** (1) **Fatal hepatotoxicity** (clinical hepatitis, hepatic decompensation); (2) **fatal and non-fatal intracranial hemorrhage (ICH)** (FAERS review: PMID:`19025478`).
- **Human PK (500 mg/200 mg BID tipranavir/ritonavir; 29× trough boost via CYP3A4 + P-gp inhibition):**
  - Males (`n=106`): `Cmax = 77.6 ± 16.6 µM`, `Ctrough = 35.6 ± 16.7 µM`, `AUC0-12h = 710 ± 207 µM·h`, `t1/2 = 6.0 h`, `CL = 1.27 L/h`.
  - Females (`n=14`): `Cmax = 94.8 ± 22.8 µM`, `Ctrough = 41.6 ± 24.3 µM`, `AUC0-12h = 851 ± 309 µM·h`, `t1/2 = 5.5 h`, `CL = 1.15 L/h`.
- **Plasma protein binding:** **`>99.9%` (`fu < 0.001`, HSA + AGP)** → **`Cmax,u < 77.6 nM` (M) / `< 94.8 nM` (F)** vs HIV-1 `EC50 = 30–70 nM` (`Cmax,u / EC50 ≈ 1.1–3.2×`, achieved *only* with ritonavir boosting).
- **Clearance/DDI:** CYP3A4-dominant, P-gp substrate/inhibitor/inducer (70% trough drop at steady state); fecal `82.3%`, urine `4.4%` (**glucuronide = `11.0%` of urine radioactivity**).

### Hypothetical `Cmax,total` Required for `CHEMBL14342` to Achieve `Cmax,u / IC50 = 1.0` (`MW = 368.41`)
Because `CHEMBL14342` has **no measured 15-PGDH `IC50` or human PK**, feasibility is bracketed across realistic unbound fractions for a lipophilic vinylogous-acid pyrone (`ALogP 4.08`):

| Assumed 15-PGDH `IC50` | Required `Cmax,total` at `fu = 0.001` *(TPV-like, 99.9% PPB)* | Required `Cmax,total` at `fu = 0.010` *(99.0% PPB)* | Required `Cmax,total` at `fu = 0.050` *(optimistic, 95% PPB)* | Multiple vs TPV Male `Cmax` (`77.6 µM`) at `fu = 0.010` |
| :--- | :--- | :--- | :--- | :--- |
| **`10 nM`** *(lead-optimized)* | `10.0 µM` (`3,684 ng/mL`) | `1.00 µM` (`368 ng/mL`) | `0.20 µM` (`74 ng/mL`) | `0.01×` *(feasible)* |
| **`100 nM`** *(strong hit)* | `100.0 µM` (`36,841 ng/mL`) | `10.0 µM` (`3,684 ng/mL`) | `2.00 µM` (`737 ng/mL`) | `0.13×` *(borderline unboosted)* |
| **`500 nM`** *(mid-hit)* | `500.0 µM` (`184,205 ng/mL`) | `50.0 µM` (`18,420 ng/mL`) | `10.0 µM` (`3,684 ng/mL`) | `0.64×` *(high DILI/ICH exposure)* |
| **`1,000 nM`** *(typical VS hit)* | `1,000 µM` (`368,410 ng/mL`) | `100.0 µM` (`36,841 ng/mL`) | `20.0 µM` (`7,368 ng/mL`) | **`1.29×`** *(infeasible unboosted)* |
| **`3,420 nM`** *(HIV-1 PR match)* | `3,420 µM` (`1,259,962 ng/mL`) | `342.0 µM` (`125,996 ng/mL`) | `68.4 µM` (`25,199 ng/mL`) | **`4.41×`** *(non-viable)* |

**Takeaway:** Without ritonavir boosting, an unoptimized `CHEMBL14342` hit (`IC50 >= 500 nM`, `fu <= 0.01`) **cannot safely reach `Cmax,u >= IC50`** without matching or exceeding tipranavir's hepatotoxic/hemorrhagic systemic exposure.

---

## 5. Consolidated FTO, Structural Alert & Translational Liability Matrix

| Liability Domain | Finding / Risk Level | Mechanistic / Evidence Basis | Mandatory Gate / De-risking Assay |
| :--- | :--- | :--- | :--- |
| **FTO / Patents** | **Moderate (Monitor)** | `EP0729465` expired ~2014; 0 pyrone 15-PGDH patents in EuropePMC; active `US-9789116-B2`–`US-11345702-B1` estates; Google Patents 503 gap | Counsel FTO review of method-of-use sarcopenia/aging claims before nomination |
| **Tautomer / Pose Integrity** | **HIGH** | ChEMBL `GGCDFMJEDCGRMB` (2-OH-4-one) vs PubChem `SINWSMZELBFKDU` (4-OH-2-one), Tanimoto `0.745`; `Ser138`/`Tyr151` absent | Re-dock & MD canonical 4-OH-2-one (neutral + enolate) in `8CVN`/`9PFL`; verify H-bonds to `Tyr151`/`Ser138` |
| **Metabolic / Reactive Alerts** | **HIGH** *(PAINS=0 is false reassurance)* | (1) **Benzylic thioether (`-SCH2Ar`)**: FMO/CYP S-oxidation (sulfoxide/sulfone) & S-dealkylation; (2) **1,4-benzodioxin**: lower CYP2D6 carbene MBI than 1,3-benzodioxole, yet ring-opening/catechol → *o*-quinone risk; (3) **4-OH-pyrone**: UGT glucuronidation | Human/mouse hepatocyte CLint, MetID, GSH/KCN trapping, CYP3A4/2D6/2C9 TDI/MBI panel |
| **AMES / hERG / DILI / QT / Bleeding** | **HIGH (Untested)** | No experimental tox data; tipranavir FDA boxed warnings (**DILI**, **ICH**; PMID:`19025478`); 4-OH-pyrone resembles 4-OH-coumarin (**VKORC1**) | Mini-Ames (±S9), micronucleus, hERG patch clamp (`IC50 > 30 µM` target), DILI (BSEP/HepG2/PHH), **VKORC1/PT-INR** counter-screen |
| **Assay Interference** | **HIGH** | Enolic lipophilic acid (`ALogP 4.08`): colloidal aggregation, divalent metal chelation, redox cycling, **potential UV absorbance/inner-filter artifact near 340 nm (NADH readout)** | `0.01%` Triton X-100 titration, **LC-MS/RapidFire PGE2→15-keto-PGE2** orthogonal readout (no NADH 340 nm!), DSF/SPR/ITC + NAD⁺ `Km` shift |
| **Off-Target Selectivity** | **MODERATE–HIGH** | Verified **HIV-1 PR `IC50 = 3.42 µM`** (`CHEMBL14578` = `790 nM`, `CHEMBL277060` = `490 nM`); broad SDR family homology | Counter-screen **HIV-1 PR** (want `>= 100×` margin) + human SDR panel (**CBR1 `CHEMBL5586`, DHRS9 `CHEMBL5974`, 11β-HSD1/2, 17β-HSD**) |
| **On-Target `HPGD` Aging Safety** | **HIGH (Chronic)** | **`HPGD` is a tumor suppressor** in GI/colon (PMID:`15574495`, `16880406`), lung (`40641109`), bladder (`40626022`). Biallelic loss causes **PHO/pachydermoperiostosis**, clubbing, enteropathy, myelofibrosis (PMID:`18500342`, `35813463`, `37705574`, `42996629`). | **Pulse/intermittent or local tissue-restricted dosing only** (never continuous chronic systemic exposure); GI/colon neoplasia & platelet/coagulation monitoring |

## 6. Recommended Next Actions
1. **Do NOT advance to in vivo or synthesis campaigns** until orthogonal, detergent-containing **recombinant human 15-PGDH LC-MS IC50 <= 100 nM** (ideally `< 20 nM` given PPB) is confirmed alongside DSF/SPR binding (`ΔTm` shift) and reversible `NAD+`/substrate competition kinetics.
2. **Replace/re-standardize `CHEMBL14342`** in the OpenAgingLab compound database to canonical PubChem `CID 54720011` (`SINWSMZELBFKDU-UHFFFAOYSA-N`), and test whether sulfoxide oxidation of `-S-CH2-` improves polarity/potency (cf. `SW033291` sulfoxide) and eliminates metabolic instability.
3. **Prioritize pulse-dosing translational design** and execute the **AMES/hERG/BSEP/VKORC1/CYP-TDI** early-liability gate if biochemical potency clears `< 100 nM`.