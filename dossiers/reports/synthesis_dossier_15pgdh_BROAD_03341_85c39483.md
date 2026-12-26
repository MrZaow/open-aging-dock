<!-- task_key=synthesis_dossier:15pgdh_BROAD_03341 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: PF-04457845 (`BROAD_03341`) vs. 15-PGDH

**Candidate ID:** `15pgdh_BROAD_03341` | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)  
**In Silico Profile:** Consensus Docking Score = `-10.536 kcal/mol` | MD Verdict = `STABLE_BINDER` (Mean RMSD = `2.254 Å`)  
**Clinical Precedent:** Phase 2 (5 completed trials: `NCT00836082`, `NCT00981357`, `NCT01092845`, `NCT01618656`, `NCT01665573`; key clinical safety/efficacy report: PMID `30528676`)

---

## 1. Chemical Identity & Commercial Sourcing (<= 1 Week Delivery)

* **Compound Name:** PF-04457845 (Redafamdastat)
* **CAS Number:** `1020315-31-4`
* **PubChem CID:** `24771824`
* **Physicochemical Properties:** MW = `455.4 g/mol`, XLogP = `3.3`, Rotatable Bonds = `4`
* **SMILES (Task Input):** `O=C(Nc1cccnn1)N1CCC(=Cc2cccc(Oc3ccc(C(F)(F)F)cn3)c2)CC1`
* **PubChem Canonical SMILES:** `C1CN(CCC1=CC2=CC(=CC=C2)OC3=NC=C(C=C3)C(F)(F)F)C(=O)NC4=NN=CC=C4`

**Verified Off-the-Shelf Suppliers (Standard <= 1 Week Fulfillment):**

