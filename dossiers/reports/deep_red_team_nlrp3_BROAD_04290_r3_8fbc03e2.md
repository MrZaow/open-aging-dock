<!-- task_key=deep_red_team:nlrp3_BROAD_04290:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Deep Research Pro Red-Team Dossier: Tecovirimat (`BROAD_04290`) vs. NLRP3 (`CHEMBL1741208`)

**Task Key:** `deep_red_team:nlrp3_BROAD_04290:r3` | **Verdict:** `PATENT_BLOCK` | **Regimen Classification:** `INTERMITTENT_PULSE_ONLY` (not a `CHRONIC_DAILY_CANDIDATE`) | **Consensus Docking Score:** `-9.43 kcal/mol` (`md_verdict: null`)

> **Executive Decision:** **Do not advance tecovirimat Form I monohydrate (`TPOXX`) for NLRP3/inflammaging repurposing.** Commercial development, manufacture, or sale of the only thermodynamically stable crystalline API/product form is actively blocked by SIGA Technologies' US Orange Book Drug Substance (`DS`) and Drug Product (`DP`) patents through **March 23, 2031** (`US9,339,466`, `US12,433,868`) and **August 8, 2032** (`US11,890,270`), with **zero approved generics**. Independently of FTO, **translational risk is severe**: zero experimental NLRP3 data exist, the molecule carries an acyclic N–N acylhydrazide structural alert, long-term carcinogenicity studies have not been conducted, and dog CNS tremors occur near **`1×` human `Cmax`** (seizures at `~4×`).

---

## 1. Chemical Identity, Primary Mechanism & Novelty Audit

| Property | Value (Verified) | Source |
| :--- | :--- | :--- |
| **Anhydrous API** | `CHEMBL1257073` / CAS `869572-92-9` (alt. `816458-31-8`), `C19H15F3N2O3`, **MW `376.33 g/mol`** | ChEMBL / Sigma-Aldrich |
| **Commercial Monohydrate (Form I)** | `CHEMBL5315121` / CAS `1162664-19-8`, `C19H17F3N2O4`, **MW `394.35 g/mol`** | ChEMBL / MCE (`HY-14805`) |
| **InChIKey (anhydrous)** | `CSKDFZIMJXRJGH-VWLPUNTISA-N` (monohydrate: `QRHXYGPOQKLBJP-NPIFKJBVSA-N`) | ChEMBL |
| **PhysChem (`CHEMBL1257073`)** | ALogP `2.40`, TPSA `66.48 Å²`, HBD `1`, HBA `3`, RTB `2`, 1 aromatic ring, 27 heavy atoms, QED `0.64`, Ro5 violations `0` | ChEMBL |
| **Primary Approved Mechanism** | Viral envelope phospholipase OPG057 / F13 (VP37) homodimer molecular-glue inhibitor (`CHEMBL5308522`/`5308523`/`5308524`) | ChEMBL / FDA NDA `208627` |
| **Experimentally Solved Complex** | Vaccinia F13 + tecovirimat: `PDB:9HAH` (`2.6 Å`, 2025), `PDB:9FJA` (`3.5 Å`, A295E mutant, 2025); apo `PDB:9FHK` (`2.1 Å`, 2025) | RCSB PDB |
| **NLRP3 Novelty (PubMed/EuropePMC)** | **0** direct PubMed hits (`pubmed_novelty: []`); EuropePMC: 42 co-mentions (viral pathogenesis/pyroptosis reviews, e.g., `PMID:38346199`, `PMID:42298149`) and 134 age-word co-mentions—**none** test tecovirimat against NLRP3 or aging | PubMed / EuropePMC |
| **ChEMBL NLRP3 Activity** | **0** records for `tecovirimat` or analogs against `CHEMBL1741208` | ChEMBL API |

