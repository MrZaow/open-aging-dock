# Primary Audit: Nebivolol (`BROAD_02974`) on ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification**: `CHRONIC_DAILY_CANDIDATE` *(clinically approved as a once-daily chronic cardiovascular therapy and contraindicated for abrupt intermittent withdrawal; however, ROCK2 target engagement at safe clinical doses remains unproven)*
- **Candidate**: Nebivolol (`CHEMBL434394`; HCl salt `CHEMBL1201731`; PubChem `CID 71301`; CAS `99200-09-6` [free base], `118457-14-0` [HCl]; MW `405.4` g/mol; XLogP `3`; QED `0.6885`)
- **Target**: Rho-associated protein kinase 2 / ROCK2 (`CHEMBL2973`; UniProt `O75116` [`ROCK2_HUMAN`], EC `2.7.11.39`)
- **Commercial / Regulatory Status**: FDA-approved **Phase 4 / Launched** prescription selective $\beta_1$-adrenergic receptor antagonist (e.g., Bystolic and generics); **not OTC**.

---

## 2. Structural Docking & PubMed Novelty
- **Docking & Pocket Contacts**: Nebivolol achieved a strong consensus docking score of **-9.975 kcal/mol** (`conf1 = -10.394 kcal/mol`, `conf2 = -9.556 kcal/mol`) with **12 total contacts** (**4 polar**) engaging ROCK2 ATP-site residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LEU123_A`, `ASP218_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`).
- **Scaffold Novelty**: `max_tanimoto = 0.2571` relative to known ROCK2 ligands, indicating a structurally distinct chemotype compared to canonical isoquinoline/aminopyridine ROCK inhibitors. Molecular dynamics validation has not yet been performed (`md_verdict: null`).
- **Literature & Biochemical Novelty**:
  - Pre-fetched PubMed target-pair novelty returned **0 hits**, and ChEMBL records **0 bioactivity measurements** (`IC50`/`Ki`/`Kd`) for either `CHEMBL434394` or `CHEMBL1201731` against `CHEMBL2973` (ROCK2).
  - Indirect pathway literature exists: `PMID:23603323` (*Clin Hemorheol Microcirc*, 2014) showed nebivolol modulates vascular tone via endothelial/smooth-muscle actin cytoskeleton remodeling and RhoA/Rho-kinase signaling, and `PMID:27124860` (*BJU Int*, 2016) discusses Rho-kinase context in corpus cavernosum relaxation. Neither establishes direct ATP-competitive ROCK2 inhibition.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary On-Target Mechanism (`CHEMBL1201731`)**:
  - `CHEMBL213` ($\beta_1$-adrenergic receptor, `ADRB1` antagonist)
  - `CHEMBL210` ($\beta_2$-adrenergic receptor, `ADRB2` antagonist)
- **Cardiac Ion Channel & Transporter Off-Targets (`CHEMBL434394` / `CHEMBL1201731`)**:
  - `CHEMBL240` (hERG / `KCNH2`): `IC50 = 316.23 nM` (lowest reported assay; two additional entries at `6309.57 nM`).
  - `CHEMBL1980` (`SCN5A` / Nav1.5): `IC50 = 6309.57 nM` and `7943.28 nM`.
  - `CHEMBL1940` (`CACNA1C` / Cav1.2): `IC50 = 15848.93 nM`.
  - `CHEMBL2221347` (`KCNQ1/KCNE1` IKs): `IC50 = 15848.93 nM` and `39810.72 nM`.
  - `CHEMBL1964` (`KCND3` / Kv4.3): `IC50 = 50118.72 nM`.
  - Hepatic efflux transporters (`BSEP`/`CHEMBL6020`, `ABCC2`/`CHEMBL5748`, `ABCC3`/`CHEMBL5918`, `ABCC4`/`CHEMBL1743128`): `IC50 > 133000 nM` (`>133 µM`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure-Affinity Gap
- **Oral Absorption & First-Pass Metabolism**: FDA prescribing information notes absolute bioavailability (%F) is not definitively established, though absorption is rapid ($T_{max} \approx 1.5\text{–}4\text{ h}$, unaffected by food) and heavily governed by **CYP2D6** polymorphism and glucuronidation: **%F $\approx 12\%$** in CYP2D6 extensive metabolizers (EMs) versus **up to $\sim 96\%$** in poor metabolizers (PMs).
- **Distribution & Clearance (`CHEMBL1148291`, `CHEMBL1614632`)**: High plasma protein binding (~**98%**, albumin; ChEMBL `Fu = 0.02`), `Vdss = 11.0–11.2 L/kg`, `T1/2 = 10.0 hr`, `CL = 14.0 mL/min/kg`.
- **Unbound Plasma $C_{max,u}$ vs. Predicted ROCK2 Affinity**:
  - **5 mg/day (EMs)**: Total $C_{max} \approx 1.5\text{–}2.6\text{ ng/mL}$ ($\approx 3.7\text{–}6.4\text{ nM}$) $\rightarrow$ **unbound $C_{max,u} \approx 0.074\text{–}0.13\text{ nM}$**.
  - **10 mg/day (EMs)**: Total $C_{max} \approx 3.5\text{ ng/mL}$ ($\approx 8.6\text{ nM}$) $\rightarrow$ **unbound $C_{max,u} \approx 0.17\text{ nM}$**.
  - **10 mg/day (CYP2D6 PMs)**: Total $C_{max} \approx 32\text{ ng/mL}$ ($\approx 78.9\text{ nM}$) $\rightarrow$ **unbound $C_{max,u} \approx 1.58\text{ nM}$**.
  - **Target-Engagement Gap**: Even if the `-9.975 kcal/mol` consensus docking score translated directly to an idealized $K_d \approx 48\text{ nM}$ (unlikely without optimization, as unvalidated docking hits typically show micromolar $IC_{50}$), clinical unbound $C_{max,u}$ in EMs (**0.07–0.17 nM**) is **>280-fold below** theoretical affinity. Dose escalation to achieve micromolar ROCK2 occupancy is blocked by potent $\beta_1$-adrenergic hemodynamic effects (bradycardia, hypotension).

---

## 5. Clinical Safety & Next Steps
- **Clinical Safety Profile**: Extensive Phase 4 and real-world data (`NCT01248338`, `NCT00999752`, `NCT07513883`, `NCT01885988`, `NCT01605370`; `PMID:43102540`, `PMID:43081519`, `PMID:42958440`, `PMID:42766102`, `PMID:43177353`) support chronic cardiovascular safety in indicated patients, with zero hepatotoxicity flags in ChEMBL (`CHEMBL1697861`, `CHEMBL1909294`). Contraindications include severe bradycardia, heart block >1st degree, cardiogenic shock, decompensated heart failure, sick sinus syndrome, and severe hepatic impairment (Child-Pugh > B). **Abrupt withdrawal** risks rebound angina, MI, or ventricular arrhythmias (requiring 1–2 week tapering), which precludes intermittent pulse dosing (`INTERMITTENT_PULSE_ONLY`).
- **Required Next Data**:
  1. Direct biochemical **ROCK2 (`O75116`) enzymatic $IC_{50}/K_i$ assay** (plus ROCK1 selectivity) to distinguish true sub-nanomolar/nanomolar potency from a docking false-positive.
  2. **100 ns MD simulation** (`md_verdict`) to assess binding-pose stability at the hinge (`ALA102_A`/`GLY101_A`/`ASP218_A`).