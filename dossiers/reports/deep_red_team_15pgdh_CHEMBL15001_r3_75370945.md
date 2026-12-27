<!-- task_key=deep_red_team:15pgdh_CHEMBL15001:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL15001`
**Target:** 15-PGDH (`HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa) | **Verdict:** **`DOWNGRADE_RISK`**  
**Candidate:** `CHEMBL15001` | `CID 54681225` | `BDBM50287037` | `SCHEMBL6964536` | `AIDS 032643`  
**InChIKey:** `WMSBSVNHGFBMSQ-UHFFFAOYSA-N` | **IUPAC:** 4-hydroxy-3-[(3-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one  
**SMILES:** `Cc1cccc(CSc2c(O)cc(-c3ccccc3)oc2=O)c1` (`C19H16O3S`, MW `324.40`, `ALogP 4.61`, `XLogP3 4.4`, `QED 0.71`, `Fsp3 0.105`)

## 1. Executive Summary
Round 2 rated `CHEMBL15001` `PROMISING_NOVEL` (`-10.479 kcal/mol`, MD `STABLE_BINDER`, RMSD `1.26 Å`, `-35.27 kcal/mol`, `PAINS=0`, max Tanimoto `0.2083`). Scaffold novelty vs known 15-PGDH chemotypes holds (`0/26,086` `CHEMBL1293255` records contain `O=c1occc(O)c1S`; PDBs `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM` lack pyrones). Still, Tier 6 verification mandates **`DOWNGRADE_RISK`**:
1. **Lost CoM IP & Active FTO Overhang:** Disclosed in expired 1993–1994 Warner-Lambert/Parke-Davis patents (`US-5808062-A`, `US-6005103-A`, `EP-0729465-B1`, `WO-9514013-A1`, `WO-9514014-A2`) and `CHEMBL1149949` (*BMCL* 1996, `doi:10.1016/0960-894X(96)00185-0`). Active 2022–2025 US grants citing `US-6005103-A` (`US-11433047-B2`, `US-12220399-B2`) claim pyrones for inflammatory/neurodegenerative disease, and active 15-PGDH MoU estates (Case Western, Stanford, Myoforte) cover core aging/repair uses.
2. **Zero 15-PGDH/ADMET Data + 33× Analog Cliff:** Only 1 ChEMBL `IC50` exists (HIV-1 PR `8,540 nM`). Shifting one methyl (`CHEMBL14792`, sim `0.867`) boosts HIV-1 PR potency **10× (`860 nM`)**; `CHEMBL14751` (`0.745`) hits **`260 nM` (33×)**.
3. **Class Safety & Chronic Oncology Limits:** 4-OH-2-pyrones show **vitamin K/bleeding** (`PMID:28387309`) and **boxed hepatotoxicity + fatal intracranial hemorrhage** (class comparator tipranavir, `NDA021814`). `HPGD` is a GI/cervical **tumor suppressor** (`US-2010284989-A1`, `PMID:41465616`).
4. **Free-Fraction Hurdle:** Planar lipophilic acid (`Fsp3 0.105`, 3 aromatic rings, `ALogP 4.61`) predicts `PPB >99%` (tipranavir `>99.9%`), blocking efficacy unless sub-`50 nM` potency is achieved.

*Tipranavir (`NDA021814`) and sodium dehydroacetate (`PMID:28387309`) are **structural-class comparators**, not direct data on `CHEMBL15001`.*

## 2. Patent & FTO Landscape
*Sources: PubChem Patent xrefs/PUG View, EuropePMC `SRC:PAT`, ChEMBL. Direct Google Patents XHR returned HTTP 503; counsel claim-chart verification on Espacenet/USPTO remains required.*

| Patent ID | Assignee | Priority / Filed / Grant | Status | FTO / Exclusivity Impact |
| :--- | :--- | :--- | :--- | :--- |
| `US-5808062-A`, `US-6005103-A` | Warner-Lambert Co. | `1993-11-19` / `1994-10-12` / `1998–1999` | **Expired (Oct 2014)** | **Exact CoM disclosure** of `CID 54681225` + 4 close analogs; kills CoM novelty. |
| `WO-9514013-A1`, `WO-9514014-A2`, `EP-0729465-B1`, `EP-0729466-A1`, `RU-2136674-C1` | Parke-Davis & Co. | `1993-11-19` / `1994-10-26` / EP-B1 `2003-01-22` | **Expired (Oct 2014)** | Global family (`CA-2176044-A1`, `JP-H09505293-A`); CoM FTO open for unmodified hit. |
| `US-11433047-B2`, `US-12220399-B2` | Biotheryx / Neurotheryx CA / Adiptotec | `2015-10-09` / `2016–2022` / `2022-09-06` & `2025-02-11` | **Active (~2036+)** | **Cites `US-6005103-A`**; pyrones for inflammatory/neurodegenerative disease. `CID 54681225` unlinked; **needs Markush check**. |
| `US-9868714-B2` | Sumitomo Chemical | `2012-10-09` / `2013-10-07` / `2018-01-16` | **Active (~2033)** | Cites `US-6005103-A`; herbicidal S/SO/SO2-pyrones (low pharma block). |
| `US-10301320-B2`, `US-10420752-B2`, `US-10869871-B2`, `US-10945998-B2`, `US-11690847-B2` | Case Western Reserve Univ. (+UT/UKRF) | `2012-04-16` to `2016-11-30` / `2019–2023` | **Active (~2032–2037)** | Broad **15-PGDH inhibitor MoU** (HSC, fibrosis, GI, steroid/TNF combos); `CID 54681225` unlinked. |
| `US-11738031-B2` | Stanford Univ. | `2017-06-09` / `2021-08-11` / `2023-08-29` | **Active (~2037–2041)** | Muscle injury/atrophy methods (`PMID:33303683`, `PMID:42228536`). |
| `US-11345702-B1` (`CHEMBL5729136`) | Myoforte Therapeutics | `2020-01-23` / `2021-09-24` / `2022-05-31` | **Active (~2041)** | *PGDH inhibitors*; crowded field (`SW033291` `CID 3337839` in **183** PubChem patents, 115 US/WO). |
| `US-2010284989-A1` | S.D. Markowitz | `2009-05-05` / `2010-05-05` | Prior art | *15-PGDH in colon cancer* (tumor-suppressor flag). |

**Assessment:** *Not* a verified `PATENT_BLOCK` (CoM expired, no active grant links `CID 54681225`), **but zero CoM exclusivity** plus active Markush/MoU overhang precludes direct development of the parent.

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & Binding Mode
Substructure `O=c1occc(O)c1S` returns **75** ChEMBL molecules (`65` HIV-1 PR, `4` HIV-1 integrase, `0` 15-PGDH, `0` hERG/CYP/COX/VKOR). At `>= 0.60` Tanimoto, all **18** analogs hit HIV-1 PR (`CHEMBL243`) only. All **7** analogs `>= 0.70` come from `CHEMBL1149949` (`CHEMBL763239`):

| ChEMBL ID (CID) | Sim. | Delta vs `CHEMBL15001` | ALogP / PSA | HIV-1 PR `IC50` (nM) | `pChEMBL` | LE / LLE |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `CHEMBL15001` (`54681225`) | **1.000** | 3-(*m*-Tol-CH2S), 6-Ph | 4.61 / 50.44 | **8,540** | 5.07 | 0.30 / 0.46 |
| `CHEMBL14792` (`54681484`) | **0.867** | 3-(BnS), **6-(*m*-Tol)** | 4.61 / 50.44 | **860** *(10×↑)* | 6.07 | 0.36 / 1.46 |
| `CHEMBL14262` (`54681367`) | 0.783 | 3-(*p*-Tol-CH2S), 6-Ph | 4.61 / 50.44 | 4,580 | 5.34 | 0.32 / 0.73 |
| `CHEMBL14931` (—) | 0.783 | 3-(BnS), 6-(*p*-Tol) | 4.61 / 50.44 | 12,260 | 4.91 | 0.29 / 0.30 |
| `CHEMBL14751` (`54681274`) | **0.745** | 3-(BnS), **6-(3,5-diMe-Ph)** | 4.92 / 50.44 | **260** *(33×↑)* | **6.58** | **0.38 / 1.66** |
| `CHEMBL14855` (`54681442`) | 0.735 | 3-(*m*-COOH-BnS), 6-Ph | 4.00 / 87.74 | 6,150 | 5.21 | 0.29 / 1.21 |
| `CHEMBL15246` (—) | 0.714 | 3-(BnS), 6-(*m*-Et-Ph) | 4.87 / 50.44 | 2,040 *(4.2×↑)* | 5.69 | 0.32 / 0.82 |

*PubChem BioAssays:* `AID 162183` (Active, `8.54 µM`), `AID 1963988` & `AID 2061329` (NIAID, Unspecified). *PSA:* `50.44 Å²` (ChEMBL, excl. S) vs `71.8 Å²` (PubChem Cactvs, incl. S).  
*Binding Mode (UniProt `P15428`):* Contacts (`ALA140`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `LEU139`, `LEU191`, `MET143`, `NAD302`, `PHE185`) engage substrate residue **`GLN148`** and flank the `NAD+` loop (`186–188`), **without** direct reported H-bonds to catalytic proton acceptor `Tyr151` or `Ser138` — cofactor-dependence kinetics are mandatory.

## 4. Structural Alerts & Assay Interference
Despite `PAINS=0`/`Ro5=0`, five liabilities persist:
- **Bioactivation/DILI (High):** Benzylic thioether (`Ar-CH2-S-C3`) undergoes CYP/FMO *S*-oxidation (`-SO-`/`-SO2-`), creating an electrophilic leaving group (**GSH trapping / idiosyncratic DILI**) plus benzylic oxidation.
- **Coagulation/Bleeding (High):** Cyclic β-keto-enol **4-OH-2-pyrone** mirrors 4-OH-coumarins (`PMID:7658450`) and **Na-DHA** (`50–200 mg/kg p.o.`), which lowered vitamin K1, prolonged PT/APTT, and caused **hemorrhage** (`PMID:28387309`, `PMID:38103582`).
- **Aggregation/Flatness (High):** `Fsp3 0.105`, 3 aromatic rings (`89.5%` C_arom), `ALogP 4.61` → poor solubility, **colloidal aggregation** (false positives without `0.01%` Triton X-100), high PPB, P-gp/CYP induction.
- **Optical Artifacts (Mod-High):** UV/photoactive 6-Ph-2-pyrone (`PMID:42602508`) risks NADH (340 nm) / resorufin quenching.
- **Chelation (Mod):** `4-OH`/`C2=O`/`C3-S` may chelate metals or bind albumin Site I.

## 5. PK / `Cmax,u` Math, Class Toxicology & Regimen Feasibility
**Clinical & Benchmark Context:** `0` interventional ClinicalTrials.gov trials exist for `SW033291` or `CHEMBL15001` (`9–12` `15-PGDH`/`HPGD` hits are indirect/observational, e.g., `NCT01465113`, `NCT01661764`, `NCT07751263`, `NCT00923949`). `SW033291` (`CID 3337839`, MW `412.6`, `XLogP 5.7`, `TPSA 132 Å²`) inhibits 15-PGDH at **`Ki = 0.1 nM`** (`PMID:28398755`, `PMID:26068857`); top ChEMBL ligands hit `0.05–0.1 nM` (`CHEMBL6151495`, `CHEMBL4070789`, `CHEMBL4061483`).  
**Class PK Benchmark — Tipranavir (`NDA021814`, 500/200 mg TPV/r BID):** `Cmax = 77.6 ± 16.6 µM` (M) / `94.8 ± 22.8 µM` (F); `t1/2 = 5.5–6.0 h`; **`PPB >99.9%` (`fu < 0.001`, `Cmax,u < 78–95 nM`)**; CYP3A4 + glucuronidation (`82.3%` fecal); **potent P-gp inducer** (`trough −70%` at SS; needs ritonavir 29× boost); **QTcF `+3.2 ms` (95% CI `5.6`)** at therapeutic / **`+8.3 ms` (`10.9`)** supra-dose; **5-test genotox battery (incl. Ames) negative**, but mouse hepatocellular tumors; **Boxed Warnings: hepatotoxicity & intracranial hemorrhage**.

**Free-Concentration Math (`MW 324.40`, `HA 23`, `ALogP 4.61`; target `Cmax,u >= 3×IC50`):**

| `15-PGDH IC50` | `LE`/`LLE` | `Cmax` (`fu=0.001`) | `Cmax` (`fu=0.01`) | `Cmax` (`fu=0.05`) | Safe `hERG` (`30×Cmax,u`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `10 µM` | 0.30/0.39 | `30 mM` (9.7 g/L) | `3,000 µM` | `600 µM` | `>900 µM` *(unviable)* |
| `1.0 µM` | 0.36/1.39 | `3,000 µM` (973 mg/L) | `300 µM` | `60 µM` | `>90 µM` |
| `0.1 µM` | 0.42/2.39 | `300 µM` (97.3 mg/L) | `30 µM` | `6.0 µM` | `>9.0 µM` |
| `0.01 µM` | 0.48/3.39 | `30 µM` (9.7 mg/L) | `3.0 µM` | `0.6 µM` | `>0.9 µM` |

**Chronic vs Pulse:** Human `HPGD` loss causes hypertrophic osteoarthropathy/digital clubbing (`P15428`). Because 15-PGDH suppresses GI/cervical tumors (`PMID:41465616`, `PMID:40708835`, `PMID:40095474`, `PMID:43027797`), **chronic systemic dosing is contraindicated**; only **pulse** (`PMID:26068857`, `PMID:40608981`, `PMID:42228536`) or **localized/topical** delivery (`PMID:35056981`, `PMID:42748895`, `PMID:42881169`) is viable.

## 6. FTO & Liability Gate Matrix

| Domain | Risk | Basis | Mandatory Gate Assay |
| :--- | :---: | :--- | :--- |
| CoM IP / Exclusivity | **HIGH** | Expired 1994 family (`US-6005103-A`, `EP-0729465-B1`) | Redesign core for novel CoM |
| Active FTO Overhang | **MOD-HIGH** | `US-11433047-B2`, `US-12220399-B2`; Case Western/Stanford/Myoforte | Counsel Markush + MoU claim chart |
| 15-PGDH Validation | **HIGH** | `0` wet-lab data; lacks `Tyr151` H-bond | LC-MS PGE2 assay ± `0.01%` Triton + `NAD+` kinetics |
| Selectivity | **MOD-HIGH** | `CHEMBL14751` = `260 nM` HIV-1 PR; `0` human panel | `HSD17B1/2/10`, `CBR1`, `COX-1/2`, `AKR1C3`, HIV-1 PR, Safety44 |
| Coagulation / Bleeding | **HIGH** | `Na-DHA` (`PMID:28387309`), TPV `NDA021814` | `VKORC1`, platelet agg., PT/APTT |
| DILI / Bioactivation | **HIGH** | Benzylic thioether *S*-ox.; TPV boxed warning | HLM/FMO + **GSH trapping**, `BSEP`, PHH |
| hERG / QT | **MOD** | `ALogP 4.61`; TPV QTcF `+8.3 ms` supra-dose | Manual patch-clamp `hERG` (`>30×Cmax,u`) |
| AMES / Genotox | **LOW-MOD** | No direct alert; TPV 5-test battery negative | Ames ± S9 + MNT |
| PK / `fu` | **HIGH** | `ALogP 4.61`, `Fsp3 0.105`, TPV `fu < 0.001` | Sol., `logD7.4`, dialysis PPB, Caco-2/P-gp |
| Oncology (Target) | **HIGH** | `HPGD` tumor suppressor (`US-2010284989-A1`) | Pulse/local TPP; exclude GI malignancy |

**Recommendation:** **Hold / `DOWNGRADE_RISK`.** Run only a low-cost detergent-controlled orthogonal LC-MS `15-PGDH` check (`IC50 <= 1 µM`). If confirmed, **scaffold-hop off the expired 3-benzylthio-4-hydroxy-6-phenyl-2-pyrone** toward higher-`Fsp3`, lower-`LogP` (`<=3.0`), non-thioether, patentable leads (benchmark: oral quinoxalines, `PMID:36322935`; bicyclics, `PMID:40104792`).