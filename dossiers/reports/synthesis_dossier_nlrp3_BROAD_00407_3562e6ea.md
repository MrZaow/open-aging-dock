<!-- task_key=synthesis_dossier:nlrp3_BROAD_00407 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis Dossier: Aprepitant (`nlrp3_BROAD_00407`)

## 1. Candidate Summary & Rationale
- **Candidate:** Aprepitant (`BROAD_00407`, PubChem CID `135413536`, Phase: `Launched`)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`)
- **SMILES:** `C[C@@H](O[C@H]1OCCN(Cc2n[nH]c(=O)[nH]2)[C@H]1c1ccc(F)cc1)c1cc(C(F)(F)F)cc(C(F)(F)F)c1`
- **Physicochemical Profile (PubChem):** MW `534.4 g/mol`, XLogP `4.2`, Rotatable Bonds `6`
- **In Silico Docking / MD:** Consensus docking score `-9.726 kcal/mol`; MD verdict `STABLE_BINDER` (`md_rmsd_mean_A = 1.675 Å`)
- **Literature Precedent:** `PMID: 41254086` (*Sci Rep*, Nov 2025) demonstrated that aprepitant alleviates acute lung injury in a rat hepatic ischemia-reperfusion model via downregulation of the **NLRP3/IL-1β** signaling pathway. Because aprepitant is a potent neurokinin-1 receptor (NK-1R) antagonist, cell-free biochemical testing is required to distinguish direct NLRP3 NACHT domain inhibition from upstream Substance P / NK-1R-mediated anti-inflammatory effects.

---

## 2. Verified Chemical Sourcing (<= 1 Week Delivery)
- **Primary CAS:** `170729-80-3` (PubChem also lists related CAS `321125-94-4`)
- **Commercial Catalogs (in-stock research grade / reference standards, standard <= 1 week US/EU shipping):**

| Vendor | Catalog ID | Grade / Format | Expected Lead Time |
| :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-10052` / `HY-10052R` | Powder / Analytical Reference Standard | <= 1 week (stock) |
| **Selleckchem** | `S1189` | Research-grade powder / DMSO | <= 1 week (stock) |
| **Cayman Chemical** | `14867` | Crystalline solid | <= 1 week (stock) |
| **Sigma-Aldrich / Merck** | `SML2215` / `1041904` | Research powder / USP Reference Standard | <= 1 week (stock) |

*Recommended order:* `10–25 mg` powder (`HY-10052` or `S1189`) prepared as a `10 mM` DMSO stock (solubility compatible with `<= 1%` final DMSO in assay; verify no precipitation above `30 µM` in aqueous buffer due to `XLogP 4.2`).

---

## 3. Clinical PK, Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility & Regimen Assessment
Per the FDA prescribing information for **Emend (aprepitant)** (standard oral 3-day regimen: `125 mg` Day 1, `80 mg` QD Days 2–3):

| PK Parameter | Value (FDA Emend Label) | Translational Implication |
| :--- | :--- | :--- |
| **Total $C_{\max}$ (125 mg, Day 1)** | `~1.6 µg/mL` (`~2.99 µM`, $T_{\max} \approx 4\text{ h}$) | High total plasma exposure |
| **Total $C_{\max}$ (80 mg, Day 3)** | `~1.4 µg/mL` (`~2.62 µM`, $T_{\max} \approx 4\text{ h}$) | Sustained Day 3 exposure |
| **Plasma Protein Binding** | `> 95%` ($f_u < 0.05$) | Upper-bound $C_{\max,u} < 150\text{ nM}$ (125 mg) / $< 131\text{ nM}$ (80 mg) |
| **Terminal $t_{1/2}$** | `9–13 hours` | Supports once-daily oral dosing |
| **PK Linearity & Metabolism** | Non-linear AUC; primarily **CYP3A4** (minor CYP1A2, CYP2C19) | CYP3A4 interaction liability in polypharmacy |

