<!-- task_key=deep_red_team:ephx2_CHEMBL3989867:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

## Red-Team Executive Verdict: `PATENT_BLOCK`
**Candidate:** `BICTEGRAVIR SODIUM` (`CHEMBL3989867`, parent `CHEMBL3989866`; PubChem CID `102593990`; CAS `1807988-02-8`)  
**Target:** Soluble epoxide hydrolase (`EPHX2` / `sEH`, `CHEMBL2409`)  
**Computational Signal:** Consensus `-11.281 kcal/mol`, MD `STABLE_BINDER` (prior reports: 1, Round 2)

Bictegravir sodium is a **hard Freedom-to-Operate (`PATENT_BLOCK`)** and a high-risk translational candidate for `EPHX2` repurposing. Although in silico docking/MD stability is strong and nonclinical genotoxicity/hERG profiles are clean, commercial repurposing is blocked by Gilead's Orange Book patent/settlement exclusivity until **2033 (EU) / April 2036 (US)**, **no single-agent approved drug or generic exists**, and there is **zero experimental evidence** of `EPHX2` inhibition across bictegravir or any close ChEMBL analog.

---

## 1. Patent / Freedom-to-Operate (FTO) & PubMed Novelty
- **Hard Composition-of-Matter & Settlement Block:** Bictegravir is a brand-only Gilead HIV-1 integrase strand transfer inhibitor (INSTI) marketed exclusively as the triple fixed-dose combination **Biktarvy** (bictegravir 50 mg / emtricitabine [FTC] 200 mg / tenofovir alafenamide [TAF] 25 mg). FDA Orange Book patents run from August 2032 (Feb 2033 with pediatric exclusivity) through **November 8, 2036**, and Gilead litigation settlements with generic challengers (Lupin, Cipla, Laurus Labs) block US generic entry before **April 1, 2036**. European patent/data exclusivity extends to **2033**.
- **Third-Party IP:** Gilead settled ViiV Healthcare/GSK integrase-inhibitor claims (`US 8,129,385`, expiring October 5, 2027) via a global license/covenant-not-to-sue covering Biktarvy. However, generic/repurposing sponsors have **no FTO** for bictegravir API commercialization without a Gilead license.
- **PubMed / Literature Novelty:** Zero experimental prior art links bictegravir to `EPHX2` / sEH inhibition (`pubmed_novelty: []`; EuropePMC `"bictegravir" AND ("EPHX2" OR "epoxide hydrolase")` returned 3 non-mechanistic hits such as `PMID:42366600` and `PMID:39309052`, none showing sEH binding or inhibition). Method-of-use is therefore unvalidated/novel, but cannot overcome the dominant composition-of-matter FTO block.

---

## 2. ChEMBL Potency, Close-Analog Selectivity (`>= 0.70` Tanimoto) & Off-Targets
- **Zero Target Validation (`CHEMBL2409`):** `CHEMBL3989867` (salt) has `0` ChEMBL bioactivity records; parent `CHEMBL3989866` (`BICTEGRAVIR`, `max_phase: 4.0`) has `26` ChEMBL activity records with **0 records on `CHEMBL2409` (`EPHX2`)**.
- **Close-Analog Sweep (`>= 0.70` Tanimoto):** Among `14` ChEMBL structures with Tanimoto similarity `>= 70%` (including `CHEMBL6000266`, `CHEMBL5962549`, `CHEMBL6066002`, `CHEMBL5819083`, `CHEMBL5761245`, `CHEMBL5870848`, `CHEMBL6056512`, `CHEMBL6028654`, `CHEMBL5995971`, `CHEMBL5932213`, `CHEMBL5792941`), **0/14** show any `CHEMBL2409` activity. Nearly all close analogs were profiled solely for renal transporter `SLC22A2` (OCT2) inhibition (`IC50 = 42–2823 nM`).
- **Primary & Secondary Target Liabilities:**
  - **HIV-1 Integrase (`CHEMBL3471`):** `IC50 = 7.5 nM` (`pChEMBL = 8.12`), antiviral `EC50 = 1.0–1.9 nM` (`CHEMBL378`). Any systemic exposure sufficient for off-target `EPHX2` engagement maximally saturates the primary antiretroviral INSTI pharmacophore.
  - **Renal OCT2 (`CHEMBL1743122`, `SLC22A2`):** `IC50 = 487 nM` (`pChEMBL = 6.31`), driving the clinical ~`+0.1 mg/dL` serum creatinine bump observed in the FDA label (75 mg QD × 14 d) without true GFR loss.
  - **NR1I2 / PXR (`CHEMBL3401`):** Weak/partial `Emax = 18.0%`.

