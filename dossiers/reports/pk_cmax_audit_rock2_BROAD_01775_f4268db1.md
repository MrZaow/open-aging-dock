<!-- task_key=pk_cmax_audit:rock2_BROAD_01775 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Fenoverine (`rock2_BROAD_01775`)

- **Candidate**: Fenoverine (`BROAD_01775`, `CHEMBL1512949`, PubChem CID `72098`, CAS `37561-27-6`, ATC `A03AX05`)
- **Target**: Rho-associated protein kinase 2 (`ROCK2`)
- **In Silico Pre-screen**: Consensus docking `-10.024 kcal/mol` (`STABLE_BINDER`); MW `459.6 g/mol`, `XLogP 4.2`, 4 rotatable bonds
- **Final Verdict**: **`PK_SAFETY_BLOCK`**

---

## 1. Dosing Regimen, Regulatory Status & Oral Bioavailability (`%F`)

- **Typical Adult Oral Dose**: **100 mg three times daily (TID)** (300 mg/day) or **200 mg twice daily (BID)** (400 mg/day), administered with food to improve GI tolerance and absorption; standard immediate-release duration is capped at **≤6 weeks** (MIMS; `NCT01507922`; PMIDs `24262593`, `3516580`). In elderly patients, dosing is capped at 100 mg TID with explicit caution (patients >60 years).
- **Regulatory Status**: **Not FDA-approved** in the United States. Historically marketed in Europe (e.g., *Spasmopriv* in France) and Asia (*Fexadin* in South Korea), but **withdrawn/suspended in France and other European jurisdictions** due to severe myotoxicity/rhabdomyolysis.
- **Oral Bioavailability (`%F`)**: Absolute human `%F` is **not disclosed** in public regulatory labels or PubMed PK abstracts. Fenoverine is described as well absorbed orally (clinical onset 30–60 min) with **extensive hepatic first-pass/systemic metabolism**, an apparent volume of distribution (`Vd/F`) of **4,789 L**, and apparent clearance (`CL/F`) of **67 L/h**.

---

## 2. Human PK (`Cmax`, `fu`, `t1/2`) & BBB Penetration

| Parameter | Value / Estimate | Notes & Evidence |
| :--- | :--- | :--- |
| **Total `Cmax`** | **308 ng/mL (`670 nM` / `0.670 µM`)** | Reported at a 300 mg oral dose (`Tmax ≈ 0.76 h`); linear scaling to 100 mg yields ~**103 ng/mL (`223 nM`)**. Consistent with validated human plasma HPLC range (10–1,000 ng/mL, PMID `1619577`). |
| **Plasma Protein Binding (`fu`)** | **High PPB** (`fu` not numerically published) | Qualitative high protein binding; given `XLogP = 4.2` and phenothiazine scaffold, plausible `fu ≈ 0.01–0.05` (conservatively `<0.10`). |
| **Estimated Unbound `Cmax`** | **~6.7–33.5 nM** (300 mg) / **~2.2–11.2 nM** (100 mg) | Derived from `670 nM` / `223 nM` total `Cmax` assuming `fu = 0.01–0.05` (`<67 nM` at 300 mg even if `fu = 0.10`). |
| **Half-life (`t1/2`)** | **4–7 h** (effective); **0.87 h** (dist.) / **49.5 h** (terminal) | Clinical literature cites 4–7 h supporting TID dosing; PK summary reports a prolonged 49.5 h terminal phase reflecting extensive tissue sequestration (`Vd/F = 4,789 L`). |
| **BBB Penetration** | **Uncharacterized / Peripheral GI focus** | Acts peripherally on visceral smooth muscle; no human CSF or brain-to-plasma `Kp,uu` measurements are available. |

---

## 3. Target Potency vs. Unbound `Cmax` & ClinicalTrials.gov Check

- **ROCK2 Potency Gap**: ChEMBL (`CHEMBL1512949`) contains **28 bioactivity entries** for fenoverine and **zero ROCK2 or ROCK1 binding/inhibition measurements**. Recorded ChEMBL off-target hits are exclusively weak micromolar HTS values (`1,584.9 nM` for EHMT2; `12.8–56.2 µM` for PMP22, TDP1, ffp, Geminin, USP1). Its primary mechanism—inhibition of smooth muscle Ca2+ channel currents—has `IC50` values of **1.9–7.5 µM** (PMID `1786520`; ~0.3–1.5 µM for inactivated channels). Without sub-10 nM ROCK2 validation, estimated unbound plasma `Cmax` (**~2–34 nM**) is **1–3 orders of magnitude below** known micromolar pharmacological concentrations.
- **ClinicalTrials.gov**: Only **1 study** is registered: **`NCT01507922`** (Phase 4, completed, n=186, Bukwang Pharmaceutical; fenoverine 100 mg TID vs. trimebutine 150 mg TID × 8 weeks in **Irritable Bowel Syndrome**). **Zero trials** evaluate aging, frailty, fibrosis, or age-related indications.

---

## 4. Safety Block Rationale (`PK_SAFETY_BLOCK`)

Chronic repurposing of fenoverine in an aging population is blocked by severe, well-documented **skeletal muscle and hepatic/renal toxicity**:
1. **Acute Rhabdomyolysis & Mortality**: In a 15-year South Korean cohort (n=8,257; PMID `32334639`), fenoverine-associated rhabdomyolysis occurred in **0.27%** overall and **2.03%** (19/936) in patients with liver cirrhosis (`p < 0.001`), progressing to acute renal failure (ARF) in 7 patients and **death in 4 patients**. Additional fatal and ARF-complicated cases are reported (PMIDs `7576832`, `1412146`, `1789536`).
2. **Toxicity in Older Adults & Short Exposure**: Acute rhabdomyolysis with proximal muscle weakness and elevated CK occurred after only **4 days** of therapy in a **77-year-old** patient without liver disease (PMID `16252617`).
3. **Contraindications & Drug Interactions**: Contraindicated in chronic liver disease, renal insufficiency, and underlying myopathies (linked to mitochondrial/lipid storage myopathies and malignant hyperthermia susceptibility, PMID `8906430`), with heightened risk alongside fibrates/lipid-lowering drugs (PMID `7576832`) and transient left-bundle-branch block noted clinically.
4. **Regulatory Ceiling**: Market withdrawals/suspensions in Europe, lack of FDA approval, 6-week IR duration cap, and elderly precautions preclude chronic geroprotective dosing.