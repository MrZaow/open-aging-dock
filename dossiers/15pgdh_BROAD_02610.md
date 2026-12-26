# Tier 1 Primary Audit Dossier: LY2801653 (Merestinib) × 15-PGDH

- **Candidate:** `BROAD_02610` — **LY2801653 (Merestinib)** | **CAS:** `1206799-15-6` | **ChEMBL:** `CHEMBL3545307` | **PubChem CID:** `44603533`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (**15-PGDH / HPGD**; `CHEMBL1293255`; UniProt `P15428`, 266 aa)
- **Docking Summary:** Consensus `-9.829 kcal/mol` (`conf1 = -9.783`, `conf2 = -9.875 kcal/mol`); `max_tanimoto = 0.2021`; `QED = 0.2739`; 13 contacts / **1 polar**
- **Final Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging/geroprotective regimens)*

---

## 1. Executive Summary

LY2801653 (merestinib) is a discontinued Eli Lilly **Phase 2 Type II ATP-competitive multi-kinase inhibitor** engineered for oncology, NOT a prostaglandin-pathway modulator. Direct literature and database cross-checks reveal **0 publications** and **0 bioassays** linking merestinib to 15-PGDH (`CHEMBL1293255`), while confirming sub-nanomolar to low-nanomolar inhibition of **12+ oncokinases** (`AXL` `0.5 nM`, `MERTK` `0.5–0.8 nM`, `DDR1` `0.95 nM` / cell `0.1 nM`, `MST1R/RON` `1.2 nM`, `c-MET` `Ki = 2.0 nM`, `TIE1` `0.9 nM`, `TEK/TIE2` `4 nM`, `MKNK1/2` `7 nM`) with slow-off target residence (`koff = 0.00132 min⁻¹`, occupancy `t1/2 = 525 min ≈ 8.5 h`; `PMID:23275061`). In humans, merestinib causes frequent **hepatotoxicity/transaminitis** (60% ALT/AST elevation in monotherapy Phase 1, 14% Grade ≥3 at 120 mg QD; Grade 3 transaminase DLT in AML Phase 1; 2.15× higher ALT elevation vs placebo in Phase 2 BTC), **pulmonary embolism/venous thrombosis** (4.9% serious PE vs 2.1% placebo), **peripheral/limb edema** (17.6–41.7%), and **myelosuppression** in combination. Coupled with `HepG2` cytotoxicity (`2.9 μM`), `CYP2C9` inhibition (`2.68 μM`), ultra-low aqueous solubility (`0.08–0.4 μM`), biologically counterproductive inhibition of regenerative `HGF/MET` and efferocytic `AXL/MERTK` axes, and discontinued clinical supply, merestinib poses an unacceptable risk-benefit ratio for any non-oncology aging indication.

---

## 2. Compound Identity, Physicochemical Profile & Commercial Access

- **Identifiers:** INN/USAN **Merestinib** (`melotinib`, `L1X`); UNII `5OGS5K699E`; InChIKey `QHADVLVFMKEIIP-UHFFFAOYSA-N`; Formula `C30H22F2N6O3`.
- **SMILES Verification:** BroadHub input SMILES matches ChEMBL `CHEMBL3545307` exactly: `Cc1ccc(C(=O)Nc2ccc(Oc3cc4cnn(C)c4cc3-c3cn[nH]c3)c(F)c2)c(=O)n1-c1ccc(F)cc1` (*N*-[3-fluoro-4-[1-methyl-6-(1*H*-pyrazol-4-yl)indazol-5-yl]oxyphenyl]-1-(4-fluorophenyl)-6-methyl-2-oxopyridine-3-carboxamide).
- **Physicochemical & Drug-Likeness Profile:**
  - **MW:** `552.54 g/mol` (ChEMBL; PubChem `552.5`) — **Ro5 violation #1** (`>500`)
  - **Lipophilicity:** `ALogP = 5.75` (ChEMBL) / `XLogP = 4.7` (PubChem) — **Ro5 violation #2** (`>5`)
  - **TPSA:** `106.83 Å²` (ChEMBL) / `105 Å²` (PubChem); **HBD:** `2`; **HBA:** `7`; **RotB:** `6`; **Heavy atoms:** `41`; **Aromatic rings:** `6`; **Complexity:** `1050`; **QED:** `0.27` (`0.2739` task)
  - **Aqueous Kinetic Solubility (`CHEMBL6182925`, `PMID:40459881`):** `0.4 μM (400 nM)` at pH 2; **`0.08 μM (80 nM)` at pH 4.5** — severely dissolution-limited ("brick-dust" profile).
