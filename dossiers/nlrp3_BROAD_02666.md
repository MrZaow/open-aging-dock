# Primary Translational Audit — MBX-2982 (`nlrp3_BROAD_02666`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(conditional research-probe tier; insufficient chronic tox, DDI, and human PK data for `CHRONIC_DAILY_CANDIDATE`; not `REJECTED_CLINICAL_SAFETY` given benign 14-day Phase 2a human safety)*  
**Target:** Human NLRP3 (`CHEMBL1741208`; `UniProt:Q96P20`, 1,036 aa)  
**Candidate:** MBX-2982 (`BROAD_02666`, `CHEMBL3260505`, `CID:25025505`, `CAS:1037792-44-1`, `UNII:B5TRY67L51`, `DTXSID20146055`, `InChIKey:NFTMKHWBOINJGM-UHFFFAOYSA-N`)  
**SMILES:** `CCc1cnc(N2CCC(c3nc(COc4ccc(-n5cnnn5)cc4)cs3)CC2)nc1`  

## 1. Executive Summary & Novelty Assessment

MBX-2982 is a Phase 2 oral **GPR119 agonist** (`CHEMBL5652`, `UniProt:Q8TDV5`; `EC50 = 3.1–3.9 nM`) from Metabolex (later CymaBay), licensed to Sanofi-Aventis in June 2010 (USD 375M deal) and terminated in May 2011 (`PMID:24060477`). It is **not approved, not OTC, and not generic**.

