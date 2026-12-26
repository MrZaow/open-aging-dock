<!-- task_key=pk_cmax_audit:nnmt_OTCC_5375048 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical PK & Exposure Audit: Indole-3-acrylic acid (`nnmt_OTCC_5375048`)

### 1. Candidate Identity & Physicochemical Profile
- **Compound**: Indole-3-acrylic acid (IA / *trans*-3-indoleacrylic acid)
- **Identifiers**: PubChem CID `5375048` | ChEMBL `CHEMBL445966` | HMDB `HMDB0000734` | CAS `29953-71-7`, `1204-06-4` | InChIKey `PLVPPLCLBIEYEA-AATRIKPKSA-N`
- **SMILES**: `O=C(O)/C=C/c1c[nH]c2ccccc12`
- **Properties**: MW `187.19 g/mol`, XLogP `2.2`, TPSA `53.1 Å²`, HBD `2`, HBA `2`, Rotatable bonds `2`
- **Target & In Silico Score**: Nicotinamide N-methyltransferase (`NNMT`), consensus docking `-8.659 kcal/mol` (`STABLE_BINDER`)

---

### 2. Oral Dosing Regimen, Bioavailability (`%F`), and Regulatory Status
- **Regulatory / OTC Status**: Indole-3-acrylic acid is **not** an FDA/EMA-approved drug and is **not** an established OTC dietary supplement. It is an endogenous gut microbiota-derived tryptophan metabolite (synthesized by commensals such as *Peptostreptococcus* spp. and *Parabacteroides distasonis*) and is sold commercially strictly as an R&D laboratory reagent (GHS SDS hazard classes: Skin Irrit. 2, Eye Irrit. 2, STOT-SE 3).
- **Human Oral Dose & `%F`**: **Not established (N/A)**. No FDA/EMA labeling, human oral dosing regimens, or human pharmacokinetic trials exist for exogenous indole-3-acrylic acid. Preclinical oral administration has been reported only in rodent disease models (e.g., mouse CIA/IL1RA-deficient arthritis models, `PMID 43108174`).
- **Clearance & Metabolism**: Analogous gut-derived indole-3-carboxylates (IAA, IPA) undergo host and microbial glycine conjugation for urinary elimination (`PMID 43224003`), and tryptophan-derived indoles interact directly with renal organic anion transporters `OAT1`/`OAT3` (`PMID 42134511`).

---

### 3. Human Plasma `Cmax`, Protein Binding (`fu`), `t1/2`, and BBB Penetration
| PK Parameter | Verified Human Status | Evidence & Notes |
| :--- | :--- | :--- |
| **Exogenous Oral `Cmax` (Total & Unbound)** | **Unknown / No human PK data** | No human exogenous oral dosing PK studies exist. |
| **Endogenous Baseline Plasma/Serum** | **Low nM (unquantified reference)** | Cataloged in HMDB (`HMDB0000734`) / Serum Metabolome as *"Detected but not quantified"*; targeted metabolomics places endogenous levels in the low nanomolar range. |
| **Oral Bioavailability (`%F`) & `t1/2`** | **Unknown** | No human ADME studies; expected rapid first-pass/conjugation turnover. |
| **Plasma Protein Binding (`fu`)** | **Unmeasured in humans** | Small aromatic carboxylic acid; expected reversible albumin binding further reduces unbound `fu`. |
| **BBB Penetration (`Kp` / `Kp,uu`)** | **Unmeasured (low passive likelihood)** | Despite low MW (`187.19`) and TPSA (`53.1 Å²`), ionization of the carboxylic acid at pH 7.4 and `OAT3` transporter interaction (`PMID 42134511`) disfavor high unbound brain accumulation (`Kp,uu` unknown). |

---

### 4. Unbound Exposure vs. Target Potency (`NNMT`) & Safety Signals
- **Lack of Experimental NNMT Potency**: Neither ChEMBL (`CHEMBL445966`) nor PubMed reports experimental `IC50` or `Ki` data for indole-3-acrylic acid against human `NNMT`.
- **Measured Off-Target Bioactivity (`CHEMBL445966`)**: Recorded ChEMBL activities show only weak micromolar potency against Tryptophan 2,3-dioxygenase (`IC50 = 18,000 nM` / `18 µM`), non-protein target `LD50 = 400 µM`, and negligible cholinesterase inhibition (`-10.03%` AChE, `4.54%` ChE).
- **Transporter DDI & Toxicology Gaps**: In vitro, IA and related microbial tryptophan metabolites inhibit renal `OAT1` (`IC50` range `5.41–121 µM` across tested panel) and `OAT3` (`IC50` range `0.31–9.50 µM`), increasing furosemide exposure 1.3–2.9-fold in rats (`PMID 42134511`). No standard human oral toxicology/NOAEL or regulatory rodent oral `LD50` clearance exists for supplement use.
- **PK/PD Margin**: Even assuming optimistic low-micromolar NNMT inhibition consistent with small-fragment carboxylates and its `18 µM` TDO IC50, endogenous low-nanomolar total plasma levels (and lower unbound `fu * Ctotal`) fall **2–4 orders of magnitude below** micromolar target engagement, and no safe human oral dosing regimen exists to elevate `Cmax,u`.

---

### 5. ClinicalTrials.gov Verification
- **Indole-3-acrylic acid (`1` trial found)**:
  - **`NCT05576038`** (*Tryptophan for Impaired AhR Signaling in Celiac Disease*, `RECRUITING`, Phase `NA`): Tests oral **L-Tryptophan** (`Freedom SimpleCap Powder`) in celiac disease—not aging, and does not dose exogenous indole-3-acrylic acid.
- **NNMT (`0` aging trials; `2` unrelated trials)**:
  - **`NCT04052464`** (`COMPLETED`, endometrial biopsy gene expression) and **`NCT01144169`** (`TERMINATED`, hydroxychloroquine in renal cell carcinoma); **0** trials evaluate NNMT modulation for aging.

---

### 6. Final Verdict: `PK_LOW_EXPOSURE`
Indole-3-acrylic acid fails Tier 10 clinical PK audit as **`PK_LOW_EXPOSURE`**: there is no approved human oral dose, no OTC supplement formulation, no established human `%F` or exogenous `Cmax`, and endogenous circulating levels are low-nanomolar/unquantified (`HMDB0000734`), providing negligible unbound systemic or CNS exposure relative to plausible micromolar NNMT potency alongside uncharacterized human oral safety.