- **Regulatory, Supply & Commercial Status:** **Not FDA- or EMA-approved** (no NDA/MAA, no Orange Book entry, no OTC/generic availability). Eli Lilly discontinued clinical drug supply (`NCT03125239`, `PMID:36534523`). Research-grade chemical vendors exist (PubChem `Chemical Vendors` flag = true; `139` SIDs) strictly for laboratory/preclinical use (not for human consumption).

---

## 3. Target Novelty, Literature Audit & Structural Critique

- **Direct Novelty Search (EuropePMC, ChEMBL, PubChem):**
  - EuropePMC query `("LY2801653" OR "merestinib") AND ("15-PGDH" OR "HPGD" OR "15-hydroxyprostaglandin" OR "SW033291" OR "PGDH" OR "MF-766" OR "15-keto-PGE2")`: **0 hits**.
  - ChEMBL `CHEMBL3545307` vs `CHEMBL1293255` (15-PGDH): **0 activity records** (vs `782` IC50 records for `CHEMBL1293255`, with leads down to `IC50 = 0.05 nM`, e.g., `CHEMBL6151495` / `CHEMBL6170291`).
  - PubChem BioAssays (`CID 44603533`): **678** total assays (`111 Active`, `506 Inactive`, `51 Inconclusive`, `10 Unspecified`); **0 assays** testing 15-PGDH/HPGD.
  - Adjacent non-15-PGDH literature: `PMID:39824447` (*Free Radic Biol Med* 2025) reports merestinib inhibits cuproptosis by binding NRF2 in murine acute liver injury, and `PMID:33303683` (*Science* 2021) validates 15-PGDH inhibition as an aged-muscle/sarcopenia target; however, merestinib itself has **no** published 15-PGDH or PGE2-elevation data.
- **Benchmark & Docking-Mode Critique (`P15428`, PDB `2GDZ`/`8CVN`/`8CWL`/`8FD8`/`9PFL`/`9PFM`):**
  - Canonical 15-PGDH inhibitor **`SW033291`** (`CHEMBL4061483`) achieves **`Ki = 0.1 nM`** (`IC50 = 0.76–2.53 nM`, `CHEMBL4049436`/`CHEMBL5214995`/`CHEMBL5726493`; `PMID:28398755`). Optimized quinoxaline amides are orally bioavailable (`PMID:36322935`).
  - Per UniProt `P15428` and MD/docking analyses of *(R)*-S(O)-SW033291 (`PMID:34641449`), productive active-site engagement relies on key polar/catalytic interactions with **`Ser138`**, **`Tyr151`** (active-site proton acceptor), and **`Gln148`**, alongside the `NAD+` binding groove (`12–20`, `36–37`, `63–65`, `91`, `151–155`, `186–188`).
  - Merestinib's predicted pose contacts `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE210_A`, `LEU139_A`, `MET213_A`, `NAD301_A`, `PHE185_A`, `PRO183_A` (**13 contacts, only 1 polar contact**), **omitting both catalytic `Ser138` and `Tyr151`**. With `max_tanimoto = 0.2021`, 6 aromatic rings, and `ALogP = 5.75`, the `-9.829 kcal/mol` score is consistent with non-specific hydrophobic/π-stacking enrichment rather than bona fide 15-PGDH catalytic recognition.

