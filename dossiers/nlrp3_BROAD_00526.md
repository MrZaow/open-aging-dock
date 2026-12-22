## Tier 1 Primary Audit: AZD2014 (Vistusertib) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (Discontinued Phase 2 oncology dual mTORC1/mTORC2 inhibitor; unacceptable clinical toxicity and zero therapeutic window over primary mTOR pharmacology)

---

### 1. Chemical Identity & Commercial / Regulatory Status
- **Name / Identifiers:** AZD2014 (Vistusertib), PubChem `CID 25262792`, `CAS 1009298-59-2`, ChEMBL `CHEMBL2336325` (`Max Phase 2`).
- **Physicochemical Profile:** MW `462.5 g/mol`, `XLogP = 2.8` (`LogD = 3.16` in ChEMBL), `4` rotatable bonds, `QED = 0.6324`, aqueous solubility `> 600,000 nM` (`> 600 uM`).
- **Commercial / OTC Status:** Strictly an investigational oncology chemical probe/drug (research vendors only; **never approved, not OTC**). Clinical development was **discontinued by AstraZeneca** across Phase 2 oncology trials (e.g., `NCT03106155` terminated; `NCT02752204` and `NCT02193633` completed) due to an unfavorable safety/efficacy balance.

---

### 2. Target Engagement & PubMed Novelty vs. NLRP3
- **In Silico Docking & MD:** Strong predicted binding to the NLRP3 NACHT pocket (`consensus_kcal = -9.982 kcal/mol`; `conf1 = -10.515`, `conf2 = -9.449 kcal/mol`, corresponding to a theoretical $K_d \approx 50\text{--}90\text{ nM}$ at 298–310 K), `max_tanimoto = 0.2222` (structurally distinct from known NLRP3 scaffolds), `12` contacts (`2` polar) across canonical pocket residues (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU413_A, LEU628_A, PHE410_A`), and `STABLE_BINDER` in MD (`RMSD mean = 0.959 A`, `interaction = -53.42 kcal/mol`).
- **PubMed & ChEMBL Novelty:** Direct search of PubMed (`vistusertib NLRP3`: `0` hits) and ChEMBL (`CHEMBL2336325` vs. `CHEMBL1741208`: `0` bioactivity records) confirms **no prior direct NLRP3 binding/inhibition data**. While mTOR inhibition indirectly intersects with NLRP3 via autophagy induction, direct NLRP3 NACHT engagement is computationally novel.

---

### 3. ChEMBL Pharmacology & Off-Target Confounding
- **Primary Potency (`PMID:23375793`, `CHEMBL2331448`):** AZD2014 is a potent, ATP-competitive dual **mTORC1/mTORC2 inhibitor** (`CHEMBL2842`, recombinant mTOR `IC50 = 2.8 nM`). In human MDA-MB-468 cells, it inhibits mTORC2 (pAKT-Ser473) at `IC50 = 80 nM` and mTORC1 (`CHEMBL4296661`, pS6-Ser235/236) at `IC50 = 200 nM`.
- **Kinase Selectivity & hERG:** Clean across ~300 proteins in Kinobeads (`Kd > 30,000 nM`) and weak hERG liability (`CHEMBL240`, KCNH2 `IC50 = 47,500 nM`).
- **Therapeutic Window Problem:** Biochemical mTOR inhibition (`2.8 nM`) and cellular mTORC2 blockade (`80 nM`) occur at concentrations **below or equal to** the predicted NLRP3 affinity (`~50–90 nM`), making selective NLRP3 modulation in vivo impossible without full dual mTORC1/2 suppression.

---

### 4. Human Oral Bioavailability, PK & Unbound $C_{max}$ vs. Affinity
- **Oral Bioavailability & ADME:** Rat oral `F = 40%` (`CHEMBL376`), mouse `F > 100%` (`CHEMBL375`), low human hepatocyte clearance (`CHEMBL613690`, `CLH < 4.2 uL/min/10^6 cells`). In the human $^{14}\text{C}$-vistusertib mass-balance Phase I trial (`PMID:30758651`), oral absorption was rapid ($T_{max} < 1.2\text{ h}$), ~78% of plasma radioactivity was unchanged parent drug, and >90% of dose was recovered (~80% fecal, ~12% urinary), confirming high oral absorption and minimal first-pass loss.
- **Clinical Dose & Unbound Exposure (`PMID:25805799`):** At the continuous Phase I/II MTD of **50 mg orally twice daily (BD)**, steady-state total $C_{max,ss}$ reached `1,664 ng/mL` ($AUC_{ss} = 6,686\text{ ng}\cdot\text{h/mL}$), equivalent to **$3.60\text{ }\mu\text{M}$ (`3,598 nM`)** total plasma concentration (`MW = 462.5`).
- **Unbound $C_{max,ss}$:** With human plasma `Fu = 0.05` (`CHEMBL613424`), unbound $C_{max,ss,u} \approx 180\text{ nM}$. While `180 nM` free drug covers the predicted NLRP3 affinity (`~50–90 nM`), it simultaneously saturates mTORC2 (`IC50 = 80 nM`) and approaches cellular mTORC1 `IC50` (`200 nM`).

---

### 5. Clinical Safety & Geroprotection Risk Assessment
- **Human Trial Toxicities (`PMID:25805799`):** At the continuous 50 mg BD MTD, dose-limiting toxicities (DLTs) were **fatigue** and **mucositis**. Common treatment-related adverse events included fatigue (up to 78%), nausea (51%), mucositis/stomatitis (49%), diarrhea, and vomiting. In non-malignant/slow-growing tumor settings (e.g., NF2-related meningioma), even intermittent schedules caused high Grade 3/4 adverse event rates and frequent treatment discontinuations.
- **mTORC2 Class Toxicity:** Unlike low-dose intermittent rapalogs (mTORC1-selective), dual mTORC1/mTORC2 inhibition suppresses AKT signaling (`IC50 = 80 nM`), carrying intrinsic risks of metabolic dysregulation/hyperglycemia, mucositis, GI toxicity, and immunosuppression—incompatible with chronic or intermittent preventive aging use.

---

### Conclusion
Despite novel computational docking to NLRP3 (`-9.982 kcal/mol`, `STABLE_BINDER`) and strong oral PK ($C_{max,ss,u} \approx 180\text{ nM}$), **AZD2014 (`CAS 1009298-59-2`, `CHEMBL2336325`) is `REJECTED_CLINICAL_SAFETY`**: it is a discontinued Phase 2 oncology drug whose potent dual mTORC1/mTORC2 inhibition (`2.8 nM` biochemical / `80 nM` cellular) leaves zero selectivity window and causes prohibitive clinical toxicity (mucositis, fatigue, GI AEs, Grade 3/4 intolerability).