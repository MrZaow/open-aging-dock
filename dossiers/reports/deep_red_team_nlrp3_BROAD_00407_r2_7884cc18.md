<!-- task_key=deep_red_team:nlrp3_BROAD_00407:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: Aprepitant (`nlrp3_BROAD_00407`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `DOWNGRADE_RISK` | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` | **Drug:** Aprepitant (`CHEMBL1471`, PubChem CID `135413536`, CAS `170729-80-3` / `321125-94-4`, MW `534.4`, XLogP `4.2`)

Although aprepitant is an FDA-approved generic drug with clean hERG/Ames profiles and stable docking (`-9.726 kcal/mol`, `STABLE_BINDER`), it faces **three major translational liabilities** that preclude `CONFIRMED` status without biochemical target deconvolution:
1. **Extreme primary-target selectivity mismatch** (`0.09–0.1 nM` at NK-1R `CHEMBL249` vs. putative µM-range NLRP3 binding) and prior literature showing indirect NLRP3/IL-1β suppression via NK-1R (**PMID `41254086`**).
2. **Tight unbound exposure ceiling** (`~130–150 nM` free `Cmax` at 80–125 mg due to `>95%` plasma protein binding).
3. **CYP3A4 inhibition/induction DDI liability** (`IC50 = 46.0 nM` at `CHEMBL340`), restricting clinical viability to intermittent pulse dosing.

---

### 1. Patent / Freedom-to-Operate (FTO) & PubMed Novelty
- **Composition-of-Matter & Generic FTO:** Core Merck patents on oral aprepitant (Emend) have expired; FDA-approved generics (40, 80, 125 mg capsules) and IV prodrug fosaprepitant (`CHEMBL1201782` / `CHEMBL1199324`) are marketed. **No composition-of-matter patent block.**
- **PubMed Novelty / Prior Art:** Not novel as an NLRP3-pathway modulator. **PMID `41254086`** (*Sci Rep*, 2025 Nov 18) already reports that aprepitant alleviates acute lung injury in rat hepatic ischemia-reperfusion via the **NLRP3/IL-1β signaling pathway**. Prior art broadly linking NK-1R antagonists to ROS/NF-κB/NLRP3 downregulation narrows second-medical-use patentability unless direct allosteric NLRP3 binding or a novel regimen/formulation is established.
- **Clinical Trials Context:** 5 sampled ClinicalTrials.gov entries (e.g., `NCT00956215`, `NCT03683225`, `NCT03219710`, `NCT06462287`, `NCT01275664`) reflect antiemetic (CINV/PONV), Parkinsonian, and Substance P / aldosterone indications—none directly testing NLRP3-driven aging endpoints.

---

### 2. ChEMBL Selectivity & Close-Analog Analysis (>= 0.70 Tanimoto)
- **NLRP3 (`CHEMBL1741208`) Bioactivity:** **0 records** for aprepitant (`CHEMBL1471`) or any of 7 close ChEMBL analogs (`>= 0.70` Tanimoto: `CHEMBL4303169` 100%, `CHEMBL3349013` 100%, `CHEMBL142819` 86.2%, `CHEMBL140745` 75.0%, `CHEMBL1201782` 73.3%, `CHEMBL1199324` 73.3%, `CHEMBL1159797` 73.3%).
- **Off-Target / Primary-Target Dominance:**
  - **Substance-P / NK-1 receptor (`CHEMBL249`):** `IC50 = 0.09–0.1 nM` for `CHEMBL1471` (and `0.07–0.88 nM` for analogs `CHEMBL140745`, `CHEMBL142819`).
  - **CYP3A4 (`CHEMBL340`):** `IC50 = 46.0 nM` (`CHEMBL1471`).
- **Required Counter-Screens:** Must test purified recombinant NLRP3 (NACHT ATPase / direct binding SPR or thermal shift) AND cellular inflammasome assays in **NK-1R-knockout (or Substance P-free)** macrophages to rule out indirect NK-1R-mediated NF-κB/ROS suppression.

---

### 3. Safety & Toxicity Liabilities (AMES / hERG / DILI / QT)
- **hERG / QT:** Clean. ChEMBL `CHEMBL240` (human KCNH2) `AC50 > 30,000 nM` (`>30 µM`), corroborated by thorough-QT clinical studies showing no clinically meaningful QTc prolongation.
- **AMES / Genotoxicity / Carcinogenicity:** Negative in Ames bacterial reverse mutation, chromosomal aberration, and DNA strand break assays. High-dose rodent bioassays showed hepatocellular adenomas/carcinomas attributed to rodent-specific hepatic CYP auto-induction (low human relevance at therapeutic exposures).
- **DILI:** Low clinical hepatotoxicity risk; ChEMBL `drug_warnings` = empty (`[]`), `DILI_severity_class = 3.0` (`DILI_Concern = None`). Direct hepatocellular injury is rare, likely aided by short 3-day clinical courses, though chronic administration would require LFT monitoring.
- **Metabolic / DDI Risk (Critical):** Substrate plus dose/time-dependent **CYP3A4 inhibitor (`IC50 = 46.0 nM`) and inducer**, and **CYP2C9 inducer**—posing major DDI hazards in older polypharmacy patients (warfarin, statins, corticosteroids, calcium-channel blockers).

---

### 4. Clinical PK, Dose Realism & Regimen Fit
- **Oral Bioavailability & Delivery:** Mean oral bioavailability **`%F = 60–65%`** (80–125 mg, minimal food effect), `Tmax ≈ 4 h`, `T1/2 ≈ 9–13 h` (`Vdss = 0.94 L/kg`, `CL = 1.0 mL/min/kg` in ChEMBL ADMET). Hepatic metabolism via CYP3A4 (minor CYP1A2/2C19). Standard oral capsules suffice; no phytosome/liposomal or sublingual reformulation needed.
- **Unbound Plasma `Cmax` vs. Predicted Affinity:**
  - Total plasma `Cmax`: `~1.4 µg/mL` (`~2.6 µM`) at 80 mg (Day 3) and `~1.6 µg/mL` (`~3.0 µM`) at 125 mg (Day 1); nonlinear PK above this range.
  - Plasma protein binding: **`>95%`** (`Fu = 0.05`).
  - **Unbound `Cmax` (`Cu,max`):** **`~130–150 nM`** (`0.13–0.15 µM`). While >1,000× above NK-1R `IC50` (`0.09 nM`) and >2.8× above CYP3A4 `IC50` (`46 nM`), `130–150 nM` free exposure risks incomplete direct NLRP3 occupancy if experimental `IC50` falls in the typical ~0.5–5 µM docking-hit range.
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** — potent CYP3A4/2C9 DDIs, chronic NK-1R CNS/peripheral saturation, and rodent hepatic enzyme induction preclude unmonitored chronic daily dosing for healthy aging.
- **Lab & Access:** CAS `170729-80-3` is commercially available from lab chemical suppliers and as **cheap prescription generics** (40/80/125 mg oral capsules; **not OTC**).