# Primary Audit: Troglitazone (`CHEMBL408`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` regimens)

---

## 1. Candidate & Structural Summary
* **Molecule:** Troglitazone (`CHEMBL408`, PubChem `CID 5591`, CAS `97322-87-7`)
* **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`)
* **Docking & Physicochemical Metrics:** Consensus Vina/docking score `-9.926 kcal/mol` (`conf1 = -9.602 kcal/mol`, `conf2 = -10.25 kcal/mol`), `11` contacts (`2` polar) involving `ALA119_A, ALA231_A, GLU170_A, ILE98_A, LEU221_A, MET169_A, MET172_A, PHE384_A, TYR171_A, VAL106_A`; `max_tanimoto = 0.1509`, `QED = 0.7166`, `MW = 441.5 g/mol`, `XLogP = 5.1`, `RotatableBondCount = 5`.
* **Regulatory & Commercial Status:** Previously launched prescription thiazolidinedione (Rezulin; ChEMBL `max_phase = 4.0`, `withdrawn_flag = True`). Voluntarily withdrawn from the U.S. market at FDA request in **March 2000** due to fatal idiosyncratic hepatotoxicity (`PMID:12681458`, `PMID:11264205`). **Not available** clinically or OTC (research reagent only).

---

## 2. Target Novelty & Pharmacology (ChEMBL & PubMed)
* **Direct ROCK2 Evidence:** `0` experimental bioactivity records in ChEMBL for `CHEMBL408` against `ROCK2` (`CHEMBL2973`), and `0` direct PubMed hits linking troglitazone to direct ROCK2 enzymatic inhibition (`pubmed_novelty = []`).
* **Indirect Pathway Literature:** `PMID:15308580` (*Circ Res*, 2004) reported that PPARγ ligands including troglitazone indirectly suppress Rho/Rho-kinase signaling in rat aortic smooth muscle cells via SHP-2 upregulation and reduced Vav phosphorylation rather than direct ROCK2 ATP-pocket inhibition.
* **Known Primary & Off-Target Pharmacology (`chembl_total_nM_records = 349`):**
  * **PPARγ (`CHEMBL235` / `CHEMBL2459`):** Potent agonist with `Ki = 302.0 nM` (`pChEMBL = 6.52`) and `EC50 = 537.03–780.0 nM` (`pChEMBL = 6.11–6.27`), plus `EC50 = 130.0 nM` in `3T3-L1` (`CHEMBL614510`).
  * **Other Targets:** Activity noted on `PC-12` (`CHEMBL612556`, `IC50 = 15000.0 nM`), PPARα/δ (`CHEMBL2128`, `CHEMBL239`, `CHEMBL2458`, `CHEMBL3979`), and direct binding/inhibition of the Gq alpha subunit (`PMID:40706404`, *Mol Pharmacol*, 2025).

---

## 3. Human Pharmacokinetics & Exposure vs. Affinity
* **Oral Bioavailability (`%F`):** `40%–50%` absolute oral bioavailability (`oral = True` in ChEMBL), increased by `30%–80%` with food.
* **Clinical Dose & Total `Cmax`:** Historical oral dosing was `200–600 mg` once daily. Following a `400 mg` oral dose, `Tmax` is `2–3 h` and total plasma `Cmax` is `~1.5–1.8 µg/mL` (`~3.4–4.1 µM`, up to `~3–6 µM` depending on fed/fasted cohort).
* **Plasma Protein Binding & Unbound `Cmax`:** Extensively bound (`>99%`, primarily albumin), yielding an unbound plasma `Cmax` of roughly `<34–60 nM` at `400 mg`. Even if the uncalibrated `-9.926 kcal/mol` docking score translated to low-to-mid nanomolar affinity, high protein binding and potent primary PPARγ activity (`Ki = 302.0 nM`) prevent selective ROCK2 target engagement without severe systemic metabolic and hepatic liability.

---

## 4. Clinical Safety & Disqualification Rationale
* **Severe Idiosyncratic DILI / Hepatotoxicity (Fatal):** Troglitazone caused acute hepatocellular injury, liver failure requiring transplantation, and death in post-marketing use (`90+` acute liver failure cases prior to March 2000 withdrawal; `PMID:12681458`, `PMID:11264205`). Hepatotoxicity is driven by mitochondrial dysfunction, metabolic bioactivation, and impaired hepatocellular transport, and remains a benchmark DILI positive-control toxicant in modern liver-toxicity assays (`PMID:41545841`, `PMID:41444459`).
* **Failure of Risk Mitigation (Why `INTERMITTENT_PULSE_ONLY` is Also Rejected):** Onset of troglitazone-induced liver failure was unpredictable (days to months) and progressed rapidly between mandatory monthly LFT monitoring intervals, making even intermittent or monitored repurposing unsafe.
* **Class & Clinical Liabilities:** Carries thiazolidinedione class risks including bone fracture (`NCT01055223`), fluid retention/edema, and non-selective PPARγ/Gq perturbation (`PMID:40706404`), with historical clinical trials (`NCT00003058`, `NCT01068860`, `NCT02475499`, `NCT03492580`) offering no aging-repurposing safety justification.

---

## 5. Final Conclusion
Despite a favorable in-silico docking score (`-9.926 kcal/mol`) and novelty against direct ROCK2 (`CHEMBL2973`), **troglitazone (`CHEMBL408`, CAS `97322-87-7`) is decisively `REJECTED_CLINICAL_SAFETY`** due to market withdrawal for fatal idiosyncratic DILI, lack of clinical/OTC availability, >99% plasma protein binding, and potent off-target PPARγ agonism (`Ki = 302.0 nM`).