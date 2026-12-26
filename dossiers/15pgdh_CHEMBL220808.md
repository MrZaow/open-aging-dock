## Primary Audit: SARIZOTAN (`CHEMBL220808`) vs. 15-PGDH (`CHEMBL1293255`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging use)

---

### 1. Target & Novelty Assessment
* **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, `CHEMBL1293255`), a validated regenerative/geroprotective target whose inhibition elevates tissue PGE2.
* **Novelty:** Zero PubMed co-mentions (`pubmed_novelty = 0`) linking sarizotan to `15-PGDH`/`HPGD`. Low structural similarity to known target actives (`max_tanimoto = 0.1765`).
* **In Silico Profile:** Strong predicted affinity (`consensus_kcal = -10.553 kcal/mol`; `conf1 = -10.951 kcal/mol`, `conf2 = -10.154 kcal/mol`) with `16` contacts (`3` polar) engaging active-site and cofactor residues (`ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, `PHE185_A`). MD simulation classified it as `STABLE_BINDER` (`md_rmsd_mean_A = 1.227 Å`, `md_interaction_kcal = -30.69 kcal/mol`). No experimental `15-PGDH` biochemical `IC50`/`Ki` data exist.

---

### 2. ChEMBL Pharmacology & Off-Target Liability
Sarizotan (EMD 128130) is a high-affinity CNS serotonergic/dopaminergic ligand (`9` nanomolar records in ChEMBL), creating severe on-target neuropharmacological off-target effects at any systemic exposure:
* **5-HT1A receptor:** `Ki = 2.239 nM` (`pChEMBL = 8.65`, `CHEMBL273`); `EC50 = 77.62 nM` (`pChEMBL = 7.11`) and `IC50 < 6.0 nM` (`CHEMBL214`).
* **Dopamine D2 / D3 / D4 receptors:** `D2` `Ki = 19.05 nM` (`pChEMBL = 7.72`, `CHEMBL339`) and `IC50 < 6.0 nM` (`CHEMBL217`); `D3` (`CHEMBL234`) and `D4` (`CHEMBL219`) `IC50 < 6.0 nM`.
* **5-HT3A receptor:** `IC50 < 6.0 nM` (`CHEMBL1899`).
* **5-HT2A receptor:** `Ki = 2137.96 nM` (`pChEMBL = 5.67`, `CHEMBL322`).

---

### 3. Human PK, Exposure Margin & Bioavailability
* **Oral PK (`PMID:17542349`):** Evaluated in Phase 1 healthy volunteer studies at single oral doses (`0.5–25 mg`) and repeat doses (`5, 10, 20 mg b.i.d.`). Absorption is rapid (`tmax = 0.5–2.25 h`), `Cmax` and `AUC` are dose-proportional and time-independent, steady state is reached within `24 h`, and `t1/2 = 5–7 h` with non-saturable hepatic metabolism yielding minor metabolites.
* **PK Data Gaps:** Exact human absolute oral bioavailability (`%F`), plasma protein binding (`PPB`), and unbound plasma `Cmax` (nM) are not disclosed in the published Phase 1 summary (`PMID:17542349`).
* **Exposure vs. Risk:** Clinically tested concentrations (relevant to `100 nM` range discussed in `PMID:31362019`) exceed the `< 6–19 nM` `5-HT1A`/`D2`/`D3`/`D4`/`5-HT3A` potency window by >5–50-fold and overlap directly with hERG cardiotoxicity (`IC50 = 183 nM`).

---

### 4. Clinical Safety, Cardiotoxicity & Development Status
* **Potent hERG / QTc Prolongation Liability (`PMID:31362019`):** Whole-cell patch-clamp recordings at `37 °C` demonstrated potent inhibition of `IhERG` (`IC50 = 183 nM`) and native guinea-pig ventricular `IKr`. At `100 nM` and `1 μM`, sarizotan prolonged ventricular action potential duration (`APD90`) by `14.1 ± 3.3%` and `29.8 ± 3.1%`, respectively, and induced AP triangulation at concentrations relevant to clinical dosing.
* **Failed & Terminated Clinical Programs:** Evaluated across `5` registered trials—Parkinson's disease dyskinesia (`NCT00105521`, `NCT00105508` Phase 3; `NCT00314288` Phase 2; Merck discontinued after Phase 3 PADDY-1/PADDY-2 failed primary endpoints with observations of worsening parkinsonism in early trials), neuroleptic-induced tardive dyskinesia (`NCT00310661`, `TERMINATED`), and Rett syndrome (`NCT02790034`, Phase 2/3 STARS, `TERMINATED` in 2020 for lack of efficacy; contextualized in `PMID:39709426`, `PMID:39251501`, `PMID:40808408`).
* **Chemical & Commercial Status:** CAS `351862-32-3` (PubChem CID `6918388`; MW `348.4`; XLogP `4.1`; PSA `34.15 Å²`; QED `0.7433`). Unapproved, discontinued clinical candidate; **not** commercially available as an approved pharmaceutical or OTC supplement (research chemical only).

---

### 5. Conclusion
Despite novel in silico docking (`-10.553 kcal/mol`) and MD stability (`1.227 Å`) against `15-PGDH` (`UniProt:P15428`), sarizotan is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`) due to potent hERG channel blockade (`IC50 = 183 nM`, `APD90` prolongation at `100 nM`, `PMID:31362019`), single-digit nanomolar `5-HT1A`/`D2`/`D3`/`D4`/`5-HT3A` polypharmacology, and failed/terminated Phase 2/3 development without regulatory approval.