- **Direct NLRP3 Novelty:** **Unvalidated / novel.** PubMed returns **0 hits** for `("MBX-2982" OR "MBX2982") AND (NLRP3 OR inflammasome OR pyroptosis OR "IL-1" OR "caspase-1")` and **0 hits** for `GPR119 AND (NLRP3 OR inflammasome OR pyroptosis)`. EuropePMC yields 4 tangential full-text mentions (reviews/terazosin papers). Across **117 PubChem BioAssays** (12 Active, 16 Inconclusive, 59 Inactive, 30 Unspecified) and **38 ChEMBL records**, **zero** NLRP3/ASC/caspase-1/GSDMD/IL-1β assays exist.
- **Structural Docking Critique:** All **10/10** contact residues (`ALA228_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `MET661_A`, `PHE410_A`, `PHE575_A`) lie within 5 Å of ligand `RM5` in the canonical NLRP3 NACHT/WHD pocket (`PDB:7ALV`, 2.835 Å X-ray; `PDB:7PZC`, 3.9 Å cryo-EM CRID3 decamer). `ALA228` resides in the Walker A motif (`Q96P20`: 226–234). Yet docking has **no MD validation** (`md_verdict: null`), `max_tanimoto = 0.1579`, and MBX-2982 is a **neutral `HBD = 0` ligand** with a **1-aryl-1H-tetrazole** (`-n5cnnn5`, N1-substituted — *not* an acidic 5-substituted tetrazole bioisostere), making only **2 polar contacts** of 11. Hydrophobic burial of 4 aromatic rings (`QED = 0.4244`) risks a docking false positive.
- **Pleiotropic Confounders:** Three verified non-NLRP3 effects can mimic inflammasome suppression in cells: (1) **GPR119/Gs/cAMP/AMPK** suppressing NF-κB p65 phosphorylation and SREBP-1c (`PMID:26399788`, `PMID:42059036`, `PMID:42235724`); (2) **OMA1–DELE1–HRI / Integrated Stress Response (ISR)** activation (`PMID:41289394`, *PNAS* 2025); and (3) **OXPHOS inhibition, glycolytic shift (lactate ↑), and autophagy suppression** (`PMID:30497501`).

## 2. Physicochemical Properties, ChEMBL Pharmacology & SAR

| Property / Assay | Verified Value | Source / ID |
|---|---|---|
| Formula / MW | `C22H24N8OS` / `448.56 Da` (exact `448.1794`) | `CHEMBL3260505` / `CID:25025505` |
| Lipophilicity | `ALogP = 3.43` / `XLogP = 3.6` | `CHEMBL3260505` / `CID:25025505` |
| TPSA / HBD / HBA / RotB | `94.74 Å²` (ChEMBL) / `123 Å²` (PubChem); `HBD=0`, `HBA=9–10`, `RotB=7`, 4 Ar rings, 0 Ro5 violations | `CHEMBL3260505` / `CID:25025505` |
| Aqueous solubility | `37.0 µg/mL` (**`82.5 µM`**) | `CHEMBL4616602` (`PMID:31898998`) |
| **hGPR119 (`CHEMBL5652`)** | **`EC50 = 3.1 nM`** (`pEC50 8.51`); **`3.9 nM`** (`pEC50 8.41`, `Emax 113%` vs OEA); **`87 nM`** (CRE-luc); `5,000 nM` (CHO HTRF outlier) | `PMID:37356344`, `PMID:31898998`, `PMID:39853173`, `PMID:29103971`, `PMID:24751443` |
| Hamster GPR119 (HIT-T15) | `EC50 = 2.0 nM` (`pEC50 8.70`) | `CHEMBL5620399` (`PMID:37356344`) |
| GPR119 cryo-EM (`8VP`) | `PDB:7WCM` (2.33 Å) & `PDB:8VHF` (3.51 Å) | `PMID:36396650`, `PMID:39471802` |
| **HLM / RLM (30 min)** | **`7.8%`** rem. (HLM; `t1/2 ≈ 8.2 min`); **`20.6%`** rem. (RLM; `t1/2 ≈ 13.2 min`) | `CHEMBL4177668` (`PMID:29103971`) |
| **ISR (OMA1–DELE1–HRI)** | Potent, selective activator in MFN2-deficient screen | `PMID:41289394` |
| hGlucokinase / HDAC6 | Activates hGK in vitro; `HDAC6` `4.3–14.7%` inh. | `PMID:28944428`; `CHEMBL4808148` |
| NLRP3 comparators | `DAPANSUTRILE` (`CHEMBL3989943`, Ph2): `IC50 = 1,000 nM` (hMDM); `NT-0796` (`CHEMBL5409389`): `0.32 nM` | `CHEMBL1741208` |

*SAR Note:* Shows **wash-resistant membrane deposition** causing prolonged cAMP signaling (`PMID:26101059`). ChEMBL lists `oral: false` (unapproved-drug curation gap), whereas human Phase 2 trials and mouse OGTT (`3–100 mg/kg PO`, 18–29% glucose AUC drop) confirm oral dosing. DS-8500a outperformed MBX-2982 in nSTZ rats (`PMID:30217957`); in T1D (`NCT04432090`, 600 mg QD), GLP-1 rose +17% (confirming L-cell engagement) with no glucagon counterregulation benefit (`PMID:40173094`).

## 3. Oral PK, Metabolism, Free-Concentration Math & BBB Profile

**Data Gap:** Human `%F`, `Cmax`, `AUC`, `t1/2`, `Vd`, `fu`, and CSF/brain ratios are **undisclosed** across PubMed, EuropePMC, FDA/EMA (openFDA 404), ChEMBL, PubChem, and CT.gov (`NCT01035879` unposted; `NCT04432090` omitted PK).

- **First-Pass / Oral Bioavailability:** `7.8%` HLM remaining at 30 min (`PMID:29103971`) gives `k = -ln(0.078)/30 = 0.0850 min⁻¹` (`t1/2 ≈ 8.2 min`; `CLint,app ≈ 170 µL/min/mg` at 0.5 mg/mL protein), predicting **very high hepatic extraction** and heavy first-pass clearance (likely CYP3A4 oxidation; UGT/SULT data absent). Oral **300–600 mg QD** overcame this locally for gut GPR119 (aided potentially by CYP3A4 autoinhibition); sustained systemic NLRP3 targeting would require microsomally stable analogs (cf. compounds 27/32d, `PMID:29103971`) or lipidic enabling formulations.
- **BBB / CNS:** **Predicted poor** (`TPSA 94.7–123 Å²`, `MW 448.56 Da`, `RotB 7`, 4 Ar rings, inconclusive P-gp flag `AID:1346987` `6.51 µM`, `PMID:31515284`).
- **Free-Concentration Math (`ΔG° = RT ln Kd`):**
  - Consensus **`-9.308 kcal/mol`** (`conf1 -9.558`, `conf2 -9.057`) maps to nominal **`Kd = 150 nM`** at 298.15 K (`99–230 nM`) and **`276 nM`** at 310.15 K (`184–415 nM`).
  - Adding standard `+2.0 kcal/mol` docking error (`-7.308 kcal/mol`) yields realistic **`Kd ≈ 4.4 µM`** (298 K) / **`7.1 µM`** (310 K).
  - *Illustrative sensitivity (measured `fu` undisclosed; high PPB `fu = 0.01–0.05` reflects `XLogP 3.6` + membrane deposition):*

| Assumed `Cmax,tot` | `fu` (est.) | `Cmax,u` (nM) | `Cmax,u/Kd` (150 nM) | `Cmax,u/Kd` (276 nM) | `Cmax,u/Kd+2kcal` (4.4 µM) | `Cmax,u/IC50,3A4` (425 nM) |
|---|---|---|---|---|---|---|
| `0.5 µM` | `0.01`/`0.05` | `5`/`25` | `0.03`/`0.17` | `0.02`/`0.09` | `0.001`/`0.006` | `0.01`/`0.06` |
| `2.0 µM` | `0.01`/`0.05` | `20`/`100` | `0.13`/`0.67` | `0.07`/`0.36` | `0.005`/`0.023` | `0.05`/`0.24` |
| `5.0 µM` | `0.01`/`0.05` | `50`/`250` | `0.33`/`1.66` | `0.18`/`0.91` | `0.011`/`0.057` | `0.12`/`0.59` |

Even at `Cmax,tot = 5 µM` and `fu = 0.05`, `GPR119` is saturated (>60× `EC50`) while realistic `+2 kcal/mol`-adjusted NLRP3 coverage stays **`<6%` (`Cmax,u/Kd ≤ 0.057`)**.

## 4. Clinical Trials, Safety, DDI & Toxicology Matrix

| Domain | Verified Quantitative Data | Risk | Source |
|---|---|---|---|
| **Phase 2 T2D (`NCT01035879`)** | Gilead; n=100; `25/100/300 mg QD × 4 wk` vs sitagliptin/PBO (2009–2010); no posted results | Undisclosed | ClinicalTrials.gov |
| **Phase 2a T1D (`NCT04432090`)** | AdventHealth; n=18 crossover (`600 mg QD × 14 d`, 2-wk washout) + 9 HNV. **0 deaths, 0 SAEs**. Other AEs: **4/18 (22.2%)** MBX-2982 vs **5/18 (27.8%)** PBO (headache 2v5, N/V 2v2, URI 1v2, capsulitis 1v0) | Benign (14 d) | `NCT04432090`; `PMID:40173094` |
| **Regulatory / Warnings** | Unapproved; not withdrawn; `black_box_warning = 0`; 0 ChEMBL warnings | No alert | `CHEMBL3260505`; openFDA 404 |
| **hERG / QT** | **`10.5%` inh. at `10 µM`** (`IC50 >> 10 µM`) | Low | `CHEMBL4177668` (`PMID:29103971`) |
| **Cytotoxicity** | **`IC50 > 100 µM`** (Vero, L929, NIH/3T3, HFL1, CHO-K1); caveat: NCATS `AID:1296008` mixed Active/Inactive/Inconcl. (no IC50) | Low; verify qHTS | `PMID:29103971`; `PMID:31498718` |
| **CYP / DDI** | **`CYP3A4`: `IC50 = 2.24 µM`** (biochem) & **`0.425 µM`** (cell qHTS); **`CYP2A6`: `3.53 µM`**; CYP1A2/2C19/2D6 `>100 µM`; CYP2C9/2D6/3A7 ant. inactive (`CYP3A7` stab. `AID:2282659` Active) | **HIGH (gut 3A4)** | `PMID:29103971`; `AID:1367671`, `1645841`, `1645842`, `2282659` |
| **DILI / Chronic / Repro / Carc.** | No published Ames/genotox, >4-wk tox, carc., repro/terato, or clinical LFT datasets; `CAR` inactive (`AID:2202728`) | Data gap | PubChem / CT.gov |
| **Bioenergetics / Autophagy** | ↓ OXPHOS, ↑ lactate (~2.5 mM intra / ~20 mM extra), ↓ autophagy, ↑ caspase-3/7 (MCF-7/MDA-MB-231); OMA1–DELE1–HRI activation | Chronic-use flag | `PMID:30497501`; `PMID:41289394` |

**Intestinal CYP3A4 DDI Flag:** At 600 mg oral dose (`1.34 mmol / 250 mL = 5.35 mM` nominal), solubility caps gut concentration at **`[I]gut = 82.5 µM`**, giving **`[I]gut/IC50,CYP3A4 = 36.8`** (biochem `2.24 µM`) to **`194`** (cell `0.425 µM`), far exceeding the **FDA/ICH threshold (`≥ 10`)** — major DDI risk with CYP3A4 substrates (sirolimus, tacrolimus, statins, DOACs, CCBs).

## 5. Access, IP & Decisive Go/No-Go Path

- **Access & IP:** `CAS:1037792-44-1`. Research reagent only (MedChemExpress `HY-15291R`, Selleck Chemicals, ApexBio, ChemScene `CS-0745`, Axon Medchem, InvivoChem, BOC Sciences, Molport, BLD Pharm, abcr GmbH). **Not OTC / not generic.** Broad patent coverage (`1,058` PubChem patent xrefs, e.g., `AU-2008279447-A1`, `AU-2009234666-B2`).
- **Required Validation Gates:**
  1. **Biophysical binding:** SPR/BLI or nanoDSF on purified NLRP3 NACHT (vs `RM5`/dapansutrile controls).
  2. **Orthogonal cell assay:** LPS+nigericin IL-1β/pyroptosis in `GPR119-KO` THP-1/BMDMs ± HRI inhibitor/ISR markers (ATF4/CHOP) + NLRP3 ATPase assay.
  3. **ADME/Safety:** Human `fu`, Caco-2/MDR1 efflux, CYP3A4 TDI (`k_inact/K_I`), 72-h HepG2 DILI, and resolve `AID:1296008`.
  4. **MD:** ≥100 ns explicit-solvent MD of `BROAD_02666` in `PDB:7ALV` prior to analog synthesis.