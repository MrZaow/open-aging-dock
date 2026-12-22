# Tier 1 Primary Audit: Etrasimod (`nlrp3_BROAD_01725`)

## 1. Candidate & Target Summary
- **Molecule:** Etrasimod (APD334; FDA-approved as Velsipity, etrasimod arginine) | **CAS:** `1206123-37-6` | **PubChem CID:** `44623998` | **ChEMBL:** `CHEMBL3358920` (parent, Max Phase 4.0) / `CHEMBL3989933` (arginine salt)
- **Physicochemical Profile:** MW `457.5 g/mol`, XLogP `6.4`, Rotatable Bonds `6`, QED `0.422`
- **Commercial / OTC Status:** Prescription-only oral medication (`2 mg` tablets); **not OTC**.
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`)
- **In Silico Docking & MD:** Consensus score `-9.68 kcal/mol` (`conf1: -9.532`, `conf2: -9.828` kcal/mol; theoretical $K_d \approx 79\text{ nM}$ at 298 K), Max Tanimoto `0.1935`, `12` contacts (`3` polar) engaging `ALA227_A, ALA228_A, ARG578_A, ILE411_A, LEU413_A, MET408_A, PHE575_A, PRO352_A, THR439_A, TYR443_A`. However, MD trajectory stability is poor: **`MARGINAL_BINDER`** (`md_rmsd_mean_A = 4.161 Å`, interaction energy `-40.03 kcal/mol`).

---

## 2. Literature & Target Novelty
- **PubMed / EuropePMC Novelty:** `0` pre-fetched PubMed hits (`pubmed_novelty: []`) and `0` EuropePMC title/abstract hits for `etrasimod AND (NLRP3 OR inflammasome)`. No peer-reviewed evidence establishes direct etrasimod–NLRP3 binding or inflammasome inhibition.
- **Indirect Context:** ELEVATE UC Phase 3 biomarker studies (`PMID:42864953`, `PMID:42542725`; also `NCT04176588`, `NCT06398626`) report mucosal innate-immune transcriptomic shifts secondary to S1PR-mediated lymphocyte trafficking blockade rather than direct NLRP3 engagement (`PMID:41630551`).

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL3358920`)
Etrasimod is a high-affinity, selective S1P receptor modulator (`PMID:41630551`):
- **Primary Pharmacology (nM):**
  - **S1PR1 (`CHEMBL4333`):** `IC50 = 1.88 nM`; `EC50 = 6.1 nM` (beta-arrestin), `0.04–0.44 nM` across recombinant functional assays (`CHEMBL3559675`, `CHEMBL1914263`).
  - **S1PR5 (`CHEMBL2274`):** `EC50 = 24.4 nM`.
  - **S1PR4 (`CHEMBL3230`):** `EC50 = 147.0 nM`.
  - **S1PR2 (`CHEMBL2955`) / S1PR3 (`CHEMBL3892`):** `EC50 = 10,000 nM` (inactive/selective).
- **Safety / CYP Panel:**
  - **hERG (`CHEMBL240`, KCNH2):** `IC50 = 30,000 nM` (`30 uM`, low direct hERG liability).
  - **Adenosine A3 (`CHEMBL256`):** `IC50 = 3,300 nM` (`3.3 uM`).
  - **CYPs (`CHEMBL3356` 1A2, `CHEMBL3397` 2C9, `CHEMBL3622` 2C19, `CHEMBL289` 2D6, `CHEMBL340` 3A4):** all `IC50 = 50,000 nM` (`50 uM`).

---

## 4. Human Oral PK vs. Predicted NLRP3 Affinity
Per the FDA prescribing information for Velsipity (`2 mg` oral once daily, `NCT06140290`):
- **Absorption & Disposition:** $T_{\max} \approx 4\text{ h}$ (range 2–8 h), dose-proportional PK (`0.7–2 mg`), no clinically meaningful food effect, and $t_{1/2} \approx 30\text{ h}$ (steady state in 7 days, 2–3x accumulation). Absolute `%F` is not stated in the FDA label; clearance is predominantly hepatic/biliary via CYP2C8, CYP2C9, and CYP3A4 (`82%` fecal recovery with ~11.2% unchanged parent; `4.89%` urinary with no unchanged drug).
- **Unbound Plasma $C_{\max,u}$ Calculation:**
  - Steady-state total $C_{\max} = 113 \pm 27.5\text{ ng/mL} \approx 247\text{ nM}$ (at MW `457.5 g/mol`).
  - Plasma protein binding = `97.9%` ($f_u = 0.021$) $\implies$ **$C_{\max,u} \approx 5.2\text{ nM}$**.
- **Therapeutic Window Failure:** At `5.2 nM` unbound $C_{\max,u}$, etrasimod already saturates S1PR1 (`1.88–6.1 nM`) to drive systemic immunosuppression. Even an optimistic docking-derived theoretical $K_d \approx 79\text{ nM}$ (likely overestimated given MD `4.161 Å` RMSD drift) sits **~15-fold above** achievable human $C_{\max,u}$, leaving zero therapeutic window to engage NLRP3 without severe S1PR-driven toxicity.

---

## 5. Clinical Safety & Regimen Classification
FDA Velsipity Warnings & Precautions (`PMID:42332476`) create unacceptable risk for geroprotective/anti-aging NLRP3 repurposing:
- **Immunosuppression & Infections:** Reversible peripheral lymphopenia increasing serious/life-threatening infection risk (requires baseline CBC and monitoring for 5 weeks post-stop; live vaccines contraindicated).
- **Cardiac Conduction:** Transient bradyarrhythmia and AV conduction delays on initiation (baseline ECG required; caution with AV-nodal blockers).
- **Organ & Systemic Toxicities:** Elevated transaminases/bilirubin (**DILI** risk requiring baseline LFTs), **macular edema** (baseline/periodic fundus exams), hypertension, **cutaneous malignancies**, **PRES**, and **fetal risk**.
- **Clinical Trials Context:** Phase 2 trials in IBD skin manifestations (`NCT03139032`) and pyoderma gangrenosum (`NCT03072953`) were terminated; approved solely for moderate-to-severe ulcerative colitis.

### Regimen Fit Classification: `REJECTED_CLINICAL_SAFETY`
Chronic daily or intermittent pulse dosing cannot overcome the **inverted selectivity profile** ($C_{\max,u} \approx 5.2\text{ nM}$ saturating S1PR1 at `1.88 nM` vs. weak/unstable `MARGINAL_BINDER` NLRP3 docking at `4.161 Å` MD RMSD) or the prolonged immunosuppressive, cardiac, hepatic, ocular, and oncogenic liabilities of S1PR1/4/5 modulation.