---

## 3. Clinical PK, Oral Bioavailability & Unbound Exposure Realism
- **Absorption & Bioavailability (`%F`):** On the FDA Biktarvy label, bictegravir 50 mg PO QD achieves $T_{max} = 2.0\text{–}4.0\text{ h}$ with minimal food effect (high-fat meal AUC ratio `1.24`, $C_{max}$ ratio `1.13`). While absolute human IV bioavailability is not reported on the FDA label, human/nonclinical pharmacology indicates good oral absorption (~60–70% estimated; ChEMBL preclinical `F = 28–50%`, aqueous solubility `119,000 µg/mL` as salt). No phytosome/liposomal delivery reformulation is required for oral absorption.
- **First-Pass & Hepatic Clearance:** Eliminated primarily via hepatic metabolism through **CYP3A4** and **UGT1A1** in roughly equal proportions (`60.3%` fecal, `35%` urinary `[14C]` recovery; median $t_{1/2} = 17.3\text{ h}$, IQR `14.8–20.7 h`). Dual strong CYP3A/UGT1A1 inducers (e.g., rifampin, St. John's wort) are contraindicated.
- **Total vs. Unbound Clinical $C_{max}$:** At the approved 50 mg QD dose (FDA label Table 5), steady-state mean $C_{max} = 6.15\,\mu\text{g/mL}$ (~`13.7 µM` free acid, MW ~`449.4` g/mol; salt MW `471.4`), $AUC_\tau = 102\,\mu\text{g}\cdot\text{h/mL}$, and $C_{trough} = 2.61\,\mu\text{g/mL}$ (~`5.8 µM`). However, plasma protein binding is **`> 99%`** (ChEMBL `Fu = 0.003`; literature ~0.25%), yielding an **unbound steady-state $C_{max,u} \approx 34\text{–}41\text{ nM}$** and **$C_{trough,u} \approx 14\text{–}17\text{ nM}$**. Although `-11.281 kcal/mol` predicts low-nanomolar affinity, docking scores are uncalibrated; any biochemical $IC_{50} > 100\text{ nM}$ on `EPHX2` would fail to achieve meaningful target coverage at clinical free concentrations.

---

## 4. Safety, Toxicity Flags & Regimen Classification
- **AMES / Genotoxicity / Carcinogenicity:** Clean on FDA label — **negative** in Ames bacterial reverse mutation, mouse lymphoma, and rat micronucleus assays; non-carcinogenic in 6-month rasH2 mice and 2-year rats (up to 31× human AUC).
- **hERG / QT Liability:** Clean — nonclinical hERG inhibition $\le 10\%$ up to `7.1 µM` (>170× $C_{max,u}$); thorough QT study (`n=48`, 1.5× and 6× dose) showed **no QT/QTc or PR prolongation**.
- **DILI & Boxed Warning:** No ChEMBL `drug_warnings` and low intrinsic hepatotoxicity for bictegravir alone, **but Biktarvy carries an FDA Boxed Warning** for severe acute post-treatment exacerbation of **Hepatitis B (HBV)** due to its mandatory co-formulated FTC/TAF components.
- **Regimen Classification:** **Cannot be classified as a practical `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` repurposing agent** in clinical practice because **monotherapy bictegravir is unapproved and unavailable**; dosing Biktarvy exposes non-HIV aging patients to systemic FTC + TAF nucleoside/nucleotide analogs and HBV-rebound risk. (If evaluated purely as a chemical probe in vitro/preclinically, bictegravir itself lacks cytotoxic/hERG/AMES flags.)

---

## 5. Lab & OTC Access + Recommended Counter-Screens
- **Commercial / OTC Access:** **Not OTC and not a cheap generic.** Available strictly as research-grade reagent (`CAS 1807988-02-8`) from **MedChemExpress (`HY-17605A`)**, **Selleckchem (`E0161`)**, **Cayman Chemical (`37488`)**, and Sigma-Aldrich marketplace partners.
- **Required Validation & Counter-Screens (research-only):**
  1. Biochemical human recombinant `EPHX2` (`sEH`) hydrolase $IC_{50}$ (e.g., PHOME/t-DPPO substrate assay) and phosphatase-domain check.
  2. Counter-screen against **HIV-1 integrase** (`IC50 = 7.5 nM`) and **human `SLC22A2`/OCT2** (`IC50 = 487 nM`) to confirm whether any sEH SAR can be decoupled from the metal-chelating INSTI diketo/hydroxypyridinone core.
  3. **Discontinue clinical/translational advancement** unless a patent-free scaffold-hop analog without INSTI/OCT2 activity is designed.