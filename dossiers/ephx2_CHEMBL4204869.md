## Executive Summary & Regimen Classification
**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing)

Elenbecestat (`CHEMBL4204869`, E2609; PubChem CID `57827330`) is an investigational oral BACE1 inhibitor that exhibited strong *in silico* binding to soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913`), including interactions with the catalytic pocket (`ASP335_A`, `TRP336_A`) and an MD `STABLE_BINDER` profile. However, elenbecestat's Phase 2 (`NCT02322021`) and Phase 3 (`NCT02956486`, `NCT03036280`) clinical programs were **terminated in September 2019** following an independent Data Safety Monitoring Board (DSMB) review citing an **unfavorable risk-benefit ratio** (adverse events worse than placebo plus lack of efficacy). Because elenbecestat is a potent (`IC50 = 7.0 nM`) BACE1 inhibitor with documented neuropsychiatric, dermatologic, and metabolic adverse events—and zero experimental validation against EPHX2—it fails clinical safety criteria for geroprotective repurposing.

---

## 1. Target & Computational Binding Profile (`EPHX2` / `CHEMBL2409`)
* **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913`).
* **Docking & Novelty:** Consensus score `-11.243 kcal/mol` (`conf1 = -11.255 kcal/mol`, `conf2 = -11.231 kcal/mol`); `max_tanimoto = 0.1807` vs. known sEH ligands, indicating high structural novelty.
* **Binding Pose & MD Stability:** 14 total contacts (6 polar) engaging key active-site residues (`ASP335_A`, `TRP336_A`, `PHE267_A`, `PHE381_A`, `GLN384_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, `PHE497_A`, `LEU499_A`). Molecular dynamics yielded `STABLE_BINDER` (`md_rmsd_mean_A = 2.715 Å`, `md_interaction_kcal = -32.24 kcal/mol`).
* **Physicochemical Properties:** MW `437.4 g/mol`, `XLogP = 1.4`, `QED = 0.7622`, `4` rotatable bonds.

---

## 2. PubMed Novelty & ChEMBL Pharmacology / Off-Targets
* **PubMed Novelty (`EPHX2` / sEH):** **0 publications** (`pubmed_novelty` empty; literature search confirms no experimental link between elenbecestat and epoxide hydrolase inhibition). Both BACE1 and sEH inhibitors have only been studied independently in Alzheimer's neuroinflammation contexts.
* **Known Primary Pharmacology (`CHEMBL4204869`):** ChEMBL records (5 nM entries) establish potent on-target inhibition of **Beta-secretase 1 (BACE1, `CHEMBL4822`)**:
  * `IC50 = 7.0 nM` (`pChEMBL = 8.15`)
  * `Ki = 27.0 nM` (`pChEMBL = 7.57`)
  * `IC50 = 57.0 nM` (`pChEMBL = 7.24`)
  * Preclinical *Canis familiaris* (`CHEMBL373`) pharmacodynamic `EC50 = 8.1 nM` (`pChEMBL = 8.09`) and `22.0 nM` (`pChEMBL = 7.66`).
* **Literature Context:** Reviewed as a clinical BACE1 inhibitor for Alzheimer's disease (`PMID:31661331`, `PMID:35184367`, `PMID:37630283`).
* **Target-Selectivity Liability:** Any systemic exposure achieved to engage EPHX2 (whose biochemical `IC50`/`Ki` for elenbecestat is unmeasured) would inevitably trigger near-complete BACE1 inhibition (`7–27 nM`), producing unavoidable on-target BACE1 toxicity.

---

## 3. Human Oral Bioavailability, PK & Exposure vs. Affinity
* **Oral Absorption & Dosing:** Orally bioavailable small molecule evaluated in Phase 1 SAD (5–800 mg) and MAD (25–400 mg/day) studies, Phase 2 dose-finding (5, 15, and 50 mg/day; `NCT02322021`), and Phase 3 at **50 mg once daily** (`NCT02956486`), which achieved ~70% predicted CSF Aβ(1-x) reduction.
* **Half-Life (`t1/2`):** Approximately **12–16 hours** in clinical/preclinical evaluations, supporting once-daily oral dosing.
* **Exposure Gaps:** Exact human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and unbound plasma `Cmax` values at 50 mg/day are not publicly disclosed in peer-reviewed/registry summaries. However, achieving ~70% CNS BACE1 target engagement confirms brain-penetrant unbound exposures in the low-to-mid nanomolar range—meaning BACE1 off-target effects dominate at clinical doses while sEH affinity remains strictly *in silico*.

---

## 4. Clinical Safety, Trial Terminations & Commercial Availability
* **Clinical Trial Terminations:**
  * `NCT02956486` (Phase 3 MISSION AD1, 24-month early AD) — **TERMINATED** (Sep 2019).
  * `NCT03036280` (Phase 3 MISSION AD2) — **TERMINATED** (Sep 2019).
  * `NCT02322021` (Phase 2 MCI due to AD) & open-label extension — **TERMINATED**.
* **Safety Findings:** Terminated by Eisai/Biogen on independent DSMB recommendation due to an **unfavorable risk-benefit ratio** (adverse event profile worse than placebo without cognitive benefit). Documented adverse events include **rash**, **nightmares / abnormal dreams** (driving discontinuations), **weight loss**, and **neuropsychiatric symptoms** (anxiety, sleep disturbances), alongside the BACE1 inhibitor class liability of **cognitive worsening** (`PMID:31661331`). Supratherapeutic dosing up to 200 mg was evaluated in QTc studies, and hepatic impairment PK trials were conducted, without advancing to regulatory approval.
* **CAS Verification & Commercial Status:** Verified CAS **`1388651-30-6`** (also cross-referenced as `1421852-77-8` in PubChem). **Not approved and not available OTC**; strictly an experimental discontinued clinical candidate sold only as a research-grade reagent (e.g., MedChemExpress, Selleckchem). Dedicated, clinical-stage selective sEH inhibitors without BACE1 liability should be prioritized instead.