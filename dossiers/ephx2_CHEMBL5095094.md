# Primary Audit Dossier: Culmerciclib (`CHEMBL5095094`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Fit Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)*

Culmerciclib (TQB3616) is a potent, prescription-only antineoplastic **CDK2/4/6 inhibitor** (with sub-nanomolar/low-nanomolar activity on CDK4/6/2 and CDK9) approved in China for advanced breast cancer (`PMID:42178468`). Despite a strong in silico docking score (`-11.375 kcal/mol`) and high structural novelty (`max_tanimoto = 0.1212`) against EPHX2, it causes severe clinical myelosuppression (80.4% neutropenia) and gastrointestinal toxicity (87.1% diarrhea) in Phase 3 trials (`PMID:41413016`), making it fundamentally unsafe for geroprotective/anti-aging repurposing.

---

## 2. Target & Literature Novelty (`EPHX2` / sEH)
- **Target:** Soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`).
- **PubMed Novelty:** `0` PubMed records link culmerciclib / TQB3616 to `EPHX2` or epoxide hydrolase (`pubmed_novelty: []`, confirmed via NCBI E-utilities).
- **In Silico Docking Profile:**
  - Consensus affinity: `-11.375 kcal/mol` (`conf1: -11.211 kcal/mol`, `conf2: -11.54 kcal/mol`)
  - Structural novelty: `max_tanimoto = 0.1212`
  - Interactions: `16` total contacts (`3` polar) engaging active-site residues `ASP335_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `LYS495_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, `PHE497_A`.
  - **MD Validation:** Missing (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`). No biochemical sEH enzymatic assay (`IC50`/`Ki`) exists.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Culmerciclib (`CHEMBL5095094`) exhibits picomolar-to-low-nanomolar potency across multiple cyclin-dependent kinases and cancer cell lines (24 nM ChEMBL records):

| Target / Cell Line | ChEMBL ID | Assay | Potency (`IC50`) | `pChEMBL` |
| :--- | :--- | :--- | :--- | :--- |
| **CDK4/cyclin D1** | `CHEMBL1907601` | `IC50` | `0.35 nM` (also `5.2 nM`) | `9.46` (`8.28`) |
| **CDK6/cyclin D1** | `CHEMBL2111455` | `IC50` | `0.49 nM` (also `60.3 nM`) | `9.31` (`7.22`) |
| **CDK2** | `CHEMBL301` | `IC50` | `2.4 nM` | `8.62` |
| **CDK4** | `CHEMBL331` | `IC50` | `2.4 nM` | `8.62` |
| **CDK6** | `CHEMBL2508` | `IC50` | `2.4 nM` | `8.62` |
| **CDK9/cyclin T1** | `CHEMBL2111389` | `IC50` | `12.5 nM` | `7.90` |
| **MCF7 (breast cancer)** | `CHEMBL387` | `IC50` | `32.1 nM` | `7.49` |
| **CDK5/CDK5R1** | `CHEMBL1907600` | `IC50` | `35.3 nM` | `7.45` |
| **CDK1/cyclin B1** | `CHEMBL1907602` | `IC50` | `246.0 nM` | `6.61` |
| **MDA-MB-436** | `CHEMBL4296465` | `IC50` | `484.0 nM` | `6.32` |
| **CDK2/cyclin E1** | `CHEMBL1907605` | `IC50` | `556.0 nM` | `6.25` |

Because primary anti-proliferative CDK4/6/2 inhibition (`0.35–2.4 nM`) and transcriptional CDK9 inhibition (`12.5 nM`) occur at sub-nanomolar to low-nanomolar concentrations—and MCF7 cytotoxicity/arrest occurs at `32.1 nM` (`0.0321 uM`)—there is **no selectivity window** to engage an unvalidated off-target like EPHX2 without driving systemic cell-cycle arrest (G1 stalling, Rb Ser807/811 dephosphorylation, and apoptosis; `PMID:38090281`).

---

## 4. Human Oral Bioavailability, PK & Cmax vs. Affinity
- **Physicochemical Properties (PubChem `CID:122544510`):** MW `446.5 g/mol`, `XLogP = 3.4`, `RotatableBondCount = 5`, `QED = 0.4819`.
- **Oral Dosing & Bioavailability (`%F`):** Clinical studies administer oral capsules at **180 mg** (single dose in healthy volunteers, `PMID:40520159`; **180 mg BID** in oncology trials). In a randomized crossover food-effect Phase I trial (`PMID:40520159`), fed vs. fasted administration yielded geometric mean ratios of **148.04%** for `Cmax`, **145.06%** for `AUC0-t`, and **143.13%** for `AUC0-∞`, confirming systemic oral absorption with a substantial positive food effect.
- **Unbound Plasma `Cmax` Gap:** Exact human absolute `%F`, total/unbound `Cmax` (`ng/mL` or `uM`), plasma protein binding (`fu`), and `t1/2` are not disclosed in public PubMed/ChEMBL abstracts (`pubmed_pk_safety: []`; ChEMBL flags `oral: False` due to incomplete annotation). Nevertheless, clinical efficacy and dose-limiting toxicities (`PMID:41413016`) prove that 180 mg BID achieves systemic unbound exposure well above the `0.35–2.4 nM` CDK2/4/6 `IC50` range; achieving putative EPHX2 occupancy in humans without saturating CDK2/4/6/9 is pharmacologically implausible.

---

## 5. Clinical Safety, Regulatory Status & Commercial Availability
- **Clinical Trial Safety (`NCT05375461`, `PMID:41413016`):** In a randomized, double-blind Phase 3 trial (`N = 293`) of culmerciclib plus fulvestrant in HR+/HER2- advanced breast cancer, the most frequent adverse events were **diarrhea (87.1%)** and **neutropenia (80.4%)**.
- **Healthy Volunteer Tolerability (`PMID:40520159`):** Even after a single 180 mg oral dose in 16 healthy subjects, **77 drug-related AEs** were recorded (including 2 Grade II AEs).
- **Preclinical & Oncology Profile (`PMID:38670537`, `PMID:38090281`):** Induces potent cell-cycle arrest and apoptosis; currently investigated across multiple Phase 2/3 breast cancer trials (`NCT07900516`, `NCT07795424`, `NCT07974954`, `NCT07857226`, `NCT07732491`).
- **CAS & Commercial / OTC Status:** Verified CAS **`2004705-28-4`** (`CID:122544510`). Culmerciclib is **not OTC** and not a consumer supplement; it is a prescription-only oncology kinase inhibitor first approved in China on 9 December 2025 (`PMID:42178468`).

---

## 6. Final Audit Conclusion
**Reject (`REJECTED_CLINICAL_SAFETY`).** While EPHX2 (`CHEMBL2409`, UniProt `P34913`) docking (`-11.375 kcal/mol`) is novel in PubMed, culmerciclib (`CHEMBL5095094`) lacks MD/biochemical EPHX2 validation and carries prohibitive on-target CDK2/4/6/9 cytotoxic and myelosuppressive liabilities (80.4% neutropenia, 87.1% diarrhea) incompatible with chronic or intermittent longevity use.