---

## 4. Known Pharmacology, Kinome Polypharmacology & Selectivity Window

Screened against **442 kinases** (`PMC3717159`, `PMID:23275061`) and curated across **358 ChEMBL activities** (`CHEMBL3545307`), merestinib potently inhibits numerous essential tyrosine and serine/threonine kinases:

| Target (`ChEMBL ID`) | Biochemical Potency | Cell / Functional Potency | Source |
| :--- | :--- | :--- | :--- |
| **15-PGDH** (`CHEMBL1293255`) | *Unmeasured* (docking ≈ `62–119 nM`*) | *No data* | Computational only |
| **AXL** (`CHEMBL4895`) | `IC50 = 0.5–11 nM` | `IC50 = 2 nM` | `CHEMBL6182925`, `PMID:23275061` |
| **MERTK** (`CHEMBL5331`) | `IC50 = 0.5–0.8 nM` | `IC50 = 10 nM` | `CHEMBL6182925`, `CHEMBL5500411` |
| **DDR1** (`CHEMBL5319`) | `Kd = 0.95 nM` (KinomeScan); `174 nM` (Kinobeads) | `IC50 = 0.1 nM` | `PMID:23275061`, `CHEMBL3991601` |
| **TIE1** | `Kd = 0.9 nM` | `>1,000 nM` | `PMID:23275061` |
| **MST1R / RON** (`CHEMBL2689`) | `IC50 = 1.2–12 nM`; `Kd = 232 nM` (Kinobeads) | `IC50 = 11 nM` | `CHEMBL4330054`, `PMID:23275061` |
| **c-MET** (`CHEMBL3717`) | **`Ki = 2.0 nM`**; `IC50 = 1.9–4.7 nM` (`D1228N = 11 nM`) | `IC50 = 35–52 nM` (`H1993 = 9.28 nM`) | `CHEMBL6182925`, `CHEMBL5543070` |
| **TEK / TIE2** | `IC50 = 4 nM` | `IC50 = 63 nM` | `PMID:23275061` |
| **MKNK1 / MKNK2** (`CHEMBL4718`/`4204`) | `IC50 = 7.0 nM` (`130`/`109 nM` EMD/KS) | `IC50 = 7 nM` | `CHEMBL5096177`, `PMID:23275061` |
| **FLT3** (`CHEMBL1974`) | `IC50 = 31 nM`; `Kd = 309 nM` (Kinobeads) | `IC50 = 7 nM` (`MV4-11 = 4–4.7 nM`) | `PMID:23275061`, `AID 1963824` |
| **DDR2** (`CHEMBL5122`) | `IC50 = 41 nM`; `Kd = 908 nM` (Kinobeads) | `IC50 = 7 nM` | `PMID:23275061`, `CHEMBL3991601` |
| **ROS1 / FLT4 / CSF1R / KDR** | `Kd/IC50 = 43 / 23 / 32 / 53–341 nM` | `23–170 / >316 / 300 / 347 nM` | `PMID:23275061`, `CHEMBL6182925` |
| **NTRK1 (TRKA)** (`CHEMBL2815`) | `Kd = 1,033 nM` (Kinobeads); Type II active | `TPM3-NTRK1` / `G667C` active | `CHEMBL3991601`, `PMID:29568395` |
| **HepG2** cytotoxicity (`CHEMBL395`) | — | **`IC50 rel = 2,900 nM` (`2.9 μM`)** | `CHEMBL5303711`, `AID 1962016` |
| **CYP2C9** antagonism | — | **`Potency = 2,684 nM` (`2.68 μM`)** | `AID 1645842` (cell-based luc.) |

*\*Idealized thermodynamic conversion of `-9.829 kcal/mol` (`62.4 nM` at 298 K; `118.6 nM` at 310 K), noting typical docking score error of ±2–3 kcal/mol.*

