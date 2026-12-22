# Tier 1 Primary Audit: Trilaciclib (`BROAD_04485`) on EPHX2 (`CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(evaluated against `CHRONIC_DAILY_CANDIDATE`, `INTERMITTENT_PULSE_ONLY`, and `REJECTED_CLINICAL_SAFETY`)*
- **Rationale:** Trilaciclib (`Cosela`, CAS `1374743-00-6`, `CHEMBL3894860` / `CHEMBL4650272`) is an FDA-approved **intravenous-only** (`oral: False`, `parenteral: True`) ultra-potent **CDK4/6 inhibitor** (`IC50 = 0.8–1.0 nM` for CDK4, `4.0–5.64 nM` for CDK6). Although docking suggests high-affinity binding to soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, UniProt `P34913`) at `-11.809 kcal/mol` with novel scaffold similarity (`max_tanimoto = 0.1667`), trilaciclib has **zero experimental EPHX2 bioactivity evidence**, **no oral formulation/established human oral %F**, **sub-nanomolar on-target cell-cycle arrest (CDK4/6)**, and **serious clinical safety liabilities** (interstitial lung disease/pneumonitis, embryo-fetal toxicity, acute hypersensitivity, infusion-site phlebitis, and senescence induction).

---

## 2. Structural & Docking Assessment (`EPHX2` / sEH)
- **Target:** Soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`), a validated cardiovascular and neuro-inflammatory aging target (`PMID:43101376`, `PMID:43078836`, `PMID:42824651`).
- **Ligand Properties (PubChem CID `68029831`):** MW `446.5 g/mol`, XLogP `2.6`, Rotatable Bonds `3`, QED `0.6392`.
- **Docking Pose:** Consensus `-11.809 kcal/mol` (`conf1 = -11.542`, `conf2 = -12.076`), `15` contacts (`2` polar) engaging `ASP335_A` (catalytic nucleophile), `GLN384_A`, `LEU408_A`, `LEU428_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, `PHE387_A`, and `PRO268_A`.
- **Novelty & Validation Gaps:** Low structural similarity to known ChEMBL `EPHX2` inhibitors (`max_tanimoto = 0.1667`). Molecular dynamics (`md_verdict`) is `null` (not yet run).

---

## 3. PubMed Novelty & ChEMBL Pharmacology (Off-Target Liability)
- **PubMed Novelty (`trilaciclib` + `EPHX2`/sEH):** Zero experimental studies linking trilaciclib to `EPHX2` inhibition (EuropePMC returned 3 unrelated oncology/chemistry reviews: `PMID:40507356`, `PMID:38892287`, `PMID:34924565`; ChEMBL has zero `CHEMBL2409` records for `CHEMBL3894860`/`CHEMBL4650272`).
- **Aging / Senescence Literature:** Five PubMed records link trilaciclib to cell-cycle arrest in geriatric oncology or cellular senescence (`PMID:38679389` *Proteomic Analysis Reveals Trilaciclib-Induced Senescence*; `PMID:36715830`; `PMID:35986858`; `PMID:41814002`; `PMID:41197618`). Inducing senescence or arresting stem/progenitor cell cycling is counter-productive for chronic geroprotection.
- **Primary ChEMBL Pharmacology (`CHEMBL3894860` / `CHEMBL4650272`):**
  - `CDK4/cyclin D1` (`CHEMBL1907601`): `IC50 = 0.8 nM`, `0.821 nM`, `1.0 nM` (`EC50 = 100.0 nM`)
  - `CDK6/cyclin D3` (`CHEMBL2111448`): `IC50 = 4.0 nM`, `5.64 nM`
  - `CDK2` (`CHEMBL301`) / `CDK2/cyclin E1` (`CHEMBL1907605`): `IC50 = 1.66–1,670 nM`, `EC50 = 100.0 nM`
  - `Prolyl endopeptidase FAP` (`CHEMBL4683`): `50.0%` inhibition
- **Selectivity Risk:** Any systemic exposure capable of engaging unvalidated `EPHX2` will saturate `CDK4` (`IC50 = 0.8 nM`) and `CDK6` (`IC50 = 4.0 nM`), forcing transient G1 cell-cycle arrest across bone marrow progenitors and proliferating tissues.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Commercial & Regulatory Status:** Prescription-only (`Rx`) IV oncology agent (`Cosela`, FDA-approved 2021, `max_phase: 4.0`, `PMID:26826116`, `PMID:33004541`; ongoing Phase 2/3 trials `NCT06699472`, `NCT05862610`, `NCT07881705`, `NCT06332287`, `NCT06992739`). **Not available OTC** and **no oral formulation**.
- **Route & Oral %F:** Administered solely via **30-minute IV infusion** (`240 mg/m²` prior to chemotherapy; `100%` IV bioavailability; `oral: False`). Human oral `%F` is unestablished; metabolized extensively by aldehyde oxidase (AO), CYP3A4, and CYP2C8 with high clearance (`~158 L/hr`), large `Vss (~1,130 L)`, `t1/2 ≈ 14 hr`, and fecal elimination.
- **Unbound Plasma $C_{max}$ vs. Potency:** At `240 mg/m²` IV, FDA clinical pharmacology data report total $C_{max} = 1,390\text{ ng/mL}$ (males) to $1,430\text{ ng/mL}$ (females), equal to `3.11–3.20 uM` (`MW = 446.5 g/mol`). With `69%` plasma protein binding ($f_u \approx 0.31$), unbound $C_{max,u} \approx 965–993\text{ nM}$ (`~0.98 uM`). While `~980 nM` unbound exposure covers putative nanomolar binding, it represents `>1,200x` the `CDK4 IC50 (0.8 nM)` and `~245x` the `CDK6 IC50 (4.0 nM)`.

---

## 5. Clinical Safety Profile
- **FDA Label Warnings (NDA 214200):** No boxed warning (`black_box_warning: 0`), but carries serious warnings for:
  1. **Interstitial lung disease (ILD) / pneumonitis** (including severe/life-threatening events),
  2. **Acute drug hypersensitivity reactions**,
  3. **Injection-site reactions** (phlebitis, thrombophlebitis),
  4. **Embryo-fetal toxicity**,
  5. **Dose-dependent delayed QTc prolongation** above `240 mg/m²`.
- **Conclusion:** Because trilaciclib requires IV infusion, lacks oral bioavailability data, induces potent sub-nanomolar `CDK4/6` cell-cycle arrest (and proteomic senescence signals, `PMID:38679389`), and carries ILD/pneumonitis and vascular phlebitis risks, it is unsuitable as a chronic or pulse `EPHX2` geroprotector.