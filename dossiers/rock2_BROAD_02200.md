# Tier 1 Primary Audit: IDH-305 (BROAD_02200) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging intervention).
- **Rationale:** Although IDH-305 shows favorable *in silico* docking (`-11.02 kcal/mol`) and MD stability (`STABLE_BINDER`, `1.747 Å`) against ROCK2 (`UniProt: O75116`), it is an investigational oncology-only mutant-IDH1 allosteric inhibitor whose first-in-human Phase 1 trial (`NCT02381886`, `PMID:35353219`) was **prematurely halted** due to a narrow therapeutic window and dose-limiting **hepatotoxicity** (hyperbilirubinemia, ALT/AST elevations), resulting in **three withdrawn Phase 1/2 trials** (`NCT02987010`, `NCT02826642`, `NCT02977689`) and complex **CYP3A4** time-dependent inhibition/induction (`PMID:42537564`).

---

## 2. Compound Identity, Availability & Structural Fit
- **Name / IDs:** `IDH-305` (`IDH305`, `BROAD_02200`) | **ChEMBL:** `CHEMBL4167360` (Max Phase 2.0) | **PubChem CID:** `90415637` | **CAS:** `1628805-46-8` (verified).
- **Physicochemical Properties:** MW `490.5 g/mol` (`C23H22F4N6O2`), XLogP `3.9` (ChEMBL ALogP `5.12`, 1 Ro5 violation), PSA `93.13 Å²`, HBD `1`, HBA `7`, Rotatable Bonds `6`, QED `0.4798`.
- **Commercial / OTC Status:** Investigational oncology agent (Novartis). **Not FDA/EMA-approved** and **not available clinically or OTC**; accessible solely as a research reagent.
- **In Silico ROCK2 (`CHEMBL2973`, `UniProt: O75116`) Metrics:**
  - Consensus docking score: `-11.02 kcal/mol` (`conf1`: `-10.725 kcal/mol`, `conf2`: `-11.314 kcal/mol`; formal $\Delta G$-derived $K_d \approx 8\text{ nM}$, likely inflated relative to true kinase binding).
  - Ligand novelty vs. known ROCK2 inhibitors: `max_tanimoto = 0.1758` (structurally unrelated scaffold).
  - MD simulation: `STABLE_BINDER` with mean RMSD `1.747 Å`, MD interaction energy `-21.44 kcal/mol`, `19` contacts (`1` polar) across `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `ILE98_A`, `LEU123_A`, and `LEU221_A`.

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty (`ROCK2` / Aging):** `0` PubMed hits linking IDH-305 to ROCK2, cellular senescence, or geroscience (`pubmed_novelty: []`).
- **Verified Pharmacology (`CHEMBL4167360`):** IDH-305 is a selective, brain-penetrant, allosteric inhibitor of mutant **Isocitrate dehydrogenase [NADP] cytoplasmic (IDH1 R132H/R132C; `CHEMBL2007625`)** (`PMID:29057061`):
  - Biochemical mutant IDH1 R132H inhibition: `IC50 = 73.0 nM` (`CHEMBL4130531`).
  - Cellular 2-hydroxyglutarate (2-HG) reduction in human HCT116 cells: `IC50 = 316.0 nM` (`CHEMBL4130531`).
  - **Off-Target / Kinase Data:** No experimental ROCK2 (`CHEMBL2973`) or kinase panel `IC50`/`Ki` activity is recorded in ChEMBL. Notably, IDH-305 possesses only `1` polar contact in the ROCK2 pocket and lacks canonical kinase hinge-binding motifs validated in wet-lab assays.

---

## 4. Human Oral Bioavailability, PK & Exposure Gap
- **Oral Absorption & Clearance:** Orally bioavailable with rapid human absorption (`PMID:35353219`). Preclinical rat liver microsomal intrinsic clearance is high (`CL = 157.0 mL/min/g` at `1 uM`, `CHEMBL4130531`).
- **Human Clinical Dosing & PK (`NCT02381886`, `PMID:35353219`):** Evaluated at **75–750 mg BID** (`n = 41` patients with IDH1(R132)-mutant AML/MDS). Mean terminal half-life $T_{1/2}$ was **4–10 hours**, with less-than-dose-proportional increases in $C_{max}$ and AUC and moderate interpatient variability.
- **Unbound $C_{max}$ & %F Data Gap:** Exact human oral bioavailability (`%F`) and unbound plasma $C_{max}$ values are not reported in public PubMed abstracts or ChEMBL records. Consequently, an unbound $C_{max}$ / ROCK2-affinity ratio cannot be substantiated—and even at high oncology doses (up to 750 mg BID), systemic tolerability failed.
- **CYP3A4 DDI Liability (`PMID:42537564`):** PBPK modeling and humanized CYP3A4 mouse studies establish IDH-305 as a **substrate, time-dependent inhibitor (TDI), and inducer of CYP3A4**, producing net repeat-dose accumulation (`1.5–1.9×` ratio) and major drug-drug interaction risks in older adults.

---

## 5. Clinical Safety & Trial Discontinuation
- **Premature Trial Termination (`NCT02381886`, `PMID:35353219`):** The Phase 1 dose-escalation study was **prematurely halted**; neither a Maximum Tolerated Dose (MTD) nor a Recommended Phase 2 Dose (RP2D) could be declared due to a narrow therapeutic margin.
- **Hepatotoxicity (DILI Signal):** Treatment-related hepatic laboratory toxicities were prominent, including **increased blood bilirubin (~14.6%)**, **increased ALT (~12.2%)**, and **increased AST (~12.2%)**, alongside nausea (~14.6%) and Grade 3/4 differentiation syndrome and tumor lysis syndrome (`PMID:35353219`).
- **Withdrawn Clinical Pipeline:** All three downstream Phase 1/2 trials were **WITHDRAWN** prior to completion:
  - `NCT02987010` (Phase 2, low-grade gliomas — `WITHDRAWN`)
  - `NCT02977689` (Phase 2, IDH1-mutant Grade II/III glioma — `WITHDRAWN`)
  - `NCT02826642` (Phase 1, IDH1-mutant AML combination — `WITHDRAWN`)

---

## 6. Conclusion
IDH-305 (`CAS 1628805-46-8`, `CHEMBL4167360`) is **rejected for clinical safety (`REJECTED_CLINICAL_SAFETY`)**. Despite computational ROCK2 (`CHEMBL2973`, `UniProt: O75116`) docking stability, its development was halted in Phase 1 due to hepatotoxicity and an unacceptable therapeutic window, compounded by CYP3A4 auto-inhibition/induction, zero experimental ROCK2 validation, and absence of approved or OTC availability.