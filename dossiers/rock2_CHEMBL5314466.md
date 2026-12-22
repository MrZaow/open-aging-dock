# Primary Scientific Audit: Gumelutamide (`CHEMBL5314466`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **Rationale:** Gumelutamide (TAS3681; CAS `1831085-48-3`) is an unapproved, investigational oncology pure androgen receptor (AR) antagonist and AR degrader (`IC50 = 250.0 nM` at `CHEMBL1871`). Despite novel in silico docking to ROCK2 (`-9.863 kcal/mol`, `max_tanimoto = 0.2222`) with zero prior PubMed linkage to ROCK2, repurposing it for aging/longevity is disqualified by: (1) **clinical cardiac dose-limiting toxicities (DLTs)** in `NCT02566772` (**QTc prolongation >480 ms** and **Grade 3 hypertension**), and (2) **profound on-target endocrine toxicity** (systemic AR antagonism and AR-FL/AR-V7 protein degradation, which drive hypogonadism, sarcopenia, and bone loss).

---

## 2. Chemical Identity, Commercial Status & Target Profile
| Attribute | Verified Evidence |
| :--- | :--- |
| **Compound** | Gumelutamide (`TAS3681`), `CHEMBL5314466`, PubChem CID `102004291` |
| **CAS Registry Number** | `1831085-48-3` (verified via PubChem & chemical vendor records) |
| **Canonical SMILES** | `CC(C)(O)c1ccc(Nc2ncnc3c2CCN(c2ccc(C#N)c(Cl)c2)C3)nc1` |
| **Physicochemicals** | MW `420.90` Da, XLogP `3.1` (ALogP `3.93`), TPSA `97.96 Å²`, HBD `2`, HBA `7`, RotBonds `4`, Ro5 violations `0`, QED `0.6593` |
| **Target** | Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`) |
| **Regulatory / OTC Status** | Investigational oncology agent (Taiho Oncology, Inc.; ChEMBL `max_phase: 2.0`, `first_approval: null`). **Not FDA/EMA approved and not OTC**; available only as a research-grade reagent or clinical trial supply. |

---

## 3. Target Novelty & In Silico Docking Assessment
- **PubMed Novelty:** Zero publications link gumelutamide/`TAS3681` to `ROCK2` (`O75116`) or aging biology (`pubmed_novelty: []`). PubMed indexing is limited to prostate cancer / AR-V7 resistance (`PMID:38600681`, `PMID:34073713`).
- **Docking & Structural Novelty:** Consensus score is `-9.863 kcal/mol` (`conf1: -10.052 kcal/mol`, `conf2: -9.674 kcal/mol`) with `max_tanimoto = 0.2222`, `13` protein contacts (`2` polar) engaging `ROCK2` ATP-site residues (`ARG100_A`, `GLY101_A`, `PHE103_A`, `LYS121_A`, `PHE136_A`, `MET169_A`, `MET172_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`).
- **Validation Gap:** No biochemical kinase assay (`IC50`/`Ki`) or molecular dynamics stability (`md_verdict: null`) confirms `ROCK2` engagement.

---

## 4. ChEMBL Pharmacology & Off-Target Liability
- **Known Primary Target:** `CHEMBL1871` (Human Androgen Receptor) — `IC50 = 250.0 nM` (`pchembl_value = 6.60`, 1 ChEMBL bioactivity record).
- **Mechanism (`PMID:38600681`):** Pure AR antagonist that blocks transcriptional activity of wild-type AR and resistant mutants (`F877L/T878A`, `H875Y/T878A`, `V716M`, `H875Y`) while actively downregulating full-length AR (AR-FL) and splice variants (`AR-V7`) in prostate cancer models.
- **Selectivity Risk:** Any systemic exposure targeting `ROCK2` overlaps with potent AR suppression (`IC50 = 250.0 nM`), creating unavoidable endocrine disruption.

---

## 5. Human Pharmacokinetics, Bioavailability & Cmax Gap
- **Clinical Dosing (`NCT02566772`, EudraCT `2015-002745-55`, N=130):** Administered orally as 100 mg tablets (including monosuccinate salt) in 28-day cycles to mCRPC patients at 25–1000 mg QD and 300–400 mg BID.
- **PK & Exposure:** Systemic `Cmax` and `AUC` increased with dose; divided BID dosing (`<=600 mg/day`) was specifically adopted to preserve daily `AUC` while blunting `Cmax` peaks linked to cardiac DLTs.
- **Quantitative Data Gap:** Absolute human oral bioavailability (`%F`), plasma protein binding (`fu`), and numerical human `Cmax` values are not publicly disclosed in `NCT02566772` or peer-reviewed PubMed records, precluding an exact unbound `Cmax` vs. predicted `ROCK2` affinity ratio.

---

## 6. Clinical Safety & Disqualification Rationale
1. **Cardiac & Vascular DLTs (`NCT02566772`):** High `Cmax` exposure triggered **QTc prolongation (>480 ms)** at 600 mg QD and 400 mg BID (indicating pro-arrhythmic / hERG-class repolarization risk) and **Grade 3 hypertension** at 400 mg BID. Peak-driven QTc liability precludes even an `INTERMITTENT_PULSE_ONLY` strategy.
2. **Endocrine Toxicity:** Chronic or repeated AR blockade and receptor degradation (`IC50 = 250.0 nM`, `PMID:38600681`) causes hypogonadism, musculoskeletal catabolism (sarcopenia, osteopenia), metabolic impairment, and reproductive toxicity—diametrically opposed to geroprotective goals.
3. **Final Determination:** **`REJECTED_CLINICAL_SAFETY`**.