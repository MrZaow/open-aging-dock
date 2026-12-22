# Tier 1 Primary Audit: Voruciclib (`BROAD_04642`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable as `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` for non-oncology aging/ROCK2 modulation).
- **Rationale:** Although voruciclib (`CHEMBL3905910`, `P1446A-05`) scores `-9.967 kcal/mol` in docking against ROCK2 (`CHEMBL2973`, UniProt `O75116`), it is an unapproved Phase 1 cytotoxic/transcriptional multi-CDK inhibitor with sub-nanomolar to single-digit-nanomolar potency against **CDK9** (`Ki ~0.63 nM`), **CDK4/6** (`Ki ~2.92–3.96 nM`), and **CDK1** (`Ki ~5.4–9.1 nM`). Published kinome profiling shows negligible ROCK1/ROCK2 inhibition (`Ki`/`IC50 >1,000 nM`). Clinically, continuous daily dosing at `100 mg` caused dose-limiting **interstitial pneumonitis** (`PMID:39705540`), alongside high rates of diarrhea, nausea, anemia, and neutropenia (`PMID:39705540`, `PMID:40809193`).

---

## 2. Candidate Identity, Structure & Commercial Status
- **Name / Aliases:** Voruciclib, `P1446A-05`, `P-1446`, `ME-522`, `BROAD_04642`
- **Identifiers:** `CHEMBL3905910` | PubChem CID `67409219` | InChIKey `MRPGRAKIAJJGMM-OCCSQVGLSA-N` | **CAS `1000023-04-0`** (verified in PubChem synonyms)
- **Physicochemical Profile:** MW `469.8 g/mol`, `XLogP 4.1`, `TPSA 90.2 Å²`, HBD `3`, HBA `9`, Rotatable Bonds `3`, `QED 0.5286`
- **Docking & Structural Novelty vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`):**
  - Consensus docking: **`-9.967 kcal/mol`** (`conf1 = -10.507 kcal/mol`, `conf2 = -9.427 kcal/mol`), `10` contacts (`4` polar) involving `ILE98_A`, `GLY99_A`, `ARG100_A`, `ALA119_A`, `LYS121_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`.
  - `max_tanimoto = 0.202` (structurally distinct from known ROCK2 ligands).
- **Commercial / OTC Availability:** **Not FDA/EMA-approved and NOT available OTC.** Only supplied as a research-grade chemical (`CAS 1000023-04-0`) by laboratory reagent vendors (e.g., MedChemExpress, Selleckchem, ProbeChem). Clinical development in `NCT03547115` is **TERMINATED** (reported as business reasons).

---

## 3. PubMed Novelty & ChEMBL Pharmacology / Off-Target Liability
- **PubMed Novelty vs. ROCK2:** **0 papers** link voruciclib to ROCK2 (`pubmed_novelty = []`; only 9 total PubMed records exist for voruciclib/`P1446A-05`, primarily in AML, DLBCL, CLL, melanoma, and one *in silico* SSc-ILD macrophage docking paper mentioning `ELF3`, `PMID:41785251`).
- **On-Target Oncology Pharmacology (`CHEMBL3905910`):** Flavonoid-scaffold CDK inhibitor (`PMID:29269870`, `PMID:26810603`) with potent biochemical inhibition of:
  - **CDK9 / cyclin T2:** `Ki ~0.63 nM` (CDK9 / cyclin T1: `Ki ~1.68 nM`)
  - **CDK6 / cyclin D1:** `Ki ~2.92 nM` | **CDK4 / cyclin D1:** `Ki ~3.96 nM`
  - **CDK1 / cyclin B:** `Ki ~5.4 nM` | **CDK1 / cyclin A:** `Ki ~9.1 nM`
- **Mechanism & Off-Target Window:** Inhibits RNA Polymerase II Ser-2 phosphorylation, represses **MCL-1**, **MYC**, and **NF-κB** transcription (`PMID:39705540`, `PMID:32296028`), induces apoptosis and cell-cycle arrest, and antagonizes ABCB1/ABCG2 drug efflux (`PMID:29486476`). Broad kinome counter-screens (ScanMax / SelectScreen / Reaction Biology) indicate **no significant ROCK1/ROCK2 inhibition** (`Ki`/`IC50 >1,000 nM`). Thus, CDK9/CDK1/CDK4/CDK6 cytotoxicity occurs >1,000-fold below any credible ROCK2 engagement.

---

## 4. Human Oral Bioavailability, PK & Unbound Cmax vs. Predicted Affinity
- **Oral Bioavailability (`%F`):** Orally active in humans (`PMID:39705540`, `PMID:40809193`), though exact absolute human `%F` and plasma unbound fraction (`fu`) are not disclosed in public clinical summaries; *in vitro* data identify voruciclib as a P-gp substrate.
- **Clinical PK & Exposure:** Mean terminal `t1/2 ~28 h` with a large volume of distribution (preferential tissue partitioning). At a steady-state clinical dose of `300 mg`, reported `AUC_0-24 ~21,526 ng·hr/mL` and mean `C_trough ~644 ng/mL` (`~1.37 µM` total plasma concentration at MW `469.8`). At `200 mg` on days 1–14 of 28-day cycles (`NCT03547115`, `PMID:39705540`), plasma exposure was sufficient for **on-target CDK9 inhibition** (MCL-1/Pol II Ser-2 suppression).
- **Exposure vs. Affinity Mismatch:** Even if docking (`-9.967 kcal/mol`) implied mid-nanomolar binding, any systemic concentration approaching ROCK2 engagement saturates **CDK9 (`0.63 nM`)** and **CDK1/4/6 (`2.9–9.1 nM`)**, guaranteeing systemic transcriptional and mitotic toxicity.

---

## 5. Clinical Safety Assessment
- **Continuous Dosing DLT (`PMID:39705540`, `NCT03547115`):** In Group 1 receiving continuous daily oral voruciclib at `100 mg` (28-day cycle), **2 patients with prior allogeneic stem cell transplantation developed DLT of interstitial pneumonitis**, requiring protocol switch to intermittent dosing (days 1–14 of a 28-day cycle).
- **Treatment-Emergent Adverse Events:**
  - **Monotherapy (`PMID:39705540`, n=40, up to 200 mg D1–14/28):** diarrhea (`30%`), nausea (`25%`), anemia (`22%`), fatigue (`22%`), constipation (`17%`), dizziness (`15%`), dyspnea (`15%`).
  - **Combination with venetoclax (`PMID:40809193`, n=41):** nausea (`34%`), **febrile neutropenia (`32%`)**, diarrhea (`22%`), dyspnea (`22%`), hypokalemia (`22%`), **thrombocytopenia (`22%`)**.
- **Conclusion:** Unacceptable cytotoxic, myelosuppressive, GI, and pulmonary (interstitial pneumonitis) toxicity profile; **rejected** for aging/ROCK2 repurposing.