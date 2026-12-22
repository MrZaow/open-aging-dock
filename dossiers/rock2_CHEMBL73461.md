## Tier 1 Primary Audit: IRINDALONE (`CHEMBL73461`) vs. ROCK2 (`CHEMBL2973` / `UniProt:O75116`)

### 1. Executive Summary & Docking Assessment
**Irindalone** (developmental code **Lu 21-098**, `CHEMBL73461`, PubChem CID `65845`, CAS `96478-43-2`, DrugBank `DB19936`) is a discontinued Phase 2 antihypertensive agent originally developed as a predominantly peripheral $5\text{-HT}_2$ receptor antagonist with secondary $\alpha_1$-adrenoceptor blockade. In silico docking against human **Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, `UniProt:O75116`)** yields a strong consensus binding score of **$-9.936\text{ kcal/mol}$** (`conf1 = -9.82 kcal/mol`, `conf2 = -10.051 kcal/mol`, implied $K_d \approx 52\text{ nM}$ at $298\text{ K}$), forming **11 contacts (3 polar)** across canonical ATP-binding/hinge residues (`ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `ILE98_A`, `LEU221_A`, `MET172_A`, `PHE384_A`, `TYR171_A`). Physicochemical drug-likeness is high (`QED = 0.8266`, `MW = 408.52`, `XLogP = 2.6`, `PSA = 38.82`, `HBD = 1`, `HBA = 3`, `RTB = 5`, `0` Lipinski violations). However, molecular dynamics validation (`md_verdict: null`) and biochemical ROCK2 assays have not yet been performed.

---

### 2. Target & Aging Novelty (PubMed & ChEMBL)
- **Novelty:** High structural and literature novelty for ROCK2. Structural similarity to known ROCK2 inhibitors is low (`max_tanimoto = 0.1765`).
- **Literature Check:** `pubmed_novelty` returned `0` hits connecting irindalone (`96478-43-2` / `Lu 21-098`) to ROCK2 or Rho-kinase signaling. Likewise, `0` of the `35` ChEMBL bioactivity records for `CHEMBL73461` evaluate `CHEMBL2973` (`UniProt:O75116`).
- **Known Literature Context:** Published PubMed records (`PMID:2903929`, `PMID:3396624`, `PMID:2255675`, `PMID:2083144`, `PMID:1706655`, `PMID:1674420`, `PMID:8410990`, `PMID:8151622`) exclusively characterize irindalone's stereoselective $5\text{-HT}_2$ antagonism, vascular smooth muscle relaxation, and antihypertensive activity in rat models.

---

### 3. ChEMBL Pharmacology & Off-Target Selectivity Risk
Experimental ChEMBL data (`19` nM-scale records across `35` total activities) reveal potent off-target pharmacology at **15- to 20-fold lower concentrations** than the predicted ROCK2 affinity ($\sim 52\text{ nM}$):

| Target | ChEMBL ID | Potency ($\text{IC}_{50}$) | $\text{pChEMBL}$ | Source |
| :--- | :--- | :--- | :--- | :--- |
| **Adrenergic receptor $\alpha_1$** | `CHEMBL1907610` | **2.6 nM** / 26.0 nM (isomer: 670 nM) | 8.59 / 7.58 | `PMID:8410990`, `PMID:2903929` |
| **Serotonin 2 ($5\text{-HT}_2$) receptor** | `CHEMBL2093870` | **3.4 nM** (isomer: 520 nM) | 8.47 | `PMID:8410990`, `PMID:2903929`, `PMID:8151622` |
| **Norepinephrine transporter (NET)** | `CHEMBL304` | **44.0 nM** (isomer: 22,000 nM) | 7.36 | `PMID:2903929` |
| **Dopamine transporter (DAT)** | `CHEMBL338` | **100.0 nM** (isomer: 25,000 nM) | 7.00 | `PMID:2903929` |
| **Dopamine $\text{D}_2$ receptor** | `CHEMBL339` | **400.0 nM** (isomer: 4,600 nM) | 6.40 | `PMID:8410990`, `PMID:2903929`, `PMID:8151622` |
| **Serotonin transporter (SERT)** | `CHEMBL313` | 14,000 nM / $> 100\text{ uM}$ | 4.85 | `PMID:2903929` |
| **SARS-CoV-2 (antiviral screen)** | `CHEMBL4303835` | $> 19.95\text{ uM}$ / $> 20\text{ uM}$ | — | `CHEMBL4651402` |

**Selectivity Implication:** Achieving unbound plasma exposure near the predicted $\sim 52\text{ nM}$ ROCK2 $K_d$ would fully saturate peripheral $5\text{-HT}_2$ ($3.4\text{ nM}$) and $\alpha_1$-adrenergic ($2.6\text{ nM}$) receptors, virtually guaranteeing pronounced systemic/orthostatic hypotension.

---

### 4. Human Pharmacokinetics, Bioavailability (%F) & Exposure Gap
- **Missing Human PK Data:** Although `CHEMBL73461` reached Phase 2 for hypertension (discontinued circa 1989), `clinical_trials_count = 0`, ChEMBL lists `oral: False` (unapproved investigational drug), and `pubmed_pk_safety` returned `0` records.
- **%F, $C_{\text{max}}$, and Clinical Dose:** Human absolute oral bioavailability (`%F`), first-pass gut/liver metabolism, unbound human plasma $C_{\text{max}}$, and Phase 2 clinical doses are **absent from public peer-reviewed literature**.
- **Preclinical Dosing Reference:** In rats, acute i.v. doses of `0.05–1.5 mg/kg` (`PMID:2255675`) and chronic oral (`~10 mg/kg/day` in food) or s.c. (`3 mg/kg/day`, `PMID:1674420`) regimens significantly reduced systemic blood pressure via $\alpha_1$/$5\text{-HT}_2$ blockade.

---

### 5. Clinical Safety, Commercial Status & Regimen Fit
- **Safety Profile & Liabilities:**
  - **Hemodynamic Toxicity:** Peripheral $\alpha_1$ (`2.6 nM`) and $5\text{-HT}_2$ (`3.4 nM`) antagonism drives dose-limiting **hypotension / orthostatic hypotension** and reflex tachycardia (`PMID:2255675`, `PMID:1674420`).
  - **CNS & Calcium Effects:** Designed for predominantly peripheral selectivity to avoid neuroleptic sedation (`PMID:2903929`, `PMID:2255675`), though high micromolar concentrations ($10\text{–}100\text{ uM}$) alter $\text{Ca}^{2+}$-dependent portal vein contractility (`PMID:1706655`).
  - **Uncharacterized Risks:** No public **hERG** (`CHEMBL240`), clinical QT, **DILI**, or carcinogenicity datasets exist (`withdrawn_flag: False`; never approved, so no FDA black-box label). Structural relatives (ketanserin-like $5\text{-HT}_2$/piperazine-indan scaffolds) warrant explicit hERG/QT evaluation.
- **CAS & Commercial Availability:** Verified CAS **`96478-43-2`** (`PubChem CID:65845`). Listed under PubChem `Chemical Vendors` as a laboratory research chemical only; **not commercially marketed or available OTC**.
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (for direct repurposing as a `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` longevity agent, because potent $2.6\text{ nM}$ $\alpha_1$ / $3.4\text{ nM}$ $5\text{-HT}_2$ hypotensive pharmacology precludes safe normotensive dosing without selectivity engineering, while human PK and hERG liabilities remain uncharacterized).

---

### 6. Next Steps to Resolve `UNCERTAIN_NEEDS_DATA`
1. Run molecular dynamics (`md_verdict`) on `CHEMBL73461`–`CHEMBL2973` (`UniProt:O75116`) and measure biochemical **ROCK2 $\text{IC}_{50}$ / $K_i$** alongside **hERG $\text{IC}_{50}$**.
2. Profile enantiomeric separation (`(+)` vs `(-)` isomers; `PMID:2083144`) to determine whether ROCK2 affinity decouples from $\alpha_1$/$5\text{-HT}_2$ blockade.
3. Obtain hepatocyte stability / oral `%F` and unbound $C_{\text{max}}$ before considering analog optimization.