# Primary Scientific Audit: Niraparib (`BROAD_03031`) vs. Monoamine Oxidase B (`MAO-B`)

## 1. Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging protocols).
- **Rationale:** Despite favorable *in silico* docking (`-11.349 kcal/mol`) and MD stability (`STABLE_BINDER`, RMSD `1.67 Å`, interaction `-37.9 kcal/mol`) against MAO-B (`CHEMBL2039`, UniProt `P27338`), **niraparib** (`CHEMBL1094636`, CAS `1038915-60-4`) is a launched cytotoxic/genotoxic anticancer **PARP1/PARP2 inhibitor** (Zejula). FDA secondary pharmacology already measured weak off-target MAO-B inhibition (`IC50 ≈ 751 nM`), which is **~235–375-fold weaker** than primary PARP1/2 inhibition (`IC50 = 2.0–3.2 nM`) and weaker than off-target monoamine transporter inhibition (DAT/NET/SERT). Clinically, niraparib causes severe myelosuppression and fatal secondary MDS/AML.

---

## 2. PubMed Novelty & Target Selectivity Profile
- **Prior Evidence for MAO-B:** Direct clinical literature for niraparib as a MAO-B-directed neuroprotective/aging agent is absent in PubMed (`pubmed_novelty: []`), and there is no peer-reviewed evidence supporting MAO-B repurposing. However, **FDA regulatory nonclinical pharmacology profiling** for Zejula already identified MAO-B as a known secondary off-target (`IC50 ≈ 751 nM`), alongside stronger off-target transporter blockade:
  - **DAT (Dopamine transporter):** `IC50 ≈ 51–63 nM`
  - **NET (Norepinephrine transporter):** `IC50 ≈ 192–239 nM`
  - **SERT (Serotonin transporter):** `IC50 ≈ 363 nM`
  - **MAO-B (`CHEMBL2039` / `P27338`):** `IC50 ≈ 751 nM`
- **Primary On-Target Potency (ChEMBL `CHEMBL1094636`):**
  - **PARP1 (`CHEMBL3105`):** `IC50 = 2.0–3.2 nM` (`CHEMBL1157008`, `CHEMBL3425485`)
  - **PARP2 (`CHEMBL5366`):** `IC50 = 2.1 nM` (`CHEMBL1157008`)
  - **PARP1/2/3 cellular `EC50`:** `4.0 nM` (`CHEMBL3390820`)
  - **Cellular Cytotoxicity (`CC50`):** `18–90 nM` in sensitive/BRCA-deficient lines (`CHEMBL3879801`, `CAPAN-1`) and `33–34 nM` in HeLa (`CHEMBL399`).
- **Selectivity Liability:** Achieving MAO-B engagement (`~751 nM`) would massively oversaturate PARP1/2 (`~250–375×` above `IC50`) and inhibit DAT/NET/SERT (`2–15×` above `IC50`), making selective MAO-B modulation pharmacologically impossible.

---

## 3. Oral Bioavailability, Human PK & Dose Realism
- **Physicochemical & ADME Properties:** PubChem `CID 24958200`, MW `320.4 g/mol`, `XLogP = 2.2`, `QED = 0.7789`.
- **Oral Bioavailability (`%F`) & Metabolism:** High human oral bioavailability **`%F ≈ 73%`** per FDA prescribing information (consistent with preclinical rat `%F = 65%` and dog `%F = 57%`, `CHEMBL3425485`; population PK analyzed in `PMID:42153442`). Primarily metabolized via carboxylesterase-mediated amide hydrolysis and subsequent glucuronidation/conjugation rather than extensive CYP first-pass oxidation, with a long human elimination half-life (`t1/2 ≈ 36.4 h`, `CHEMBL3352686`) and high volume of distribution (`Vd/F ≈ 1,074–1,220 L`). Food does not meaningfully alter overall systemic exposure. No specialized delivery system (liposomal/sublingual) is needed for absorption—and none can overcome its off-target toxicity.
- **Unbound Plasma `Cmax` vs. Target Affinity:**
  - At the standard oncology maximum tolerated dose (`MTD = 300 mg/day`, `CHEMBL3352686`), FDA label single-dose total `Cmax` is `~804 ng/mL` (`~2,509 nM`; ChEMBL reports `Cmax = 2,000 nM` at `300 mg/day`, `CHEMBL3352686`).
  - Human plasma protein binding is **`83%`** (`fu ≈ 0.17`; ChEMBL `CHEMBL613424` `Fu = 0.16`).
  - Resulting **unbound plasma `Cmax` is `~320–426 nM` (`0.32–0.43 uM`)**, which remains **below** the measured MAO-B `IC50` (`~751 nM`) even at the toxic oncology MTD, while already exceeding PARP1/2 `IC50` (`2.0–3.2 nM`) by `>100-fold` and DAT/NET `IC50` (`51–239 nM`).

---

## 4. Clinical Safety & Toxicology Assessment
- **Severe Hematologic Toxicity:** In Phase 3 maintenance therapy (e.g., PRIMA), Grade ≥3 **thrombocytopenia** occurred in **~39%** of patients alongside anemia, neutropenia, and pancytopenia, requiring weekly CBC monitoring initially and frequent dose interruptions/discontinuations (`PMID:43083921`).
- **Secondary Malignancies (MDS/AML):** FDA labeling warns of fatal **Myelodysplastic Syndrome (MDS) and Acute Myeloid Leukemia (AML)** (investigated in `NCT04326023` and post-authorization safety study `PMID:42159951`).
- **Cardiovascular & Reproductive Liabilities:** Off-target DAT/NET inhibition (`IC50 = 51–239 nM`) correlates with clinical **hypertension, hypertensive crisis, and tachycardia**. As a PARP1/2 DNA-repair inhibitor, niraparib is also clastogenic/genotoxic and embryo-fetal lethal.

---

## 5. Chemical Identity & Commercial / OTC Availability
- **CAS Number:** `1038915-60-4` (niraparib free base; tosylate monohydrate `CHEMBL3989922`).
- **Regulatory & Market Status:** Prescription-only (Rx) oncology medication (**Zejula**, launched). **Not available OTC** and not a low-cost generic supplement; commercial research-grade material exists for laboratory assays only.