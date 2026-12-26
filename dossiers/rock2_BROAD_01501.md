# Primary Audit: Domperidone (`BROAD_01501`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict / Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Candidate:** Domperidone (`CHEMBL219916`, PubChem CID `3151`, CAS `57808-66-9`, MW `425.9 g/mol`, XLogP `3.9`, QED `0.5143`, Phase: Launched)
- **Rationale:** Although domperidone exhibits favorable in silico docking (`-10.465 kcal/mol`, novel scaffold with max Tanimoto `0.1932`) and MD stability (`STABLE_BINDER`, mean RMSD `2.158 Å`, interaction energy `-36.33 kcal/mol`), it is **unsafe for chronic geroprotective or repurposing use**. Domperidone is a potent **hERG** (`CHEMBL240`) potassium channel blocker (`IC50 = 57.54–162.18 nM`, `PMID: 15840939`) linked to QTc prolongation, Torsades de Pointes, ventricular arrhythmias, and sudden cardiac death—with elevated mortality risk specifically in **adults >60 years old** (`PMID: 20394569`, `PMID: 25712774`). It is **not FDA-approved** in the US and is restricted by the EMA PRAC to `<=30 mg/day` for a maximum of 1 week.

---

## 2. Structural Binding & PubMed Novelty
- **Computational Profile:** Consensus docking score `-10.465 kcal/mol` (`conf1: -10.394`, `conf2: -10.535`), `14` contacts (`1` polar) across residues `ALA102_A, ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A`. MD confirms `STABLE_BINDER` (`2.158 Å` RMSD, `-36.33 kcal/mol`).
- **ChEMBL Target Check:** `0` experimental bioactivity records exist for domperidone (`CHEMBL219916`) against `ROCK2` (`CHEMBL2973`).
- **PubMed Novelty:** Pre-fetched direct novelty query returned `[]`. Manual literature search identified one indirect phenotypic report (`PMID: 36273581`), in which domperidone modulated motility of nontransformed cells surrounding transformed cells via actin stress fibers regulated downstream by ROCK/myosin II signaling (compared alongside Y27632), without establishing direct biochemical inhibition of ROCK2.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Domperidone (`CHEMBL219916`) has nanomolar activity at primary and safety-critical off-targets:
- **Primary Target — Dopamine D2/D3 receptors:** `DRD2` (`CHEMBL339`) `IC50 = 2.5–13.6 nM`; `DRD3` (`CHEMBL234`/`CHEMBL3138`) `Ki = 3.5 nM`, `IC50 = 2.68 nM` (causing hyperprolactinemia/galactorrhea at clinical doses).
- **Cardiac Safety Off-Target — hERG (`CHEMBL240`):** `IC50 = 57.54 nM` (`pChEMBL 7.24`, consistent with `~57 nM` in `PMID: 15840939`) and `162–162.18 nM` (`pChEMBL 6.79`; `AC50 = 940 nM`) across multiple ChEMBL patch-clamp assays.
- **Adrenergic Off-Targets:** Alpha-1B (`CHEMBL315`, `Ki = 87 nM`), Alpha-1A (`CHEMBL319`, `Ki = 116 nM`), Alpha-2C (`CHEMBL1916`, `Ki = 147 nM`).

---

## 4. Human Oral Bioavailability, PK & Dose Realism
- **Oral Bioavailability (`%F`):** Poor (**~13%–17%**, commonly cited as **~15%**) due to extensive gut-wall and hepatic first-pass CYP3A4 metabolism plus intestinal P-gp (ABCB1) efflux (`PMID: 6363050`, `PMID: 21261775`).
- **Clinical Plasma Exposure (`Cmax`):** Following a standard single **10 mg** oral dose in fasting healthy adults, total plasma `Cmax` is **15–20 ng/mL** (`~35–47 nM`, `Tmax ~0.6–1.2 h`; `PMID: 6363050`), with ~2–3-fold accumulation upon repeated dosing.
- **Unbound Plasma `Cmax`:** Plasma protein binding is **91%–93%** (`fu ≈ 0.07–0.09`), yielding an **unbound `Cmax` of ~2.5–4.2 nM** after a single 10 mg dose (~5–12 nM with repeated 10–20 mg QID dosing).
- **PK/Safety Margin:** Even if domperidone possessed nanomolar ROCK2 potency, its narrow therapeutic window is bounded by potent **hERG** blockade (`IC50 = 57.54 nM`). Co-administration with CYP3A4 or P-gp inhibitors sharply elevates `Cmax` into the hERG-inhibitory range (`PMID: 21261775`). Formulation changes (e.g., sublingual/liposomal) to boost systemic exposure would directly worsen cardiac arrhythmia risk.

---

## 5. Regulatory Safety, Clinical Trials & Commercial Access
- **Regulatory Warnings:**
  - **US FDA:** **Not approved** for any indication due to serious risks of cardiac arrhythmias, cardiac arrest, and sudden death (available only under Expanded Access IND, e.g., `NCT02494687` for refractory gastroparesis).
  - **EMA PRAC (2014):** Restricted solely to nausea/vomiting, capped at **30 mg/day** for **<=1 week**, and contraindicated in cardiac disease, electrolyte imbalance, or concurrent CYP3A4/QT-prolonging drugs, specifically highlighting higher risk in **adults >60 years**.
- **Clinical Trials Context:** Sampled trials (`NCT02494687`, `NCT00284024`, `NCT06590805`, `NCT01355276`, `NCT07720323`) reflect gastroparesis expanded access and lactation/GI indications, with zero aging or ROCK2 trials.
- **CAS & Availability:** CAS **`57808-66-9`** is commercially available as a generic/chemical reagent and as a prescription antiemetic outside the US (shifted largely from OTC to Rx in the EU post-2014 PRAC restrictions; unavailable OTC or via standard Rx in the US).
- **Final Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** — unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging trials due to hERG-mediated arrhythmia/sudden cardiac death liability in older adults.