**Selectivity Verdict:** Even if merestinib bound 15-PGDH at ~`60–120 nM`, it would be **30–240× MORE potent** against `AXL`, `MERTK`, `DDR1`, `RON`, `c-MET`, `TEK`, and `MKNK1/2`, causing severe, irreversible-like (slow-off) multi-kinase blockade at any dose approaching putative 15-PGDH occupancy.

---

## 5. Human & Preclinical PK and Free-Concentration Math

Clinical PK in Japanese advanced-cancer patients (`NCT03027284`, Study I3O-JE-JSBG, `PMC8495281`, `PMID:34499416`, 40-mg tablets PO QD) and mCRC trough data (`PMID:32537847`), converted using `MW = 552.54 g/mol`:

| Regimen / Cohort | Cycle / Day | `Tmax` (h) | `Cmax` total (ng/mL → **nM**) | `AUC0–∞` (ng·h/mL) | `t1/2` (h) | `CL/F` (L/h) | `Vz/F` (L) | `Cmax,u` est. (`fu=0.01` / `0.05`)* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **80 mg QD** mono (n=3) | C1D1 | 4.0 | 464 (**840 nM**) | 6,490 (`11.8 μM·h`) | 10.0 | 12.3 | 178 | **8.4 nM / 42.0 nM** |
| **120 mg QD** RP2D (n=7) | C1D1 | 4.0 | 571 (**1,033 nM**) | 7,190 (`13.0 μM·h`) | 8.92 | 16.7 | 215 | **10.3 nM / 51.7 nM** |
| **120 mg QD** RP2D (n=6) | C2D1 | 6.07 | 604 (**1,093 nM**) | *partial sampling* | — | — | — | **10.9 nM / 54.7 nM** |
| **80 mg QD + Cis/Gem** (n=8) | C1D1 | 4.75 | 323 (**585 nM**) | 4,570 (`8.27 μM·h`) | 7.45 | 17.5 | 188 | **5.8 nM / 29.2 nM** |
| **80 mg QD + Ramucirumab** | C1D15 `Cmin` | — | 130 (**235 nM** trough) | — | — | — | — | **2.4 nM / 11.8 nM** |

*\*Human plasma protein binding (`fu`) is **not disclosed** in open-access publications; `fu = 0.01–0.05` are bracketed sensitivity scenarios typical for high-`ALogP` (5.75), 6-ring Type II kinase inhibitors. Preclinical mouse `t1/2 = 2.9 h`, NHP `t1/2 = 14.3 h`; mouse S114 `p-MET` `TEC50 = 0.2 μM`, `TEC90 = 2 μM` (`PMID:23275061`).*

- **Active Metabolites (`PMC8495281` Table 5; `NCT02370485`):** Two pharmacologically active metabolites accumulate with slightly longer `t1/2` (~`9–14 h`): at **120 mg QD (C2D1)**, **`LSN2887652`** reaches `Cmax = 311 ng/mL` (`51%` of parent) and **`LSN2800870`** reaches `Cmax = 114 ng/mL` (`19%` of parent), i.e., ~**70% combined metabolite-to-parent Cmax exposure**. Their chemical structures, CYP/UGT formation pathways, and potency on 15-PGDH/kinases are not publicly disclosed.
- **Unbound Exposure vs Target Ratio (`Cmax,u / Kd`):** At the maximum oncology dose (`120 mg QD`, C2D1), `Cmax,u` (`~10.9 nM` at `fu=0.01` to `~54.7 nM` at `fu=0.05`) achieves **`5.5–27×` over `c-MET Ki` (`2 nM`)** and **`22–109×` over `AXL/MERTK IC50` (`0.5 nM`)**, while remaining **sub-therapeutic (`0.09–0.88×`)** against the idealized docking `Kd` of 15-PGDH (`62–119 nM`). Dose escalation is blocked by Grade ≥3 hepatotoxicity.
- **Oral Bioavailability & Absorption Gaps:** Absolute human `%F`, urinary/fecal mass-balance excretion (`NCT01981408`, n=6), and food-effect/formulation ratios (`NCT02370485`, n=23; `NCT02779738`, n=24) are **completed but unpublished** on ClinicalTrials.gov. Given kinetic solubility of `0.08–0.4 μM`, systemic absorption is exposure-limited (`Cmax` increases only 1.23× from 80 to 120 mg, `AUC0–∞` only 1.11×). Human BBB/CNS penetration (`Kp,uu`) is unpublished.

