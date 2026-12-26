# Tier 1 Primary Audit: Cabotegravir (`BROAD_00877`) × NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit Classification (Geroprotection):** **`REJECTED_CLINICAL_SAFETY` for unsupervised/chronic daily anti-aging use** (HIV-resistance boxed warning, rare SJS/TEN, depression/suicidality, brand-only Rx); **`INTERMITTENT_PULSE_ONLY`** strictly if future wet-lab testing proves potent NLRP3 engagement (`IC50,u ≤ 40 nM`) in an HIV-negative-screened translational study. More realistically, cabotegravir represents a **novel chemical starting point for medicinal-chemistry de-coupling** from HIV integrase activity and plasma protein binding.

---

## 1. Executive Summary & Audit Highlights

Cabotegravir (`CHEMBL2403238`, PubChem CID `54713659`, CAS `1051375-10-0`) is a **first-in-class long-acting HIV-1 integrase strand transfer inhibitor (INSTI)**—note task metadata lists `"Phase 3"`, whereas it is **FDA-approved (Phase 4)** since January 2021 (`Vocabria` oral lead-in `NDA212887`, `Cabenuva` `NDA212888`) and December 2021 (`Apretude` IM PrEP `NDA215499`).

1. **Genuine Target Novelty:** **0 PubMed title/abstract hits** and **0 ChEMBL bioactivities** link cabotegravir to NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`). All 21 EuropePMC full-text hits for `"cabotegravir" AND "NLRP3"` reflect HIV/inflammation background reviews or unrelated co-formulation work.
2. **Authentic Canonical Pocket Binding Pose:** All **10/10 reported docking contact residues** line the canonical CRID3/MCC950-analog (`RM5`) allosteric pocket in human NLRP3 NACHT (`PDB:7ALV`, 2.835 Å), spanning the **Walker A P-loop (`ALA227_A`, `ALA228_A`)** through the HD2/NBD/WHD cleft (`ARG578_A` at 2.93 Å). Scaffold similarity to MCC950 is very low (`max_tanimoto = 0.1863`).
3. **Critical Quantitative Gaps:** No experimental biochemical or cellular NLRP3 `IC50`/`Kd` exists. Moreover, **extreme plasma protein binding (`>99.8%`, `fu < 0.002`)** clamps human unbound oral steady-state `Cmax,u` to **≤ 39.5 nM** (30 mg PO QD), **below** even the optimistic illustrative `Kd` derived from `-9.719 kcal/mol` (**75.1 nM** at 298 K; **141.8 nM** at 310 K).
4. **Nuanced Safety Profile:** Intrinsic genotoxicity, carcinogenicity (2-year mouse/rat), fertility, hERG/QT (negative at `2.8×` oral `Cmax`), and overt cytotoxic liability (`SI ≥ 22,000`) are **clean**. However, clinical repurposing in HIV-negative aging adults is constrained by **`Apretude`'s Boxed Warning** (HIV-1 resistance in undiagnosed infection), **severe hypersensitivity/SJS/TEN**, **depressive disorders**, **OAT1/OAT3 inhibition**, an **irreversible ≥12-month IM tail**, and **brand-only prescription cost**.

---

## 2. Compound Identity, Stereochemistry & Structure Verification

| Property | Verified Value | Source |
| :--- | :--- | :--- |
| Preferred Name / Salt | Cabotegravir (free acid); Cabotegravir sodium (`Vocabria`) | Drugs@FDA, ChEMBL |
| Research Codes | `GSK1265744`, `GSK744`, `GSK1265744A`, `S-265744` (Na salt: `GSK1265744B`) | PubChem, ChEMBL |
| CAS Registry Numbers | **`1051375-10-0`** (free acid; PubChem also maps `1264720-72-0`); **`1051375-13-3`** (Na salt) | PubChem CID `54713659` / `46215800` |
| Regulatory / DB IDs | `CHEMBL2403238` (free acid), `CHEMBL3137330` (Na salt), DrugBank `DB11751`, ChEBI `172944`, UNII `HMH0132Z1Q` / `3L12PT535M` | ChEMBL, PubChem |
| Formula / MW | `C19H17F2N3O5`; MW `405.36 g/mol` (ChEMBL) / `405.4` (PubChem); Exact Mass `405.1136 Da` | ChEMBL, PubChem |
| InChIKey | `WCWSTNLSLKSJPK-LKFCYVNXSA-N` | ChEMBL, PubChem |
| Stereochemistry Check | `(3S,11aR)` (fused tricyclic numbering, `PMID:26134155`) ≡ `(3R,6S)` (PubChem bridged numbering). Task SMILES matches ChEMBL canonical SMILES verbatim. | ChEMBL, PubChem |
| Lipophilicity / Polarity | `XLogP 2.1` (PubChem); `ALogP 0.96` (ChEMBL); **`LogD7.4 = 3.49`** (`CHEMBL2401737`); `TPSA 99.2–100.9 Å²` | PubChem, ChEMBL |
| Drug-Likeness / Physchem | `HBD = 2`, `HBA = 6–8`, `RotB = 3`, `Ro5 = 0`, `QED = 0.79` (`0.7925` task); GI fluid solubility `42 µg/mL`; MDCK `Papp = 425 nm/s` | ChEMBL `CHEMBL2401737` |
| Regulatory Status | **FDA-Approved (Phase 4)** — `NDA212887` (`Vocabria`, 2021-01-21), `NDA212888` (`Cabenuva`, 2021-01-21), `NDA215499` (`Apretude`, 2021-12-20); latest efficacy supplements `2026-11-16` | Drugs@FDA, OpenFDA |
| Commercial / OTC / Generic | **Prescription-only, brand-only (ViiV Healthcare)**; **0 ANDAs/generics** in Drugs@FDA; **NOT OTC**. US/Asia-Pacific PrEP cost-effectiveness models require **24–88% price cuts** (`PMID:43020268`). Generic LA roadmap ongoing (`PMID:41704016`). | Drugs@FDA, `PMID:43020268` |

---

## 3. PubMed / EuropePMC Novelty & Analog SAR Audit

- **Direct Novelty Search (Negative):**
  - PubMed E-utilities (`[Title/Abstract]`): `("cabotegravir" OR "GSK1265744") AND ("NLRP3" OR "inflammasome" OR "pyroptosis")` → **`0` hits**.
  - ChEMBL (`CHEMBL2403238` vs `CHEMBL1741208`): **`0` records** (out of 58 cabotegravir bioactivities and 1,334 NLRP3 `IC50` records).
  - EuropePMC full-text: `21` hits (`"cabotegravir" AND "NLRP3"`), `34` (`"inflammasome"`), `18` (`"pyroptosis"`), `1` (`"7ALV"|"7PZC"|"8EJ4"|"NLRP3 inhibitor"|"CRID3"` — a conference abstract book, `PMID:40313365`). **None** test cabotegravir as a direct or indirect NLRP3 inhibitor.
  - ClinicalTrials.gov v2: `160` total cabotegravir trials; `1` inflammation match (`NCT05584397`), which evaluates tenofovir vs NRTI-sparing ART, not cabotegravir-driven inflammasome blockade.
- **Disambiguated Near-Miss Publications:**
  - `PMID:41429380` (*J Control Release* 2026): Co-delivered **MCC950** inside a subcutaneous implant with **TAF + bictegravir** (not cabotegravir) to curb implant foreign-body response.
  - `PMID:42300985` (*Immunology* 2026), `PMID:41834023` (*Sci Rep* 2026), `PMID:40312985` (*HIV Med* 2025): Switching PWH to LA CAB/RPV reduced CD4/CD8 activation/senescence (`CD38+HLA-DR+`, `CD28-CD57+`) and monocyte/sCD14 markers—confounded by sustained virologic suppression and rilpivirine co-therapy. Contrastingly, `PMID:41901769` (*Pathogens* 2026) saw divergent sCD14 trajectories (`+0.43 ng/mL` LA vs `-0.62 ng/mL` oral), and `PMID:40712893` (*Antiviral Res* 2025) found **no significant change** in CSF inflammatory/injury biomarkers (neopterin, β2-microglobulin, NfL).
  - `PMID:39999644` (*Biomed Pharmacother* 2025): In mice, cabotegravir altered UGT expression and **increased liver inflammatory cytokines** with morphological hepatic changes in males during morphine co-exposure.
- **INSTI Class Precedent & Analog SAR:**
  - **Dolutegravir** (`CHEMBL1229211`, 6-membered oxazine ring homolog of cabotegravir's 5-membered oxazole ring) showed **indirect** NLRP3 attenuation in 2026 (`PMID:41943612`, *Ren Fail*): direct **BRD9** inhibition destabilized *NLRP3* mRNA, suppressing caspase-1/GSDMD cleavage and IL-1β/IL-18 release in high-glucose mesothelial cells. Notably, however, a 1-year human cohort switching to dolutegravir-based 2DR saw plasma **IL-18 rise** (`63.33 → 75.10 pg/mL`, *p* = 0.009; `PMID:42292407`). This necessitates a **BRD9 counter-screen** in any cabotegravir follow-up.
  - Known potent reference: **MCC950 / CRID3** (`CHEMBL3183703`) achieves **`IC50 = 5.0–8.1 nM`** in human MDM/THP-1 IL-1β assays (`CHEMBL4184214`, `CHEMBL4321841`, `CHEMBL4602705`, `CHEMBL4765468`).

---

## 4. Structural Binding Site Audit & Computational Caveats

Mapping the 10 docking contact residues against human NLRP3 NACHT crystal structure **`PDB:7ALV`** (2.835 Å, Dekker et al. 2021; co-crystallized with `ADP` and sulfonylurea inhibitor **`RM5`**, `C20H27ClN2O5S`) confirms exact engagement of the canonical allosteric inhibitor cleft (`PMID:40033437` reviews `7ALV` ensemble docking):

| Residue (Chain A) | NLRP3 Domain / Motif (`Q96P20`) | Min Distance to `RM5` in `7ALV` (Å) | Min Distance to `ADP` in `7ALV` (Å) |
| :--- | :--- | :---: | :---: |
| `ALA227_A` | **NACHT / Walker A P-loop (226–234)** | **3.36** | **3.73** |
| `ALA228_A` | **NACHT / Walker A P-loop (226–234)** | **2.98** | **3.97** |
| `PHE410_A` | NACHT (HD1/WHD wall) | 3.54 | >6.0 |
| `ILE411_A` | NACHT (hydrophobic pocket) | 3.48 | >6.0 |
| `ARG578_A` | **Key anionic anchor (CRID3/RM5 salt bridge)** | **2.93** | >6.0 |
| `GLN624_A` | HD2/WHD pocket | 4.02 | >6.0 |
| `LEU628_A` | HD2/WHD pocket | 3.60 | >6.0 |
| `GLU629_A` | HD2/WHD pocket | 3.80 | >6.0 |
| `MET661_A` | HD2/WHD pocket | 3.62 | >6.0 |
| `ASP662_A` | HD2/WHD rim | 4.81 | >6.0 |

- **Docking & MD metrics:** Consensus **`-9.719 kcal/mol`** (`conf1`: `-9.727`, `conf2`: `-9.711`), **13 contacts / 3 polar**, `STABLE_BINDER` (`RMSD = 2.417 Å`, `E_int = -34.78 kcal/mol`).
- **Medicinal-chemistry critique:** Cabotegravir's **β-hydroxy-carbamoyl-pyridone** is a divalent **Mg²⁺ two-metal-ion chelator** (`PMID:23845180`), not a classic anionic sulfonylurea. While it may form polar/chelation contacts near `ALA227/228`–`ARG578`, empirical Vina scores carry **±1.5–2.0 kcal/mol uncertainty** (~10–30× in `Kd`) and do not capture exact desolvation or metal-chelation polarization energies.

---

## 5. Human Pharmacology, Oral PK & Free-Concentration (`Cmax,u`) Math

Using `MW = 405.36 g/mol` (free acid) and approved FDA steady-state PK (`Vocabria` `NDA212887` Tables 2–3; `Apretude` `NDA215499` Tables 9–10; `PMID:26134155`; `PMID:35695476`; `PMID:40712893`):

| PK / Exposure Parameter | Oral Lead-In (`Vocabria` 30 mg QD) | LA IM PrEP (`Apretude` 600 mg Q2M) | Notes / Source |
| :--- | :--- | :--- | :--- |
| Oral `%F` / Mass Balance | Abs. `%F` N/R on FDA label; oral:LA rel. `F = 75.6%` (`PMID:35695476`). `[14C]` recovery: **85.3%** (27% urine [0% unch.], 59% feces [47% unch.]) | Depot IM (rate-limited release) | Preclinical oral `%F`: monkey `6.2%`, dog `8.0%` (`CHEMBL2401737`). Minimal food effect: AUC0–inf GMR `1.14` (`1.02–1.28`). |
| `Tmax` / `t1/2` | `3 h` / **`41 h`** (39–41 h in `[14C]` study) | `7 days` / **`5.6–11.5 weeks`** | Residual systemic IM drug persists **≥ 12 months** (`Apretude` §5.3). |
| Primary Metabolism | **UGT1A1** (~67%) & **UGT1A9** (~33%) → M1/M2 *O*-glucuronides | Same | Minimal CYP metabolism; P-gp/BCRP substrate (high permeability overcomes efflux in gut; `PMID:26340566`). |
| Plasma Protein Binding / `fu` | **`>99.8%`** (`fu < 0.002`, FDA); ChEMBL `fu = 0.004` (`CHEMBL2401737`) | **`>99.8%`** | Predominantly albumin-bound; blood:plasma ratio `0.52`. |
| Total `Cmax` (GMean, 5–95%) | **`8.0 µg/mL` = `19.74 µM`** (`13.07–29.36 µM`) | **`4.0 µg/mL` = `9.87 µM`** (`5.67–16.78 µM`) | Adolescents (≥35 kg) PO: `10.7 µg/mL` (`26.40 µM`). TQT 150 mg q12h: `~55.3 µM`. |
| Total `Ctau` (GMean, 5–95%) | **`4.6 µg/mL` = `11.35 µM`** (`6.91–18.50 µM`) | **`1.6 µg/mL` = `3.95 µM`** (`1.97–7.40 µM`) | `Ctau` / HIV PA-`EC50` (`102 nM`, `PMID:25367908`) ≈ **`111×`** (oral). |
| **Unbound `Cmax,u` (`fu = 0.002` upper)** | **`≤ 39.5 nM`** (`26.2–58.7 nM`) | **`≤ 19.7 nM`** | If `fu = 0.004` (`CHEMBL2401737`): PO `78.9 nM`, IM `39.5 nM`. If `fu = 0.001`: PO `19.7 nM`. |
| **Unbound `Ctau,u` (`fu = 0.002` upper)** | **`≤ 22.7 nM`** | **`≤ 7.9 nM`** | TQT 150 mg q12h (`2.8× Cmax`): **`≤ 110.5 nM`** unbound. |
| CSF / BBB Penetration | Total CSF:plasma = **`0.003` (`0.002–0.004`)**; projected CSF **`~59 nM`** at oral `Cmax` | Measured median CSF **`3.48 ng/mL` = `8.58 nM`** (range `3.6–18.8 nM`) vs plasma `3.39 µM` (ratio **`0.0025`**) | `PMID:40712893`. Ratio ≈ `fu`, implying near-unity free equilibrium (**`Kp,uu,CSF ≈ 1`**), yet absolute free CNS levels stay low nM. |

### Free-Concentration vs Potency Ratios (Core Go/No-Go Math)

Illustrative thermodynamic conversion of `-9.719 kcal/mol` (`ΔG = RT ln Kd`; **not calibrated affinity**): **`Kd = 75.1 nM` (298.15 K)** | **`141.8 nM` (310.15 K)**.

- **On-target HIV-1 Integrase (`IC50 = 3.0 nM`; PBMC `EC50 = 0.22–1.7 nM`):** Oral `Cmax,u / IC50 = 39.5 / 3.0` = **`13.2×`** (high therapeutic margin; explains why `30 mg` works despite `>99.8%` PPB).
- **Predicted NLRP3 (`75.1–141.8 nM` illustrative):** Oral `Cmax,u / Kd` = **`≤ 0.53×` (298 K) / `≤ 0.28×` (310 K)**; LA IM `Cmax,u / Kd` = **`≤ 0.26×` / `≤ 0.14×`**. (At `fu = 0.004`, PO reaches `1.05×` at 298 K.)
- **If true NLRP3 `IC50` is typical for unoptimized hits (`1–10 µM`):** Oral `Cmax,u / IC50` = **`0.004–0.04×`** → **25–250× insufficient exposure**!
- **Off-target Renal Transporters (`OAT3 IC50 = 410 nM`, `OAT1 IC50 = 810 nM`, `PMID:26340566`):** Systemic `Cmax,u / IC50` = **`0.096` (OAT3)** / **`0.049` (OAT1)** — borderline for FDA transporter DDI flags (PBPK predicts `<25%` mean, up to **`80%` AUC increase** on sensitivity analysis; `PMID:40284525`).
- **Delivery note:** Standard oral tablets already achieve **~20 µM total** with minimal food effect (`AUC GMR 1.14`); solubility/TPGS micelles (`PMID:41873213`, +237% relative F in rats) would raise *total* dose exposure, not fix the fundamental `>99.8%` albumin-binding ceiling.

---

## 6. Off-Target Pharmacology & Clinical Safety Matrix

| Safety / Tox Domain | Evidence & Quantitative Finding | Risk Rating | Source |
| :--- | :--- | :---: | :--- |
| **Boxed Warning** | **`Apretude` NDA215499:** Drug-resistant HIV-1 variants may emerge if given as monotherapy PrEP in **undiagnosed HIV-1 infection** (requires acute HIV RNA testing before initiation and each dose). | **HIGH (deployment)** | OpenFDA `Apretude` |
| **Hypersensitivity / SCAR** | Serious reactions including **Stevens-Johnson syndrome (SJS) & toxic epidermal necrolysis (TEN)** (postmarketing; 2026 TEN case report `PMID:42997817`). Contraindicated if prior hypersensitivity. | **HIGH (rare/severe)** | `Vocabria` §5.2, `PMID:42997817` |
| **Hepatotoxicity (DILI)** | Transient ALT elevation in up to **7%** (`>5× ULN` in **1–2%**); **no clinically apparent jaundice/liver injury** in pivotal trials or postmarketing LiverTox. Label recommends monitoring. | **LOW–MODERATE** | `Vocabria` §5.3, PubChem/LiverTox |
| **Neuropsychiatric / CNS** | **Depressive disorders** (incl. suicidal ideation/attempt `<1%`, mostly prior psychiatric history); prominent FAERS signal (`PMID:42605295`). Common: headache, dizziness, insomnia, abnormal dreams. | **MODERATE** | `Vocabria` §5.4/6.1, `PMID:42605295` |
| **Cardiac / hERG / QTc** | Clinical TQT at **150 mg PO q12h** (`10×` daily dose, `2.8×` `Cmax` ≈ `55.3 µM` total / `≤110.5 nM` unbound): **no clinically relevant QT prolongation**. | **LOW (clean)** | `Vocabria` §12.2 |
| **Cytotoxicity & Selectivity** | HIV-1 antiviral **selectivity index `≥ 22,000`**; non-cytotoxic in standard PBMC/MT-4/HEK293T panels. | **LOW (clean)** | `PMID:25367908` |
| **Genotox / Carc / Fertility** | Negative Ames, mouse lymphoma, rodent micronucleus; 2-yr mouse (`7–8×` AUC) & rat (`26×` AUC) **negative for tumors**; rat fertility unaffected (`>20×` M / `28×` F AUC). | **LOW (clean)** | `Vocabria` §13.1 |
| **Pregnancy / Teratology** | HPTN 084 OLE (`n = 283` pregnancies, 287 outcomes): **2.5%** major congenital defects vs `2.7%` MACDP background; systematic review (`n = 41`): 0 defects (`PMID:41225339`). However, mouse INSTI study saw **0.15% NTD litters** (vs 0% control), lower fetal/placental weight, & bleeding defects (`PMID:40662735`); rat pre/postnatal mortality at `>28×` AUC. | **LOW–MODERATE (caution)** | `Vocabria` §8.1, `PMID:40662735` |
| **CYP / UGT / Transporter DDIs** | **Contraindicated** with strong UGT1A1 inducers (rifampin [AUC GMR `0.41`], rifapentine, carbamazepine, oxcarbazepine, phenobarbital, phenytoin). **Separate 2 h before / 4 h after** polyvalent cations (`Al/Mg/Ca` antacids). Inhibits **OAT1/OAT3** (`0.81 / 0.41 µM`). No clinically relevant CYP/UGT inhibition. | **MODERATE (elderly polypharmacy)** | `Vocabria` §4/7/12.3, `PMID:40284525` |
| **EUbOPEN DSF Panel** | `CHEMBL5724796`: BRPF1/Peregrin `ΔTm +2.22 °C`, BRD4 `-2.15 °C`, Aurora A `-0.95 °C`, GSK3β `-0.88 °C`, CDK2 `+0.09 °C`, MAPK1 `+0.40 °C`, FGFR2 `+0.45 °C`, ABL1 `+0.13 °C`. Inactive vs SARS-CoV-2/3CL-Pro. | **LOW (selective)** | ChEMBL `CHEMBL5724796` |

---

## 7. Actionable Next-Step Protocol (Go / No-Go Gates)

1. **Biochemical & Cellular Validation (Primary Gate):** Assay cabotegravir (`1 nM–100 µM`, **both serum-free and 10% FBS / 4% HSA** to quantify protein-binding shift) in LPS + nigericin-stimulated human THP-1 macrophages and PBMCs for IL-1β / caspase-1 / GSDMD cleavage (positive control: MCC950 `CHEMBL3183703`, expected `IC50 ~5–8 nM`), plus direct recombinant NLRP3 (`Q96P20`) NACHT ATPase / SPR binding assay.
2. **Mechanistic Counter-Screen:** Measure **BRD9** binding/inhibition and *NLRP3* mRNA half-life (excluding dolutegravir-like indirect transcriptional suppression, `PMID:41943612`), and test non-chelating / Mg²⁺-free conditions to distinguish metal-dependent interaction.
3. **Decision Thresholds:**
   - **Kill (`NO-GO`):** If cellular free `IC50 > 500 nM` (≥12× above human `Cmax,u`), deprioritize cabotegravir and scaffold.
   - **Advance Scaffold (`GO — MedChem Only`):** If direct `Kd` / `IC50,u ≤ 100 nM`, prioritize **analogs designed to abolish HIV-1 integrase binding** (eliminating antiretroviral resistance risk) and **lower plasma protein binding (`fu > 0.02`)** rather than repurposing brand-only cabotegravir directly.