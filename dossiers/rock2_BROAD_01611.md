## Tier 1 Primary Audit: Enasidenib (`BROAD_01611`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (FDA Boxed Warning oncology agent; also experimentally inactive against ROCK2 in published kinase profiling)

---

### 1. Target & Computational Hit Summary
- **Aging Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`).
- **Candidate:** **Enasidenib** (`AG-221`, `CC-90007`, *Idhifa*; `CHEMBL3989908` free base, `CHEMBL3989931` mesylate; PubChem CID `89683805`; MW `473.4` g/mol; XLogP `3.5`; QED `0.4553`; max Tanimoto `0.1932`).
- **In Silico Docking & MD:** Consensus score `-10.194 kcal/mol` (`conf1`: `-10.361 kcal/mol`, `conf2`: `-10.027 kcal/mol`) with `14` contacts (`4` polar) involving `ALA119_A, ARG100_A, ASP218_A, ASP232_A, GLU170_A, GLY101_A, ILE98_A, LEU221_A, LYS121_A, MET169_A`. MD classified it as `STABLE_BINDER` (`md_rmsd_mean_A` = `2.295` Å, `md_interaction_kcal` = `-13.9 kcal/mol`).

---

### 2. PubMed Novelty & ChEMBL Pharmacology
- **ROCK2 Novelty & Selectivity Check:** Pre-fetched PubMed novelty query returned `0` hits linking enasidenib to ROCK2 inhibition. Crucially, preclinical kinase selectivity profiling (`PMID: 28381585`, Yen et al., 2017) already evaluated enasidenib across a kinase panel and demonstrated **no meaningful inhibition of ROCK2** (`IC50 > 10,000 nM` / `> 10 uM`). Thus, the docking/MD prediction is contradicted by experimental biochemical profiling.
- **Primary On-Target Pharmacology:** Enasidenib is a selective, slow/tight-binding allosteric inhibitor of mutant **IDH2** (`PMID: 28381585`, `PMID: 30013764`, `PMID: 28450360`) with biochemical `IC50` values of `~10 nM` (`IDH2-R172K/WT` heterodimer), `~30 nM` (`IDH2-R140Q/WT` heterodimer), `100–160 nM` (`IDH2-R140Q` homodimer), and `~400 nM` (`IDH2-R172K` homodimer).

---

### 3. Human Oral Bioavailability, PK & Unbound Exposure Realism
Per the FDA prescribing information for *Idhifa* (`NCT02577406`, `NCT02218346`):
- **Oral Bioavailability (`%F`):** `~57%` absolute oral bioavailability (no phytosome/liposomal delivery workaround required; small-molecule oral tablet).
- **Half-Life & Accumulation:** Long terminal `t1/2` of `~137 hours` (`5.7–7.9 days`), causing `~10-fold` plasma accumulation with chronic once-daily `100 mg` dosing.
- **Plasma Cmax & Unbound Fraction (`fu`):**
  - Human plasma protein binding is `98.5%` (`fu = 0.015`; active metabolite AGI-16903 is `96.6%` bound).
  - Single `100 mg` dose: total `Cmax = 1.4 mcg/mL` (`~2.96 uM`), corresponding to an **unbound `Cmax,u ≈ 44 nM`**.
  - Steady-state (`100 mg/day`): total `Cmax,ss = 13.1 mcg/mL` (`~27.67 uM`), corresponding to an **unbound `Cmax,ss,u ≈ 415 nM` (`0.415 uM`)**.
- **Exposure vs. Target Affinity:** Steady-state unbound plasma exposure (`~415 nM`) covers mutant IDH2 (`IC50 = 10–400 nM`), but falls **>24-fold short** of the published ROCK2 biochemical inactivity threshold (`IC50 > 10,000 nM` in `PMID: 28381585`).

---

### 4. Clinical Safety & Regimen Classification
- **Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or intermittent geroprotective repurposing).
- **FDA Boxed Warning:** Potentially fatal **Differentiation Syndrome** (fever, dyspnea, acute respiratory distress, pulmonary infiltrates, pleural/pericardial effusions, rapid weight gain/edema, multi-organ dysfunction).
- **Metabolic & Organ Toxicities:** Potent **UGT1A1** inhibition driving **hyperbilirubinemia** in up to `81%` of patients (`~15%` Grade `>=3`).
- **Reproductive Toxicity:** **Embryo-fetal toxicity** requiring strict non-hormonal contraception during therapy and for `2 months` post-final dose.
- **Clinical Development Context:** Phase 1–3 oncology/hematology trials (`NCT02577406`, `NCT05102370`, `NCT03383575`, `NCT03878524` terminated; `PMID: 41075807`, `PMID: 41351223`).

---

### 5. CAS Verification & Commercial Access
- **CAS Numbers:** `1446502-11-9` (free base) and `1802003-09-3` (mesylate salt).
- **Availability:** Approved prescription-only specialty AML drug (*Idhifa*); **not** OTC and **not** an inexpensive generic, though research-grade powder is commercially available from chemical vendors.