---

## 6. Clinical Trial Landscape & Safety / Toxicology Table

Across **11 registered trials** (no Phase 3; Lilly terminated supply), major clinical safety and efficacy signals include:

| Study / Source | Regimen & Population | Key Quantitative Safety & Outcome Findings |
| :--- | :--- | :--- |
| **`NCT01285037`** (`PMID:30833489`) | Phase 1 FIH, n=186 advanced cancer | RP2D **120 mg PO QD**; 1 CR + 3 PR (cholangiocarcinoma), 32% SD. |
| **`NCT03027284`** (`PMID:34499416`) | Phase 1 Japan: Part A mono (80 mg n=3, 120 mg n=7); Part B + Cis/Gem (n=8) | **Mono:** **ALT inc. 6/10 (60%)** [Gr ≥3: 1/7 = 14% at 120 mg]; **AST inc. 6/10 (60%)** [Gr ≥3: 1/7]; GGT inc. 3/10 (30%); CPK inc. 2/7 (29%). **Combo:** Gr ≥3 neutropenia 4/8 (50%), Gr ≥3 platelets 2/8 (25%, 1 Gr 4 DLT-equiv. d/c), ALT/AST 3/8 (37.5%), Cr inc. 3/8 (37.5%). |
| **`NCT02711553`** (`PMID:34592180`) | Phase 2 RCT, BTC: 80 mg QD + Cis/Gem (n=102) vs oral placebo + Cis/Gem (n=48) | **Primary PFS failed:** 7.0 vs 6.6 mo (`HR 0.92`, `p = 0.64`). **SAEs:** 56/102 (54.9%) vs 23/48 (47.9%); **2 treatment-related deaths** (PE, sepsis). **ALT inc.:** **32/102 (31.4%) vs 7/48 (14.6%)** (+1 SAE ALT, 1 hypertransaminasaemia, **1 venoocclusive liver disease**, 2 non-serious hepatic failure). **AST inc.:** 26/102 (25.5%) vs 8/48 (16.7%). **Pulmonary embolism SAE:** **5/102 (4.9%) vs 1/48 (2.1%)**. **Neutropenia:** 52/102 (51.0%, 5 SAE) vs 19/48 (39.6%, 0 SAE). **Thrombocytopenia:** 42/102 (41.2%) vs 15/48 (31.2%). **Periph. edema:** 18/102 (17.6%) vs 6/48 (12.5%); face edema 7/102 (6.9%) vs 2/48 (4.2%); Cr inc. 11/102 (10.8%) vs 3/48 (6.2%). |
| **`NCT02920996`** (CT.gov results) | Phase 2 NSCLC `METex14` mono, n=12 (**terminated**: funding pulled) | **SAEs 4/12 (33.3%):** AST inc. **3/12 (25.0%)**, limb edema 1/12, HTN 1/12. **Other:** ALT inc. **5/12 (41.7%)**, limb edema **5/12 (41.7%)**, AST inc. 4/12 (33.3%), hypoalbuminemia 3/12 (25.0%), bilirubin inc. 2/12 (16.7%). |
| **`NCT03125239`** (`PMID:36534523`) | Phase 1 R/R AML ± FGFRi, n=16 | **Primary DLT:** reversible **Grade 3 transaminase elevation (2/16 = 12.5%)**. Stopped early due to **drug supply discontinuation**. |
| **`PMID:32537847`** | Phase 1 mCRC + ramucirumab (80 mg QD) | 43% Gr ≥3 TRAEs (fatigue 17%, ALP/diarrhea/HTN 9% each); **1 d/c for cholestatic hepatitis**. |

