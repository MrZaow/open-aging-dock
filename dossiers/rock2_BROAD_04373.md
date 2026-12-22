# Tier 1 Primary Audit: TIC10 (`rock2_BROAD_04373`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing).
- **Executive Summary:** This BroadHub entry (`BROAD_04373`, `TIC10`) exhibits two fatal disqualifiers: (1) **Structural Regioisomer Mismatch** — the docked SMILES, PubChem `CID 336423`, CAS `41276-02-2`, and ChEMBL `CHEMBL1488771` represent the **biologically inactive linear `[4,3-d]` regioisomer** rather than the clinically active **angular `[3,4-e]` isomer** (`ONC201` / dordaviprone / Modeyso, `CHEMBL4297310`) (`PMID:24838721`, `PMID:25587031`); and (2) **Unacceptable Oncology & Cardiac Safety** — even evaluating the clinical angular drug ONC201, it is a cytotoxic oncology agent (mitochondrial ClpP protease activator + DRD2 antagonist) carrying an FDA warning for **QTc prolongation / torsades de pointes** backed by **`KCNH2` (hERG, `CHEMBL240`) `IC50 = 3710.0 nM`** (`3.71 uM`), alongside Grade 3/4 cytopenias and transaminase elevations.

---

## 2. Target Novelty & Pharmacology vs. ROCK2 (`CHEMBL2973`, UniProt `O75116`)
- **Docking & Structural Novelty:** Consensus docking score `-10.042 kcal/mol` (`Conf1: -10.644`, `Conf2: -9.44 kcal/mol`), forming `11` contacts (`1` polar) across `ALA119_A, ALA231_A, ARG100_A, ASP218_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, ILE98_A, LEU123_A`; `QED = 0.8103`; `max_tanimoto = 0.1648` (high structural novelty vs. known ROCK2 inhibitors).
- **Literature & ChEMBL Novelty:** Zero PubMed/EuropePMC records demonstrate biochemical, enzymatic, or cellular inhibition of ROCK2 (`CHEMBL2973`, UniProt `O75116`) by TIC10 or ONC201 (`pubmed_novelty: []`).
  - **`CHEMBL1488771` (Docked linear isomer):** Only 14 ChEMBL bioactivity entries exist, none for ROCK2; notable off-target screening hit is `CYP3A4` (`CHEMBL340`) `AC50 = 3981.07 nM` (`3.98 uM`), plus inactive HDAC6 (`-12.02%` / `-1.5%` inhibition).
  - **`CHEMBL4297310` (Clinical angular ONC201 / dordaviprone):** 245 ChEMBL bioactivity entries, none for ROCK2. Primary validated targets are **mitochondrial caseinolytic protease P (ClpP)** activation—causing loss of TFAM/TUFM and ATF4/CHOP integrated stress response (`PMID:31021596`)—and **DRD2** antagonism, driving TRAIL-mediated tumor apoptosis (`IC50 = 3000.0 nM` in MV4-11, `6300.0 nM` in MOLM-14, `8900.0 nM` in MDA-MB-468/PC-3).

---

## 3. Regioisomer Verification, CAS & Commercial / OTC Status
- **Verified Identifiers:**
  - **Docked Structure (`BROAD_04373`):** `CAS 41276-02-2` | PubChem `CID 336423` | `CHEMBL1488771` | MW `386.5 g/mol` | `XLogP = 2.3` | `SMILES`: `Cc1ccccc1CN1C2=NCCN2C(=O)C2=C1CCN(Cc1ccccc1)C2` (linear `[4,3-d]` imidazolinopyrimidinone).
  - **Clinical Drug (`ONC201` / dordaviprone):** `CHEMBL4297310` | `SMILES`: `Cc1ccccc1CN1C(=O)C2=C(CCN(Cc3ccccc3)C2)N2CCN=C12` (angular `[3,4-e]` imipridone).
