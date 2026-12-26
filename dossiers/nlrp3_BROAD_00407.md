# Tier 1 Primary Audit: Aprepitant (`BROAD_00407`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `PROMISING_NOVEL` (Scaffold-Novel Approved Drug Repurposing Lead; Requires Direct Biochemical De-risking)
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** — Oral FDA-approved antiemetic (`CHEMBL1471`) with favorable acute safety and `60%–65%` oral bioavailability, but **unsuitable for unmonitored chronic daily dosing** due to biphasic time-dependent CYP3A4 inhibition followed by delayed CYP3A4/CYP2C9 induction and high-affinity (`0.09 nM`) NK1R saturation.
- **Identifiers:** Aprepitant | CAS `170729-80-3` (also `321125-94-4`) | PubChem CID `135413536` | `CHEMBL1471` | MW `534.4` g/mol | XLogP `4.2` | QED `0.4376` | Target: Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`).
- **Commercial / Regulatory Status:** FDA-approved oral prescription drug (**Launched**, Emend and generics; **Rx-only, not OTC**).

---

## 2. In Silico Structural Fit & Novelty
- **Docking & Molecular Dynamics:** Strong consensus binding score of **`-9.726 kcal/mol`** (`conf1`: `-10.218 kcal/mol`, `conf2`: `-9.233 kcal/mol`) and MD classification **`STABLE_BINDER`** with low ligand RMSD (`1.675 Å`) and favorable mean interaction energy (`-41.2 kcal/mol`).
- **Binding Pocket Engagement:** Forms `11` total contacts (`4` polar) with `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET408_A` — overlapping key Walker A / NACHT domain allosteric pocket residues (`ALA227`, `ALA228`, `ARG351`, `ARG578`, `ILE411`, `MET408`, `GLU629`).
- **Chemical Novelty:** `max_tanimoto = 0.2039` against known NLRP3 ligands, representing a structurally distinct morpholine–triazolinone scaffold.

---

## 3. Literature Novelty & ChEMBL Pharmacology
- **PubMed / EuropePMC NLRP3 Novelty:**
  - **`PMID: 41254086`** (2025, *Sci Rep*): Aprepitant alleviated hepatic ischemia-reperfusion-induced acute lung injury in rats and downregulated **NLRP3** inflammasome and IL-1β expression alongside oxidative stress/apoptosis.
  - **`PMID: 35940899`**: Aprepitant suppressed NLRC4-dependent neuronal pyroptosis via the canonical **NK1R/PKCδ** axis in intracerebral hemorrhage.
  - **Novelty Gap:** No ChEMBL bioassay or published biochemical/structural study proves **direct** physical binding or ATPase inhibition of human NLRP3 (`Q96P20`) by aprepitant; the in vivo NLRP3 suppression observed in `PMID: 41254086` may be secondary to upstream NK1R blockade.
- **On-Target & Off-Target ChEMBL Profile:**
  - Primary target is human Substance-P / Neurokinin-1 receptor (**NK1R**, `CHEMBL249`), with `IC50 = 0.09 nM` (literature $K_d \approx 19\text{–}86\text{ pM}$).
  - **Selectivity Window Concern:** On-target NK1R antagonism occurs at sub-nanomolar concentrations (`0.09 nM`), >700–10,000-fold lower than typical micromolar-to-high-nanomolar off-target engagement expected from `-9.726 kcal/mol` docking.

---

## 4. Human Pharmacokinetics & Exposure vs. Predicted Affinity
- **Oral Bioavailability (`%F`):** `60%–65%` across clinical doses (non-linear PK; no clinically meaningful food effect); terminal $t_{1/2} = 9\text{–}13\text{ hours}$.
- **Clinical Doses & Total Plasma $C_{max}$ (FDA Label):**
  - `40 mg` single oral dose (PONV, e.g., `NCT00956215`): total $C_{max} \approx 0.7\ \mu\text{g/mL}$ (**`~1.31 µM`** at MW `534.4`, $T_{max} \approx 3\text{ h}$).
  - `125 mg` Day 1 / `80 mg` Days 2–3 (CINV, e.g., `NCT01275664`): total $C_{max} \approx 1.6\ \mu\text{g/mL}$ (**`~2.99 µM`**) on Day 1 and `1.4 µg/mL` (**`~2.62 µM`**) on Day 3 ($T_{max} \approx 4\text{ h}$).
- **Unbound Plasma $C_{max,u}$:** Plasma protein binding is **`>95%`** ($f_u < 0.05$), limiting unbound peak plasma concentrations to **`<65–150 nM`** (`<0.065–0.15 µM`) at approved `40–125 mg` doses.
- **PK/PD Verdict:** While theoretical $\Delta G = -9.726\text{ kcal/mol}$ corresponds to ~74 nM, empirical docking often overpredicts potency into the `0.5–10 µM` range; thus, clinical unbound $C_{max,u}$ (`<150 nM`) is **borderline** for direct NLRP3 inhibition without supratherapeutic dosing, while completely saturating NK1R (`0.09 nM`).

---

## 5. Clinical Safety & Chronic Dosing Constraints
- **General Safety:** No FDA black-box warning (`black_box = 0`), low DILI liability (occasional transient, asymptomatic ALT/AST elevations), and minimal hERG / QTc prolongation risk at clinical exposures.
- **CYP3A4 / CYP2C9 DDI Liability (Why `INTERMITTENT_PULSE_ONLY`):** Aprepitant acts as a **moderate CYP3A4 inhibitor** during acute multi-day dosing (Days 1–3), then shifts to a **delayed CYP3A4 and CYP2C9 inducer** (~1 week post-initiation), creating complex drug–drug interactions (warfarin, corticosteroids, oral contraceptives, CYP3A4 substrates) that contraindicate casual chronic daily anti-aging use.
- **Active Clinical Repurposing Context:** Evaluated beyond CINV/PONV in Phase 2 Parkinsonian disorders (`NCT03683225`, `UNKNOWN`) and Substance P/aldosterone in OSA/hypertension (`NCT06462287`, `RECRUITING`).

---

## 6. Recommended Next Experimental Validation
1. **Direct Cell-Free / Target Engagement Assay:** Measure aprepitant `IC50`/`Ki` on recombinant human NLRP3 (`Q96P20`) NACHT ATPase activity and MCC950 competitive displacement.
2. **NK1R-Independent Cellular Assay:** Test IL-1β / ASC speck inhibition in LPS+nigericin-stimulated macrophages (with NK1R knockout or comparison against structurally distinct NK1R antagonists) to confirm direct NLRP3 engagement at `<150 nM` free drug.

---

## 7. Wave 4 Boltz-2 & 3×2 ns Explicit-Water MD Update (2026-12-26)
- **Boltz-2 Co-Folding (Wave 4, Colab T4):** **`p_bind = 0.5209` (52.09%)**, `ipTM = 0.9450`, `complex_pLDDT = 0.9143`, **`affinity_pred_logIC50_uM = -0.5045` (~`313 nM`)**. Watchlist tier (below the `70%` finalist cutoff).
- **3×2 ns Explicit-Water MD (`7ALV`, `ADP` retained, TIP3P + PME + 150 mM NaCl + 310 K NPT, NVIDIA L4 CUDA, `79,305` atoms, `145.1 ns/day`):**
  - **Verdict:** **`MARGINAL_EXPLICIT`** *(remains fully bound inside the pocket with `100%` contacts, relaxing slightly into a deeper conformation in r1/3)*
  - **RMSD:** **`3.231 ± 0.636 Å`** across **`[4.124, 2.870, 2.698] Å`** (`last1ns = 3.392 Å`, `final = 3.163 Å`, `max = 5.134 Å`)
  - **Contacts / H-bonds:** **`100.0%`** contacts (`56.3`/frame), **`99.7%`** H-bonds (`ARG578_A 81.7%`, `THR439_A 50.3%`, `GLN624_A 43.3%`, `SER626_A 42.3%`, `TYR632_A 37.0%`)
  - **MM-GBSA (OBC2):** **`-28.96 ± 8.62 kcal/mol`**
  - **Transparency note:** Replicate 3/3 (`rep_idx=2`) used `rep_seed=3101` after `rep_seed=2101` hit a deterministic equilibration `NaN`. An earlier partial `81,236`-atom solvated run (`results/md_explicit_3x2ns_nlrp3_BROAD_00407_backup_81236atoms.json`) yielded tighter RMSDs across its 2 completed replicates (`r1/3 = 1.643 Å`, `r2/3 = 1.679 Å`, `100%` H-bonds, MM-GBSA `-29.39` / `-27.75 kcal/mol`).
- **RDKit Structural Alerts:** **`PAINS = 0`**, **`BRENK = 0`**, **`NIH = 0`**, `MW = 534.43` (`1` Lipinski violation; already FDA-approved oral drug), `TPSA = 83.24 Å²`, `QED = 0.4376`.
- **Updated Verdict:** Remains **`PROMISING_NOVEL`** (strong watchlist candidate backed by 2025 *in vivo* NLRP3 reduction `PMID:41254086`, NOT promoted to Lab-ready finalist due to Boltz-2 `52.1% < 70%`, `MARGINAL_EXPLICIT 3.23 Å`, `<150 nM` free $C_{\max}$, and biphasic CYP3A4 DDI).