- **Additional Safety Liabilities:** No formal FDA black-box warning exists solely because the drug was **never approved**. Preclinical/in vitro **`CYP2C9` antagonism (`2.68 μM`, `AID 1645842`)** flags DDI risk (e.g., warfarin, NSAIDs, sulfonylureas). **Human hERG `IC50`, thorough QTc, carcinogenicity, and reproductive/teratogenicity data are not publicly disclosed** (note: `NCT02370485` restricted healthy volunteers to individuals unable to have children, standard for investigational oncology agents with teratogenic risk via `MET`/`VEGFR2`/`NTRK`).

---

## 7. Aging Translation Risk & Final Recommendation

1. **Mechanistic Antagonism of Tissue Repair:** Inhibiting 15-PGDH aims to raise `PGE2` and rejuvenate aged skeletal muscle (`PMID:33303683`). However, merestinib simultaneously shuts down `HGF/c-MET` (essential for **myogenic precursor cell migration/survival** and liver regeneration; `PMC8495281`), `AXL/MERTK` (macrophage efferocytosis), `TEK/VEGFR2` (vascular integrity; edema/thrombosis), and `NTRK1–3` (neuronal maintenance).
2. **Unbridgeable Safety Margin:** Hepatotoxicity, pulmonary embolism, limb edema, and multi-kinase blockade appear even at sub-target exposures relative to the unvalidated 15-PGDH docking score.
3. **Recommendation:** **DO NOT ADVANCE** `15pgdh_BROAD_02610` (merestinib) into biochemical validation, MD refinement, or repurposing. Prioritize selective, non-kinase 15-PGDH chemotypes (e.g., `SW033291` / quinoxaline amide series; `PMID:28398755`, `PMID:36322935`).

---

## 8. Key Verified References

- `PMID:23275061` (`PMC3717159`, Yan et al., *Invest New Drugs* 2013) — Preclinical MET/kinome profile, `Ki = 2 nM`, `t1/2` species PK.
- `PMID:29568395` (`PMC5862616`, Konicek et al., *Oncotarget* 2018) — Type II NTRK1/2/3 inhibition.
- `PMID:30833489` (`PMC6738318`, He et al., *Oncologist* 2019) — FIH Phase 1 (`NCT01285037`, n=186, RP2D 120 mg QD).
- `PMID:32537847` (`PMC7648328`, Saleh et al., *Oncologist* 2020) — mCRC Phase 1, `Cmin = 130 ng/mL`, cholestatic hepatitis.
- `PMID:34499416` (`PMC8495281`, Doi et al., *Cancer Med* 2021) — Japanese Phase 1 (`NCT03027284`), PK Tables 4–5 (`LSN2800870`/`LSN2887652`), monotherapy AE Table 2.
- `PMID:34592180` (Valle et al., *Lancet Oncol* 2021) — Phase 2 BTC RCT (`NCT02711553`, n=309).
- `PMID:36534523` (`PMC9992000`, Garcia et al., *Clin Cancer Res* 2023) — AML Phase 1 (`NCT03125239`), Grade 3 transaminase DLT & supply discontinuation.
- `PMID:40459881` (`CHEMBL6182925`, *J Med Chem* 2025) — Kinase panel & pH 2/4.5 kinetic solubility.
- `PMID:39824447` (*Free Radic Biol Med* 2025) — NRF2/cuproptosis binding.
- `PMID:33303683`, `PMID:28398755`, `PMID:34641449`, `PMID:36322935` — 15-PGDH sarcopenia validation, `SW033291` SAR, and active-site binding mode.
- `CHEMBL3545307`, `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL5303711`, PubChem `CID 44603533` (`AID 1645842`, `AID 1962016`), UniProt `P15428`, PDB `2GDZ`.