- **Pharmacophore Reassignment:** Total synthesis, NMR, and X-ray crystallography established that `CAS 41276-02-2` (the originally misassigned linear `[4,3-d]` isomer) is **inactive** in TRAIL induction and antitumor assays, whereas angular `[3,4-e]` ONC201 is the active species (`PMID:24838721`, `PMID:25587031`).
- **Commercial / OTC Availability:** **Not OTC.** `CAS 41276-02-2` is sold solely as a research-use-only chemical reference/negative control. Angular dordaviprone (**Modeyso**) is a **prescription-only oncology drug** with FDA accelerated approval for progressive H3 K27M-mutant diffuse midline glioma (`NCT05580562`; Phase 1/2 trials `NCT03394027`, `NCT04055649`, `NCT03416530`; withdrawn/terminated trials `NCT04629209`, `NCT02038699`, `NCT03492138`).

---

## 4. Human Pharmacokinetics vs. Predicted Affinity (Angular ONC201 Data)
- **Clinical Dosing & Absorption:** Standard adult oncology dose is **625 mg orally once weekly** (fasted). Systemic exposure is dose-proportional across `125–625 mg`, with fasted median $T_{max} \approx 0.75\text{ h}$ (`0.5–2 h` range) (`PMID:39817482`). High-fat food lowers $C_{max}$ by ~40% (90% CI `0.55–0.67`, delaying $T_{max}$ to `2.25 h`) without reducing total AUC (`PMID:39817482`). Absolute oral bioavailability (`%F`) is not publicly reported in Phase 1 summaries; elimination is predominantly hepatic via **CYP3A4** with negligible renal clearance (`~50%` AUC increase in severe renal impairment, `PMID:40742663`), and rapid clearance between weekly doses prevents accumulation (`PMID:38400780`).
- **Total vs. Unbound $C_{max}$:** At `625 mg` oral dosing, clinical mean total plasma $C_{max}$ ranges roughly `1,800–3,700 ng/mL` (`4.66–9.57 uM` at MW `386.5`). Because human plasma protein binding is **95%–97%** (`f_u ≈ 0.03–0.05`, concentration-independent across `0.5–20 uM` to HSA/AAG), estimated **unbound plasma $C_{max,u}$** is **`140–480 nM`** (`0.14–0.48 uM`).
- **PK/PD Assessment:** Although `140–480 nM` unbound $C_{max}$ could theoretically cover an idealized `-10.042 kcal/mol` ligand if potency were confirmed, **no wet-lab ROCK2 `IC50`/`Ki` exists**, the docked structure (`CHEMBL1488771`) is the inactive isomer, and the clinical schedule is once-weekly oncology pulsing rather than chronic daily target coverage.

---

## 5. Clinical Safety & Toxicology Disqualifiers
1. **Cardiac / hERG Liability:** `CHEMBL4297310` inhibits **`KCNH2` (hERG, `CHEMBL240`) with `IC50 = 3710.0 nM` (`3.71 uM`)**, directly overlapping total plasma $C_{max}$ (`4.66–9.57 uM`). Modeyso FDA labeling warns of **concentration-dependent QTc interval prolongation** (`>500 ms` or `>60 ms` change from baseline) and risk of *torsades de pointes*, requiring ECG/electrolyte monitoring and dose interruption/discontinuation.
2. **Mitochondrial & Cytotoxic Pharmacology:** Potent activation of mitochondrial ClpP disrupts mitochondrial proteostasis (TFAM/TUFM depletion, `PMID:31021596`) and induces apoptosis—fundamentally incompatible with safe chronic geroprotection in non-oncology aging populations.
3. **Clinical Adverse Events & Organ Toxicity:** Common AEs (`≥20%`) include fatigue (`~34%`), headache, nausea/vomiting, musculoskeletal pain, and dizziness/gait disturbance; Grade 3/4 lab toxicities include **decreased lymphocytes, leukopenia, anemia, hypocalcemia, and elevated ALT/AST**, alongside hypersensitivity reactions.

**Conclusion:** Rejected on clinical safety (`REJECTED_CLINICAL_SAFETY`) due to hERG/QTc liability, oncology-grade mitochondrial cytotoxicity, and regioisomer misassignment (`CAS 41276-02-2` inactive linear isomer vs. clinical angular ONC201).