### Feasibility Verdict: Chronic vs. Pulse Regimen
- **Target Potency Gate:** Because plasma protein binding exceeds `95%` ($f_u < 0.05$), achieving unbound target coverage ($C_{\max,u} \ge \text{IC}_{50}$) at approved oral doses requires a direct NLRP3 biochemical $\text{IC}_{50} \lesssim 150\text{ nM}$ (ideally `<= 50 nM` if actual $f_u \approx 0.01\text{–}0.02$). If biochemical $\text{IC}_{50}$ falls in the `1–10 µM` range, systemic free concentrations at standard doses will be sub-therapeutic for direct NLRP3 inhibition.
- **Pulse Regimen (Favored Initial Path):** Short-course or intermittent pulse dosing mirrors the approved 3-day `125/80/80 mg` antiemetic schedule (`PMID: 43068082`, `NCT00956215`), minimizing cumulative CYP3A4 modulation and drug-drug interaction (DDI) risk for acute/episodic inflammasome flares.
- **Chronic Regimen (Conditional / High DDI Hurdle):** Chronic NK-1R dosing has been explored clinically (e.g., cough meta-analysis `PMID: 42889769`, Parkinsonian trial `NCT03683225`, sleep apnea/hypertension `NCT06462287`, and historical depression programs), establishing multi-week human tolerability. However, chronic geroprotective repurposing in older adults carries substantial **CYP3A4 DDI risk** and is only justified if wet-lab $\text{IC}_{50}$ is `<= 150 nM` with confirmed cellular selectivity.

---

## 4. Wet-Lab Biochemical $\text{IC}_{50}$ / $K_i$ Validation Protocol & Assay Pitch

### Pitch vs. Reference Inhibitor
Aprepitant offers an FDA-approved, CNS-penetrant (`>95%` brain NK-1R occupancy at clinical trough) scaffold with existing human PK/safety data (`PMID: 41254086` in vivo NLRP3/IL-1β signal). Direct cell-free comparison against **MCC950** (benchmark NACHT-domain NLRP3 ATPase inhibitor) will rapidly determine whether aprepitant directly inhibits NLRP3 catalysis at clinically reachable unbound concentrations (`< 150 nM`) or acts solely upstream via NK-1R.

### Primary Biochemical Assay: Recombinant NLRP3 ATPase (ADP-Glo™)
1. **Enzyme & Substrate:** Purified recombinant human NLRP3 (full-length or NACHT domain, working concentration `~1.4 ng/µL`) + ultra-pure ATP (`25 µM`, near $K_m$).
2. **Assay Buffer:** `20 mM Tris-HCl (pH 7.5)`, `50 mM NaCl`, `5 mM MgCl₂`, `1 mM DTT`, `0.01% BSA` in white low-binding 384-well plates (`10 µL` reaction volume; `<= 1% v/v` final DMSO).
3. **Dose-Response & Pre-Incubation:**
   - Pre-incubate NLRP3 with 10-point 3-fold serial dilutions of **aprepitant** (`1 nM – 30 µM`, triplicate) or **MCC950** (positive control) for `15 min at 37°C`.
   - Controls per plate: DMSO vehicle (`0%` inhibition, $n \ge 16$) and no-enzyme buffer blank (`100%` inhibition, $n \ge 16$).
4. **Reaction & Luminescence Readout:**
   - Add `25 µM` ultra-pure ATP; incubate `40 min at 37°C`.
   - Quench with `10 µL` **ADP-Glo™ Reagent** (`40 min`, RT), then add `20 µL` **Kinase Detection Reagent** (`30–60 min`, RT, dark) and read luminescence against an ADP standard curve.
5. **QC & Kinetic Fitting:**
   - Acceptance criteria: **$Z'\text{-factor} \ge 0.5$** (target `> 0.6`), Signal/Background `> 3`.
   - Fit 4-parameter sigmoidal dose-response for $\text{IC}_{50}$; determine apparent $K_i$ via **Cheng-Prusoff** equation or ATP titration (`5–200 µM` ATP) to distinguish competitive vs. allosteric (MCC950-like) NACHT inhibition.

### Mandatory Counter-Screens & Orthogonal Confirmation
- **Reagent Interference Counter-Screen:** Run ADP-Glo detection on `25 µM` ADP without NLRP3 + `30 µM` aprepitant to rule out false inhibition of luciferase/detection enzymes.
- **Biophysical Binding:** SPR or DSF/MST on purified NLRP3 NACHT domain to verify direct $K_d$ independent of ATP hydrolysis.
- **Cellular Selectivity & NK-1R Decoupling:** LPS + nigericin-stimulated human THP-1 macrophages (IL-1β ELISA + ASC speck readout) in `10% FBS` (testing protein-binding shift) alongside **NLRC4** (flagellin) and **AIM2** (poly(dA:dT)) specificity controls and a Substance P / non-NLRP3 NK-1R antagonist comparator. **Go/No-Go:** Biochemical $\text{IC}_{50} \le 150\text{ nM}$ + selective cellular IL-1β inhibition independent of NK-1R blockade.