<!-- task_key=pk_cmax_audit:rock2_BROAD_00167 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Acalabrutinib (`rock2_BROAD_00167`)

## 1. Executive Verdict: `PK_LOW_EXPOSURE`
Acalabrutinib (`BROAD_00167`; CID `71226662`; CAS `1420477-60-6`; `CHEMBL3707348`; MW `465.5` g/mol) fails human PK target engagement for **Rho-associated protein kinase 2 (`ROCK2`, UniProt `O75116`)**. At the approved clinical dose (`100 mg` BID), steady-state unbound plasma `Cmax` is **`30.2 nM`** (`0.0302 µM`), whereas experimental kinome profiling (`CHEMBL5685388` / PubChem AID `2172616`, PMID `27903679`) demonstrates **`100.0%` remaining human ROCK2 activity at `1,000 nM` (`1 µM`)**—meaning zero measurable inhibition at **`33×` the human unbound `Cmax`**. Furthermore, poor BBB penetration and FDA oncology safety warnings preclude dose escalation or chronic geroprotective repurposing.

---

## 2. Human Oral Dosing & FDA Label PK Parameters (Calquence)
From the FDA prescribing information for **Calquence (acalabrutinib)**:

| Parameter | Value (Acalabrutinib) | Active Metabolite (`ACP-5862`) |
| :--- | :--- | :--- |
| **Clinical Regimen** | `100 mg` oral twice daily (BID) | Formed via CYP3A metabolism |
| **Absolute Bioavailability (`%F`)** | **`25%`** (geometric mean) | — |
| **Time to Peak (`Tmax`)** | `0.5 h` (range `0.2–3.0 h`) | `0.75 h` |
| **Food Effect (High-Fat Meal)** | `Cmax` decreased `54%`; `Tmax` delayed `1–2 h`; AUC unchanged | — |
| **Steady-State Total `Cmax`** | **`563 ng/mL`** (`29%` CV) = **`1,209.5 nM`** (`1.21 µM`) | `451 ng/mL` (`52%` CV) |
| **Plasma Protein Binding (`fu`)** | `97.5%` bound (**`fu = 0.025`**) | `98.6%` bound (`fu = 0.014`) |
| **Steady-State Unbound `Cmax`** | **`30.2 nM`** (`0.0302 µM`) | ~`13.1 nM` (est.) |
| **Terminal Half-Life (`t1/2`)** | **`1.4 h`** (`50%` CV) | `6.4 h` (`37%` CV) |

### CNS / Blood-Brain Barrier (BBB) Penetration
* **Efflux Liability:** Acalabrutinib is a **P-glycoprotein (P-gp)** substrate at the BBB; rat radiolabeled biodistribution studies show brain-to-plasma ratios of only **`~3–4%`**.
* **Human CSF Data:** In CNS lymphoma clinical correlative studies (`100 mg` BID), median CSF levels are low (`~2.7–4.6 ng/dL`, overall `1.5–10.6 ng/dL`, i.e., `<0.25 nM`), with `ACP-5862` median CSF levels around `~7.06 ng/dL`. Central `ROCK2` exposure is therefore negligible.

---

## 3. Target Potency vs. Unbound Human Exposure (`ROCK2`)
* **On-Target (`BTK`):** Acalabrutinib is a selective covalent inhibitor of Bruton's tyrosine kinase (`BTK` Cys481) with biochemical `IC50 ~3 nM`, which is comfortably covered (`~10×`) by its `30.2 nM` unbound `Cmax` despite the short `1.4 h` half-life (owing to irreversible covalent occupancy).
* **Candidate Target (`ROCK2`):** `ROCK2` lacks the homologous targetable cysteine and is not inhibited by acalabrutinib:
  * **Computational:** Consensus docking `-10.034 kcal/mol` (`MARGINAL_BINDER`).
  * **Experimental (`CHEMBL5685388` / PubChem AID `2172616`, PMID `27903679`):** ATP-competition binding assay against human `ROCK2` (`O75116`) at **`1,000 nM` (`1 µM`)** yielded **`100.0%` remaining activity** (`0%` inhibition).
  * **Exposure Margin:** Human unbound `Cmax` (`30.2 nM`) is **`>33-fold` below** a concentration (`1,000 nM`) that already exhibits zero `ROCK2` binding/inhibition (`IC50 >> 1 µM`).

---

## 4. ClinicalTrials.gov & Safety Considerations
* **Clinical Trial Landscape:** Registered trials are overwhelmingly hematologic oncology studies (`NCT02112526`, `NCT05057494`, `NCT05517265`), including elderly/frail oncology cohorts (`NCT04963946`, `NCT05952024`, `NCT05214183`). Exploratory inflammatory (CRP, IL-6, IL-17, TNF-α) and cardiac fibrosis (PICP, galectin-3, TGF-β1, MMPs) biomarkers are monitored as safety/cardiac endpoints in `NCT06757647` (CLL). Non-oncology trials include acute COVID-19 hyperinflammation (`NCT04380688`, `NCT04346199` completed; `NCT04497948` terminated) and dermatologic biomarker profiling (`NCT07021495`). No trials evaluate acalabrutinib for primary aging or longevity indications.
* **Safety Warnings (FDA Label & Pharmacovigilance):** FDA Warnings and Precautions include **major hemorrhage** (intracranial/GI), **serious/opportunistic infections** (including PML and HBV reactivation), **Grade 3–4 cytopenias**, **second primary malignancies** (skin and solid tumors), **cardiac arrhythmias** (atrial fibrillation/flutter, ventricular arrhythmias), and **hepatotoxicity/DILI** (see also popPK/AE reports: PMID `43045861`, PMID `43088189`, PMID `43128397`). These risks prohibit dose escalation and make chronic healthy-aging use clinically unacceptable.

---

## 5. Conclusion
Acalabrutinib cannot achieve `ROCK2` engagement at human therapeutic exposure (`30.2 nM` unbound `Cmax` vs. `0%` inhibition at `1,000 nM` in `CHEMBL5685388`), has minimal BBB penetration (`~3–4%` brain/plasma), and carries significant immunosuppressive, bleeding, and cardiac toxicities. Verdict: **`PK_LOW_EXPOSURE`**.