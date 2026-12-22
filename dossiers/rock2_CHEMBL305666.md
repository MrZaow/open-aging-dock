## Primary Audit: Lurtotecan (`CHEMBL305666`) vs. ROCK2 (`CHEMBL2973`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging/geroprotective regimens).
- **Summary:** Lurtotecan is a non-oral, cytotoxic camptothecin-class DNA topoisomerase I inhibitor (`CHEMBL1781`) developed exclusively via intravenous (IV) oncology infusion up to Phase 2. Severe dose-limiting myelosuppression (neutropenia, thrombocytopenia), genotoxic DNA double-strand break pharmacology, lack of oral bioavailability, and absence of experimental ROCK2 activity preclude geroprotective repurposing.

---

### 2. Target Novelty & In Silico vs. Experimental Evidence
- **Target:** Human Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`).
- **Docking Profile:** Consensus docking score `-9.971 kcal/mol` (`conf1 = -10.522 kcal/mol`, `conf2 = -9.419 kcal/mol`), `13` contacts (`3` polar) engaging `ILE98_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LYS121_A, GLU140_A, ASP218_A, LEU221_A, ASP232_A`; `max_tanimoto = 0.1682` (structurally dissimilar to known ROCK2 actives). No MD simulation data (`md_verdict: null`).
- **PubMed & ChEMBL Validation:** **0** ChEMBL bioactivity records (`chembl_total_nM_records: 0`) against `CHEMBL2973` and **0** PubMed studies (`pubmed_novelty: []`) experimentally validating direct biochemical inhibition (IC50/Ki) of ROCK2 (`O75116`).
- **Known Pharmacology (Off-Target Dominance):** ChEMBL (`CHEMBL305666`) records primary activity on **DNA topoisomerase 1 (`CHEMBL1781`)** and interaction with **ABCG2 (`CHEMBL5393`)**. In human tumor cell lines, lurtotecan stabilizes the Topo I–DNA cleavable complex and inhibits proliferation with low-nanomolar potency (`IC50` **1.6 nM** in IGROV-1 ovarian, **2.4 nM** in WiDr colon, and **99 nM** in multidrug-resistant SKVLB cells; overall reported cellular `IC50` range **1.6–416 nM**).

---

### 3. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Physicochemical & Route Data:** PubChem `CID 60956`, MW `518.6 g/mol`, `XLogP = 0.3`, `3` rotatable bonds, `QED = 0.4049`, ChEMBL `oral: False`.
- **Human Oral Bioavailability (%F):** Negligible / not clinically viable. Like other camptothecins, free lurtotecan suffers from pH-dependent lactone-ring opening (inactive carboxylate conversion), first-pass metabolism, and active GI/hepatic transporter handling (`ABCB1`, `ABCG2` / `CHEMBL5393`, and `OATP1B1`; `PMID:19139163`, `PMID:15377400`). Clinical development relied strictly on IV administration (free GI147211 or liposomal OSI-211 / NX-211).
- **Clinical Dosing & Plasma Exposure:** In Phase 1/2 oncology trials (`NCT00006036`, `NCT00010179`, `NCT00046800`, `NCT00046787`, `NCT00022594`), liposomal OSI-211 was administered as a 30-minute IV infusion every 3 weeks at a recommended Phase 2 dose of **3.8 mg/m²** (evaluated range **0.4–4.3 mg/m²**; `PMID:15122073`, `PMID:15571957`, `PMID:15699482`), with low liposomal plasma clearance (`0.82 ± 0.78 L/h/m²`) and ~`10.1%` urinary recovery (`Fu`). Any systemic exposure sufficient to approach unverified ROCK2 binding would far exceed the low-nM cytotoxic `IC50` (1.6–2.4 nM) on DNA topoisomerase I.

---

### 4. Clinical Safety & Regulatory / Commercial Status
- **Primary Toxicities:** Dose-limiting **myelosuppression**, specifically severe **neutropenia** and **thrombocytopenia** (`PMID:15122073`, `PMID:15571957`, `PMID:15699482`), alongside anemia, fatigue, nausea, vomiting, and diarrhea. As a topoisomerase I poison inducing replication-fork collapse and DNA double-strand breaks, it carries intrinsic cytotoxic, clastogenic, and bone-marrow-suppressive hazards incompatible with chronic or intermittent healthspan/aging use.
- **CAS & Commercial Availability:** Verified **CAS `149882-10-0`** (`CID 60956`). Never received FDA/EMA marketing approval (`max_phase: 2.0`); **not** commercially available as an approved prescription drug or OTC/nutraceutical product (available solely as a research reagent).