<!-- task_key=pk_cmax_audit:rock2_BROAD_03762 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Risdiplam (`rock2_BROAD_03762`)

**Candidate:** Risdiplam (`BROAD_03762`, Evrysdi, RO7034067) | **CAS:** `1825352-65-5` | **PubChem CID:** `118513932` | **ChEMBL:** `CHEMBL4297528` | **MW:** `401.5 g/mol` | **XLogP:** `0.5`
**Target:** Rho-associated protein kinase 2 (`ROCK2`) | **Docking Consensus:** `-10.469 kcal/mol` (`STABLE_BINDER`)
**Verdict:** **`PK_SAFETY_BLOCK`**

---

## 1. Human Dosing & Clinical Pharmacokinetics (FDA Label & Literature)

Per the FDA Prescribing Information for **EVRYSDI (risdiplam)** (`openFDA`) and clinical pharmacology reviews (e.g., PMID `41299848`; Sturm et al., 2019):

| PK Parameter | Verified Human Value | Source / Notes |
| :--- | :--- | :--- |
| **Clinical Oral Regimen** | **5 mg once daily (QD)** (patients ≥2 years & ≥20 kg, including adults); pediatric <20 kg weight-tiered (`0.15–0.25 mg/kg` QD) | FDA Label §2.1 (oral solution or tablet, with or without food) |
| **Oral Bioavailability (`%F`)** | **>80%** | Mass-balance & clinical pharmacology data (FDA label: only 14% unchanged in feces, 8% unchanged in urine after 18 mg; tablet bioequivalent to solution) |
| **Absorption (`Tmax`) & Food Effect** | `Tmax` **3.26–4.0 h** (fasted); delayed ≤1 h fed; no clinically relevant food effect | FDA Label §12.3 |
| **Plasma Protein Binding (`fu`)** | **11% unbound (`fu = 0.11`)** (predominantly bound to serum albumin; no α1-acid glycoprotein binding) | FDA Label §12.3 & `CHEMBL4297528` (`Fu = 0.11`) |
| **Steady-State Total `Cmax`** | **120 ng/mL** (**299 nM** / `0.299 µM`) in later-onset SMA (SUNFISH Part 2)<br>**194 ng/mL** (**483 nM** / `0.483 µM`) in infantile SMA (`0.2 mg/kg`, FIREFISH) | FDA / Health Canada prescribing data (`MW = 401.5 g/mol`); ~3-fold accumulation; steady state in 7–14 days |
| **Steady-State Unbound `Cmax,u`** | **~13.2 ng/mL** (**32.9 nM** / `0.033 µM`) at 120 ng/mL<br>**~21.3 ng/mL** (**53.2 nM** / `0.053 µM`) at 194 ng/mL | Calculated as `Cmax,total × 0.11` |
| **Terminal Half-Life (`t1/2`)** | **~50 hours** in healthy adults (range ~40–69 h) | FDA Label §12.3; supports QD dosing |
| **Metabolism & Elimination** | FMO1, FMO3 (primary) + CYP1A1, 2J2, 3A4, 3A7; parent = 83% of circulating drug-related material; `CL/F = 2.45 L/h` (31.3 kg patient) | FDA Label §12.3; avoid MATE substrate co-administration |
| **BBB / CNS Penetration** | **High passive permeability; non-P-gp (MDR1) substrate.** Total brain-to-plasma ratio **~1:1** in preclinical species; **CSF concentration directly mirrors unbound plasma (`~33–53 nM` at `Cmax`)** | Preclinical/translational PK (Poirier et al., 2018; FDA Label §12.1 CNS SMN elevation) |

---

## 2. Target Potency Comparison (`ROCK2`) & Translational Gap

* **On-Target vs. Predicted Target:** Risdiplam is an approved **SMN2 pre-mRNA splicing modifier** (not an ATP-competitive kinase inhibitor). In `CHEMBL4297528` (60 bioactivity records), **zero ROCK2 or protein kinase assays** are reported; its canonical *SMN2* splicing/cellular potency is `67–155 nM` (and hERG `KCNH2` `IC20 > 5 µM`).
* **Unbound Exposure vs. Plausible ROCK2 Potency:** At the adult chronic regimen (`5 mg QD`), unbound plasma and CSF `Cmax,u` is **~33 nM (`0.033 µM`)**. Even if the computational `-10.469 kcal/mol` (`STABLE_BINDER`) score translated to optimistic mid-nanomolar biochemical ROCK2 binding (e.g., 50–200 nM), intracellular ATP competition (1–5 mM) typically shifts cellular kinase `IC50` 3–10× higher (~150–1000+ nM), placing clinical `Cmax,u` (~33 nM) below meaningful target engagement—with **no safe margin for dose escalation**.

---

## 3. ClinicalTrials.gov Check (Aging / Age-Related Indications)

Querying ClinicalTrials.gov returned **5 trials**, **all restricted to Spinal Muscular Atrophy (SMA)**—**0 trials** in aging, longevity, sarcopenia, or ROCK2-mediated disorders:
* `NCT05115110` (Phase 2/3, COMPLETED): RO7204239 + risdiplam (`RO7034067`) in SMA.
* `NCT05808764` (Phase 2, COMPLETED): PK and safety of risdiplam in infants with SMA.
* `NCT07403214` (COMPLETED): Real-world DMT outcomes in SMA.
* `NCT06310421` (UNKNOWN): SMA neonatal screening program.
* `NCT05769465` (UNKNOWN): MAP THE SMA predictive response algorithm.
*(Additional SMA extension/safety cohorts identified on PubMed: JEWELFISH PMID `38733387`, FIREFISH 3-year OLE PMID `42385757`.)*

---

## 4. Safety & Repurposing Verdict: `PK_SAFETY_BLOCK`

While risdiplam is orally bioavailable (`%F > 80%`), CNS-penetrant, and approved for chronic use in fatal SMA, it faces a **clear safety block** for non-SMA chronic aging/geroprotective repurposing or dose escalation:
1. **In Vivo Clastogenicity:** Pronounced increase in bone marrow micronuclei in adult and juvenile rats (FDA Label §13.1).
2. **Carcinogenicity at Narrow Margin:** 2-year rat carcinogenicity positive (preputial gland squamous cell carcinomas; thyroid follicular adenomas/carcinomas); the **NOAEL (`1 mg/kg/day`) equals ~1× human MRHD (`5 mg/day`) AUC**.
3. **Male Reproductive Toxicity & Teratogenicity:** Seminiferous tubule degeneration/atrophy in rats (NOAEL **~1× human MRHD AUC**) and embryo-fetal toxicity requiring contraception.
4. **Off-Target Splicing Liability:** Documented alternative splicing of ***FOXM1*** (cell cycle) and ***MADD*** (apoptosis) (FDA Label §12.1), linked to preclinical epithelial/retinal/hematopoietic toxicities.

**Conclusion:** **`PK_SAFETY_BLOCK`** — Unbound exposure at `5 mg QD` (`~33 nM`) is unvalidated and likely sub-therapeutic for cellular ROCK2 inhibition, and genotoxicity/carcinogenicity/off-target splicing liabilities at `1×` human MRHD exposure preclude both dose escalation and chronic aging repurposing.