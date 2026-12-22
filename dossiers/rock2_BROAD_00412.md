# Primary Audit: APTO-253 (`BROAD_00412`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)

---

## 1. Identity, Physicochemical Profile & Commercial Status
- **Compound:** APTO-253 (also known as LOR-253; `BROAD_00412`)
- **CAS Number:** `916151-99-0` (verified via PubChem `CID:11960271`)
- **Canonical SMILES:** `Cc1[nH]c2ccc(F)cc2c1-c1nc2c3cccnc3c3ncccc3c2[nH]1`
- **Physicochemical Properties (PubChem):** MW `367.4` g/mol, `XLogP = 4.3`, `RotatableBondCount = 1`, `QED = 0.3897`
- **Commercial / OTC Availability:** Research-grade chemical reagent only (e.g., MedChemExpress, Selleckchem). **Not FDA/EMA-approved and not available OTC.** Clinical development was halted at Phase 1 (`NCT02267863` terminated due to *"Drug manufacturing process and procedure review"*).

---

## 2. Target Novelty & In Silico Docking Assessment (`CHEMBL2973`)
- **Target:** Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`)
- **Novelty Check:** Zero PubMed publications link APTO-253 to ROCK2 or aging (`pubmed_novelty: []`), and no experimental ROCK2 biochemical `IC50` or `Ki` (in `nM` or `uM`) has been reported for APTO-253.
- **Docking & Structural Metrics:**
  - Consensus docking score: `-11.095 kcal/mol` (`conf1`: `-10.977 kcal/mol`, `conf2`: `-11.212 kcal/mol`)
  - Structural novelty: `max_tanimoto = 0.1951` vs. known ROCK2 ligands
  - Binding-site interactions: 8 total contacts (`ALA119_A`, `ARG100_A`, `ASP232_A`, `ILE98_A`, `LEU221_A`, `LYS121_A`, `PHE384_A`, `VAL106_A`), including 1 polar contact. While the flat heteroaromatic scaffold scores favorably in rigid-receptor docking, no wet-lab kinase selectivity or ROCK2 inhibition data exist.

---

## 3. Pharmacology, Pharmacokinetics & Oral Bioavailability
- **Primary Mechanism of Action:** APTO-253 chelates endogenous intracellular iron to form an active ferrous complex `[Fe(253)3]`, stabilizes G-quadruplex (G4) DNA structures in the *MYC* promoter, suppresses *MYC* expression, induces KLF4 and CDKN1A (p21), and triggers **DNA damage and apoptosis** in cancer cells (`PMID:29626127`).
- **Route of Administration & Human Oral `%F`:** Administered **strictly via intravenous (IV) infusion** as APTO-253 HCl in clinical trials (`PMID:26268924`; `NCT02267863`). No human oral formulation or oral bioavailability (`%F`) has been established, consistent with its planar polycyclic phenanthroline-indole scaffold (`XLogP 4.3`, single rotatable bond) and IV salt formulation.
- **Clinical Dosing & Exposure (`PMID:26268924`):**
  - Phase 1 solid-tumor study (n = 32; IV on days 1–2 and 15–16 of a 28-day cycle): escalated from `20` to `387 mg/m^2`.
  - Maximum Tolerated Dose (MTD): `298 mg/m^2`; Recommended Phase 2 Dose (RP2D): `229 mg/m^2`.
  - Quantitative unbound plasma `Cmax` at the RP2D was not reported in the retrieved PubMed/ClinicalTrials records; furthermore, any systemic comparison against a hypothetical ROCK2 `IC50`/`Ki` is ungrounded because no ROCK2 biochemical potency exists and oral dosing is unavailable.

---

## 4. Clinical Safety & Toxicology Risks
1. **Genotoxicity / DNA Damage (`PMID:29626127`):** APTO-253 directly induces DNA damage and double-strand breaks via G-quadruplex stabilization and iron-complex formation in AML cells—an unacceptable chronic or intermittent liability for non-oncology longevity indications.
2. **Dose-Limiting Toxicities & Early Discontinuations (`PMID:26268924`):** In the Phase 1 solid-tumor trial, DLTs at `387 mg/m^2` were **hypersensitivity reactions and transient hypotension despite prophylaxis**. Although myelosuppression was limited compared with classical cytotoxics and fatigue was the only TEAE >10%, **9 of 32 patients (28%) discontinued prior to the end of Cycle 2 due to adverse events** (11 total discontinued early including 2 for progression).
3. **Cardiac / Off-Target Profiling:** Preclinical safety panel reports noted minimal hERG tail-current inhibition in vitro, but clinical transient hypotension and hypersensitivity remain limiting systemic risks.
4. **Trial Termination (`NCT02267863`):** The Phase 1a/b relapsed/refractory AML/MDS trial was **terminated** citing *"Drug manufacturing process and procedure review"*.

---

## 5. Conclusion
Despite a strong predicted docking score (`-11.095 kcal/mol`) and low Tanimoto similarity (`0.1951`) against `CHEMBL2973` (ROCK2), APTO-253 (`CAS 916151-99-0`) is **rejected (`REJECTED_CLINICAL_SAFETY`)**. It is an unapproved, IV-only, DNA-damaging, iron-chelating antineoplastic agent with hypersensitivity/hypotension DLTs, high AE discontinuation rates, a terminated clinical program, and no oral bioavailability or verified ROCK2 biochemical activity.