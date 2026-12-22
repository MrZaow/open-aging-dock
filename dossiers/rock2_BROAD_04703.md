# Primary Audit: Xaliproden (`BROAD_04703`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
* **Verdict:** `UNCERTAIN_NEEDS_DATA`
* **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(Not suitable for chronic daily longevity dosing given 5-HT1A-mediated GI/CNS adverse events and cardiac event imbalance in elderly Phase 3 cohorts; would shift to `REJECTED_CLINICAL_SAFETY` if experimental ROCK2 IC50 exceeds sub-/low-nanomolar unbound plasma exposure).*
* **Core Rationale:** Xaliproden (`CHEMBL1512580`, `SR57746A`, CAS `135354-02-8`) exhibits a strong consensus docking score (`-10.945 kcal/mol`) and structural novelty (`max_tanimoto = 0.1798`) against ROCK2 (`CHEMBL2973`, UniProt `O75116`). However, there is **zero experimental biochemical validation** of ROCK2 inhibition, **no MD verification** (`md_verdict: null`), high lipophilicity (`XLogP = 6.2`) with only 1 polar contact, and **missing quantitative human PK** (`%F`, `Cmax,u`). Moreover, xaliproden is a potent central `5-HT1A` (`CHEMBL211`) agonist whose Phase 3 program was discontinued for lack of efficacy and showed elevated GI, psychiatric, and cardiac discontinuations at `0.25–0.50 mg/day`.

---

## 2. Target & Novelty Assessment (ROCK2 / `O75116`)
* **Docking Profile (`rock2_BROAD_04703`):** Consensus `-10.945 kcal/mol` (`conf1`: `-10.858 kcal/mol`, `conf2`: `-11.032 kcal/mol`), `QED = 0.5208`, `17` total contacts (`1` polar) across `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `ILE98_A`, `LEU123_A`, `LEU221_A`, and `LYS121_A`. The single polar contact combined with `XLogP = 6.2` (PubChem CID `128919`, MW `381.4 g/mol`, 4 rotatable bonds) suggests predominantly hydrophobic/aromatic binding that requires enzymatic confirmation.
* **Literature & Bioassay Novelty:** PubMed queries return **0 publications** linking xaliproden/`SR57746A` to ROCK2 or ROCK1/2 (`pubmed_novelty = []`). Similarly, ChEMBL bioactivity records for `CHEMBL1512580` contain **no ROCK2 (`CHEMBL2973`) Ki or IC50 measurements**. Repurposing xaliproden for ROCK2 is therefore **novel but strictly unvalidated in vitro**.

---

## 3. Known Pharmacology & ChEMBL Off-Target Profile
* **Primary Mechanism:** Xaliproden is an orally active, BBB-penetrant, selective **serotonin 5-HT1A receptor (`HTR1A`, `CHEMBL211`) agonist** (`PMID:19508400`, `PMID:14584974`, `PMID:34417821`) that activates downstream MAPK/ERK1/2 signaling (`PMID:15888246`, `PMID:15698508`, `PMID:18762202`) and was clinically studied for Alzheimer's disease (`PMID:16370917`), chemotherapy-induced peripheral neuropathy (`PMID:25765877`, `PMID:18571399`, `PMID:24070812`, `PMID:27562704`), and geographic atrophy (`PMID:27110092`).
* **ChEMBL (`CHEMBL1512580`) Secondary/Off-Target Assays (all weak or inactive):**
  * **USP1 (`CHEMBL1795087`):** Potency = `19,952.6 nM` (~20.0 µM; `CHEMBL1201862`)
  * **APEX1 (`CHEMBL5619`):** Potency = `17,782.8 nM` (~17.8 µM; `CHEMBL1201862`)
  * **BSEP (`CHEMBL6020`):** `IC50 = 117,100.0 nM` (~117.1 µM; `CHEMBL4017441`) — negligible bile salt export pump inhibition
  * **SARS-CoV-2 (`CHEMBL4303835`):** `IC50 > 19,952.62 nM` / `> 20,000 nM` (`CHEMBL4651402`)
  * **HDAC6 (`CHEMBL1865`):** `44.19%` and `-1.32%` single-point inhibition (`CHEMBL4808148`, inconclusive/inactive)

---

## 4. Human Pharmacokinetics, Exposure Margin & Commercial Status
* **Commercial / Regulatory Status:** Verified CAS **`135354-02-8`** (`PubChem CID 128919`, `CHEMBL1512580`, `CHEMBL3183486`). **Not FDA/EMA-approved and not OTC available**; Sanofi discontinued Phase 3 development (2007–2009) due to insufficient efficacy (`NCT00103649`, `NCT00104013`, `NCT00305188`, `NCT00272051`, and terminated `NCT00603577`). Available only as a chemical research reagent.
* **Oral Bioavailability & Unbound Cmax vs. Affinity:** Orally active once daily as the HCl salt (`SR57746A`) with CNS penetration. Phase 3 Alzheimer's regimens used **0.25 mg/day** titrated to **0.50 mg/day** (`NCT00103649`). Exact absolute human oral bioavailability (`%F`) and unbound plasma `Cmax` are not publicly reported in open-access datasets. However, at a `0.50 mg/day` oral dose and `XLogP = 6.2` (implying high plasma protein binding and low unbound fraction), systemic unbound `Cmax` is expected to be sub-nanomolar to low-nanomolar—sufficient for potent `5-HT1A` engagement, but leaving an unverified therapeutic window for ROCK2 until biochemical `IC50`/`Ki` and human `Cmax,u` are established.

---

## 5. Clinical Safety Profile
* **Observed Phase 3 Adverse Events:** In large Phase 3 cohorts, xaliproden showed higher AE-related discontinuation rates than placebo (~14.9% vs. 11.1% in AD trial extensions), driven by:
  * **GI toxicity:** Diarrhea (major discontinuation driver), nausea, vomiting.
  * **Neuropsychiatric (on-target 5-HT1A):** Insomnia, agitation, anxiety, depression, dizziness, vertigo, asthenia, paresthesia, hallucinations.
  * **Cardiovascular:** Higher incidence of cardiac-related adverse events and cardiovascular trial withdrawals (including acute myocardial infarction and ischemic/rhythm events) compared with placebo in elderly AD patients.
* **Other Flags:** No FDA black-box warning (unapproved investigational drug); BSEP `IC50 = 117.1 µM` indicates low cholestatic DILI risk via BSEP; not an industrial/non-drug chemical.

---

## 6. Recommended Next Steps
1. Run an in vitro biochemical **ROCK2 (`O75116`) kinase IC50/Ki assay** (and counter-screen ROCK1 / broad kinome) to determine whether xaliproden inhibits ROCK2 below its `5-HT1A` (`CHEMBL211`) functional EC50.
2. Execute **MD stability simulation** (`md_rmsd_mean_A`, `md_interaction_kcal`) on the docked ROCK2 pose to test whether the single-polar-contact hydrophobic pose persists.
3. Obtain Sanofi Phase 1/3 human PK parameters (`%F`, `Cmax`, `fu`, `t1/2`) before considering any intermittent pulse repurposing.