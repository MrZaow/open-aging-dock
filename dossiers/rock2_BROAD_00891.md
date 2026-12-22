# Tier 1 Primary Audit: Camptothecin (`BROAD_00891`) vs ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable as `CHRONIC_DAILY_CANDIDATE` and unsuitable as `INTERMITTENT_PULSE_ONLY` for non-oncology aging indications).
- **Candidate:** Camptothecin (`BROAD_00891`, `CHEMBL65`, PubChem `CID: 24360`, `CAS: 7689-03-4`, MW `348.4 g/mol`, XLogP `1`, QED `0.5328`).
- **Target:** Human Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt: O75116`).
- **Docking & Novelty Snapshot:** Consensus score `-9.966 kcal/mol` (`conf1: -10.02`, `conf2: -9.913`), `9` contacts (`3` polar; `ALA119_A, ARG100_A, ASP218_A, GLU170_A, GLY99_A, ILE98_A, LEU221_A, MET169_A, MET172_A, PHE384_A`), `max_tanimoto: 0.1735`, MD not run. While structurally novel against ROCK2, camptothecin is a potent, genotoxic DNA topoisomerase I poison (`IC50 = 679 nM` on `CHEMBL1781`; `3.1–57 nM` cellular cytotoxicity) with <5% oral bioavailability and severe dose-limiting myelosuppression and hemorrhagic cystitis (`PMID:8993516`).

---

## 2. Target Novelty & Aging Biology (PubMed & ChEMBL)
- **Zero Direct ROCK2 Evidence:** ChEMBL records **no** experimental bioactivity or mechanism linking camptothecin (`CHEMBL65`) to ROCK2 (`CHEMBL2973`, `UniProt: O75116`). PubMed queries for `camptothecin` + `ROCK2` / `Rho kinase` returned only 5 tangential hits (e.g., `PMID:16010439`, where the irinotecan metabolite SN-38 induced caspase-3-mediated ROCK cleavage secondary to apoptosis, and `PMID:20679242` transcriptional profiling).
- **Aging / Senescence Liability:** Out of 229 PubMed records pairing camptothecin with aging/senescence, camptothecin-class topoisomerase I inhibitors are well-established **inducers of DNA double-strand breaks and cellular senescence** (`PMID:42727200`, `PMID:41957225`, `PMID:42571840`), rather than geroprotective agents.

---

## 3. ChEMBL Pharmacology & Off-Target Dominance
Camptothecin (`CHEMBL65`) is a canonical cytotoxic **DNA topoisomerase 1 (`CHEMBL1781`)** inhibitor whose primary pharmacology completely precludes selective ROCK2 engagement:
- **DNA Topoisomerase 1 (`CHEMBL1781`):** `IC50 = 679 nM` (`0.679 uM`) to `700 nM` (`0.70 uM`).
- **Nanomolar Cellular Cytotoxicity (ChEMBL):**
  - `MCF7` (`CHEMBL387`): `IC50 = 3.1 nM`
  - `A-427` (`CHEMBL614515`): `IC50 = 24 nM`
  - `L1210` (`CHEMBL386`): `IC50 = 30 nM`
  - `P388` (`CHEMBL389`): `IC50 = 32 nM`
  - `HT-29` (`CHEMBL384`): `IC50 = 46 nM`
  - `LOX IMVI` (`CHEMBL614096`): `IC50 = 48 nM`
  - `PC-3` (`CHEMBL390`) & `K562` (`CHEMBL385`): `IC50 = 57 nM`
- Even if the predicted `-9.966 kcal/mol` docking pose corresponded to sub-micromolar ROCK2 affinity, off-target DNA damage and cytotoxicity occur at `3.1–57 nM`, leaving zero therapeutic window for ROCK2 inhibition.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax
- **Oral Bioavailability (`%F`):** Native camptothecin (`CHEMBL65`, `oral: false`) exhibits **extremely low and erratic oral bioavailability (`<5%`)** due to poor aqueous solubility and rapid, pH-dependent hydrolysis of the active closed E-ring lactone into the inactive open-ring carboxylate at physiological pH (>= 7.4).
- **Plasma Protein Binding & Unbound `Cmax`:** Camptothecin displays high plasma protein binding (`>85–90%`), with human serum albumin preferentially binding and stabilizing the inactive carboxylate form. Parenteral clinical dosing yields total lactone `Cmax` values in the ~`0.1–2.0 uM` range, which immediately produces dose-limiting systemic toxicity while unbound active lactone levels fluctuate widely. Oral dosing of parent camptothecin cannot achieve safe, predictable unbound exposure in humans.

---

## 5. Clinical Safety, Regulatory Status & Availability
- **Severe Clinical Toxicities:** Clinical trials of 20-(S)-camptothecin (`PMID:8993516`) were historically halted due to severe, unpredictable **myelosuppression** (leukopenia, neutropenia, thrombocytopenia), severe **gastrointestinal toxicity / diarrhea**, clastogenicity/genotoxicity, and **sterile hemorrhagic cystitis** (caused by renal excretion and acidic urinary precipitation damaging the urothelium).
- **Clinical & Commercial Status:** `CAS: 7689-03-4` (`CID: 24360`) is strictly an oncology cytotoxic natural product / laboratory research chemical (`max_phase: -1.0` in ChEMBL for native camptothecin; clinical oncology development shifted to water-soluble analogs such as irinotecan in `NCT00969033`, `NCT05025033`, `NCT03977233`, `NCT05954078`, `NCT00004235`). It has **no OTC or dietary supplement availability**.