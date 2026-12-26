<!-- task_key=pk_cmax_audit:maob_BROAD_03031 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: Niraparib (`maob_BROAD_03031`) -> MAO-B

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** Niraparib (Zejula; MK-4827) | **PubChem CID:** `24958200` | **CAS:** `1038915-60-4` | **MW:** `320.4 g/mol` | **XLogP:** `2.2`  
**Target:** Monoamine oxidase B (MAO-B) | **Consensus Docking:** `-11.349 kcal/mol` | **MD Verdict:** `STABLE_BINDER`

---

## 1. Human Clinical Dosing & Oral Pharmacokinetics (FDA Label)

* **Approved Regimen:** Oral **200 mg QD** (weight <77 kg or baseline platelets <150,000/µL) or **300 mg QD** (weight ≥77 kg and platelets ≥150,000/µL) for oncology maintenance.
* **Oral Bioavailability (`%F`):** **~73%** absolute oral bioavailability; `Tmax` ~3 h (high-fat meal has no clinically significant effect).
* **Plasma Protein Binding & `fu`:** **83.0%** bound (primarily serum albumin) → unbound fraction **`fu = 0.17`**.
* **Terminal Half-Life & Accumulation:** `t1/2` = **36 hours** (36–48+ h across studies); linear, dose-proportional PK (30–400 mg/day) with **~2-fold accumulation** at steady state (`Vd/F` ≈ 1,074–1,220 L; `CL/F` ≈ 16.2 L/h).
* **Peak Plasma `Cmax` Calculations (MW = `320.4 g/mol`):**
  * **Single 300 mg dose (FDA label):** Total `Cmax` = **804 (±403) ng/mL** = **2,509 nM** (2.51 µM) → Unbound `Cmax,u` = **427 nM** (0.43 µM).
  * **Steady-State 300 mg QD (~2× accumulation):** Est. Total `Cmax,ss` ≈ **1,608 ng/mL** (**5,019 nM**) → Unbound `Cmax,ss,u` ≈ **853 nM** (0.85 µM).
  * **Steady-State 200 mg QD (dose-proportional):** Est. Total `Cmax,ss` ≈ **1,072 ng/mL** (**3,346 nM**) → Unbound `Cmax,ss,u` ≈ **569 nM** (0.57 µM).

---

## 2. CNS / Blood-Brain Barrier (BBB) Penetration

* Unlike first-generation PARP inhibitors (e.g., olaparib, brain/plasma AUC ~0.03), niraparib shows substantial CNS penetration:
  * **Preclinical Brain/Plasma (`Kp`):** Brain-to-plasma AUC ratio **~0.30 (30%)** with uniform brain parenchymal distribution and higher unbound partition (`Kp,uu`) than olaparib/rucaparib.
  * **Primate CSF:** Mean CSF-to-plasma AUC ratio **~18%** in rhesus macaques (CSF `Cmax` up to ~30% of plasma).
  * **Human CNS Trials:** Direct human plasma/CSF/brain tumor LC-MS/MS bioanalysis in CNS malignancy trials (e.g., `NCT05076513`, `NCT04992013`) confirms CNS penetration.

---

## 3. Exposure vs. MAO-B Potency & Off-Target Selectivity

* **Experimental MAO-B Potency (FDA Secondary Pharmacology Review):** Niraparib is a known off-target inhibitor of human **MAO-B with `IC50 = 751 nM`**.
* **Exposure Margin:** Steady-state unbound plasma `Cmax,ss,u` (~569–853 nM) reaches **~0.76–1.14×** the experimental MAO-B `IC50` (751 nM), while docking (`-11.349 kcal/mol`, `STABLE_BINDER`) overpredicts affinity relative to the 751 nM biochemical potency. Even accounting for ~18–30% CNS partitioning, brain free concentrations (`Cmax,brain,u`) would sit below or near threshold (~100–250 nM assuming `Kp,uu` ~0.2–0.3) unless pushed to oncology doses.
* **Selectivity Liability:** In the same FDA panel, niraparib inhibits monoamine transporters **15× to 2× more potently than MAO-B**:
  * **DAT:** `IC50 = 51 nM`
  * **NET:** `IC50 = 239 nM`
  * **SERT:** `IC50 = 363 nM`
  * **MAO-B:** `IC50 = 751 nM`
* **Primary Target Liability:** Clinical exposures are driven by potent nanomolar PARP1/2 inhibition and DNA trapping.

---

## 4. ClinicalTrials.gov & Safety Block Assessment

* **Aging / Neurodegenerative Trials:** **None identified.** Pre-fetched ClinicalTrials.gov records (`n = 5` sampled: `NCT03871816`, `NCT03709316`, `NCT01110603`, `NCT04326023`, `NCT07783022`) are exclusively oncology/safety studies (ovarian, prostate, solid tumors, and PARP-inhibitor–related secondary leukemia).
* **Disqualifying Safety Liabilities (`PK_SAFETY_BLOCK`):**
  1. **MDS/AML:** Fatal myelodysplastic syndrome / acute myeloid leukemia is a major FDA Warning & Precaution (directly studied in `NCT04326023`, *MyeloRIB*).
  2. **Severe Myelosuppression:** High-grade thrombocytopenia, anemia, neutropenia, and pancytopenia requiring weekly CBC monitoring in month 1 and frequent dose reductions/interruptions.
  3. **Cardiovascular Toxicity:** Hypertension, hypertensive crisis, and tachycardia linked to potent DAT/NET/SERT blockade (`IC50` 51–363 nM), requiring regular BP/HR monitoring.

**Conclusion:** Although niraparib has high oral bioavailability (`~73%`), long half-life (`36 h`), meaningful BBB penetration, and steady-state unbound plasma exposure (`~569–853 nM`) near its experimental MAO-B `IC50` (`751 nM`), **chronic non-oncology/aging repurposing is strictly blocked (`PK_SAFETY_BLOCK`)** by PARP1/2-mediated myelosuppression and MDS/AML risk as well as 2–15× more potent off-target DAT/NET/SERT cardiovascular toxicity.