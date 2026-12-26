<!-- task_key=pk_cmax_audit:nnmt_BROAD_00859 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Butylphthalide (`nnmt_BROAD_00859`) vs. NNMT

## 1. Candidate & Regulatory Status
- **Compound**: Butylphthalide (*dl*-3-*n*-butylphthalide / NBP; SMILES `CCCC[C@H]1OC(=O)c2ccccc21`; PubChem CID `61361`; CAS `6066-49-5`; MW `190.24 g/mol`; XLogP `2.8`).
- **Regulatory Status**: **Not FDA- or EMA-approved** (no FDA/EMA prescribing label). Approved in China by NMPA/CFDA since 2004 (soft capsules and IV injection, e.g., Enbipu) for acute ischemic stroke (`PMID: 41571363`, `PMID: 42377822`).
- **Target & Computational Prior**: Nicotinamide N-methyltransferase (NNMT); `consensus_kcal = -8.825 kcal/mol` (`STABLE_BINDER`).

---

## 2. Human Dosing & Oral Pharmacokinetics
- **Standard Clinical Oral Regimen**: **200 mg soft capsules orally three times daily (TID; 600 mg/day)**, used chronically (12 weeks to 12 months) in stroke recovery, cognitive impairment, and neurodegeneration trials (`PMID: 42742595`, `PMID: 39002963`, `PMID: 36384493`, `PMID: 34797324`).
- **Oral Bioavailability (`%F`)**: **Low (~15% to 22%)**, limited by poor aqueous solubility and extensive gut/hepatic first-pass metabolism via `CYP3A4`, `CYP2E1`, `CYP1A2`, and alcohol/aldehyde dehydrogenases (`PMID: 23169608`, `PMID: 40527422` citing `18.80%` free oral bioavailability in rat control arm).
- **Absorption ($T_{\max}$) & Half-Life ($t_{1/2}$)**:
  - Rapid oral absorption: **$T_{\max} \approx 0.75\text{–}1.0\text{ h}$** (range 0.5–1.5 h).
  - Parent soft-capsule elimination **$t_{1/2} \approx 5.33\text{ h}$** (slower disposition up to 11–14.8 h reported in *L*-NBP/alternative oral cohorts).
  - Urinary recovery is ~81.6% mainly as oxidized/conjugated metabolites (`PMID: 23169608`).
- **Circulating Metabolites**: Systemic exposure of major metabolites substantially exceeds parent NBP (`PMID: 23169608`, `PMID: 23434525`): 10-hydroxy-NBP (M3-2, AUC 10.3× parent), NBP-11-oic acid (M5-2, 4.1×), 3-hydroxy-NBP (M3-1, 2.9×), and 10-keto-NBP (M2, 1.6×).

---

## 3. Human Peak Plasma $C_{\max}$ (Total & Unbound) & BBB Penetration
- **Total Human $C_{\max}$ (200 mg oral soft capsule)**: **~514 ng/mL** (~0.514 µg/mL), corresponding to:
  $$C_{\max,\text{total}} = \frac{514\text{ }\mu\text{g/L}}{190.24\text{ g/mol}} \approx \mathbf{2.70\text{ }\mu\text{M}\;(2{,}702\text{ nM})}$$
- **Plasma Protein Binding ($f_u$) & Unbound $C_{\max}$**:
  - Direct human plasma $f_u$ for parent NBP is not established in regulatory labels; however, as a neutral lipophilic lactone (`XLogP = 2.8`), expected $f_u$ is **~0.05–0.20** (bounded above by its more polar hydroxylated metabolite 3-OH-NBP at $f_u \approx 0.22 \pm 0.023$, vs. $f_u \approx 0.60 \pm 0.052$ for 10-OH-NBP; `PMID: 26567730`).
  - **Estimated Single-Dose Unbound $C_{\max,u}$**: **~135–270 nM** (`0.14–0.27 µM`) at $f_u = 0.05\text{–}0.10$, and up to **~594 nM** (`0.59 µM`) at the upper $f_u = 0.22$ bound.
  - **Steady-State TID Accumulation** ($R_{\text{ac}} \approx 1.55$ for $t_{1/2} = 5.33\text{ h}$, $\tau = 8\text{ h}$): peak $C_{\max,u,\text{ss}}$ **~210–420 nM** (up to ~920 nM at $f_u = 0.22$), with rapid post-peak clearance creating wide peak-to-trough swings.
- **BBB Penetration**: High passive lipophilic BBB permeability (`PMID: 41571363`, `PMID: 26567730`), with clinically demonstrated CNS activity; active metabolite brain distribution is isomer-selective and modulated by P-gp/BCRP efflux and tissue binding (`PMID: 26567730`).

---

## 4. Target Potency Comparison (NNMT) & ClinicalTrials.gov Aging Evidence
- **Potency Comparison**:
  - No experimental NNMT IC50/Ki exists in ChEMBL (`CHEMBL248594` / `CHEMBL250205` only record non-NNMT assays: platelet IC50 420–700 nM, plasma IE50 13–193 µM) or PubMed for butylphthalide.
  - Docking score `-8.825 kcal/mol` implies a theoretical $\Delta G$-derived $K_d \approx 340\text{ nM}$, which human $C_{\max,u}$ (**~135–594 nM**) can only transiently bracket near $T_{\max}$ (~0.75–1 h).
  - By contrast, benchmark unoptimized/hit small-molecule NNMT inhibitors typically require **~1.2–5.0 µM** (e.g., NNMTi ~1.2 µM, JBSNF-000088 ~1.6–5.0 µM; only optimized leads like JBSNF-00002 reach ~33 nM). Against micromolar IC50s, parent $C_{\max,u}$ is **2–35× sub-therapeutic** unless metabolites contribute or potency is genuinely sub-µM.
- **ClinicalTrials.gov & Aging Trials**:
  - Active/completed age-related and neurodegenerative clinical evaluations include:
    - `NCT03804229` (Phase 3, Active not recruiting): Vascular Dementia (NBP soft capsule).
    - `NCT07193277` (Phase 4, Recruiting): Cognitive Impairment in Elderly Patients with Focal Epilepsy.
    - `NCT07518810` (Phase 2/3, Recruiting): Multiple System Atrophy.
    - `NCT06508671` (Phase 4, Not yet recruiting): Chemotherapy-Induced Cognitive Impairment.
    - Acute/secondary ischemic stroke trials: `NCT02905565` (Phase 2, Completed), `NCT07230587` (Phase 3), `NCT07528456` (Phase 4).
    - Published aging/cognitive RCTs: `PMID: 39002963` (EBMCI trial in MCI, 200 mg TID × 12 mo), `PMID: 43070071` (aMCI, 2026), `PMID: 42742595` (SCA3 12-mo RCT: AE 23.2% vs. 15% placebo, P=0.26, 0 SAEs). Main clinical ADR is reversible transaminase elevation (`PMID: 40152931`, `PMID: 42377822`).

---

## 5. Verdict: `PK_PULSE_ONLY`
Oral butylphthalide (200 mg TID) is chronically well tolerated in elderly/neurodegenerative cohorts and achieves BBB entry, but low oral bioavailability (~15–22%), extensive CYP first-pass clearance, and a ~5.3 h parent half-life restrict free parent exposure to **pulsatile sub-micromolar peaks (~135–594 nM)**. This only transiently approaches docking-implied affinity (~340 nM) near $T_{\max}$ without sustaining chronic trough target engagement, and would be insufficient if true NNMT IC50 lies in the typical ≥1–5 µM hit range.