**Key Structural Warning for Docking Score:** Tecovirimat lacks the acidic sulfonylurea/diaryl-urea anchor characteristic of nanomolar NLRP3 Walker A/MCC950-pocket binders (`PDB:7PZC`; e.g., MCC950 analog F34, IL-1β `IC50 = 38.81 nM`, SPR `KD = 2.12 µM`, `PMID:43095978`). A rigid, hydrophobic tetracyclic cage with a `p-CF3`-phenyl cap can yield artificially favorable empirical docking scores (`-9.43 kcal/mol`) in hydrophobic pockets without true productive affinity—compounded by the absence of MD stability data (`md_verdict: null`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No patents on Google Patents co-mention `"tecovirimat"` with `"NLRP3"`, `"inflammasome"`, `"IL-1beta"`, `"anti-inflammatory"`, `"senescence"`, or `"geroprotect"`. Thus **repurposing method-of-use white space exists**, *but* SIGA Technologies holds a formidable **API/polymorph and formulation patent thicket** blocking any commercial product using the standard Form I monohydrate:

| Patent / Exclusivity | Assignee / Type | Scope / Claims Summary | Status / Expiry | Repurposing FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2004112718`** | SIGA (Core genus family) | Foundational tricyclic/tetracyclic acylhydrazide genus & anti-orthopoxvirus uses (Dec 2004 filing) | Base 20-yr term expired **~Dec 2024** (ex-PTE) | **Low** (core genus lapsed outside PTE-extended national patents) |
| **`US7,737,168 B2`** | SIGA (Orange Book `U-2346`) | Claim 1: *method* of treating/preventing orthopoxvirus infection; dependent claims cover ST-246 | **Sep 4, 2031** (PTE under 35 U.S.C. § 156) | **Moderate/Indirect** (PTE limited to approved indication; does not directly claim NLRP3) |
| **`US8,039,504`** | SIGA (Orange Book `DP`) | Pharmaceutical compositions & capsule unit dosage forms | **Jul 2027** | **Short-term block** on conventional oral capsule compositions |
| **`US9,339,466`** (`WO2011119698`) | SIGA (Orange Book `DS`/`DP`) | **Polymorphic Form I monohydrate** (sole thermodynamically stable commercial solid form) & preparation | **Mar 23, 2031** | **HARD BLOCK (`PATENT_BLOCK`)** across *all* indications using Form I API/capsules |
| **`US12,433,868`** | SIGA (Orange Book) | Polymorphic forms of ST-246 / drug product formulation | **Mar 23, 2031** | **HARD BLOCK** across Form I DP |
| **`US10,576,165`** | SIGA (Liquid/IV) | ST-246 liquid/cyclodextrin formulations & methods | **Aug 2, 2031** | **Block** on cyclodextrin/liquid delivery vehicles |
| **`US11,890,270`** | SIGA (Continuation) | Polymorphic forms, preparations & smallpox treatment method-of-use | **Aug 8, 2032** | **Extended block** / litigation risk on commercial solid-state forms |
| **EMA Orphan / Regional** | SIGA (`Tecovirimat SIGA`, Jan 6, 2022) | 10-year EU orphan exclusivity (orthopoxvirus indications); EU patent family (e.g., `EP1638938` / counterparts) | **Jan 2032** (orphan); national EP terms vary | **High** in EU for orthopoxvirus; requires formal counsel FTO audit for NLRP3 |

*Reference review:* `PMID:36146675` (*Viruses* 2022). **Design-around routes:** (1) Wait for Mar 2031–Aug 2032 expiry; (2) develop a non-Form-I amorphous dispersion, cocrystal, or alternative polymorph (poor stability/CMC risk); or (3) synthesize a *de novo* scaffold analog outside `US9,339,466`/`US11,890,270` claims.

---

## 3. Clinical PK, Bioavailability & Free-Concentration Math

| Parameter | FDA NDA `208627` (`600 mg BID`, Fed) | `NCT04971109` Day 28 (`n=26` PK Subset) | Translational Assessment |
| :--- | :--- | :--- | :--- |
| **Food Effect & Dosing** | Take within 30 min of ~600 kcal / 25 g fat meal; **AUC₂₄ₕᵣ +39%** vs. fasted (up to +41% AUC / +31% Cmax) | 600 mg BID PO × 28 d (fed) | Strong positive food effect drives variable absorption |
| **Clearance / Implied `%F`** | Oral `CL/F ≈ 31 L/h` (PopPK `35.5 L/h`) vs. IV `CL ≈ 13 L/h` → **implied `F ≈ 41.9%`** *(derived ratio)* | — | Moderate oral absorption; no phytosome/sublingual needed for POC, though fed compliance mandatory |
| **`Vz/F` & `t₁/₂`** | `Vz/F ≈ 1,030 L`; `t₁/₂ ≈ 19–21 h`; steady state by Day 6 (slight accumulation) | `Tmax = 4 h` (range `2.00–8.00 h`) | Extensive tissue partitioning; supports BID (or QD exploration) |
| **Metabolism / Excretion** | **Not a major CYP substrate**; **amide hydrolysis + UGT1A1/1A4 glucuronidation** → inactive **M4**, **M5**, **TFMBA** (urinary glucuronides: parent `24.4%`, M4 `30.3%` of dose) | — | Renal impairment: no oral adjustment; **IV uses hydroxypropyl-β-cyclodextrin** (renal risk if impaired) |
| **`Cmax,total`** | `2,106 ng/mL` (CV 33%) = **`5.60 µM`** | `1,950 ng/mL` (Geo CV 45.1%) = **`5.18 µM`** | High CV (`33–45%`) yields wide exposure tails |
| **`Cmin,total`** | `587 ng/mL` (CV 38%) = **`1.56 µM`** | `792 ng/mL` (Geo CV 52.5%) = **`2.11 µM`** | Sustained trough across 12 h |
| **`AUC`** | `AUC₀₋₂₄ = 28,791 h·ng/mL` (CV 35%) | `AUC₀₋ₗₐₛₜ = 51,100 ng·h/mL` (Geo CV 46.0%) | Day-28 accumulation consistent with `t₁/₂ ≈ 20 h` |
| **Plasma Protein Binding (`fu`)** | **77–82% bound** (`fu = 0.18–0.23`; EMA EPAR `fu ≈ 0.203` human vs. `0.125` NHP) | Same `fu` applied | Unbound fraction ~20% (verify free fraction if >10 µM) |
| **`Cmax,u` (Unbound Peak)** | **`1.01–1.29 µM`** (mid `1.14 µM`) | **`0.93–1.19 µM`** (mid `1.05 µM`) | Achievable human free ceiling at approved dose |
| **`Cmin,u` (Unbound Trough)** | **`0.28–0.36 µM`** (mid `0.32 µM`) | **`0.38–0.48 µM`** (mid `0.43 µM`) | Free trough ceiling |

**Free-Concentration vs. Predicted Affinity (`MW = 376.33 g/mol`, `T = 298.15 K`, `R = 0.0019872 kcal/(mol·K)`):**
* Central docking estimate (`ΔG = -9.43 kcal/mol`): **`Kd,pred = exp(-9.43 / 0.59248) = 122.4 nM` (`0.122 µM`)** → nominal `Cmax,u / Kd,pred = 8.3–10.5×`; `Cmin,u / Kd,pred = 2.3–2.9×` (FDA label).
* Standard `±2.0 kcal/mol` empirical docking error envelope (`-11.43` to `-7.43 kcal/mol`): **`Kd,pred = 4.2 nM` to `3.58 µM`**.
* **Stress-test failure:** If true NLRP3 `IC50`/`Kd` sits at the realistic pessimistic bound (`3.58 µM`, comparable to weak fragment/repurposing hits), **`Cmax,u / Kd = 0.28–0.36×` (`Cmin,u / Kd = 0.08–0.10×`)**, failing to achieve target engagement (`IC50` coverage) even at the full acute antiviral dose of `1,200 mg/day`.

---

## 4. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & Structural Alerts

**13 ChEMBL records** match `>= 0.70` Tanimoto (4 at `100%`: `CHEMBL5315121`, `CHEMBL1257073`, `CHEMBL485653`, `CHEMBL221054`; **9 distinct analogs** at `72.7–75.0%`; `624` total activities fetched). All potency readouts are **strictly orthopoxvirus antiviral EC₅₀** with **zero NLRP3/inflammasome hits**:

| ChEMBL ID | Tanimoto | Modification / Props | Orthopoxvirus `EC50` | Host/Counter-Screen |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL1257073` / `221054` | `100%` | Parent (`4-CF3` phenyl), MW `376.33`, ALogP `2.40` | Vaccinia `40 nM`; Ectromelia `≤70 nM`; Cowpox `600 nM` | HFF `CC50 > 100 µM` (SI `>2,000×`); HSV-1/HCMV/RSV/BVDV-1/Rotavirus `>40 µM`; HIV-1 `>200 µM` |
| `CHEMBL375768` | `75.0%` | MW `378.35`, ALogP `2.63`, QED `0.80` | Vaccinia `20 nM`; Camelpox `30 nM`; MPXV `80 nM`; Cowpox `300 nM` | `CC50 > 100 µM` |
| `CHEMBL220610` | `74.4%` | `4-Br` phenyl, MW `387.23`, ALogP `2.15` | MPXV `10 nM`; Camelpox `10 nM`; Vaccinia `20 nM`; Variola `20 nM`; Cowpox `1.6 µM` | `CC50 > 100 µM` |
| `CHEMBL220150` | `72.7%` | `4-pyridyl`, MW `309.32`, ALogP `0.78`, PSA `79.37` | Camelpox `110 nM`; MPXV `150 nM`; Variola `220–400 nM` | No human single-protein hit retrieved |
| `CHEMBL1716233`, `1707970`, `376645`, `1894234`, `1543236`, `219690` | `72.7–74.4%` | Stereoisomers / `4-Cl` / polar variants (MW `322–387`) | Orthopoxvirus series | **Caveat:** ChEMBL API timed out on the `Homo sapiens` single-protein slice; verify absence of off-target kinase/GPCR/CRBN activity experimentally |

**ChEMBL Structural Alerts (`CHEMBL5315121`) & Assay-Interference Risks:**
1. **`MLSMR Hetero_hetero` (Alert 1064, Priority 3):** Acyclic **N–N acylhydrazide** (`*[N,S,O]-&!@[N,S,O][#6]`) — genuine med-chem liability; undergoes amide hydrolysis in vivo to **M4** + **TFMBA**, requiring monitoring for hydrazine/reactive-metabolite formation in chronic dosing (mitigated acutely by negative Ames/genotox).
2. **`Dundee phthalimide` (Alert 133, Priority 4):** Cyclic dicarboximide (`[cR,CR]~C(=O)NC(=O)~[cR,CR]`) — **counter-screen for cereblon (CRBN)** binding/neomorphic degradation despite non-planar cage geometry differing from IMiDs.
3. **`Dundee isolated alkene` (Alert 110, Priority 4):** Strained bicyclic olefin — potential epoxidation / metabolic oxidation soft spot in repeat-dose studies.
4. **`Glaxo N4 Cytochalasin` / `MLSMR cytochalasin` (Alerts 51 & 1103):** Substructure false positive on the fused imide ring (`O=C1NCC2CCCCC21`).
5. **PAINS / Aggregation:** No classic PAINS core (catechol/rhodanine/quinone/Michael acceptor) and low aromaticity (1 ring → low fluorescence-quenching risk). However, moderate lipophilicity (`ALogP 2.40`) and low aqueous solubility mandate detergent-sensitive aggregation checks (`±0.01% Triton X-100`, DLS) plus orthogonal SPR/DSF.

---

## 5. Integrated FTO, Toxicity & Safety Liability Matrix

| Liability Domain | Finding / Quantitative Data | Risk Level | Source |
| :--- | :--- | :--- | :--- |
| **FTO / Patents** | `US9,339,466` & `US12,433,868` (Form I DS/DP, exp. Mar 2031); `US11,890,270` (Aug 2032); `US10,576,165` (Aug 2031); no generics | **CRITICAL (`PATENT_BLOCK`)** | FDA Orange Book / Google Patents |
| **NLRP3 Evidence** | 0 wet-lab hits; 0 ChEMBL `CHEMBL1741208` records; no MD validation; lacks acidic sulfonylurea NLRP3 anchor | **HIGH** | PubMed / EuropePMC / ChEMBL |
| **hERG / QT** | HEK293 hERG: `~7.1%` inhibition at `30 µM` (`IC50 > 30 µM`; **`>23.3×` vs. `Cmax,u = 1.29 µM`**, `>5.4×` vs. `Cmax,total`). FDA IRT TQT: `<10 ms` QTc concern | **LOW** | FDA NDA `208627` / PMDA |
| **Genotoxicity (AMES)** | **Negative**: Ames, mouse lymphoma `L5178Y/TK±`, in vivo mouse micronucleus | **LOW** | FDA Label §13.1 |
| **Carcinogenicity** | **NOT CONDUCTED** (ICH S1A waiver for 14-day acute indication) | **HIGH (for chronic use)** | FDA Label §13.1 / EMA EPAR |
| **CNS / Seizure Risk** | Dog repeat-dose: **tremors at `100 mg/kg` (`Cmax ≈ 1×` human RHD)**; **tonic/clonic convulsions + EEG seizures at `300 mg/kg` (`Cmax ≈ 4×` RHD)** | **HIGH (narrow margin)** | FDA Label / EMA EPAR |
| **Reproductive / Fertility** | Male mouse testicular toxicity (abnormal sperm, ↓motility, ↓fertility) at `1,000 mg/kg/day` (`AUC ≈ 24×` human RHD); female unaffected; 1 spontaneous abortion in `NCT04971109` (`1/369`) | **MODERATE** | FDA Label §13.1 / `NCT04971109` |
| **DILI / Hepatic** | Low incidence of transient ALT/AST elevations; `NCT04971109`: ALT↑ `1/369` (`0.3%`) vs. `2/95` (`2.1%`) placebo | **LOW–MODERATE** | `NCT04971109` / FDA Label |
| **CYP DDIs** | Weak **CYP2C8/2C19 inhibitor** (repaglinide AUC/Cmax `+~27%`, hypoglycemia) & weak **CYP3A4 inducer** (midazolam AUC `−30–32%`) | **MODERATE** | FDA Label / EMA EPAR |
| **Human 28-day Tolerability** | `NCT04971109` (`n=467`): SAE `1/369` (`0.27%`) vs. `1/95` (`1.05%`); other AE `90/369` (`24.4%`) vs. `20/95` (`21.1%`) — headache `8.4%` vs `4.2%`, nausea `6.8%` vs `4.2%`, diarrhea `4.9%` vs `2.1%` | **LOW (short-term)** | ClinicalTrials.gov `NCT04971109` |
| **Clinical Efficacy / Regulatory Context** | **PALM007** (`PMID:40239067`, clade I, `n=597`): HR `1.13` (`P=0.14`, mortality `1.7%`). **STOMP** (`PMID:41740032`, clade II, `n=412`): Day-29 `83%` vs `84%`, sHR `0.98` (`P=0.89`). Meta-analysis (`PMID:42848952`, `n=941`): RR `1.00`. **EMA CHMP (Mar 2026)** recommended removing the mpox indication (smallpox/cowpox/vaccinia retained; no new safety trigger) | **NOTE (context)** | *NEJM* 2025/2026 / EMA |
| **Lab & OTC Access** | **Rx-only / stockpile** (NOT OTC, NOT cheap generic; BARDA SNS bulk `~$300/14-d course`, higher ex-US). Research reagent widely available (`HY-14805`, Sigma, Cayman, Selleckchem) | **RESTRICTED** | BARDA / Vendors |

---

## 6. Regimen Verdict & Mandatory Counter-Screen Gate Plan

* **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(strictly for research hypothesis testing only; disqualifies `CHRONIC_DAILY_CANDIDATE` due to missing carcinogenicity package, `~1–4×` dog CNS tremor/seizure window, N–N hydrazide chronic metabolite exposure, and lack of human data beyond 28 days).*
* **Required Gate Experiments (before any further investment):**
  1. **Direct NLRP3 engagement & orthogonality:** Human THP-1/PBMC nigericin-induced IL-1β release (`±` LPS priming) vs. **MCC950 / F34** (`PMID:43095978`), plus **NLRC4/AIM2 selectivity**, **NLRP3 ATPase**, and **SPR/DSF** (`±0.01% Triton X-100`). **Kill criterion:** `IC50 > 0.3 µM` (fails `Cmin,u` coverage) or SPR `KD > 1 µM`.
  2. **Structural-alert & primary-target counter-screens:** Cereblon (CRBN) TR-FRET (phthalimide alert), **GSH trapping / reactive-metabolite LC-MS** in human hepatocytes (N–N hydrazide + isolated alkene alerts), and broad 44-target SafetyScreen (especially CNS receptors/GABA/ion channels given dog tremors/seizures).
  3. **Medicinal-chemistry pivot:** If unexpectedly active (`IC50 < 100 nM`), immediately deprioritize Form I tecovirimat due to `US9,339,466`/`US11,890,270` and pivot to a patent-free scaffold replacing the acylhydrazide N–N bond.