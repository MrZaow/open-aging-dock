## Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Summary:** Although **rociletinib** (`CO-1686`, `CHEMBL3545308`, CAS `1374640-70-6`) shows favorable in silico binding to **NLRP3** (`CHEMBL1741208`, UniProt `Q96P20`) and already has published indirect NLRP3-pathway activity via covalent **NEK7** inhibition (`PMID:39587676`), its clinical development was discontinued in Phase 3 (`NCT02322281`, `PMID:34589984`) due to severe, dose-limiting **Grade >=3 hyperglycemia** (metabolite **M502** off-target inhibition of **IGF-1R/insulin receptor**) and **Grade >=3 QTc prolongation**.

---

## 1. Computational Binding & Structural Assessment (NLRP3)
- **Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Ligand:** Rociletinib (`BROAD_03797`, `CHEMBL3545308`, PubChem CID `57335384`, MW `555.6` Da, XLogP `4`, rotatable bonds `8`, QED `0.3407`).
- **Docking & MD:** Consensus Vina affinity `-9.826 kcal/mol` (`conf1: -9.603`, `conf2: -10.049 kcal/mol`), `max_tanimoto = 0.2453` vs known ligands, `13` contacts (`4` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE575_A, PRO352_A`. MD simulation classified it as `STABLE_BINDER` (mean RMSD `1.877 Å`, interaction energy `-38.31 kcal/mol`).

---

## 2. PubMed Novelty vs. Target (`NLRP3`)
- **Partially Anticipated via Pathway (Not Mechanistically Virgin):** `PMID:39587676` (*Cell Commun Signal*, 2024) demonstrated that rociletinib inhibits NLRP3 inflammasome assembly and activation by **covalently binding Cys79 of NEK7** through its reactive $\alpha,\beta$-unsaturated acrylamide warhead, blocking the NEK7–NLRP3 interaction and alleviating metainflammation in a mouse type 2 diabetes (T2D) model.
- While direct non-covalent engagement of the NLRP3 NACHT pocket (`Q96P20`) is computationally modeled here, the functional NLRP3 inflammasome repurposing claim is already disclosed in `PMID:39587676`.

---

## 3. ChEMBL Pharmacology & Off-Target Liabilities
- **Primary Pharmacology:** Third-generation covalent mutant-selective **EGFR** TKI (`EGFR L858R/T790M` `IC50`/`Ki` ~`21.5 nM`; wild-type `EGFR` `Ki` ~`303 nM`).
- **Reactive Electrophile:** Contains an irreversible N-phenylacrylamide Michael-acceptor warhead designed to alkylate EGFR Cys797 (and NEK7 Cys79 in `PMID:39587676`), posing covalent off-target reactivity risks for chronic non-oncology use.
- **Metabolic Off-Target Toxicity (M502):** In humans, rociletinib undergoes extensive amide hydrolysis to the major circulating metabolite **M502**, which potently inhibits **IGF-1R** and the **insulin receptor (IR)** due to conserved ATP-pocket homology (methionine gatekeeper), directly impairing peripheral glucose uptake.

---

## 4. Human PK, Oral Bioavailability, and Dose vs. Affinity
- **Oral Bioavailability (%F) & Formulation:** Early free-base oral dosing showed variable PK, requiring reformulation as an **HBr salt** to improve oral absorption. Exact human absolute `%F` and unbound plasma `Cmax` values were not explicitly retrieved in public summary records, though systemic exposure increases roughly dose-proportionally alongside rapid conversion to circulating **M502**.
- **Clinical Dosing:** Phase 2/3 NSCLC regimens evaluated **500 mg BID** and **625 mg BID** orally (`PMID:34589984`, `NCT02322281`; Phase 1/2 explored 150–900 mg BID). Despite nanomolar primary EGFR potency (~`21.5 nM`), achieving clinical efficacy required high oral BID milligram doses that generated toxic M502 systemic exposures.

---

## 5. Clinical Safety, Regulatory Status & Availability
- **Terminated Development:** Clovis Oncology discontinued rociletinib and withdrew regulatory filings in **May 2016** (`PMID:34589984`). Phase 1–3 trials are terminated (`NCT02322281` TIGER-3, `NCT02186301` TIGER-1, `NCT02147990`, `NCT02580708`).
- **Major Safety Signals:**
  1. **Severe Hyperglycemia:** >40% overall incidence and >=24% **Grade >=3 hyperglycemia** in clinical studies (`PMID:34589984`), driven by M502-mediated IGF-1R/IR blockade—an unacceptable metabolic hazard for aging/inflammaging cohorts.
  2. **Cardiac Repolarization Liability:** Higher rates of **Grade >=3 QTc interval prolongation** than single-agent cytotoxic chemotherapy in TIGER-3 (`PMID:34589984`), requiring ECG monitoring.
  3. **General Oncology Toxicities:** Nausea, diarrhea, vomiting, and fatigue.
- **CAS & Commercial/OTC Availability:** CAS `1374640-70-6` (`CHEMBL3545308`, CID `57335384`) is available strictly as a **preclinical/research chemical**; it is **not FDA/EMA-approved**, **not marketed**, and **not available OTC**.