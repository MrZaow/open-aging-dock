## Tier 1 Primary Audit: EW-7197 (Vactosertib) vs. Soluble Epoxide Hydrolase (sEH / EPHX2)

### 1. Compound & Target Overview
- **Candidate**: EW-7197 (Vactosertib, TEW-7197; `BROAD_01735`, `CHEMBL3260567`, PubChem CID `54766013`, CAS `1352608-82-2`), an investigational **Phase 2** oral small-molecule kinase inhibitor (`MW = 399.43 Da`, `C22H18FN7`, `XLogP = 3.2`, `PSA = 83.79 Å²`, `HBD = 2`, `HBA = 6`, `QED = 0.4618`, 0 Lipinski violations).
- **Target**: Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`).
- **Commercial / Regulatory Status**: Unapproved investigational oncology/antifibrotic drug (CAS `1352608-82-2`); **not FDA/EMA-approved and not available OTC** (available only as a laboratory research chemical).

### 2. Structural Novelty & Docking Assessment
- **Docking & Pocket Engagement**: Strong consensus binding score of **-12.109 kcal/mol** (`conf1`: -11.97 kcal/mol; `conf2`: -12.248 kcal/mol) with 16 total contacts and 3 polar interactions spanning key sEH active-site residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU428_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE387_A`, `PHE497_A`).
- **Structural & Literature Novelty**: Very high scaffold novelty (`max_tanimoto = 0.1368`). Pre-fetched PubMed novelty returned 0 hits, and an expanded EuropePMC search (`(EW-7197 OR Vactosertib) AND (EPHX2 OR epoxide hydrolase OR sEH)`) confirmed **zero prior experimental reports** linking EW-7197 to sEH/EPHX2 inhibition.
- **Validation Gap**: No molecular dynamics simulation (`md_verdict: null`) and no biochemical sEH `IC50`/`Ki` assay exist to corroborate the docking pose.

### 3. ChEMBL Pharmacology & Off-Target Liability
EW-7197 is not pharmacologically silent; it is a potent, nanomolar ATP-competitive inhibitor of TGF-β superfamily kinases (`CHEMBL3260567`):
- **Primary Target — TGF-β receptor type-1 (ALK5, `CHEMBL4439`)**: `IC50 = 11.0 nM` (`CHEMBL5260837`; literature `11–12.9 nM`).
- **Equipotent Off-Target — Activin receptor type-1B (ALK4, `CHEMBL5310`)**: `IC50 = 13.0 nM`.
- **Other Kinases**: `p38α MAPK` (`CHEMBL260`) `IC50 = 1,720 nM` (246-fold selectivity); `ALK1`/`ALK2`/`ALK3`/`ALK6` (`CHEMBL5311`, `CHEMBL5903`, `CHEMBL5275`, `CHEMBL5476`) `IC50 = 10,000 nM` in ChEMBL radioisotopic assays (note secondary vendor literature cites ALK2 inhibition around 13–17.3 nM in alternative formats); `MAP4K4` (`CHEMBL6166`) showed 41–92% inhibition in screening assays.
- **Selectivity Conflict**: Even if EW-7197 bound sEH at nanomolar potency, systemic exposure required for sEH engagement would trigger **near-complete blockade of ALK5 (11 nM) and ALK4 (13 nM)**, rendering selective sEH modulation in humans pharmacologically impossible.

### 4. Human Oral Pharmacokinetics (%F, Clinical Dose, Cmax vs. Affinity)
- **Clinical Dosing**: Phase 1 dose escalation (`NCT02160106`) tested **30–340 mg QD** oral (fasted). Phase Ib/II trials use intermittent oncology schedules such as **200 mg BID (5 days on / 2 days off)** (`PMID:38363333`, `PMID:42481476`).
- **Oral Bioavailability & PK (`NCT02160106`)**: Characterized as orally bioavailable, though **explicit absolute human oral `%F` and unbound fraction (`fu`) are not disclosed** in public Phase 1 summaries (rat plasma LC data logged in `CHEMBL613652`). Rapidly absorbed (`Tmax = 1.2–1.5 h`) with dose-proportional `Cmax`/AUC, large apparent volume of distribution (`Vz/F ≈ 133 L`, range 77–222 L), high oral clearance (`CL/F ≈ 29 L/h`, range 21–44 L/h), short elimination half-life (`t1/2 ≈ 3.0–3.2 h`), and negligible accumulation upon QD dosing (ratio ~0.87).
- **Exposure vs. Target**: While exact numerical human `Cmax` (`ng/mL` or `µM`) and `fu` were not retrieved from open abstracts, clinical pharmacodynamic TGF-β/Smad inhibition at 200 mg BID confirms unbound systemic levels comfortably exceed the **11–13 nM** ALK5/ALK4 `IC50` threshold.

### 5. Clinical Safety & Toxicology Assessment
- **On-Target Class Toxicity (Valvulopathy & Tissue/Immune Homeostasis)**: Small-molecule ALK5 inhibitors carry a well-established preclinical class liability for **heart valve lesions (valvulopathy)** caused by extracellular matrix dysregulation. Although EW-7197 was optimized for a wider acute safety margin than earlier ALK5 inhibitors, clinical trials avoid continuous chronic daily dosing in favor of **intermittent 5-days-on / 2-days-off** regimens (`PMID:42481476`, `PMID:38363333`).
- **Pathway-Intrinsic Geroprotection Risks**: Chronic systemic TGF-β/ALK5 inhibition impairs normal tissue repair/anastomotic and wound remodeling (`PMID:41898343`, `PMID:38834729`), compromises immune tolerance, and removes TGF-β's physiological tumor-suppressive checkpoint in normal and early-stage pre-neoplastic epithelium (`PMID:43089345`, `PMID:40352593`). Additionally, in vitro hepatocyte toxicity at `0.5 µM` EW-7197 was noted in a 2025 MASH study (`PMID:41238600`).
- **Clinical Trial Attrition & Adverse Events**: Of four sampled trials, two are halted (`NCT05400122` Phase 1 `SUSPENDED`; `NCT03844750` Phase 2 `TERMINATED`), while `NCT02160106` and `NCT03143985` are `COMPLETED`. In `NCT03724851` (`PMID:42481476`, n=120, + pembrolizumab), treatment-related AEs occurred in **70.8%** of patients (most commonly pruritus and rash); in `PMID:38363333` (n=27, + imatinib), Grade 3–4 neutropenia (22.2%) and anemia (18.5%) occurred alongside myalgia (37%) and nausea (33.3%).

### 6. Regimen Fit Classification & Conclusion
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Verdict**: **`REJECTED_CLINICAL_SAFETY`** — Despite high docking novelty (`-12.109 kcal/mol`, `max_tanimoto = 0.1368`) on sEH (`CHEMBL2409`), EW-7197 (`CHEMBL3260567`) is an unapproved Phase 2 oncology drug whose **11 nM ALK5 (`CHEMBL4439`) / 13 nM ALK4 (`CHEMBL5310`)** potency creates prohibitive mechanism-based risks (preclinical ALK5-class valvulopathy, immune/ECM dysregulation, early-stage tumor-suppression loss, and suspended/terminated trials) incompatible with non-oncology aging prophylaxis.