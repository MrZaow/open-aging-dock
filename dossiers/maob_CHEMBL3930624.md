# Primary Audit: Fluzoparib (`CHEMBL3930624`) against Monoamine Oxidase B (`CHEMBL2039`)

## 1. Verdict & Executive Summary
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent anti-aging repurposing)
- **Summary:** Fluzoparib (fuzuloparib; SHR3162; CAS `1358715-18-0`; PubChem CID `56649297`) is an NMPA-approved oral oncology PARP1/2 inhibitor (`IC50` = 1.46–10.2 nM on `CHEMBL3105`, `pChEMBL` 7.99–8.84) with no published activity against Monoamine Oxidase B (`CHEMBL2039`). Although docking predicts strong MAO-B cavity binding (`-12.184 kcal/mol` consensus; `max_tanimoto` = 0.186) and human oral exposure reaches micromolar plasma levels, fluzoparib carries unacceptable mechanism-based genotoxicity, dose-limiting myelosuppression, and therapy-related MDS/AML risks that preclude non-oncology longevity use.

---

## 2. Docking & Target Novelty Assessment
- **PubMed Novelty (`PMID` check):** Zero prior PubMed publications link fluzoparib to MAO-B inhibition or modulation (`pubmed_novelty` = 0 hits). All clinical and preclinical literature focuses on oncology and PARP inhibition (e.g., `PMID:43037769`, `PMID:41487694`, `PMID:41945076`).
- **Structural & Binding Profile:**
  - Consensus Vina/docking score: **-12.184 kcal/mol** (`conf1`: -11.756 kcal/mol; `conf2`: -12.612 kcal/mol), with 11 contacts and 6 polar interactions.
  - Interacting residues include key MAO-B substrate/entrance-cavity residues (`TYR326_A`, `TYR398_A`, `ILE199_A`, `CYS172_A`, `LEU171_A`, `GLN206_A`, `PHE343_A`, `ILE198_A`, `ILE316_A`, `PRO102_A`).
  - Low structural similarity to known MAO-B ligands (`max_tanimoto` = 0.186), MW = 472.4 g/mol, XLogP = 2.4, QED = 0.4628, 3 rotatable bonds.
- **Known Pharmacology (`CHEMBL3105`):** Potent nanomolar PARP1 inhibitor across 10 ChEMBL bioactivity records (`IC50` = 1.46 nM to 10.2 nM; `pChEMBL` = 7.99–8.84). Any hypothetical MAO-B binding in vivo would be completely confounded by near-complete PARP1/2 blockade at sub-10 nM unbound concentrations.

---

## 3. Oral Bioavailability, Human PK & Dose Realism
- **Clinical Dosing:** Standard NMPA-approved oncology regimen is **150 mg orally BID** (evaluated across Phase 1–3 trials including `NCT03863860` [FZOCUS-2] and `NCT04521192`).
- **Oral Absorption & Food Effect:** Orally active small molecule with rapid GI absorption (`Tmax` ~3 h fasted). High-fat meals delay `Tmax` (3–6 h) and reduce `Cmax` by ~18.6% without materially lowering overall AUC; exact human absolute oral bioavailability (`%F`) is not publicly disclosed.
- **Metabolism & Elimination:** Primarily cleared hepatically via **CYP3A4** (significant drug–drug interaction liability with strong CYP3A4 inhibitors/inducers), terminal `t1/2` ≈ 9.14 h, excreted via both fecal and urinary routes (renal impairment PBPK modeled in `PMID:41945076`).
- **Unbound Plasma `Cmax` vs. Target:**
  - Single 100 mg postprandial oral dose in healthy subjects yielded mean total `Cmax` ≈ 2,395 ng/mL (≈ **5.07 µM** at MW 472.4 g/mol).
  - Plasma protein binding is **74.3%–81.6%** (unbound fraction `fu` ≈ 0.184–0.257), giving an estimated unbound `Cmax` of **~0.93–1.30 µM** after 100 mg (and ~1–2+ µM at steady-state 150 mg BID).
  - While low-micromolar unbound exposure would cover hypothetical nanomolar MAO-B binding, it exceeds fluzoparib's primary PARP1 `IC50` (1.46 nM) by ~600–1,000-fold, making selective MAO-B engagement impossible in humans.

---

## 4. Clinical Safety & Regimen Classification
- **Classification:** `REJECTED_CLINICAL_SAFETY`
- **Key Safety Liabilities:**
  - **Myelosuppression (Dose-Limiting Toxicity):** High incidence of anemia, neutropenia, leukopenia, and thrombocytopenia requiring dose interruptions/reductions or transfusions in oncology trials (`NCT03863860`, `PMID:41487694`).
  - **Secondary Hematologic Malignancies:** Class-wide PARP inhibitor risk of therapy-related **myelodysplastic syndrome (MDS)** and **acute myeloid leukemia (AML)** driven by genomic instability in hematopoietic stem/progenitor cells.
  - **Genotoxicity & Organ Toxicity:** Mechanism-based impairment of DNA base-excision repair / PARP trapping causes clastogenicity and embryofetal toxicity; non-hematologic adverse events include nausea, vomiting, fatigue, and transient transaminase/creatinine elevations.
  - **DDI & Renal Considerations:** Strong CYP3A4 metabolism liability and altered exposure in renal impairment (`PMID:41945076`).
- **Conclusion:** Because PARP1 inhibition (`IC50` 1.46 nM) cannot be separated from any putative MAO-B effect in the parent scaffold, neither chronic daily dosing nor intermittent pulsing is clinically justifiable for aging/MAO-B indications.

---

## 5. Commercial & Lab Access
- **CAS Number:** `1358715-18-0` (PubChem CID `56649297`)
- **Availability:** Available as a research-grade chemical from standard vendors (e.g., MedChemExpress, Selleckchem) for *in vitro* enzymatic counter-screening, and as an NMPA-approved prescription oncology capsule (*AiRuiYi*) in China. **Not available OTC** and **not a low-cost generic**.