| Supplier | Catalog / Item Number | Notes |
| :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-14376` (`HY-14376R` analytical standard) | In-stock small-molecule catalog |
| **Selleckchem** | `S2421` | In-stock inhibitor catalog |
| **Cayman Chemical** | `19306` (`19306-5` for 5 mg; `19306-25` for 25 mg) | Ready-to-ship pack sizes |
| **Sigma-Aldrich / Merck** | `PZ0184` (e.g., `PZ0184-25MG`) | Global stock availability |

* **Procurement Recommendation:** Order **10–25 mg** solid powder (>=98% purity) to prepare 10 mM DMSO stocks for immediate biochemical $\text{IC}_{50}/K_i$, time-dependency, and counter-screen assays.

---

## 2. Clinical PK / Dose & Unbound $C_{max}$ vs. $\text{IC}_{50}$ Feasibility

PF-04457845 is a potent, irreversible covalent fatty acid amide hydrolase-1 (**FAAH1**) inhibitor evaluated clinically across single ascending doses (**0.1–40 mg**) and multiple ascending once-daily doses (**0.5–8 mg QD** for 14 days, `NCT00836082`; **4 mg QD** in Phase 2 knee osteoarthritis `NCT00981357` and cannabis withdrawal `NCT01618656` / PMID `30528676`).

* **Human PK Parameters:**
  * **Absorption ($t_{max}$):** `0.5–1.2 h` (rapid oral absorption; supraproportional exposure from 0.1–10 mg single dose due to FAAH1 target-mediated drug disposition, becoming linear from 10–40 mg and dose-proportional at steady state by Day 7 on QD dosing).
  * **Terminal Half-Life ($t_{1/2}$):** `18–22 h` (~`20 h`).
  * **Observed Total $C_{max}$:**
    * **4 mg dose:** `~30–35 ng/mL` (e.g., `~34.6 ng/mL` Day 1) = **`~66–77 nM`** total (at MW 455.4 g/mol).
    * **40 mg single dose:** `~129 ng/mL` = **`~283 nM`** total.
  * **Protein Binding & Unbound Exposure Estimate:** In vitro human liver microsomal protein binding is `~90%` ($f_{u,\text{mic}} \approx 0.10$). Exact human plasma $f_{u,p}$ was not printed in the retrieved PK abstracts; assuming a conservative plasma unbound range of `1–10%` ($f_{u,p} \approx 0.01\text{–}0.10$, consistent with XLogP `3.3`), estimated unbound peak exposure is:
    * **4 mg QD:** $C_{max,u} \approx$ **`0.7–7.7 nM`**
    * **40 mg dose:** $C_{max,u} \approx$ **`2.8–28.3 nM`**

* **Translational Feasibility (Chronic vs. Pulse Regimen):**
  * **Potency Gate:** To achieve meaningful target engagement in humans within the **40 mg** $C_{max,u}$ ceiling (`~3–28 nM`), experimental 15-PGDH $\text{IC}_{50}$ should be **`<= 10–30 nM`** (or **`<= 5 nM`** at the well-tolerated **4 mg QD** Phase 2 dose). The strong docking score (`-10.536 kcal/mol`) and MD stability (`2.254 Å`) support testing, though potency remains unverified in vitro.
  * **Chronic vs. Pulse Assessment:** Chronic QD dosing (`4 mg`) yields sustained `>97%` irreversible FAAH1 inhibition (long PD duration despite `t1/2 ~20 h`) and sustained endocannabinoid elevation, while continuous systemic 15-PGDH blockade may also pose $\text{PGE}_2$ accumulation liabilities. An **intermittent high-dose pulse regimen** (e.g., `10–40 mg` pulsed for acute regenerative windows) is preferable to maximize transient $C_{max,u}$ above a 15-PGDH $\text{IC}_{50}$ threshold while limiting chronic exposure, recognizing that FAAH1 will remain suppressed between pulses due to slow enzyme resynthesis. If experimental 15-PGDH $\text{IC}_{50} > 50\text{ nM}$, PF-04457845 is PK-limited for direct clinical repurposing and should instead serve as a scaffold to remove the pyridazine-urea FAAH warhead.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

**Wet-Lab Pitch:** Benchmark `PF-04457845` head-to-head against the gold-standard 15-PGDH inhibitor **SW033291** in a 384-well NADH fluorescence kinetic assay (plus pre-incubation time-course) to establish $\text{IC}_{50}$, reversibility, and selectivity over FAAH1 within 1 week of compound arrival.

### Assay Configuration
* **Enzyme:** Recombinant human full-length 15-PGDH (`5–20 nM` final, adjusted for linear initial velocity over 15–30 min).
* **Substrates:** $\text{PGE}_2$ (`10–20 µM`, near $K_m$) + $\text{NAD}^+$ cofactor (`1 mM`).
* **Assay Buffer:** `50 mM Tris-HCl (pH 7.5)`, `0.01% Tween-20` (required to prevent hydrophobic aggregation at XLogP `3.3`), `1 mM DTT` (or TCEP), `0.1%` final DMSO.
* **Readout:** Direct continuous kinetic monitoring of **NADH** generation via fluorescence ($\lambda_{ex} = 340\text{ nm}$, $\lambda_{em} = 460\text{ nm}$) or absorbance at `340 nm` (optional coupled diaphorase/resazurin readout at $\lambda_{ex} = 535\text{ nm}$, $\lambda_{em} = 590\text{ nm}$ if higher signal-to-background is needed).
* **Reference Control Inhibitor:** **SW033291** (literature 15-PGDH $\text{IC}_{50} \approx 0.7\text{ nM}$ via $[15\text{-}^3\text{H}]\text{PGE}_2$ tritium transfer; $\approx 1.6\text{ nM}$ via fluorescence assay; non-competitive $K_i \approx 0.1\text{ nM}$ vs. $\text{PGE}_2$).
* **Dose-Response & Reversibility:**
  * 10-point, 3-fold serial dilution of PF-04457845 (`10 µM` down to `0.5 nM`, $n = 3$ replicates/concentration) vs. SW033291 (`1 µM` down to `0.05 nM`).
  * Run **0 min vs. 30 min / 60 min pre-incubation** of PF-04457845 with 15-PGDH ($\pm\ \text{NAD}^+$) before adding $\text{PGE}_2$ to detect any slow-binding or covalent carbamoylation via the pyridazine-urea moiety.
  * For hits with $\text{IC}_{50} < 1\text{ µM}$, perform a 4×4 $\text{PGE}_2$ titration matrix to derive $K_i$ and mode of inhibition (competitive vs. non-competitive).

### Quality Control & Counter-Screens
* **Plate QC ($Z'$-factor):** Require **`Z' >= 0.7`** between DMSO vehicle (high control) and `1 µM` SW033291 / no-enzyme blank (low control).
* **Aggregation Counter-Screen:** Repeat $\text{IC}_{50}$ at **`0.1% Tween-20`** (10× detergent) to rule out colloidal aggregation artifacts.
* **Optical / Coupled-Enzyme Counter-Screen:** Confirm no intrinsic fluorescence/quenching at `340/460 nm` (using exogenous NADH standard) and no diaphorase inhibition if coupled detection is used.
* **Orthogonal & Selectivity Confirmation:** Validate active hits by Differential Scanning Fluorimetry (DSF $\Delta T_m$) or LC-MS quantification of 15-keto-$\text{PGE}_2$, alongside a parallel **FAAH1 $\text{IC}_{50}$** check to quantify the off-target selectivity index.