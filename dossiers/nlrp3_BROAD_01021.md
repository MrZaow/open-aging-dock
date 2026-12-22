# Tier 1 Primary Audit: CFI-402257 (`BROAD_01021`) vs. NLRP3

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)

---

## 1. Compound Identity, Structure & Commercial Status
- **Name / INN:** CFI-402257 / **Luvixasertib** (`BROAD_01021`)
- **Identifiers:** PubChem `CID:118086034`, ChEMBL `CHEMBL4469414` (Phase 2 oncology asset; also mapped to `CHEMBL4442392`), UNII `HE97PTK3Q6`
- **CAS Number:** `1610759-22-2` (verified via PubChem `CID:118086034`)
- **Physicochemical Profile:** MW `498.6 g/mol`, XLogP `3.6`, Rotatable Bonds `8`, QED `0.3308`, pKa `3.7`, aqueous solubility `560.0 µg/mL` (pH 2) vs. `3.3 µg/mL` (pH 7.4) (`CHEMBL4469414`)
- **Commercial / OTC Availability:** **Not OTC and not FDA/EMA-approved.** CFI-402257 is an investigational Phase 1/2 anticancer drug (Treadwell Therapeutics) evaluated in `NCT02792465`, `NCT03568422`, `NCT05251714`, and `NCT05601440`; commercially available strictly as a research reagent/API from specialty chemical vendors.

---

## 2. Target Novelty & In Silico Binding Assessment
- **Target:** Human **NLRP3** (NACHT, LRR and PYD domains-containing protein 3; `CHEMBL1741208`; **UniProt** `Q96P20`).
- **Computational Fit:** Strong predicted binding (`consensus_kcal = -9.965 kcal/mol`, `conf1 = -10.068`, `conf2 = -9.862`), low scaffold similarity to known NLRP3 ligands (`max_tanimoto = 0.1905`), `13` protein–ligand contacts (`4` polar) spanning `ALA227_A, ALA228_A, PRO352_A, PHE410_A, ILE411_A, LEU413_A, PHE575_A, ARG578_A, GLN624_A, GLU629_A`, and `STABLE_BINDER` MD behavior (`md_rmsd_mean_A = 1.33 Å`, `md_interaction_kcal = -43.02 kcal/mol`).
- **PubMed & ChEMBL Novelty:** `pubmed_novelty` returned `0` hits linking CFI-402257 to NLRP3, and `CHEMBL4469414` contains **no experimental bioactivity** on NLRP3 (`CHEMBL1741208`). While computationally novel for NLRP3, its primary mechanism triggers mitotic catastrophe, micronuclei formation, and cytosolic DNA-driven **cGAS-STING** innate immune activation (`PMID:28270606`), which is counter-productive to anti-inflammatory inflammasome suppression.

---

## 3. Primary Pharmacology & Off-Target Profile (ChEMBL / PubMed)
- **Primary Potency (TTK / Mps1 Kinase, `CHEMBL3983`):** Potent, ATP-competitive type I½ inhibitor of human **TTK/Mps1**, with **`Ki = 0.1 nM`** and **`IC50 = 1.2–1.7 nM`** (`CHEMBL4469414`, `PMID:27437075`, `PMID:28270606`), and cellular spindle assembly checkpoint (SAC) `EC50 = 6.5–64 nM`.
- **Cytotoxicity Across Human Cell Lines (`CHEMBL4469414`):** Single-digit nanomolar growth inhibition (`GI50 = 2.0 nM` in `MDA-MB-468` [`CHEMBL614335`] and `HCT-116` [`CHEMBL394`]; `GI50 = 4.0 nM` in `OVCAR-3` [`CHEMBL614213`]).
- **Metabolic Off-Target:** Moderate **CYP3A4** inhibition (`CHEMBL340`, **`IC50 = 510 nM`**), posing drug–drug interaction liabilities.

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure vs. Predicted Affinity
- **Oral Bioavailability (`%F`) & Preclinical PK:** Rat oral bioavailability **`F = 53.0%`** at 5 mg/kg PO (`AUC0-inf = 3,400 ng·h/mL`, `CL = 14.0 mL/min/kg`, `CHEMBL4469414`). In athymic CD-1 nude mice at 10 mg/kg PO, **`Cmax = 5,014.14 nM`** (~`5.0 µM`, `AUC = 7,500 ng·h/mL`, `CHEMBL4469414`); at the repeat-dose mouse MTD of 6.5 mg/kg PO, `Cmax = 1,070 ng/mL` (~`2.15 µM`) with `t1/2 = 2–3 h` (`PMID:28270606`).
- **Human Clinical PK & Dose:** In Phase 1/2 oncology trials (`NCT02792465`, `NCT05251714`), CFI-402257 showed rapid oral absorption and dose-proportional linear PK up to the **MTD / RP2D of `168 mg` PO QD**.
- **Exposure vs. Target Window:** Even if putative NLRP3 engagement occurred in the low-to-mid nanomolar range (consistent with `-9.965 kcal/mol`), systemic exposures required for target engagement sit orders of magnitude above the **`0.1–1.7 nM` TTK `Ki`/`IC50`** and **`2–4 nM` cytotoxic `GI50`**, making selective NLRP3 modulation without lethal mitotic kinase inhibition pharmacologically impossible.

---

## 5. Clinical Safety & Toxicology Assessment
- **Genotoxicity / Aneugenicity (Class Mechanism):** TTK/Mps1 inhibition forces premature mitotic exit with unattached kinetochores, inducing severe **chromosome missegregation, aneuploidy, and micronuclei** (`PMID:28270606`). Chronic or even intermittent pulse dosing in non-oncology aging populations carries unacceptable risks of somatic aneuploidy, secondary carcinogenesis, stem/progenitor cell depletion, and bone marrow toxicity.
- **Human Dose-Limiting Toxicities (`NCT02792465` / `NCT05251714`):** At the `168 mg` QD RP2D, clinical DLTs were **Grade 3 neutropenia (>7 days)**, **febrile neutropenia**, and **colitis**, alongside frequent dose-dependent myelosuppression, anemia, nausea, and fatigue.
- **Drug Resistance / Efflux:** Subject to **ABCG2**-mediated efflux (`PMID:41898529`).

**Conclusion:** Reject immediately from aging/NLRP3 repurposing (`REJECTED_CLINICAL_SAFETY`). Despite favorable in silico docking to NLRP3 (`UniProt Q96P20`), CFI-402257 (`CHEMBL4469414`, CAS `1610759-22-2`) is a sub-nanomolar cytotoxic TTK/Mps1 mitotic inhibitor (`Ki = 0.1 nM`) that causes aneuploidy, Grade 3/febrile neutropenia, and colitis at clinical doses.