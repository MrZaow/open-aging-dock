# Primary Scientific Audit: `sanguinarium-chloride` (`BROAD_03884`) vs. `ROCK2` (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective dosing)

---

## 1. Compound Identity & Regulatory / Commercial Status
- **Compound:** Sanguinarium chloride / sanguinarine chloride (`BROAD_03884`; ChEMBL references `CHEMBL417799`, `CHEMBL496884`, `CHEMBL1565133` — note: ChEMBL API returned HTTP 500/timeouts during lookup, so quantitative ChEMBL bioassay values were not retrievable).
- **Verified Identifiers:**
  - **Sanguinarine (iminium cation):** PubChem `CID 5154`, CAS `2447-54-3` (EC `219-503-3`), MW `332.3` g/mol, `XLogP = 4.4`, `0` rotatable bonds.
  - **Sanguinarium chloride (chloride salt):** PubChem `CID 68635`, CAS `5578-73-4` (EC `621-641-8`).
- **Clinical & Commercial History:** Listed as `Phase 1` (`clinical_trials_count = 0` on ClinicalTrials.gov; prior human clinical studies `PMID:9058328` and `PMID:9058327` evaluated **local subgingival** delivery for periodontitis rather than systemic administration). Historically marketed OTC in dental products (**Viadent** toothpaste/mouthwash containing *Sanguinaria canadensis* bloodroot extract), sanguinarine was removed from Viadent in 2001 and the brand was withdrawn globally following epidemiological links to **oral leukoplakia** (`PMID:22318955`). It has no approved systemic clinical indication and appears in unapproved escharotic "black salve" pastes (`PMID:29173498`, `PMID:29603306`).

---

## 2. Target Novelty & In Silico Docking Assessment (`ROCK2` / `CHEMBL2973`)
- **PubMed Novelty:** `0` PubMed hits for `sanguinarine AND ROCK2` (`pubmed_novelty: []` in pre-fetched evidence and verified via E-utilities search). Experimental inhibition of Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`) by sanguinarine has not been established in peer-reviewed literature.
- **Docking Profile:** Consensus score `-10.281 kcal/mol` (`conf1: -10.278`, `conf2: -10.284`), `max_tanimoto = 0.1538`, `QED = 0.3654`, `12` contacts (`1` polar; `ALA119_A, ARG100_A, ASP232_A, GLU170_A, GLY101_A, LEU221_A, LYS121_A, MET169_A, MET172_A, PHE384_A`). MD simulation (`md_verdict`) is `null` (not performed).
- **Structural Red Flag:** Sanguinarine is a rigid, planar polycyclic benzophenanthridine cation (`0` rotatable bonds, `XLogP = 4.4`) closely resembling polycyclic aromatic hydrocarbon (PAH) intercalators (`PMID:29173498`). Such planar hydrophobic scaffolds frequently score well in kinase ATP pockets (`LEU221`, `MET169`, `MET172`, `PHE384`) via non-selective hydrophobic/pi-stacking interactions despite forming only `1` polar contact.

---

## 3. Pharmacokinetics: Oral Bioavailability & Exposure Margin
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** Oral bioavailability is ultra-low (`<1%`, reported `<0.5%` in rodents) due to poor intestinal absorption, P-glycoprotein efflux, and rapid presystemic reduction of the iminium bond to **dihydrosanguinarine (DHSA)** by intestinal mucosa microsomes, cytosol, and gut microflora (`PMID:31943246`, `PMID:43103732`).
- **Systemic `Cmax` vs. Therapeutic Window:**
  - Quantitative human systemic PK for purified oral sanguinarine is absent.
  - In pigs (`PMID:31943246`), single oral dosing achieved total plasma `Cmax = 3.41 ± 0.36 ng/mL` (~`10.3 nM` at MW `332.3`) at `Tmax = 2.75 ± 0.27 h` with `T1/2 = 2.33 ± 0.11 h` (multiple-dose steady-state `Css = 3.03 ± 0.39 ng/mL`, ~`9.1 nM`; vs. i.m. `Cmax = 30.16 ± 5.85 ng/mL` or ~`90.8 nM` at `0.25 h`).
  - Unbound human plasma concentrations achievable via oral dosing would be sub-nanomolar to low-nanomolar, and systemic escalation to overcome low `%F` is precluded by severe dose-limiting vascular, cardiac, and hematologic toxicity.

---

## 4. Clinical Safety & Toxicology (Disqualifying Hazards)
1. **Epidemic Dropsy & Vascular/Hematologic Toxicity:** Sanguinarine chloride is the causative toxin of **epidemic dropsy** (from argemone oil adulteration), presenting with widespread capillary dilation, vascular leakage, severe bilateral edema, glaucoma, heart failure, and hemolytic anemia (`PMID:37182084`, `PMID:34081931`). In human erythrocytes (`1–100 uM`, 24 h), sanguinarine chloride causes dose-dependent hemolysis, eryptosis (phospholipid scrambling and Ca2+ influx), and selective platelet/lymphocyte toxicity (`PMID:34081931`).
2. **Genotoxicity, Pre-Neoplasia & Carcinogenicity:** Sanguinarine intercalates DNA, induces oxidative/endoplasmic reticulum stress and `8-hydroxyguanine` DNA lesions, and is epidemiologically associated with pre-neoplastic **oral leukoplakia** from chronic oral care exposure as well as proposed involvement in gallbladder carcinoma (`PMID:29173498`, `PMID:22318955`).
3. **Cardiotoxicity:** Causes cardiac malformations, bradycardia/reduced stroke volume, and cardiomyocyte apoptosis/ROS generation via MAPK (`JNK`/`p38`) and caspase-3/9 activation in zebrafish and HL1 cardiomyocytes (`PMID:34744004`).
4. **Broad Cytotoxicity & Escharotic Activity:** Acts as a non-selective cytotoxic/escharotic agent (basis of tissue-destructive black salve use; `PMID:29603306`, `PMID:29173498`).

---

## 5. Conclusion
Although `sanguinarium-chloride` (`BROAD_03884`, CAS `5578-73-4` / `2447-54-3`) has no prior literature linking it to `ROCK2` (`CHEMBL2973`) and achieves a strong docking score (`-10.281 kcal/mol`), it is **rejected on clinical safety grounds (`REJECTED_CLINICAL_SAFETY`)**. Its DNA-intercalating genotoxicity, epidemiological link to oral leukoplakia (`PMID:22318955`, `PMID:29173498`), cardiotoxicity (`PMID:34744004`), hemolytic/epidemic dropsy toxicity (`PMID:34081931`, `PMID:37182084`), and `<1%` oral bioavailability (`PMID:31943246`) render it non-viable for human geroprotective repurposing under any regimen.