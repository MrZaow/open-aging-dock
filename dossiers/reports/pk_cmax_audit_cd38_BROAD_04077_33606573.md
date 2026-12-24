<!-- task_key=pk_cmax_audit:cd38_BROAD_04077 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SP-141 (`SP141`) -> CD38 (`cd38_BROAD_04077`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Oral PK Limitations, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical oncology candidate (`CHEMBL4303369`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human & Preclinical PK**: **Zero human clinical dosing, plasma `Cmax`, `%F`, `fu`, or `t1/2`** exist. Crucially, `PMID:27394681` explicitly identifies **"low oral bioavailability [as] the major hurdle for moving this drug to clinical trial"**, necessitating FcRn-targeted nanoparticle delivery (`SP141FcNP`). Preclinical intracranial glioma xenograft studies (`PMID:32630235` / `PMC7408354`) used parenteral dosing and noted brain penetration (`MW 324.38`, **`ALogP = 5.54`**, `1` Ro5 violation, `PSA = 37.91 Å²`, `HBD = 1`, `QED = 0.46`).

## 2. ChEMBL Potency, Cytotoxicity, and Safety Blockers
- **ChEMBL (`CHEMBL4303369`)**: `11` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `CD38` bioactivity** (docking `-11.375 kcal/mol`, `STABLE_BINDER`, `RMSD 1.387 Å`) and zero `hERG` records.
- **Verified Cytotoxicity & Antitumor Pharmacology**:
  - **ChEMBL (`PMID:34332400`)**: Cytotoxic against human **pancreatic cancer cells (`IC50 = 380.0 nM`, `pChEMBL = 6.42`)** and **breast cancer cells (`IC50 = 390.0 nM`, `pChEMBL = 6.41`)** at 72 h.
  - **Brain & Solid Tumor Killing**: Killed 9 human glioblastoma/medulloblastoma lines at **`IC50 = 35.8–688.8 nM`** with G2/M arrest and marked apoptosis (`PMID:32630235`), and induced MDM2 autoubiquitination/degradation (`PMID:25271708`, `PMID:25016295`) plus β-catenin inhibition (`PMID:29387014`) independent of p53 status (`PMID:31832522`, `PMID:33291373`).

## 3. Audit Conclusion
- Cytotoxic p53-independent MDM2 degrader/β-catenin inhibitor (`IC50 35.8–688.8 nM`, ChEMBL `380–390 nM`) with poor native oral bioavailability, `ALogP 5.54`, and zero human PK (`PK_SAFETY_BLOCK`).