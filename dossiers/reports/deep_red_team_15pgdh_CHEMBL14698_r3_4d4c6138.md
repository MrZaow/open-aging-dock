<!-- task_key=deep_red_team:15pgdh_CHEMBL14698:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Tier 6): `15pgdh_CHEMBL14698`

**Candidate:** `CHEMBL14698` | PubChem `CID 54681279` | SureChEMBL `SCHEMBL6958994` | BindingDB `BDBM50287042` | InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N`  
**IUPAC Name:** 3-benzylsulfanyl-4-hydroxy-6-(2-methylphenyl)pyran-2-one (`C19H16O3S`, MW `324.40`)  
**SMILES:** `Cc1ccccc1-c1cc(O)c(SCc2ccccc2)c(=O)o1`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)  
**Computational Baseline (Task Input):** Consensus `-10.171 kcal/mol`, MD `STABLE_BINDER` (mean RMSD `1.27 Å`, interaction `-34.54 kcal/mol`), `QED 0.7119`, `max_tanimoto 0.1944`, contacting `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`  
**Verdict:** **`DOWNGRADE_RISK`** (downgraded from Round 2 `PROMISING_NOVEL`)

---

## Executive Summary

Round 2 classified `CHEMBL14698` as `PROMISING_NOVEL` based on zero PubMed hits, PAINS-free status, stable docking/MD, and a weak `14.16 µM` HIV-1 protease off-target. Multi-source verification across PubChem, SureChEMBL, ChEMBL, UniProt, RCSB PDB, EuropePMC, OpenFDA, and ClinicalTrials.gov overturns the "novel" premise and uncovers **four material downgrade drivers**:

1. **Prior-Art & CoM Novelty Loss (Likely Expired, Not `PATENT_BLOCK`):** `CHEMBL14698` is indexed in **SureChEMBL (`SCHEMBL6958994`) and 11 patent publications** (`WO-1995014013-A1`, `WO-1995014014-A2`, `US-5808062-A`, `US-6005103-A`, `EP-0729465-B1`, `EP-0729466-A1`, `RU-2136674-C1`) plus 1996 *BMCL* prior art (`CHEMBL1149949`, `DOI:10.1016/0960-894X(96)00185-0`). Statutory 20-year term from ~1993–1994 priority/PCT filing places expiry at ~2013–2015 (likely FTO-open for CoM, pending formal register checks), but **generic CoM exclusivity is eliminated**.
2. **Sharp Close-Analog Off-Target Cliff:** ChEMBL `≥0.70` Tanimoto analogs from the same paper (`CHEMBL14437`, `0.7234`; `CHEMBL14751`, `0.7021`) jump **54.5–56.6× in HIV-1 PR potency (`250–260 nM`)**, while broader 3-thio-4-hydroxy-2-pyrone congeners reach **`14–50 nM`** (`CHEMBL275546`, `CHEMBL276097`, `CHEMBL14592`). No clean non-HIV selectivity profile exists.
3. **Acidic/Lipophilic PK & Free-Concentration Squeeze:** `ALogP 4.61` (`XLogP 4.4`) + ionizable 4-hydroxy-2-pyrone (scaffold `pKa ≈ 4.0–5.2`, `>99%` anionic at pH 7.4) drives extreme plasma protein binding (`fu ≈ 0.0002–0.001` in comparators SW033291 and tipranavir). With **zero wet-lab 15-PGDH IC50**, achieving `Cmax,u ≥ IC50` for even a hypothetical `100 nM–1 µM` hit requires unviable total `Cmax = 100–1,000 µM` at `fu = 0.001`.
4. **Class Safety, Reactive Metabolite & Assay-Artifact Risks:** The `3-benzylthio` moiety is a CYP/FMO S-oxidation and S-debenzylation soft spot (enethiol/disulfide/metal-chelation liability); structural analog **tipranavir (`CHEMBL222559`)** carries FDA **Black Box Warnings for fatal hepatotoxicity and intracranial hemorrhage**, rodent vitamin K-dependent coagulopathy, and a mild dose-dependent `QTcF` signal; and chronic systemic `15-PGDH` inhibition carries **on-target tumor-promotion / pro-resolving-lipid liabilities**.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

`CHEMBL14698` (`VENKRQMGDZPEIV-UHFFFAOYSA-N`) returned **11 PubChem `PatentID` cross-references** (8 distinct publications) and a **SureChEMBL record (`SCHEMBL6958994`)**, linked to the Parke-Davis / Warner-Lambert (later Pfizer) nonpeptidic HIV-1 protease program (`CHEMBL1149949`, Vara Prasad et al., *Bioorg. Med. Chem. Lett.* **1996**, 6(10):1133–1138, `DOI:10.1016/0960-894X(96)00185-0`; follow-up `CHEMBL1129760` *BMCL* 1996, `DOI:10.1016/0960-894X(96)00180-1`; `CHEMBL1130235` *J. Med. Chem.* 1997, `PMID:9371244`). Identical 11 patent IDs map to close analog `CHEMBL14437` (`CID 54681477`).

| Jurisdiction / Category | Verified Patent IDs | Source & Scope | Term / FTO Assessment (as of Dec 2026) |
| :--- | :--- | :--- | :--- |
| **PCT / International (1995)** | `WO-1995014013-A1`, `WO-1995014014-A2` | PubChem `xrefs/PatentID` + WIPO PATENTSCOPE (`CID 54681279`, `54681477`) | 1995 publication (~1993–1994 priority/PCT). 20-yr statutory term expired ~2013–2015 (**11–13 yr past expiry**). |
| **United States (CoM family)** | `US-5808062-A` (`US05808062`), `US-6005103-A` (`US06005103`, `US6005103`) | PubChem `xrefs/PatentID` | National-phase family members of the 1995 PCT filings; expired absent extraordinary PTE/adjustment (**verify on USPTO Patent Center**). |
| **Europe / Russia (CoM family)** | `EP-0729465-A1`, `EP-0729465-B1`, `EP-0729466-A1`, `RU-2136674-C1` | PubChem `xrefs/PatentID` | European/RU counterparts; expired absent SPC (**verify on EPO Register**). |
| **Active 15-PGDH Method/CoM Estates** | `US-9789116-B2` (2017, `CHEMBL5726493`), `US-9790233-B2` (2017, `CHEMBL5726509`), `US-10301320-B2` (2019, `CHEMBL5727011`) | ChEMBL patent docs (modulating SDR / 15-PGDH activity) | **Active through ~2035–2038.** Distinct heterocycles (e.g., SW033291 thieno[2,3-*b*]pyridine series), but **method-of-use claim scope** for systemic 15-PGDH inhibition/aging requires claim-chart review. |
| **Legacy Cosmetic 15-PGDH Filings** | `US7705041`, `US7320967`, `EP1594438`, `WO2005107687` | EuropePMC `SRC:PAT` (hair growth / skin pigmentation, 2002–2005 priority) | Unrelated chemotypes (tetrazoles, styryl-pyrazoles, oxy-acetamides, thiazolidinediones); largely expired/expiring. |
| **15-PGDH + 2-Pyrone Overlap** | **0 hits** | EuropePMC `SRC:PAT` query (`15-PGDH` AND `pyran-2-one`/`4-hydroxypyrone`) | No patent pairing identified in EuropePMC patent corpus (non-exhaustive). |

*Verification Limitation:* Direct HTML retrieval of Google Patents returned HTTP `503` and Justia/FreePatentsOnline returned HTTP `403`, so exact claim text, original assignee strings, PTE/SPC, and maintenance fee status were **not** inspected directly and must be cleared via formal counsel search on USPTO Patent Center, EPO Register, and WIPO PATENTSCOPE before any wet-lab investment.

---

## 2. ChEMBL Close-Analog Selectivity, SAR & Scaffold Promiscuity

ChEMBL holds **1 bioactivity record** for `CHEMBL14698` (`HIV-1 PR`, `CHEMBL243`, `IC50 = 14,160 nM`, `pChEMBL 4.85`, `LE = 0.29`, `LLE = 0.24`, `BEI = 14.95`, `SEI = 9.61`, assay `CHEMBL763239` / PubChem `AID 162183`, plus NIAID `AID 1963988` `SID 614776` with unspecified outcome). Substructure query (`O=c1occc(O)c1SC`) yielded **73 molecules** (`68` HIV-1 PR records), plus **4 analogs at `≥0.70` Tanimoto**:

| Compound (`ChEMBL` / `CID`) | Tanimoto | Key Modification vs `CHEMBL14698` | Target / Assay (`Doc`) | Activity (`nM`) | `pChEMBL` | Ratio vs Hit |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| **`CHEMBL14698`** (`54681279`) | `1.000` | 6-(*o*-tolyl), 3-SBn | HIV-1 PR (`CHEMBL1149949`) | `14,160` (`IC50`) | `4.85` | `1.0×` |
| **`CHEMBL14437`** (`54681477`) | `0.723` | 6-(3,5-diMe-4-OH-Ph), 3-SBn | HIV-1 PR (`CHEMBL1149949`) | **`250`** (`IC50`) | **`6.60`** | **`56.6×`** more potent |
| **`CHEMBL14751`** | `0.702` | 6-(3,5-diMe-Ph), 3-SBn | HIV-1 PR (`CHEMBL1149949`) | **`260`** (`IC50`) | **`6.58`** | **`54.5×`** more potent |
| **`CHEMBL14931`** | `0.702` | 6-(*p*-tolyl), 3-SBn | HIV-1 PR (`CHEMBL1149949`) | `12,260` (`IC50`) | `4.91` | `1.15×` |
| `CHEMBL14792` | `0.674` | 6-(*m*-tolyl), 3-SBn | HIV-1 PR (`CHEMBL1149949`) | `860` (`IC50`) | `6.07` | `16.5×` |
| `CHEMBL14298` | `0.642` | 6-(3-Me-4-OMe-Ph), 3-SBn | HIV-1 PR (`CHEMBL1149949`) | `740` (`IC50`) | `6.13` | `19.1×` |
| `CHEMBL275546` | `<0.55` | 3-thio-4-OH-pyrone analog | HIV-1 PR (`CHEMBL1129760`) | **`14`** (`IC50`) | **`7.85`** | **`1,011×`** more potent |
| `CHEMBL276097` | `<0.55` | *o*-iPrO2C-benzylthio, 6-Ph | HIV-1 PR (`CHEMBL1149949`) | **`34`** (`IC50`) | **`7.47`** | **`416×`** more potent |
| `CHEMBL14592` | `<0.55` | *o*-cPentO2C-benzylthio, 6-Ph | HIV-1 PR (`CHEMBL1149949`) | **`50`** (`IC50`) | **`7.30`** | **`283×`** more potent |
| `CHEMBL1492922` (fused oxathiine) | `<0.55` | CF3-acrylate fused 2-pyrone | **15-PGDH** (`AID 2429`), RORγ, HIF-1α, TDP1 | `7,943` / `708` / `3,981` / `2,060` | `5.10–6.15` | Promiscuous qHTS artifact |
| `CHEMBL5612954` / `5614093` | `<0.55` | 3-thio-4-OH-coumarins | **HepG2** cytotoxicity (`CHEMBL5608172`) | `1,780` / `3,460` (`IC50`) | `5.46–5.75` | Hepatic cytotoxicity flag |

**Key Structural & Target Takeaways:**
- The *ortho*-methyl group weakens HIV-1 PR binding (`14.16 µM`) via steric torsion relative to *3,5-dimethyl* (`0.25–0.26 µM`), but **any medicinal chemistry walk around the 6-aryl or 3-benzylthio ring risks restoring nanomolar HIV-1 PR activity**. Achieving `≥30×` / `≥100×` selectivity over measured HIV-1 PR (`14.16 µM`) requires 15-PGDH `IC50 ≤ 472 nM` / `≤ 142 nM` (`≤ 14.2 nM` for `1,000×`).
- **Benchmark Potency Gap:** `CHEMBL1293255` has `783` ChEMBL IC50 records. Benchmark **SW033291** (`CHEMBL4061483`, `PMID:28398755`) achieves `Ki = 0.1 nM` / `IC50 = 2.2 nM` (`pChEMBL 8.66`, `LE = 0.44`, `LLE = 2.48` on IC50; `LE = 0.51`, `LLE = 3.82` on Ki), and 2025 bicyclic leads (`CHEMBL6151495`, `CHEMBL6170291`, `CHEMBL6173663`, `CHEMBL6152103`; `PMID:40104792`) hit **`0.05–0.06 nM` cellular / `0.22–0.30 nM` biochemical IC50**. Docking alone on `CHEMBL14698` does **not** establish sub-micromolar engagement; notably, cryo-EM structures `8CVN`/`8CWL` (`PMID:36774348`) show potent 15-PGDH inhibitors exploit a **physiologic induced-fit closing system** rather than rigid apo/NAD+ coordinates (`2GDZ`, `PMID:21072165`). Newer crystal complexes (`9PFL`, `9PFM`, `PMID:40864846`; `12YV`, 2026) confirm NAD+-state dependency.
- **No ChEMBL Structural Alerts (`0` alerts for all 4 `≥0.70` analogs)** — yet the sole 15-PGDH-active `O=c1occc(O)c1SC` hit (`CHEMBL1492922`) is an electrophilic frequent hitter (active even in the `VP16` counterscreen at `1,122 nM`!). Simple PAINS filters do **not** capture `3-benzylthio` metabolic cleavage, colloidal aggregation (`ALogP 4.61`, `Fsp3 = 2/19 = 0.105`, 3 aromatic rings), or UV quenching/interference at **340 nm** (the exact NADH absorbance wavelength used in coupled 15-PGDH enzyme assays).

---

## 3. Physicochemical Profile, Clinical PK & Unbound `Cmax` Margin Math

`CHEMBL14698` has `MW 324.40`, `ALogP 4.61` (`XLogP 4.4`), `HBD 1`, `HBA 4`, `RTB 4`, `TPSA 50.44 Å²` (ChEMBL, excl. S) / `71.8 Å²` (PubChem, incl. S), `0` Ro5 violations, `Fsp3 = 0.105` (`2/19`), `QED 0.71`, and `Complexity 503`. The 4-hydroxy-2-pyrone acts as a **vinylogous carboxylic acid** (typical scaffold-class `pKa ≈ 4.0–5.2`; **unmeasured** for `CHEMBL14698`):

| Assumed `pKa` (4-OH) | `% Neutral` (pH 7.4) | `% Anionic` (pH 7.4) | `LogD7.4` (from `ALogP 4.61`) | `LogD7.4` (from `XLogP 4.40`) |
| :---: | :---: | :---: | :---: | :---: |
| `4.0` | `0.040%` | `99.96%` | `1.21` | `1.00` |
| `4.5` | `0.126%` | `99.87%` | `1.71` | `1.50` |
| `4.9` | `0.315%` | `99.68%` | `2.11` | `1.90` |
| `5.2` | `0.627%` | `99.37%` | `2.41` | `2.20` |

**Free-Concentration (`Cmax,u`) Comparison & Required Exposure:**
- **SW033291 (`CHEMBL4061483`, mouse PK, `CHEMBL4049436`):** Solubility `0.3 µg/mL` (`0.73 µM`), `PPB = 99.98%` (`fu = 0.0002`), liver `t1/2 = 1.383 h`, `Cmax = 1,500 nM` → **`Cmax,u = 0.30 nM`** (`3.0× Ki [0.1 nM]`, `0.14× IC50 [2.2 nM]`), `AUC = 1,383.33 ng·h/mL`.
- **Tipranavir (`CHEMBL222559`, Aptivus FDA label, 500/200 mg BID + ritonavir):** `PPB > 99.9%` (`fu < 0.001`, albumin + α1-AGP), `t1/2 = 4.8 h` (HV) / `6.0 h` (HIV+), `Cmax = 77.6 µM` (M) / `94.8 µM` (F) → **`Cmax,u < 77.6–94.8 nM`**, `Ctrough,u < 35.6–41.6 nM`, `AUC0-12h = 710–851 µM·h`.
- **`CHEMBL14698` (zero PK/PPB data — sensitivity matrix for `Cmax,u = 1×` / `10×` hypothetical 15-PGDH IC50):**
  - If `IC50 = 100 nM`, `fu = 0.001`: `1× = 100 µM` (`32.4 µg/mL`), `10× = 1,000 µM` (**unviable**). At `fu = 0.01`: `1× = 10 µM` (`3.2 µg/mL`), `10× = 100 µM`.
  - If `IC50 = 1,000 nM`, `fu = 0.001`: `1× = 1,000 µM` (`324.4 µg/mL`); even at `fu = 0.01`: `1× = 100 µM`, `10× = 1,000 µM`.
  - *Conclusion:* Unless wet-lab `IC50` is **low double-digit nM** *and* `fu ≥ 0.01`, systemic free-drug coverage requires total plasma concentrations in the **high-µM DILI/CYP/hERG danger zone** (`>50–100 µM`). Also, acidic amphiphiles (`LogD7.4 ≈ 1.2–2.4`) exhibit limited passive BBB penetration unless actively transported.

---

## 4. Safety, Reactive Metabolites & Master FTO/Liability Table

| Risk Domain | Rating | Verified Evidence & Mechanistic Rationale | Mandatory Gate / Counter-Screen |
| :--- | :---: | :--- | :--- |
| **Patent / CoM Novelty** | **MEDIUM-HIGH** | Indexed in `SCHEMBL6958994` + 11 1995-family patents (`WO-1995014013-A1`, `US-5808062-A`, `US-6005103-A`, `EP-0729465-B1`). Statutory term ~2013–2015 (likely FTO-open), **zero CoM novelty**. Active 15-PGDH patents: `US-9789116-B2`, `US-9790233-B2`, `US-10301320-B2`. | Formal legal status, PTE/SPC, continuation & method-of-use claim chart review; scaffold hopping required for CoM IP. |
| **Primary Target Validation** | **HIGH** | **Zero** wet-lab `15-PGDH` IC50/Ki/DSF/SPR data. Docking (`-10.171 kcal/mol`) misses `8CVN`/`8CWL` induced-fit closing (`PMID:36774348`). | Recombinant human `15-PGDH` IC50 ±0.01% Triton X-100, ±NAD+/NADH, orthogonal HTRF-PGE2 + DSF/SPR (avoid 340 nm NADH interference alone). |
| **HIV-1 PR / Off-Target Selectivity** | **HIGH** | `CHEMBL14698` = `14.16 µM`; `0.70–0.72` Tanimoto analogs = **`250–260 nM`** (`CHEMBL14437`, `CHEMBL14751`); scaffold reaches **`14 nM`** (`CHEMBL275546`). | HIV-1 PR (`CHEMBL243`) counter-screen + related human SDRs (e.g., 17β-HSD, DHRS, CBR1) + Eurofins SafetyScreen44/CEREP panel. |
| **AMES / Genotoxicity** | **LOW-MED (Untested)** | No data for `CHEMBL14698`. Comparator **tipranavir** is negative in 5-test battery (Ames *S. typhimurium*/*E. coli*, UDS, CHO, human lymphocyte CA, mouse micronucleus; FDA label). Unchecked risk: benzylic oxidation/aldehydes. | Mini-Ames (±S9, TA98/TA100/TA1535/TA1537/WP2) + in vitro micronucleus. |
| **hERG / QT Liability** | **MEDIUM (Untested)** | Lipophilic acid reduces basic-amine hERG risk, **but** `ALogP 4.61` + **tipranavir** clinical `QTcF` `+3.2 ms` (upper 95% CI `5.6 ms`) at 500/200 mg BID and **`+8.3 ms` (upper CI `10.9 ms`)** at 750/200 mg BID (FDA label; 0 ChEMBL hERG records). | Automated patch-clamp hERG (`IC50`, target `>30× Cmax,u`) + Nav1.5/Cav1.2. |
| **DILI / Reactive Metabolites / BSEP** | **HIGH (Untested)** | **Tipranavir** carries **FDA BBW for fatal hepatotoxicity** & rodent hepatocellular tumors below human AUC (no sulfonamide in `CHEMBL14698`, caveat applies). `3-benzylthio` → **S-oxidation** (sulfoxide/sulfone) + **S-debenzylation** (free 3-mercapto-4-OH-pyrone enethiol, benzaldehyde) + *o*-tolyl oxidation + glucuronidation. `3-thio-4-OH-coumarins` kill HepG2 at `1.78–3.46 µM`. | Human/mouse hepatocyte stability + GSH/cyanide trapping (LC-HRMS) + HepG2/primary hepatocyte cytotoxicity + BSEP inhibition. |
| **Coagulation / VKORC1 Bleeding** | **MEDIUM (Class Flag)** | **Tipranavir** carries **FDA BBW for intracranial hemorrhage** (`PMID:18831696`) + rat PT/aPTT↑, decreased vitamin K-dependent factors, bleeding deaths (FDA label §13.2). Flat 4-OH-2-pyrone mimics 4-OH-coumarin core. | In vitro VKORC1 enzymatic inhibition + CYP2C9/CYP3A4 inhibition/induction (tipranavir is mixed CYP3A4/P-gp modulator, `PMID:20147896`). |
| **Chronic vs Pulse Target Safety** | **HIGH (Mechanism)** | `15-PGDH` (`HPGD`) acts as a **tumor suppressor** in lung (`PMID:15358636`), colorectal (`PMID:24760190`), and cholangiocarcinoma (`PMID:24699315`) and clears lipoxins/resolvins (`P15428`). Epirium `MF-300` completed Phase 1 (`NCT07613684`); Phase 2 sarcopenia (`NCT07921420`) is not yet recruiting. | **Pulse/intermittent or local dosing** preferred over continuous systemic exposure; monitor PGE2, neoplasia biomarkers, and GI/mucosal histology in vivo. |

---

## 5. Strategic Recommendation

Do **not** advance `CHEMBL14698` to in vivo aging studies as a standalone lead. **Hold as a Tier-C tool-fragment hypothesis** pending a low-cost (`<$5k` equivalent) **Stage-Gate 1 assay triage**: (1) detergent-tolerant recombinant human `15-PGDH` IC50 + orthogonal HTRF-PGE2/DSF (confirm `IC50 ≤ 300 nM` to achieve `≥45×` margin over `14.16 µM` HIV-1 PR), (2) kinetic solubility, `LogD7.4`, measured `pKa`, plasma `fu`, and liver-microsomal `t1/2` with metabolite ID (tracking sulfoxide/sulfone and S-debenzylation), and (3) `CYP3A4`/`CYP2C9`/`VKORC1`/`hERG`/mini-Ames/GSH-trapping check. Only proceed to **scaffold-hopped, patentable analogs** (replacing the metabolically labile `3-benzylthio` and flat *o*-tolyl biaryl to raise `Fsp3`, lower `ALogP`, and eliminate HIV-1 PR cross-reactivity) if wet-lab `15-PGDH` binding is genuinely confirmed—while benchmarked directly against `SW033291` (`PMID:26068857`, `PMID:33303683`) and modern oral `15-PGDH` leads (`PMID:36322935`, `PMID:40104792`, `PMID:40397680`, `PMID:40608981`, `PMID:42398271`).